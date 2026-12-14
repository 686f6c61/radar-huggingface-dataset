# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). El trabajo lo publica el usuario hletrd, con pesos empaquetados en el formato de tiles de TT-NN y un esquema de cuantizacion en coma flotante por bloques (block floating point, BFP) desarrollado por Xylolabs: el MLP se almacena en bfloat4_b, la atencion en bfloat8_b y el resto de capas permanece en bf16. El resultado es un checkpoint de aproximadamente 6,27 GB empaquetado que conserva una divergencia KL media de 0,0470 frente al modelo en BF16, medida sobre 16.104 posiciones de texto en ingles y coreano.

El interes de esta ficha no esta en el modelo base, que es un transformer denso de 7.000 millones de parametros con 32.000 tokens de contexto y licencia Apache 2.0, sino en la ruta de despliegue: permite ejecutar un LLM instructivo de tamano medio en hardware de inferencia no-GPU con un consumo de memoria reducido. Frente a la alternativa de servir el mismo modelo en BF16 (unos 15 GB), la variante BFP4 recorta el peso a menos de la mitad a costa de una degradacion medible pero acotada.

Es relevante ahora porque ejemplifica la maduracion del ecosistema de cuantizacion especifico para aceleradores, con formatos propietarios (tiles Tensix) y herramientas propias de carga y desempaquetado. Quien vaya a desplegar en Tenstorrent debe asumir que el modelo no se carga con `transformers` directamente: requiere `tensix-runner` o un paso previo de conversion a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | ingles (declarado en la model card); el modelo base soporta mas idiomas, no verificados aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), no safetensors estandar; conversion a bf16 posible con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y activacion SwiGLU en el MLP, entrenado por el equipo Qwen sobre un corpus multilingue de varios billones de tokens y afinado con instrucciones y preferencias humanas. La model card de esta variante no documenta el proceso de entrenamiento del modelo base; solo describe la cuantizacion.

La innovacion tecnica esta en la cuantizacion. Se emplea block floating point con exponente compartido por bloque, en los formatos bfloat4_b y bfloat8_b propios de Tenstorrent, y los pesos se almacenan directamente como tiles de TT-NN para evitar conversion en tiempo de carga. La model card reporta una divergencia KL media frente a BF16 de 0,00158 para BFP8 y de 0,0470 para BFP4, calculada sobre WikiText-2 y Wikipedia en coreano. No se indica si hubo calibracion especifica ni cuantas muestras se usaron para el proceso de cuantizacion.

## Capacidades

- Generacion de texto instructiva y conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matematicas de nivel medio, adecuado para tareas de varios pasos.
- Generacion de codigo y explicacion de fragmentos de codigo.
- Soporte de tool calling y function calling del modelo base (la model card de la cuantizacion no lo verifica explicitamente).
- Capacidades multilingues del modelo base, aunque la model card declara solo ingles para esta variante.
- No incluye vision, audio ni modo de razonamiento extendido: es un modelo de texto puro.
- La cuantizacion BFP4 degrada con mas intensidad las capas MLP, lo que puede afectar tareas que dependen de calculo numerico fino.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar un asistente conversacional en Wormhole o Blackhole usando `tensix-runner`, aprovechando el formato de tiles para evitar conversion en caliente y reducir el uso de memoria a unos 6,3 GB.
- Servicio de chat con contexto largo: el modelo admite hasta 32.768 tokens, suficiente para resumir documentos extensos o mantener conversaciones prolongadas en un unico prompt.
- Generacion de codigo en pipelines internos: el modelo base tiene buen rendimiento en tareas de programacion; la variante BFP4 es valida para autocompletado y revision de parches donde no se requiere precision numerica extrema.
- Prototipado de agentes con tool calling: integrar el modelo en un bucle de agente que llame a APIs externas mediante function calling, siempre que la perdida de calidad por cuantizacion sea aceptable.
- Evaluacion de hardware: usar esta ficha como banco de pruebas para medir el impacto real de BFP4 frente a BFP8 y BF16 en tareas de generacion, comparando la divergencia KL reportada con metricas aguas abajo.
- Educacion e investigacion: experimentar con cuantizacion block floating point en un modelo abierto de 7B sin necesidad de infraestructura GPU, usando las herramientas de Xylolabs para desempaquetar y analizar los pesos.
- Despliegue en entornos con restricciones de memoria: cuando el presupuesto de VRAM o de memoria de acelerador es limitado, la variante BFP4 permite cargar el modelo completo donde BF16 no cabria.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Formato | Tamano empaquetado | KL media a BF16 |
|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6,269 GB | 0,0470 |
| BFP8 (atencion y MLP bfloat8_b) | 9,121 GB | 0,00158 |

La KL se calcula sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible, ni en Blackhole (TT-QuietBox 2) segun la propia model card.

## Requisitos de hardware

- Acelerador Tenstorrent Tensix (Wormhole o Blackhole); no es un modelo pensado para GPU convencional.
- Memoria necesaria: aproximadamente 6,3 GB para BFP4 y 9,1 GB para BFP8, mas overhead de runtime de TT-NN.
- No cabe en una GPU de consumo como la RTX 4090 en su formato nativo de tiles; para usarlo en GPU habria que desempaquetar a bf16 (unos 15 GB) y cargarlo con `transformers`, lo que si cabe en una RTX 4090 de 24 GB.
- Software: `tensix-runner` version e4361257 o posterior; `tensix-bfp-gptq` para el desempaquetado a bf16.
- Opciones de despliegue: `tensix-runner` (nativo), o conversion a bf16 y uso de vLLM, TGI o llama.cpp con el checkpoint resultante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (esta ficha) | 7B | 32.768 | BFP4/BFP8 en tiles Tensix | Apache 2.0 | NPU Tenstorrent |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 | bf16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-7B-Instruct-GGUF (variantes de la comunidad) | 7B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | CPU/GPU via llama.cpp |
| Llama 3.1 8B Instruct | 8B | 131.072 | bf16, GGUF, AWQ, GPTQ | Llama 3.1 Community License | GPU/CPU |

La comparativa directa mas util es con el propio Qwen2.5-7B-Instruct en bf16 y con sus cuantizaciones GGUF: esta variante gana en integracion con Tenstorrent y en tamano empaquetado, pero pierde portabilidad y no ofrece benchmarks de tareas publicados. Frente a Llama 3.1 8B, el modelo base Qwen2.5 tiene menos contexto (32K frente a 128K) y una licencia mas permisiva (Apache 2.0).

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card; el comportamiento multilingue del modelo base no esta verificado en esta cuantizacion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16, que puede traducirse en degradacion perceptible en tareas de razonamiento o codigo; BFP8 es mucho mas fiel (0,00158).
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Los pesos no se cargan con `transformers` directamente: requieren `tensix-runner` o un paso de desempaquetado a bf16.
- No hay resultados de benchmarks de tareas ni de rendimiento en Blackhole publicados; el despliegue en TT-QuietBox 2 no esta validado segun la model card.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos respecto al modelo base.
- El repositorio tiene 13,2 GB porque incluye varias carpetas de formatos; descargar solo la carpeta necesaria para evitar consumo innecesario de disco.
- La model card menciona que las carpetas empaquetadas conservan los valores identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
