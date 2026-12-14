# keptn/gemma4-31b-exl3

## Resumen

Gemma 4 31B-it EXL3 (KTQ-v1) es una cuantización del modelo multimodal google/gemma-4-31B-it, publicada por el usuario keptn, empaquetada específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA 4. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint oficial de Google a un formato propietario de pesos con trellis EXL3-V3 y precisión mixta, orientada a reducir el espacio en VRAM sin degradar de forma apreciable la calidad frente al original en bf16.

El interés de esta ficha es doble: por un lado, permite ejecutar un modelo de 31 mil millones de parámetros con capacidades de visión, vídeo, razonamiento y tool calling en hardware AMD consumer y profesional (Radeon AI PRO R9700 con 32 GB), algo que con pesos bf16 sería inviable en esas tarjetas. Por otro, demuestra una técnica de cuantización (KTQ-v1 con codebook `mad`) que compite en calidad con cuantizaciones int8 clásicas ocupando entre un 21 % y un 50 % menos de espacio.

La ventana de contexto declarada es de 262.144 tokens, con soporte de decodificación especulativa mediante la cabeza asistente propia de Gemma 4 y seis tokens de borrador adaptativos. El repositorio ocupa 91,1 GB porque incluye las cuatro variantes de cuantización (3,25, 4,07, 4,89 y 6,0 bits por peso), aunque cada archivo individual pesa entre 16,77 y 26,15 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, vídeo) con capas lineales en trellis EXL3-V3; base google/gemma-4-31B-it |
| Parametros totales | 31 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis KTQ-v1 con codebook `mad`; 3,25, 4,07, 4,89 y 6,0 bits por peso; activaciones int8 (a8g128); `lm_head` int8 con escala bf16 por cada 128 pesos; embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor radiance); no compatible con safetensors, GGUF ni otros runtimes |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-31B-it, un transformer multimodal que acepta texto, imagen y vídeo como entradas. Esta publicación no entrena ni afina el modelo: parte del checkpoint oficial y sustituye las capas lineales de los bloques del transformer por pesos en trellis EXL3-V3, con precisión mixta por capa (entre 2,75 y 6,0 bits por capa en las mezclas de 3,25, 4,07 y 4,89 bpw, y 6,0 bits uniformes en el archivo de 6,0 bpw). El resto de componentes (embeddings en bf16, `lm_head` en int8) se mantiene en mayor precisión para preservar la calidad de la distribución de salida.

La innovación técnica principal es el esquema de cuantización KTQ-v1 con codebook `mad`, que según la model card alcanza una divergencia KL muy cercana a la de una cuantización int8 de referencia (0,00236) incluso en el archivo de 4,07 bpw (0,00608), con una tasa de acuerdo top-1 del 98,0 %. Además, el motor radiance aprovecha la cabeza asistente de Gemma 4 como modelo borrador para decodificación especulativa con seis tokens y ventana adaptativa, lo que multiplica el throughput en decodificación. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información corresponde a la model card oficial de Google, no a esta conversión.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imágenes (image-text-to-text) y de vídeo como entradas multimodales.
- Modo de razonamiento explícito (thinking) activable por petición mediante `chat_template_kwargs` con `enable_thinking`.
- Soporte de tool calling / function calling, probado según la model card en configuraciones de 1 y 2 GPUs.
- Soporte de rol de sistema y plantilla de chat propia de Gemma 4.
- Decodificación especulativa con la cabeza asistente de Gemma 4 (seis tokens de borrador, ventana adaptativa).
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Generación de código y matemáticas: presumibles por herencia del modelo base, pero no verificadas en esta publicación.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana y KV cache en int8, el modelo puede mantener conversaciones o analizar documentos extensos (informes, expedientes, bases de código) sin truncar, siempre que se despliegue en dos o cuatro R9700 para disponer de contexto completo.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de facturas, informes escaneados o capturas de pantalla en un pipeline interno, con la ventaja de que el vision tower puede ubicarse en RAM (`vision-tower-placement: ram`) para liberar VRAM.
- Procesamiento de vídeo para monitorización o resumen: la entrada de vídeo permite generar descripciones, resúmenes o alertas sobre clips, adecuado en entornos donde ya se dispone de hardware AMD RDNA 4.
- Agentes con tool calling: integrado en un orquestador que exponga funciones (APIs internas, consultas a bases de datos), el modelo puede encadenar llamadas multi-paso; la model card confirma pruebas de tool calls en tp 1 y tp 2.
- Razonamiento asistido con modo thinking: para tareas de análisis, depuración o planificación donde se requiere una cadena de razonamiento explícita, activable por petición sin recompilar el modelo.
- Despliegue on-premise con hardware AMD: organizaciones con Radeon AI PRO R9700 que quieran evitar GPUs NVIDIA pueden servir el modelo con radiance en Docker, con throughput de hasta 255 tokens/s en decodificación con cuatro tarjetas.
- Evaluación de técnicas de cuantización: investigadores que comparen KTQ-v1 frente a int8 o GGUF pueden usar los cuatro archivos publicados y la tabla de KL incluida para reproducir el análisis de degradación.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Sí aporta métricas de calidad de la cuantización (distancia KL frente al original bf16 en 80 preguntas de MT-Bench, ambos turnos, 42.283 tokens de respuesta) y de velocidad en Radeon AI PRO R9700 a 300 W con radiance 2.3.0.

| Archivo | Tamano | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| `gemma4-31b-i8g` (referencia int8, radiance 1.13) | 33,37 GiB | 0,00236 | 98,8 % |
| EXL3 6,0 bpw | 26,15 GiB | 0,00245 | 98,7 % |
| EXL3 4,89 bpw | 22,36 GiB | 0,00317 | 98,6 % |
| EXL3 4,07 bpw | 19,57 GiB | 0,00608 | 98,0 % |
| EXL3 3,25 bpw | 16,77 GiB | 0,0183 | 96,6 % |
| `gemma4-31b-w5` (referencia 5 bits) | 23,36 GiB | 0,00792 | 97,8 % |
| `gemma4-31b-a4` (referencia 4 bits) | 19,95 GiB | 0,0246 | 96,1 % |

Velocidad con el archivo de 4,07 bpw (BetterBench 0.6.1, temperatura 0,7, KV en i8, seis tokens de borrador adaptativos, contexto de 262.144, ocho secuencias, thinking desactivado):

| 4,07 bpw | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---:|---:|---:|
| Decodificación, un stream (tok/s) | 96,4 | 168,0 | 255,0 |
| Prefill a 24k tokens (tok/s) | 1.703 | 3.034 | 4.095 |
| Cuatro streams, total (tok/s) | 189 | 321 | 460 |

## Requisitos de hardware

- VRAM: cada archivo requiere al menos su propio tamaño más el KV cache. El de 3,25 bpw (16,77 GiB) y el de 4,07 bpw (19,57 GiB) caben en una sola tarjeta de 32 GB; el de 4,89 bpw (22,36 GiB) también, pero con menos margen de contexto; el de 6,0 bpw (26,15 GiB) no cabe en una sola tarjeta.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, RDNA 4) es la plataforma probada. Se ha validado con 1, 2 y 4 tarjetas.
- Consumer GPU: no se confirma compatibilidad con GPUs de consumo (Radeon RX 9000 series u otras RDNA 4); la model card solo menciona R9700. No hay soporte documentado para NVIDIA ni para ROCm fuera de RDNA 4.
- Despliegue: exclusivamente mediante el motor radiance 2.3.0 o superior (imagen Docker `stilldeadcode/radiance:2.3.0`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad`.
- Configuración de paralelismo: `tp: 1`, `tp: 2` o `tp: 4`. Con tres tarjetas no funciona porque las 32 cabezas de atención no se dividen entre tres.
- Latencia y throughput: ver tabla de benchmarks; 96,4 tok/s en decodificación con una tarjeta y 255 tok/s con cuatro, siempre con el archivo de 4,07 bpw.
- Memoria de contexto: con una tarjeta y 4,07 bpw se dispone de 275.344 tokens de pool KV (1,1 contextos completos); con cuatro tarjetas, 2.097.248 tokens (8 contextos completos de 262.144).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/gemma4-31b-exl3 (4,07 bpw) | 31B | 262.144 | `.rad` / radiance en AMD RDNA 4 | Apache 2.0 | Hugging Face, 194 descargas |
| google/gemma-4-31B-it (bf16) | 31B | 262.144 (heredado) | safetensors / transformers, vLLM, TGI | Gemma (terminos propios) | Hugging Face oficial |
| gemma4-31b-i8g (referencia int8 de la propia model card) | 31B | 262.144 | `.rad` / radiance | Apache 2.0 (presumible) | Archivado, no publicado como repo activo |
| gemma4-31b-a4 (referencia 4 bits de la propia model card) | 31B | 262.144 | `.rad` / radiance | Apache 2.0 (presumible) | Archivado, no publicado como repo activo |

La comparación más directa es con el checkpoint bf16 original: esta versión ocupa entre un 21 % y un 50 % menos de espacio y mantiene una KL muy baja, pero pierde portabilidad total al quedar atada a radiance y a GPUs AMD RDNA 4. Frente a las referencias int8 y 4 bits del propio autor, el archivo de 4,07 bpw mejora la KL de la referencia de 4 bits (0,00608 frente a 0,0246) con un tamaño similar (19,57 frente a 19,95 GiB).

## Limitaciones y advertencias

- La velocidad solo se ha medido para el archivo de 4,07 bpw; el resto de variantes no tiene cifras publicadas.
- Las pruebas de velocidad con 2 y 4 tarjetas usan `tp-wire: wht6`, mientras que el Quick start emplea el wire por defecto de radiance; los resultados pueden diferir en producción.
- Las imágenes y el vídeo no se han comparado con HF transformers para estos archivos; solo se verifica que el vision tower del 4,07 bpw es idéntico byte a byte al de la referencia `gemma4-31b-a4`.
- El formato `.rad` es propietario y solo lo lee radiance; no hay conversión documentada a GGUF ni a safetensors.
- Requiere hardware AMD RDNA 4 (probado en R9700); no hay soporte documentado para NVIDIA, ROCm en otras arquitecturas ni GPUs de consumo.
- Con tres tarjetas no funciona por la división de las 32 cabezas de atención.
- El archivo de 6,0 bpw no cabe en una sola tarjeta y exige al menos dos.
- Riesgo de alucinación y sesgos: no evaluados en esta publicación; dependen del modelo base Gemma 4 y de su model card oficial.
- Idiomas soportados no declarados en esta ficha; conviene consultar la model card de google/gemma-4-31B-it.
- Aunque la licencia del repo es Apache 2.0, el modelo base Gemma tiene sus propios términos de uso que pueden imponer restricciones adicionales al uso comercial; verificar antes de desplegar.
- Solo 194 descargas y 0 likes en el momento de la consulta: comunidad pequeña, sin garantías de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma4-31b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Motor radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset de referencia MT-Bench human judgments: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
