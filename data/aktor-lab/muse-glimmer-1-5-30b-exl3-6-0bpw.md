# aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-6.0bpw es una cuantizacion verificada en formato EXL3 (ExLlamaV3) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por aktor-lab. El modelo base combina un decodificador de texto denso de 27,86B parametros con un codificador de vision ViT-G/14 de 1,92B, lo que da un total de 29,78B parametros y una pipeline de tipo image-text-to-text.

La cuantizacion se realizo con ExLlamaV3 v1.7.4 usando calibracion de 250x2048 tokens y el esquema `-cb mul1 -hb 6 -vb 6 -eb 16`. El resultado ocupa 22,495 GiB en disco (7 shards safetensors) frente a los 50,24 GiB de VRAM del BF16 de referencia, con una fidelidad muy alta: KL media de 0,004116, top-1 del 98,54% y una perplexidad de 8,4079 frente a 8,4005 del BF16 (+0,088%).

Es relevante porque permite desplegar un modelo multimodal de casi 30B en GPUs con alrededor de 18,65 GiB de VRAM para el texto mas 1,51 GiB para la torre de vision, es decir, en tarjetas consumer de gama alta como la RTX 4090 o en plataformas tipo DGX Spark, manteniendo una degradacion minima respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: decodificador de texto de 52 capas (39 SWA-2048 RoPE + 13 Global NoPE, GQA 32Q/2KV) + codificador de vision ViT-G/14 |
| Parametros totales | 29,78B (27,86B texto denso + 1,92B vision ViT-G/14) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 6.0 bpw (tambien existen variantes 5.0, 4.0, 3.5 y 3.0 bpw en la coleccion del autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 18 archivos, 24.124.578.356 bytes de tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por un decodificador de texto denso de 52 capas y un codificador de vision ViT-G/14. El decodificador alterna 39 capas con atencion de ventana deslizante (SWA-2048) con RoPE y 13 capas globales sin RoPE (NoPE), usando atencion agrupada por consultas (GQA) con 32 cabezas de consulta y 2 de clave/valor. La torre de vision aporta 1,92B parametros sobre los 27,86B del texto.

Esta ficha corresponde a la cuantizacion EXL3 de 6,0 bpw realizada por aktor-lab con ExLlamaV3 v1.7.4 (`-cb mul1 -hb 6 -vb 6 -eb 16`). Los 416 lineales del decodificador de texto y el `lm_head` se cuantizan a 6,0 bpw, mientras que las embeddings (`embed_tokens`, via `-eb 16`) y los 209 tensores RMSNorm del texto se mantienen en BF16 sin tocar. La torre de vision se cuantiza tambien a 6,0 bpw con calibracion de imagenes (`vision-exl3-6bpw.safetensors`, 1,43 GiB en disco, 1.709 claves: 300 lineales cuantizados y 509 tensores BF16), reduciendo su huella de 3,58 GiB a 1,43 GiB en disco y de 3,69 GiB a 1,51 GiB en VRAM. La calibracion se hizo sobre 250x2048 tokens y la evaluacion sobre 116 filas retenidas y 130.956 posiciones en 8 dominios. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag `conversational`).
- Comprension de imagenes y texto combinados gracias al codificador ViT-G/14.
- Razonamiento y generacion de codigo propios de un modelo denso de casi 30B (capacidades inferidas por tamano; no hay benchmarks publicados en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking) o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal de escritorio en GPU consumer: con 18,65 GiB de VRAM para texto y 1,51 GiB para vision, cabe en una RTX 4090 de 24 GB y permite conversaciones con imagenes en local sin depender de la nube.
- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion estructurada, aprovechando la torre de vision cuantizada a 6,0 bpw con perdida minima.
- Atencion al cliente automatizada con soporte visual: conversaciones multi-turno donde el usuario adjunta capturas de error o productos; la fidelidad del 98,54% top-1 respecto al BF16 reduce el riesgo de respuestas degradadas por la cuantizacion.
- Despliegue en DGX Spark o nodos Blackwell: el tag `dgx-spark` y `blackwell` indica que la cuantizacion EXL3 esta pensada para estas plataformas, donde el ahorro de 2,19 GiB de VRAM en vision y unos 31 GiB frente al BF16 es critico.
- Prototipado de pipelines de vision-lenguaje en investigacion: la escalera de 5 niveles (6,0 a 3,0 bpw) permite ajustar el compromiso calidad/memoria segun la GPU disponible, desde 9,83 GiB de VRAM en 3,0 bpw hasta 18,65 GiB en 6,0 bpw.
- Generacion de codigo y razonamiento en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse con ExLlamaV3 en local, se puede integrar en flujos internos sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: el manifiesto SHA256SUMS y las metricas KL/PPL publicadas permiten reproducir y auditar la fidelidad de la cuantizacion en un pipeline de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al BF16 de referencia:

| Metrica | 6.0 bpw (este repo) | BF16 referencia |
|---|---|---|
| Mean KL | 0,004116 | 0,000000 |
| Median KL | 0,000180 | 0,000000 |
| Top-1 | 98,54% | 100,00% |
| PPL | 8,4079 (+0,088%) | 8,4005 |
| Disco | 22,495 GiB | 59,553 GB (tensores) |
| VRAM texto | 18,65 GiB | 50,24 GiB |

La evaluacion se realizo sobre 116 filas retenidas y 130.956 posiciones en 8 dominios. La escalera completa del autor muestra la degradacion progresiva: 5,0 bpw (KL 0,013946, top-1 96,80%), 4,0 bpw (KL 0,026504, top-1 95,39%), 3,5 bpw (KL 0,041277, top-1 93,79%) y 3,0 bpw (KL 0,066234, top-1 92,19%).

## Requisitos de hardware

- VRAM estimada para inferencia: 18,65 GiB para el texto mas 1,51 GiB para la torre de vision en 6,0 bpw (total aproximado de 20,2 GiB, mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para 6,0 bpw; plataformas Blackwell y DGX Spark segun los tags del repo; A100/H100 sobradas para este nivel de cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB a 6,0 bpw; para GPUs de 16 GB habria que bajar a 4,0 bpw (12,85 GiB texto) o 3,5 bpw (11,27 GiB texto).
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3, `library_name: exllamav3`) y el motor Hyperflare del autor (repositorio GitHub aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparacion mas directa disponible es con el propio modelo base y con los otros niveles de cuantizacion de la misma coleccion:

| Modelo | Parametros | Contexto | PPL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-6.0bpw (este) | 29,78B | No disponible | 8,4079 (+0,088%) | Apache 2.0 | Hugging Face, 13 descargas |
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw | 29,78B | No disponible | 8,3880 (-0,149%) | Apache 2.0 | Hugging Face (coleccion aktor-lab) |
| Muse-Glimmer-1.5-30B-EXL3-4.0bpw | 29,78B | No disponible | 8,4055 (+0,061%) | Apache 2.0 | Hugging Face (coleccion aktor-lab) |
| Muse-Glimmer-1.5-30B BF16 | 29,78B | No disponible | 8,4005 (referencia) | Apache 2.0 | Hugging Face (meta-models) |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible aunque pequena: KL media de 0,004116 y top-1 del 98,54%, con un 1,46% de posiciones donde el token mas probable difiere del BF16.
- El recuento de parametros del repo esta marcado como no verificado en Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de ese campo.
- El formato EXL3 solo es compatible con ExLlamaV3 (y el motor Hyperflare del autor), lo que limita la portabilidad frente a GGUF o safetensors estandar.
- Al ser una cuantizacion de un modelo de terceros, los sesgos y riesgos de alucinacion del modelo base se heredan; no se documentan en la informacion disponible.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- La torre de vision cuantizada a 6,0 bpw puede degradar tareas visuales finas (OCR de baja resolucion, detalles pequenos) aunque el autor reporta fidelidad alta en la evaluacion de texto.
- El modelo tiene solo 13 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio Hyperflare (motor y recetas): https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Manifiesto de integridad: SHA256SUMS.txt (en el repo de Hugging Face)
- Web del autor: https://aktorlab.com
- Variantes de la escalera: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw, https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw, https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw, https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Redes del autor: https://x.com/AktorLab, https://x.com/lasse_ai, https://x.com/niklaslenz_ai
