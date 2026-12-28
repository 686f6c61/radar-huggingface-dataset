# experimentalmachines/Llama-3.2-3B-Instruct-q8kv-ExecuTorch

## Resumen

`experimentalmachines/Llama-3.2-3B-Instruct-q8kv-ExecuTorch` es una version cuantizada de meta-llama/Llama-3.2-3B-Instruct preparada para ejecutarse en CPU mediante ExecuTorch (XNNPACK), orientada a inferencia on-device en Android. El paquete redistribuye peso cuantizado a 4 bits (GPTQ, esquema 8da4w) y anade una cache KV almacenada en 8 bits en lugar de 32, lo que reduce el consumo de memoria durante la generacion en ventanas de contexto largas.

La relevancia de esta publicacion es que el proyecto comparativo del autor indica que la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la variante de cache de 32 bits con la ventana casi llena, con mayor ganancia en contextos largos. Sin embargo, el propio autor advierte que esta version no cumple su umbral de calidad: conserva el primer token del modelo original mas de 5 puntos porcentuales menos que la version de cache de 32 bits, por lo que recomienda esta ultima para uso en produccion.

Se publican cinco ficheros `.pte`, todos de ~2,21-2,24 GB, que corresponden a ventanas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens. El modelo base hereda la arquitectura, tamano y licencia de Llama 3.2, por lo que las especificaciones de arquitectura de la familia no se detallan en esta model card y se marcan como no disponibles en la tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (derivada de Llama 3.2; detalles de la arquitectura base no disponibles) |
| Parametros totales | No disponible (modelo base: Llama 3.2 3B; el numero exacto no se indica en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, segun el fichero `.pte` elegido |
| Tipos de cuantizacion | Pesos 4 bits (GPTQ, esquema 8da4w); cache KV a 8 bits (`q8kv`); variante de cache 32 bits publicada aparte |
| Idiomas soportados | No disponible en la model card (los hereda de Llama 3.2) |
| Licencia | llama3.2 (licencia Llama 3.2; se incluyen `LICENSE.txt` y `USE_POLICY.md` originales) |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK/CPU; tamano por fichero ~2,21-2,24 GB |

Ficheros publicados:

| Fichero | Ventana | Tamano | Primer token del original conservado |
|---|---|---|---|
| `xnnpack/Llama-3.2-3B-Instruct-q8kv-8da4w-gptq-2k.pte` | 2.048 tokens | 2,21 GB | 12 de 12 |
| `xnnpack/Llama-3.2-3B-Instruct-q8kv-8da4w-gptq-4k.pte` | 4.096 tokens | 2,21 GB | 12 de 12 |
| `xnnpack/Llama-3.2-3B-Instruct-q8kv-8da4w-gptq-8k.pte` | 8.192 tokens | 2,21 GB | 12 de 12 |
| `xnnpack/Llama-3.2-3B-Instruct-q8kv-8da4w-gptq-16k.pte` | 16.384 tokens | 2,22 GB | 12 de 12 |
| `xnnpack/Llama-3.2-3B-Instruct-q8kv-8da4w-gptq-32k.pte` | 32.768 tokens | 2,24 GB | 12 de 12 |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `meta-llama/Llama-3.2-3B-Instruct` (revision `0cb88a4f764b`). La card no describe la arquitectura interna del transformer base, por lo que los detalles de capas, dimensiones o mecanismo de atencion se marcan como no disponibles. Lo que si se especifica es el pipeline de conversion: los pesos 4 bits son identicos a los de la publicacion previa del mismo autor con cache de 32 bits, `experimentalmachines/Llama-3.2-3B-Instruct-ExecuTorch`, y la anchura de la cache KV queda fijada dentro de cada `.pte`.

No se reportan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que el autor no reentrena el modelo base, solo lo cuantiza y lo exporta a ExecuTorch. La innovacion tecnica destacada es el almacenamiento de la cache KV en 8 bits, pensado para reducir uso de memoria y acelerar la escritura de la cache en ventanas casi completas. Los binarios se generaron con ExecuTorch 1.5.1 y requieren esa version o superior, ademas de las ops personalizadas de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados; segun la card, cinco ficheros de cinco familias distintas tambien se ejecutaron en 1.6.0 y 1.7.0 sobre x86.

## Capacidades

- Generacion de texto (pipeline `text-generation`), heredada de Llama 3.2 3B Instruct.
- Instruccion y formato conversacional propios de una variante Instruct del modelo base.
- Ejecucion on-device en CPU con XNNPACK, sin requerir GPU ni acelerador externo.
- Ventanas de contexto configurables por fichero, desde 2.048 hasta 32.768 tokens.
- Reduccion de memoria de cache KV al almacenar en 8 bits en lugar de 32.
- Compatibilidad con las apps mencionadas por el autor: `openweights` y ExecuServe para Android (en ExecuServe el nombre corto del modelo termina en `-q8kv`).
- Tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de texto en Android sin conexion: el fichero `.pte` se ejecuta sobre CPU con XNNPACK, de modo que una app puede ofrecer generacion de texto local sin depender de red ni de GPU.
- Redaccion y reescritura corta en aplicaciones moviles: las ventanas de 2k y 4k tokens cubren tareas de resumen, reescritura y respuesta a mensajes con un unico fichero de ~2,21 GB.
- Analisis de documentos largos en el dispositivo: los ficheros de 16k y 32k permiten pasar articulos, contratos o conversaciones extensas en una misma llamada, con menos coste de memoria que la variante de cache 32 bits.
- Prototipado de pipelines de IA en movil: el paquete sirve para validar integraciones con ExecuTorch, las ops `llama::custom_quantized_sdpa` y las apps `openweights` o ExecuServe antes de pasar a un modelo de mayor tamano.
- Aplicaciones privadas con datos sensibles: al ejecutarse localmente, el texto del usuario no sale del dispositivo, lo que encaja en escenarios de salud, legal o empresa con politicas de residencia de datos.
- Uso educativo y de investigacion sobre cuantizacion: los ficheros permiten reproducir las mediciones del autor (por ejemplo, KL frente al modelo original en prompts reservados) y estudiar el efecto de reducir la cache KV a 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La card proporciona mediciones de fidelidad de la cuantizacion en el fichero de 2k, sobre x86 con ExecuTorch 1.5.1, usando 141 prompts reservados (primer token) y 1.178 tokens a lo largo de las respuestas del propio modelo original; un KL menor indica mayor cercania al original.

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Reservado: primer token del original conservado | 71,6 % | 77,3 % |
| Reservado: KL medio | 0,221 | 0,259 |
| A lo largo de las respuestas: token del original conservado | 96,4 % | 97,3 % |
| A lo largo de las respuestas: KL medio | 0,031 | 0,032 |

El autor aclara que se trata de mediciones de eleccion de primer token y de distribucion, no de precision en tareas. Ademas, indica que las ventanas mas largas usan los mismos pesos y solo se comprobaron en la tabla del primer token (12 de 12 en todos los casos). No hay tiempos medidos en telefono para estos ficheros; el estudio comparado del autor con otros cuatro modelos reporta una velocidad de escritura de respuestas 1,2-3,4 veces superior con cache de 8 bits frente a 32 bits con la ventana casi llena, y un tiempo de lectura del prompt similar o algo menor.

## Requisitos de hardware

- VRAM estimada: no disponible como VRAM; el modelo esta pensado para CPU con XNNPACK, y cada fichero ocupa entre 2,21 y 2,24 GB en disco o memoria.
- GPU recomendadas: no aplica; la exportacion es para CPU (XNNPACK). No se indican requisitos de GPU.
- Cabida en GPU consumer: no aplica, al ser una exportacion de CPU.
- Despliegue: ExecuTorch 1.5.1 o posterior con las ops `llama::custom_quantized_sdpa` y kernels cuantizados; apps `openweights` y ExecuServe en Android. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han medido tiempos en telefono para estos ficheros; en el estudio del autor con otros modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Cache KV | Licencia | Estado de calidad |
|---|---|---|---|---|---|---|
| `experimentalmachines/Llama-3.2-3B-Instruct-q8kv-ExecuTorch` (este) | Base Llama 3.2 3B | 2k-32k segun fichero | `.pte` / ExecuTorch CPU | 8 bits | llama3.2 | No cumple el umbral de calidad del autor |
| `experimentalmachines/Llama-3.2-3B-Instruct-ExecuTorch` | Base Llama 3.2 3B | no disponible | `.pte` / ExecuTorch CPU | 32 bits | llama3.2 | Recomendado por el autor como opcion mas segura |
| `meta-llama/Llama-3.2-3B-Instruct` | ~3B | no disponible en la ficha | safetensors (modelo original) | FP32 | llama3.2 | Referencia de calidad; requiere mas memoria |

No se dispone de comparaciones con otras alternativas on-device (por ejemplo, otros exportadores a GGUF o LiteRT) en la informacion proporcionada.

## Limitaciones y advertencias

- La cache de 8 bits no cumple el umbral de calidad del autor: conserva el primer token del original 71,6 % frente a 77,3 % de la cache de 32 bits, mas de 5 puntos de diferencia. El propio autor recomienda los ficheros de cache de 32 bits para uso seguro.
- Las mediciones de calidad se hicieron en x86 con ExecuTorch 1.5.1 y sobre el fichero de 2k; las ventanas mayores solo se comprobaron en el primer token (12 de 12) y no en tareas.
- No hay tiempos medidos en telefono para estos ficheros; las cifras de velocidad provienen de un estudio con otros cuatro modelos.
- Requiere ExecuTorch 1.5.1 o superior con ops personalizadas (`llama::custom_quantized_sdpa`) y kernels cuantizados; versiones antiguas no son compatibles.
- La licencia Llama 3.2 impone condiciones de uso (se incluyen `LICENSE.txt`, `USE_POLICY.md` y `NOTICE`); debe revisarse antes de un uso comercial.
- No se han publicado datos de sesgos, riesgos de alucinacion ni cobertura de idiomas en esta ficha; estos aspectos heredan del modelo base.
- El repositorio ocupa 11,1 GB y agrupa los cinco ficheros; cada despliegue solo necesita el `.pte` de la ventana elegida.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Llama-3.2-3B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Version con cache 32 bits del autor: https://huggingface.co/experimentalmachines/Llama-3.2-3B-Instruct-ExecuTorch
- Estudio de cache KV del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Licencia: `LICENSE.txt`, `USE_POLICY.md` y `NOTICE` en el propio repositorio
