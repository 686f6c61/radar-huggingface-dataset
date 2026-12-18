# basyauma-tech/Haas-ja-v1.5-mlx-8bit

## Resumen

Haas-ja-v1.5-mlx-8bit es una versión cuantizada a 8 bits del modelo de reconocimiento automático de voz (ASR) en japonés Haas-ja-v1.5, desarrollado originalmente por Third Intelligence, Inc. y convertido a formato MLX por la empresa japonesa basyauma-tech (合同会社馬車馬テクノロジーズ) para su ejecución en Mac con Apple Silicon. El modelo resuelve la transcripción offline de audio en japonés con un tamaño reducido de 728,18 MB, un 40,9 % menos que la versión MLX bf16 equivalente.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), propia de la familia Parakeet de NVIDIA NeMo. La conversión aplica cuantización afín de 8 bits con tamaño de grupo 64 a todas las capas lineales, manteniendo convoluciones, normalizaciones y embeddings en bf16. Es relevante ahora porque demuestra que un modelo ASR japonés de calidad competitiva (CER del 3,37 % en FLEURS) puede ejecutarse íntegramente en local en hardware de consumo Apple con un pico de memoria de 1,08 GB, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento; los audios más largos se dividen en silencios) |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 en capas lineales; convoluciones, normalizaciones y embeddings en bf16 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 727.882.699 bytes para `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base Haas-ja-v1.5 emplea una arquitectura FastConformer con decodificador TDT, un esquema de transducer que predice tanto el token como su duración, lo que permite alineamientos temporales a nivel de token sin necesidad de un modelo de alineamiento externo. La conversión a MLX sustituye las capas lineales del modelo original por capas cuantizadas a 8 bits con cuantización afín y tamaño de grupo 64, mientras que las convoluciones, las capas de normalización y los embeddings permanecen en bf16 para preservar la estabilidad numérica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card del derivado se centra en la evaluación del proceso de cuantización y no documenta el entrenamiento del modelo base. La innovación técnica destacable de esta versión es la propia cuantización: reduce el tamaño del repositorio de 1.232,12 MB (bf16) a 728,18 MB con un impacto mínimo en precisión (CER en FLEURS pasa de 3,3152 % a 3,3703 %; en JVNV mejora ligeramente de 4,1671 % a 4,1196 %).

## Capacidades

- Reconocimiento automático de voz offline en japonés con salida de texto.
- Dos estilos de transcripción seleccionables mediante `--mode`: `verbatim` (incluye muletillas y autocorrecciones tal como se pronuncian) e `intended` (las elimina y produce el texto pretendido).
- Salida de marcas de tiempo por token con resolución de 80 ms mediante `--json --timestamps`.
- Procesamiento por lotes de archivos de audio uno a uno (no streaming).
- Conversión automática de audio a 16 kHz mono; segmentación de grabaciones de más de 30 segundos en posiciones silenciosas.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni capacidades multilingües más allá del japonés.
- No soporta el modo de enfoque por hablante, el reconocimiento en streaming ni el vocabulario personalizado del modelo original.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés en local: el modelo procesa audio de 16 kHz mono con un RTFx de 221,4 en Apple M5 Max, lo que permite transcribir una hora de audio en aproximadamente 16 segundos sin enviar datos a la nube. El estilo `intended` es adecuado para actas limpias y `verbatim` para análisis de discurso.
- Subtitulado y generación de transcripciones con marcas de tiempo: la salida JSON con timestamps por token a 80 ms permite alinear el texto con el audio para generar subtítulos SRT o VTT en flujos de postproducción.
- Archivado y búsqueda de contenido audiovisual japonés: al ejecutarse offline con 1,08 GB de pico de memoria, puede integrarse en pipelines de digitalización de archivos de audio históricos en Macs de sobremesa o portátiles.
- Atención al cliente con grabaciones: la transcripción local de llamadas permite cumplir requisitos de privacidad y residencia de datos en Japón sin depender de APIs externas, con un CER del 3,37 % en FLEURS.
- Investigación lingüística y corpus orales: el modo `verbatim` conserva muletillas y reparaciones, útil para estudios de habla espontánea, mientras que `intended` facilita la anotación de contenido semántico.
- Aplicaciones de accesibilidad en macOS: integración en herramientas de dictado o subtitulado en tiempo casi real (procesamiento por archivo, no streaming) para usuarios japoneses con hardware Apple Silicon.
- Evaluación comparativa de cuantizaciones: el repositorio incluye JSON de evaluación con SHA-256, CER y métricas de velocidad que permiten reproducir y comparar el impacto de la cuantización en pipelines de investigación.

## Benchmarks y rendimiento

Evaluación con asr-ja-bench v1.1 sobre FLEURS (650 enunciados en japonés) y JVNV (1.375 enunciados), decodificación greedy con lote 1 en modo `verbatim`, puntuada con jacer 1.2.0:

| Formato | Dataset | Errores / caracteres de referencia | strict CER | flex CER | kana CER | strict CER v1.0 |
|---|---|---:|---:|---:|---:|---:|
| MLX 8bit | FLEURS | 1.101 / 32.668 | 3,37 % | 2,69 % | 2,30 % | 3,68 % |
| MLX 8bit | JVNV | 1.997 / 48.475 | 4,12 % | 2,93 % | 2,20 % | 4,49 % |

Comparativa entre formatos del mismo modelo (FLEURS CER / JVNV CER / tamaño):

| Formato | FLEURS CER | JVNV CER | Tamaño |
|---|---:|---:|---:|
| MLX bf16 | 3,3152 % | 4,1671 % | 1.232,12 MB |
| MLX 8bit | 3,3703 % | 4,1196 % | 728,18 MB |
| ONNX fp32 | 3,3182 % | 4,1630 % | 2.492,02 MB |
| ONNX int8 | 3,6335 % | 4,3321 % | 627,72 MB |

Rendimiento en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, MLX 0.32.4, caché limitada a 1 GiB, sobre 647 enunciados de FLEURS (8.473,62 s de audio):

| Formato | RTFx total | RTFx mediano | Pico RSS |
|---|---:|---:|---:|
| MLX bf16 | 244,9 | 244,6 | 1,58 GB |
| MLX 8bit | 221,4 | 217,2 | 1,08 GB |

El 94,9 % de los enunciados de FLEURS y el 87,5 % de JVNV producen exactamente la misma transcripción que la versión bf16. Con `intended`, el CER en FLEURS baja a 3,32 % y en JVNV sube a 4,33 %.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de RSS de 1,08 GB en la medición oficial con MLX 8bit sobre Apple M5 Max.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra) con soporte Metal; el modelo está empaquetado específicamente para MLX y no se ha validado en GPU NVIDIA o AMD.
- Cabe en cualquier Mac con Apple Silicon: el pico de memoria de 1,08 GB permite ejecutarlo incluso en configuraciones de 8 GB de RAM unificada.
- Opciones de despliegue: MLX (librería `haas-ja-local` con extra `[mlx]`, Python 3.12); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para esta versión MLX. Existen variantes ONNX del mismo modelo para otros entornos.
- Latencia y throughput: RTFx total de 221,4 (mediano 217,2) en Apple M5 Max con Metal, es decir, aproximadamente 221 segundos de audio transcritos por segundo de cómputo. La versión bf16 es un 10,6 % más rápida (RTFx 244,9) a costa de un 46 % más de memoria.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | CER FLEURS (ja) | Licencia | Plataforma |
|---|---|---:|---|---|
| Haas-ja-v1.5-mlx-8bit | MLX 8bit, 728,18 MB | 3,37 % (strict) | Apache 2.0 | Apple Silicon (MLX) |
| Haas-ja-v1.5-mlx (bf16) | MLX bf16, 1.232,12 MB | 3,32 % (strict) | Apache 2.0 | Apple Silicon (MLX) |
| Haas-ja-v1.5-onnx int8 | ONNX int8, 627,72 MB | 3,63 % (strict) | Apache 2.0 | Multiplataforma (ONNX) |
| Haas-ja-v1.5-lite | no disponible en la información | no disponible (evaluación con condiciones distintas) | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks de otros modelos ASR japoneses (Whisper, ReazonSpeech, etc.) en la información proporcionada, por lo que no se incluye comparación con ellos. La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- El modelo solo reconoce japonés; no soporta otros idiomas.
- El audio debe convertirse a 16 kHz mono antes de la inferencia.
- Las grabaciones de más de 30 segundos se dividen en posiciones silenciosas; si la división ocurre a mitad de frase, la precisión puede degradarse.
- El rendimiento empeora con habla solapada, ruido de fondo y nombres propios.
- Procesa archivos uno a uno; no hay soporte de streaming ni de procesamiento en tiempo real continuo.
- Las marcas de tiempo son por token con resolución de 80 ms, no por carácter ni por palabra.
- No implementa el modo de enfoque por hablante, el reconocimiento en streaming ni el vocabulario personalizado del modelo original; esas funciones solo están disponibles en la implementación oficial de Third Intelligence.
- Riesgo de alucinación en segmentos de audio ambiguos o con silencios largos, inherente a los modelos transducer.
- Es una conversión no oficial: no cuenta con el respaldo, la aprobación ni el patrocinio de Third Intelligence, Inc., titular de los derechos del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo NOTICE con las atribuciones correspondientes.
- La cuantización introduce pequeñas diferencias respecto a bf16: el 5,1 % de los enunciados de FLEURS y el 12,5 % de JVNV no coinciden exactamente con la transcripción bf16.
- La evaluación se realizó con FFmpeg 9.0.2 para la conversión a 16 kHz en JVNV, frente a la versión 7.1 especificada por el benchmark, lo que puede introducir diferencias menores en las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-8bit
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Versión MLX bf16: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx
- Versión ONNX: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx
- Versión lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite
- Repositorio de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Documentación de verificación y reproducción: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-12-18-haas-ja-v1.5.md
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Implementación oficial Haas-ASR: https://github.com/third-intelligence/Haas-ASR
- Implementación comunitaria haas-mlx: https://github.com/matsuurajun/haas-mlx
- Conversión ONNX comunitaria: https://huggingface.co/Sanami/haas-ja-onnx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-8bit/blob/main/LICENSE
- Atribuciones: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-8bit/blob/main/NOTICE
