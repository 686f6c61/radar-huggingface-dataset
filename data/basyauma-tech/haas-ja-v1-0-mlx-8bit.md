# basyauma-tech/Haas-ja-v1.0-mlx-8bit

## Resumen

Haas-ja-v1.0-mlx-8bit es una versión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) Haas-ja-v1.0 de Third Intelligence, convertida de forma no oficial por Basyauma Technologies LLC para su ejecución local en Macs con Apple Silicon mediante el framework MLX. El modelo transcribe voz en japonés de forma totalmente offline, con un peso en disco de 728,17 MB (un 40,9 % menos que la versión MLX bf16) y una tasa de error de caracteres (CER) de 3,68 % en FLEURS y 4,49 % en JVNV, prácticamente idéntica a la del modelo original en bf16.

La conversión aplica cuantización afín de 8 bits con tamaño de grupo 64 a todas las capas lineales, manteniendo convoluciones, normalizaciones y embeddings en bf16. La arquitectura subyacente es un FastConformer con decodificación TDT (Token-and-Duration Transducer), orientada a transcripción precisa con marcas temporales a nivel de token (resolución de 80 ms). Es relevante para desarrolladores que necesitan ASR japonés privado y sin conexión en hardware de consumo Apple, donde el modelo cabe holgadamente en memoria y alcanza más de 220 veces el tiempo real de audio en un M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en segmentos; las grabaciones de mas de 30 s se dividen en pausas) |
| Tipos de cuantizacion | 8-bit afin con grupo de 64 en capas lineales; convoluciones, normalizaciones y embeddings en bf16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 0,7 GB |

## Arquitectura y entrenamiento

El modelo base Haas-ja-v1.0 emplea una arquitectura FastConformer (variante eficiente de Conformer con atención lineal/por bloques) acoplada a un decodificador TDT, que predice de forma conjunta tokens y duraciones, lo que permite transcripción con alineamiento temporal sin necesidad de un modelo de lenguaje externo. La conversión a MLX reimplementa esta arquitectura para Metal en Apple Silicon, aplicando cuantización afín de 8 bits con grupo de 64 a todas las capas lineales mientras conserva convoluciones, normalizaciones y embeddings en bf16.

No se dispone de información sobre el número de horas de audio, la composición del dataset de entrenamiento ni si hubo etapas de ajuste supervisado o preferencias. La model card documenta que la cuantización a 4 bits degradaba el CER estricto en JVNV hasta el 5,00 %, motivo por el que solo se publica la versión de 8 bits. El 88,8 % de las emisiones en FLEURS y el 84,9 % en JVNV producen exactamente la misma transcripción que la versión bf16.

## Capacidades

- Transcripción de voz en japonés totalmente offline en Apple Silicon.
- Salida con marcas temporales por token (resolución de 80 ms) mediante `--json --timestamps`.
- Procesamiento de archivos de audio de 16 kHz mono; los audios de más de 30 s se segmentan en pausas.
- Decodificación voraz (greedy) con evaluación documentada en FLEURS y JVNV.
- No soporta identificación de hablante, reconocimiento en streaming ni vocabulario personalizado.
- No es un modelo de texto: no genera lenguaje, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés en local: el modelo procesa archivos WAV de 16 kHz mono y devuelve texto con timestamps por token, útil para generar actas o subtítulos sin enviar audio a la nube.
- Subtitulado de vídeo en japonés: la salida JSON con marcas temporales de 80 ms permite alinear subtítulos con la pista de audio en un pipeline de postproducción.
- Archivado y búsqueda de audio histórico: al ejecutarse offline en un Mac, permite transcribir grandes volúmenes de grabaciones confidenciales (sanidad, legal, periodismo) sin salida de datos.
- Accesibilidad en aplicaciones macOS: integración en apps nativas para mostrar transcripción en vivo de notas de voz o llamadas grabadas, aprovechando el bajo consumo de memoria (1,09 GB de RSS pico).
- Anotación de corpus para investigación lingüística: la salida con timestamps y la licencia Apache 2.0 facilitan la creación de datasets etiquetados de japonés hablado.
- Transcripción por lotes en servidores Mac: con un RTFx superior a 220 en M5 Max, un solo equipo puede procesar horas de audio en minutos para backends de podcast o atención al cliente.
- Prototipado de asistentes de voz en japonés: como componente ASR en un pipeline local junto a un LLM, manteniendo toda la conversación en el dispositivo.

## Benchmarks y rendimiento

Evaluación con asr-ja-bench v1.1, decodificación voraz con batch 1 y puntuación con jacer 1.2.0. CER estricto = (sustituciones + eliminaciones + inserciones) / caracteres de referencia.

| Formato | Dataset | Errores / referencia | CER estricto | CER flex | CER kana |
|---|---|---:|---:|---:|---:|
| MLX 8bit | FLEURS (650 emisiones) | 1.203 / 32.668 | 3,68 % | 3,01 % | 2,37 % |
| MLX 8bit | JVNV (1.375 emisiones) | 2.176 / 48.475 | 4,49 % | 3,06 % | 2,25 % |
| MLX bf16 | FLEURS | no disponible en detalle | 3,6550 % | no disponible | no disponible |
| MLX bf16 | JVNV | no disponible en detalle | 4,5137 % | no disponible | no disponible |
| ONNX fp32 | FLEURS | no disponible en detalle | 3,6886 % | no disponible | no disponible |
| ONNX int8 | FLEURS | no disponible en detalle | 4,0529 % | no disponible | no disponible |

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, MLX 0.32.4, caché limitada a 1 GiB:

| Formato | RTFx total | RTFx mediana | RSS pico |
|---|---:|---:|---:|
| MLX bf16 | 263,4 | 260,1 | 1,57 GB |
| MLX 8bit | 226,6 | 223,3 | 1,09 GB |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 1,1 GB de RSS pico durante la inferencia (frente a 1,57 GB del bf16); el repo pesa 728,17 MB en disco.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra) mediante Metal y MLX; no está soportado en CUDA ni en CPU x86.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: librería MLX y el paquete `haas-ja-local[mlx]` instalado desde GitHub; no hay soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a este ASR).
- Latencia/throughput: RTFx de 226,6 en M5 Max (más de 220 veces el tiempo real de audio); no hay mediciones publicadas en otros chips.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | CER FLEURS (ja) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Haas-ja-v1.0-mlx-8bit (este) | ASR japonés, MLX | 728,17 MB | 3,68 % | Apache 2.0 | Hugging Face (MLX) |
| Haas-ja-v1.0-mlx (bf16) | ASR japonés, MLX | 1.232,12 MB | 3,6550 % | Apache 2.0 | Hugging Face (MLX) |
| Haas-ja-v1.0-onnx int8 | ASR japonés, ONNX | 620,58 MB | 4,0529 % | Apache 2.0 | Hugging Face (ONNX) |
| Haas-ja-v1.0-lite | ASR japonés, versión reducida | no disponible | no disponible (evaluación con otras condiciones) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos ASR japoneses (por ejemplo Whisper o modelos NeMo) en la información proporcionada.

## Limitaciones y advertencias

- Solo japonés; no hay soporte multilingüe.
- Requiere audio convertido a 16 kHz mono; los segmentos de más de 30 s se dividen en pausas, lo que puede cortar frases y degradar la precisión.
- Baja precisión con hablantes solapados, ruido de fondo y nombres propios; puede omitir muletillas o emitir palabras cortas en silencios.
- No soporta identificación de hablante, streaming ni vocabulario personalizado; procesa un archivo cada vez.
- Riesgo de alucinación en pasajes ambiguos o silenciosos (inserción de palabras no pronunciadas).
- Licencia Apache 2.0 permite uso comercial, pero es una conversión no oficial no respaldada por Third Intelligence, Inc.; se debe conservar el archivo NOTICE con la atribución.
- Dependencia exclusiva de Apple Silicon y MLX: no se puede desplegar en GPUs NVIDIA ni en servidores Linux estándar.
- La versión de 4 bits no se publica por la degradación de precisión (CER estricto de 5,00 % en JVNV).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx-8bit
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Versión MLX bf16: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Versión ONNX: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx
- Versión lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Dataset de evaluación asr-ja-bench v1.1: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Repositorio de inferencia haas-ja-local: https://github.com/basyauma-tech/haas-ja-local
- Documentación de verificación de cuantización: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-mlx-quant.md
- Documentación de verificación numérica: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-numerics.md
- Repositorio Haas-ASR de Third Intelligence: https://github.com/third-intelligence/Haas-ASR
- Implementación haas-mlx: https://github.com/matsuurajun/haas-mlx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Conversión ONNX de referencia: https://huggingface.co/Sanami/haas-ja-onnx
