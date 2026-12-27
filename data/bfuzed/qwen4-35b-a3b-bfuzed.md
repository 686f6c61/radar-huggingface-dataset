# BFuzed/Qwen4-35B-A3B-BFuzed

## Resumen

Qwen4-35B-A3B-BFuzed es una redistribución en cuatro niveles de compresión del modelo Qwen4-35B-A3B de Qwen, publicada por BFuzed para ejecutarse en su motor de inferencia gratuito para GPU NVIDIA en Windows y Linux. Es un modelo de arquitectura Mixture of Experts (MoE) con un total de 35.000 millones de parámetros, de los que aproximadamente 3.000 millones se activan por token, y entrada multimodal de tipo imagen-texto.

Su relevancia está en la eficiencia: el nivel lossless (BFuzed16, 52,7 GB) conserva los pesos BF16 originales bit a bit, mientras que los niveles inferiores (hasta 29,9 GB) cuantizan los expertos usando el formato EXL3 de ExLlamaV3 y mantienen una coincidencia Top-1 de entre el 96,6 % y el 97,5 % frente al original. Gracias a la activación dispersa de la MoE, el modelo puede ejecutarse con GPUs de 10 GB de VRAM, repartiendo el resto de pesos en RAM, con una penalización de velocidad menor que la de un modelo denso equivalente. Se apoya además en decodificación especulativa con un modelo draft DFlash2 de 0,8 GB.

La publicación es reciente (creada en diciembre de 2026) y tiene un uso muy limitado todavía (37 descargas, 0 likes), por lo que debe considerarse disponible pero poco contrastada por la comunidad. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal imagen-texto |
| Parametros totales | ~35.000 millones |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible (se mencionan pruebas con prompts de 128K tokens) |
| Tipos de cuantizacion | BFuzed16 (BF16 lossless), BFuzed8.88, BFuzed7.89, BFuzed6.59 (EXL3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bfuzed` (propietario del motor BFuzed); draft model en `.safetensors` |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 200,5 GB |
| Modelo draft | RadixArk/Qwen4-35B-A3B-Dflash2 (0,8 GB, Apache 2.0) |
| Tabla PLE compartida | 41,0 GB (se mantiene en SSD) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño. La pipeline declarada es image-text-to-text, es decir, acepta imágenes y texto como entrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card es una ficha de redistribución cuantizada y no del modelo original.

La innovación técnica de esta versión está en el motor BFuzed. En el nivel BFuzed16 se almacenan los exponentes de los pesos BF16 en menos bits dejando intactos el signo y la fracción, y la GPU reconstruye cada peso bit a bit durante el cálculo. Los niveles menores cuantizan los expertos con el formato EXL3 de ExLlamaV3, y BFuzed6.59 cuantiza además aproximadamente la mitad de los pesos no pertenecientes a expertos. Se añade decodificación especulativa con el modelo draft DFlash2: el draft propone tokens y el modelo principal los verifica, de modo que la salida permanece idéntica token a token mientras aumenta la velocidad. Existe una tabla de búsqueda (PLE) lossless de 41,0 GB compartida por todos los niveles, que reside en el SSD.

## Capacidades

- Generación de texto y razonamiento, con la capacidad heredada del modelo base Qwen4-35B-A3B.
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`).
- Generación de código y matemáticas: la documentación incluye pruebas específicas en código y matemáticas.
- Conversaciones multiturno con ventanas largas (se han probado prompts de 128K tokens).
- Decodificación especulativa integrada mediante el draft model DFlash2, con salida idéntica al modelo principal.
- Servido a través de APIs compatibles con OpenAI y Anthropic.
- Compatibilidad declarada con herramientas de desarrollo de agentes: Claude Code, Codex, Open WebUI, Continue, Cline y OpenCode.
- Tool calling y uso como agente: no se detalla de forma explícita en la información disponible, aunque el soporte de los clientes citados y las pruebas en sesiones de agente sugieren capacidad de uso en flujos agénticos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno de forma local, servido mediante la API compatible con OpenAI en `http://127.0.0.1:8816/v1`, sin enviar datos a terceros.
- Generación de código en producción: puede integrarse en clientes como Continue o Cline y en flujos de desarrollo asistido por agentes, con velocidades de 324-548 tokens/s en tareas de código según el modelo de GPU.
- Asistente de programación con Claude Code o Codex: el motor expone endpoints compatibles con las APIs de OpenAI y Anthropic, lo que permite conectar estos clientes con el modelo local.
- Procesamiento de documentos con imágenes: la entrada imagen-texto permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Asistentes de análisis con prompts largos: la ventana extendida (probada hasta 128K tokens) permite resumir o consultar documentos extensos, con velocidades de prefill de hasta 13.483 tokens/s en RTX 5090.
- Inferencia local en estaciones de trabajo con GPU consumer: con 10-12 GB de VRAM y 48 GB de RAM se puede ejecutar BFuzed6.59, útil para entornos con restricciones de privacidad o sin acceso a la nube.
- Despliegue en entornos aislados o sin conexión: al ser un motor autónomo con archivos locales y verificaciones SHA256, es apto para instalaciones on-premise.

## Benchmarks y rendimiento

Calidad frente al modelo original (KLD sobre WikiText, Top-1 match en conversaciones):

| Nivel | Tamano (GB) | VRAM (GiB) | KLD | Top-1 match |
|---|---:|---:|---:|---:|
| BFuzed16 | 52,7 | 46,1 | lossless | lossless |
| BFuzed8.88 | 40,3 | 34,9 | 0,0114 | 97,5 % |
| BFuzed7.89 | 35,8 | 30,8 | 0,0155 | 97,1 % |
| BFuzed6.59 | 29,9 | 25,3 | 0,0225 | 96,6 % |

Velocidad de inferencia (tokens/s, una petición, temperatura 0,6):

| GPU | Nivel | Conversacion | Codigo | Prefill, prompt 32K |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 268 | 298 | 11.360 |
| RTX 5090 | BFuzed6.59 | 346 | 548 | 13.483 |
| RTX 4090 | BFuzed6.59 | 206 | 324 | 9.051 |
| RTX 3090 | BFuzed6.59 | 140 | 210 | 4.806 |

Picos en RTX 5090: 828 tokens/s en generación (cambio pequeño en un archivo de código, temperatura 0) y 14.860 tokens/s en prefill con un prompt de 128K. En comparación con formatos GGUF, la documentación del autor indica que BFuzed8.88 y BFuzed7.89 son más cercanos al original que UD-Q8_K_XL, y BFuzed6.59 está a la par de UD-Q6_K_XL. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima: 10 GB, suficiente para ejecutar BFuzed6.59 con parte de los pesos en RAM.
- Recomendaciones de VRAM y RAM por el autor:
  - 10-12 GB VRAM → BFuzed6.59, 48 GB de RAM.
  - 16-24 GB VRAM → BFuzed6.59, 32 GB de RAM.
  - 32 GB VRAM → BFuzed6.59 con los pesos en VRAM, 16 GB de RAM.
  - 64 GB de VRAM (dos GPU) → BFuzed16 completo en VRAM, 16 GB de RAM.
- GPUs citadas en las mediciones: RTX 5090, RTX 4090 y RTX 3090.
- Disco: el nivel BFuzed6.59 ocupa 29,9 GB, BFuzed16 52,7 GB, más la tabla PLE compartida de 41,0 GB, que reside en SSD; también 0,8 GB para el draft model.
- Opciones de despliegue: motor BFuzed (Windows y Linux, gratuito, API compatible con OpenAI y Anthropic en `http://127.0.0.1:8816/v1`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rokuro estimado: prefill de 4.806 a 14.860 tokens/s según GPU y longitud del prompt; generación de 140 a 828 tokens/s según GPU, nivel y tarea.
- Almacenamiento: si la RAM no alcanza los requisitos indicados, parte del modelo se lee del SSD, lo que ralentiza gravemente la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BFuzed (este) | 35B totales / ~3B activos | no disponible | `.bfuzed` | Apache 2.0 | Cuantización lossless a 52,7 GB; cuatro niveles; solo motor BFuzed |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Original sin comprimir; requiere mucha más VRAM |
| UD-Q8_K_XL (GGUF de Qwen4-35B-A3B) | 35B totales | no disponible | GGUF | Apache 2.0 | Según el autor, BFuzed8.88 y BFuzed7.89 tienen menor KLD que este |
| UD-Q6_K_XL (GGUF de Qwen4-35B-A3B) | 35B totales | no disponible | GGUF | Apache 2.0 | Según el autor, BFuzed6.59 está a la par en KLD |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | safetensors | Apache 2.0 | Modelo draft para decodificación especulativa, 0,8 GB |

## Limitaciones y advertencias

- Formato propietario: los pesos `.bfuzed` solo se ejecutan en el motor BFuzed; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Dependencia de la tabla PLE: todos los niveles requieren el archivo PLE de 41,0 GB hospedado en SSD, lo que añade almacenamiento y latencia de acceso.
- Sin datos de benchmarks académicos: no hay resultados de MMLU, HumanEval o GSM8K, por lo que la calidad solo está documentada frente al propio modelo original.
- Idiomas no disponibles: la información no detalla qué idiomas soporta el modelo, sesgos ni calidad multilingüe.
- Sin información sobre sesgos o alucinación: la model card no incluye advertencias ni evaluaciones sobre sesgos étnicos, de género o de dominio, ni sobre tasas de alucinación.
- Licencia: Apache 2.0 permite uso comercial, pero la documentación no detalla si el uso comercial del motor BFuzed tiene condiciones distintas.
- Madurez baja: el repositorio tiene 37 descargas y 0 likes; es una publicación reciente sin validación comunitaria.
- Rendimiento degradado si la RAM es insuficiente: cuando el modelo no cabe en VRAM más RAM, la lectura desde SSD hace la inferencia muy lenta.
- El modelo draft es opcional; sin él, se pierde el beneficio de la decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BFuzed/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor BFuzed: https://github.com/BFuzed/BFuzed
- Descarga del motor: https://bfuzed.com/download
- Documentación de conexión de clientes: https://bfuzed.com/docs/connect
- Benchmarks: https://bfuzed.com/benchmarks
- Investigación sobre compresión lossless: https://bfuzed.com/research/lossless-compression
- Investigación sobre niveles menores: https://bfuzed.com/research/smaller-levels
- Investigación sobre el motor: https://bfuzed.com/research/inside-the-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
