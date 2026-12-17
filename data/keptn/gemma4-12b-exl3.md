# keptn/gemma4-12b-exl3

## Resumen

`keptn/gemma4-12b-exl3` es una familia de contenedores cuantizados de precisión mixta del modelo multimodal `google/gemma-4-12B-it`, publicada por el usuario keptn para el motor de inferencia Radiance (versión 2.10.0 o superior) sobre GPUs AMD con ROCm y arquitectura RDNA4. La cuantización emplea KTQ-v1 (Knapsack Trellis Quant) con codebook EXL3-V3 `mad` y asignación por tensor mediante programación dinámica exacta tipo Knapsack Lagrangiano, con pasos fraccionarios de 1/8 de bit por peso.

El objetivo es reducir el peso de un modelo de 12.000 millones de parámetros desde los 24,95 GiB del BF16 hasta 7,26-9,71 GiB, de modo que quepa en tarjetas de consumo como la RX 9070 de 16 GB con una ventana de contexto de 262.144 tokens y caché KV en `i8`. La familia conserva íntegras en BF16 las torres multimodales (visión, vídeo y audio) e incluye la cabeza MTP nativa de Gemma 4 para decodificación especulativa con 6 tokens de borrador adaptativos.

Es relevante porque demuestra que es posible servir un modelo multimodal de 12B con contexto de 262k en una GPU de 16 GB manteniendo una fidelidad frente al BF16 de referencia superior al 97,2 % en Top-1 y un KLD medio por debajo de 0,01, algo que las cuantizaciones uniformes de 4 bits rara vez consiguen en modelos con torres multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión, vídeo y audio) con cabeza MTP para decodificación especulativa; 48 capas en el tronco |
| Parametros totales | 12B (según el nombre del modelo base `google/gemma-4-12B-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens con caché KV en `i8` |
| Tipos de cuantizacion | KTQ-v1 (EXL3-V3 `mad`, pasos de 1/8 bpw) en lineales del tronco; embedding en `w4nl` 4 bits (fwht128, grupo 128); LM head y MTP head en `i8` simétrico (grupo 128); normas y escalares en BF16; torres multimodales en BF16 sin pérdida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Contenedores `.rad` propietarios de Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 48 capas con torres separadas de visión, vídeo y audio, más una cabeza asistente MTP (Multi-Token Prediction) que actúa como modelo borrador para decodificación especulativa. La cuantización KTQ-v1 asigna precisión por tensor mediante un Knapsack Lagrangiano exacto con pasos de 1/8 de bit por peso, usando pesos de proyección `measured-share` y activaciones `a8g128` en int8 para los pasos grandes de prefill. Los embeddings se cuantizan a 4 bits con transformada FWHT de 128 puntos y se mantienen en RAM del host; las cabezas de salida y MTP van en int8 simétrico por grupos de 128.

La calibración se realizó con Hessianos `RADGRAM2` de rango completo sobre las 48 capas, recogidos sobre aproximadamente 1,5 millones de tokens diversos de instrucción y visión-lenguaje, estrictamente separados de los conjuntos de evaluación. La versión de diciembre de 2026 reduce el KLD medio un 15 % respecto a la versión de noviembre en el nivel `m407`. No se dispone de información sobre el número total de tokens de preentrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Entrada de imagen y vídeo (pipeline `image-text-to-text`, torre de visión y vídeo en BF16).
- Entrada de audio (torre de audio en BF16, verificada en servidor en vivo).
- Decodificación especulativa mediante la cabeza MTP nativa de Gemma 4 con 6 tokens de borrador y ventana adaptativa.
- Conversación multimodal combinando texto, imagen y audio en una misma petición.
- Modo de razonamiento con etiquetas think (desactivado en las mediciones de KLD del autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en GPU de consumo: con el archivo `m489.rad` (8,30 GiB) el modelo cabe en una RX 9070 de 16 GB junto con la caché KV en `i8` para 262k tokens, lo que permite desplegar un asistente que acepta texto, imagen y audio en un único equipo.
- Análisis de documentos largos con imágenes: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos con figuras intercaladas sin trocear el contexto, manteniendo coherencia entre secciones.
- Transcripción y comprensión de audio: la torre de audio en BF16 permite tareas de resumen de reuniones o atención a grabaciones combinadas con texto de contexto largo.
- Generación de código asistida por contexto de repositorio: el contexto de 262k admite incluir varios archivos fuente y la salida de pruebas en una sola petición; la decodificación especulativa con 6 tokens MTP reduce la latencia en generaciones largas.
- Servidor de inferencia multiusuario en una sola GPU: la configuración de ejemplo admite `max-num-seqs: 8` y `max-num-batched-tokens: 2048`, adecuada para un equipo de desarrollo que comparte una R9700 de 32 GB con el archivo `m600.rad` (9,71 GiB).
- Evaluación de cuantizaciones en investigación: los tres niveles publicados (`m407`, `m489`, `m600`) con sus métricas KLD y Top-1 permiten estudiar el compromiso entre tamaño y fidelidad en modelos multimodales.
- Despliegue en entornos con restricciones de memoria: el nivel `m407.rad` (7,26 GiB) deja margen para la torre de visión en RAM (`vision-tower-placement: ram`) cuando la VRAM es limitada.

## Benchmarks y rendimiento

Mediciones del autor con Radiance `--kld-ref` (`i8` KV, `tp: 1`) frente a la referencia BF16 de `google/gemma-4-12B-it` en FP32 (`PPL = 2,8150`), sobre 160 turnos de MT-Bench (42.283 posiciones puntuadas, razonamiento desactivado):

| Modelo | Tamano `.rad` | KV | Mean KLD | Top-1 | Delta Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|
| `google/gemma-4-12B-it` BF16 (ref. FP32) | - | fp32 | 0,000000 | 100,00 % | +0,00 pp | 2,8150 |
| `gemma4-12b-ktq-v1-m600.rad` | 9,71 GiB | i8 | 0,002664 | 98,59 % | -1,41 pp | 2,8028 |
| `gemma4-12b-ktq-v1-m489.rad` | 8,30 GiB | i8 | 0,004721 | 98,10 % | -1,90 pp | 2,7989 |
| `gemma4-12b-ktq-v1-m407.rad` | 7,26 GiB | i8 | 0,009998 | 97,26 % | -2,74 pp | 2,7896 |
| `keptn/gemma4-12b-bf16` (BF16 + i8 KV) | 24,95 GiB | i8 | 0,00177 | 98,9 % | -1,1 pp | no disponible |

El autor señala que 0,00177 de KLD es el suelo de la caché KV en `i8` con aritmética BF16, de modo que el nivel `m600` queda a 0,0009 de ese suelo. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,26 GiB (`m407`), 8,30 GiB (`m489`) o 9,71 GiB (`m600`) de pesos, más la caché KV en `i8` para el contexto configurado; el embedding se mantiene en RAM del host.
- GPU recomendadas por el autor: AMD RX 9070 (16 GB) para `m407` y `m489`; AMD R9700 (32 GB) para `m600`.
- Cabe en GPU de consumo: sí, en RX 9070 de 16 GB con los niveles `m407` y `m489`; en tarjetas de 16 GB ajustadas se recomienda `vision-tower-placement: ram`.
- Opciones de despliegue: exclusivamente Radiance 2.10.0 o superior con el plugin `radiance-ktq` (`ktq-2.10.0-r0.6.13` o posterior); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Entorno: ROCm sobre AMD RDNA4; el autor no menciona soporte para CUDA ni para GPUs NVIDIA.
- Latencia y throughput: no disponibles; el autor solo indica que la especulación MTP procesa 6 tokens por paso en verificación en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Fidelidad vs BF16 | Licencia | Motor |
|---|---|---|---|---|---|---|
| `keptn/gemma4-12b-exl3` (`m489`) | 12B | 262.144 | 8,30 GiB | 98,10 % Top-1, KLD 0,0047 | Apache 2.0 | Radiance (ROCm) |
| `keptn/gemma4-12b-bf16` | 12B | 262.144 | 24,95 GiB | 98,9 % Top-1, KLD 0,00177 | Apache 2.0 | Radiance (ROCm) |
| `google/gemma-4-12B-it` (BF16 original) | 12B | no disponible | ~24 GiB | referencia | Apache 2.0 | HF Transformers, Radiance |
| Cuantizaciones GGUF de 4 bits de modelos 12B comparables | 12B | variable | ~7-8 GiB | no disponible | según base | llama.cpp, Ollama |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de otros modelos de 12B multimodales. Frente al BF16 del mismo autor, el nivel `m489` reduce el tamaño un 67 % a cambio de 0,8 puntos de Top-1 y un aumento de KLD de 0,0029.

## Limitaciones y advertencias

- Dependencia fuerte de un motor concreto: los archivos `.rad` solo se cargan en Radiance 2.10.0+ con el plugin `radiance-ktq`; no son compatibles con llama.cpp, vLLM, Ollama ni TGI.
- Soporte limitado a AMD ROCm y RDNA4 según la documentación del autor; no se declara funcionamiento en NVIDIA CUDA.
- El nivel `m407` presenta un KLD máximo de 3,714 y un p99 de 0,1299, con un 2,74 % de posiciones en las que el Top-1 difiere del BF16; en tareas sensibles a la fidelidad exacta conviene usar `m489` o `m600`.
- Las métricas publicadas son del propio autor y se limitan a perplejidad y KLD sobre MT-Bench; no hay evaluación en tareas estándar (MMLU, HumanEval, GSM8K) ni en multimodalidad.
- Los idiomas soportados no están documentados en la ficha; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación inherente a un modelo de 12B, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue requiere compilar o instalar Radiance y el plugin `radiance-ktq`, ambos en Codeberg, cuya madurez de soporte a largo plazo no está garantizada.
- El repositorio ocupa 67,7 GB porque incluye los tres niveles y los archivos auxiliares; conviene descargar solo el archivo y `config.json` necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-12b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cabeza asistente MTP: https://huggingface.co/google/gemma-4-12B-it-assistant
- Versión BF16 del mismo autor: https://huggingface.co/keptn/gemma4-12b-bf16
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de Radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Créditos y agradecimientos: https://codeberg.org/keptn42/radiance-ktq#credits-and-acknowledgments
