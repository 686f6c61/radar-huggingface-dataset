# basyauma-tech/Haas-ja-v1.5-mlx

## Resumen

Haas-ja-v1.5-mlx es una conversión no oficial a MLX del modelo de reconocimiento automático del habla (ASR) en japonés Haas-ja-v1.5, desarrollado originalmente por Third Intelligence, Inc. y convertido por basyauma-tech (合同会社馬車馬テクノロジーズ) para su ejecución en Apple Silicon. El modelo resuelve la transcripción offline de audio en japonés en Macs con chips de Apple, manteniendo los pesos originales en bf16 sin recuantización: solo se reordenan ejes y se eliminan valores no leídos en inferencia sin hablante especificado (`num_batches_tracked` y la red de hablante).

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), con 615.872.160 parámetros y un repositorio de 1,2 GB. En el benchmark asr-ja-bench v1.1 obtiene un CER estricto del 3,32 % en FLEURS (650 enunciados) y del 4,17 % en JVNV (1.375 enunciados), mejorando los valores de la versión MLX de v1.0 (3,65 % y 4,51 % respectivamente). Su relevancia actual radica en que ofrece transcripción japonesa de alta precisión completamente local, sin conexión y con licencia Apache 2.0, con dos estilos de salida (verbatim e intended) y marcas temporales a nivel de token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 615.872.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio de 30 s por segmento, con división automática en pausas) |
| Tipos de cuantizacion | bf16 (este repositorio); existen variantes MLX 8bit y ONNX fp32/int8 del mismo modelo |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `model.safetensors` de 1.231.828.672 bytes |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo FastConformer: un encoder Conformer optimizado para audio que alimenta un decodificador TDT (Token-and-Duration Transducer), un esquema de transducer que predice conjuntamente el token y su duración, lo que permite alinear audio y texto sin necesidad de un modelo de lenguaje externo. Los pesos provienen de third-intelligence/Haas-ja-v1.5 y esta conversión a MLX no los recuantiza: mantiene bf16 y solo aplica un reordenamiento de ejes y la eliminación de parámetros no utilizados en inferencia sin hablante especificado.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no están disponibles en la información proporcionada. La innovación técnica destacable de esta versión es la portabilidad a Apple Silicon mediante MLX, con una verificación de equivalencia frente a la implementación oficial en PyTorch float32: coincidencia de transcripción en 791 de 800 casos (FLEURS y JVNV, primeros 200 de cada uno, ambos estilos de salida) y en 637 de 650 casos en FLEURS completo. El modelo soporta dos estilos de decodificación, `verbatim` (incluye titubeos y correcciones) e `intended` (los elimina), y el decodificador TDT permite emitir marcas temporales por token con resolución de 80 ms.

## Capacidades

- Reconocimiento automático del habla en japonés, offline y sin conexión, sobre audio de 16 kHz mono.
- Dos estilos de transcripción: `verbatim` (fiel a lo dicho, con titubeos) e `intended` (texto depurado).
- Marcas temporales a nivel de token con resolución de 80 ms (`--json --timestamps`).
- Manejo de audio largo mediante división automática en pausas para segmentos de más de 30 segundos.
- Inferencia por lotes de tamaño 1 (procesa un archivo cada vez).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo ASR puro.
- No soporta visión, audio generativo ni modo de pensamiento.
- Capacidades no implementadas en esta conversión: modo de enfoque por hablante, reconocimiento en streaming y vocabulario personalizado (disponibles en la implementación oficial del modelo original).

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés en Mac: el modelo procesa archivos de audio localmente con un RTFx de 244,9 en M5 Max, lo que permite transcribir horas de audio en minutos sin enviar datos a la nube. El estilo `intended` resulta adecuado para actas limpias y el `verbatim` para análisis de discurso.
- Subtitulado y etiquetado temporal: las marcas temporales por token a 80 ms permiten generar subtítulos sincronizados o indexar contenido audiovisual por fragmentos, útil en pipelines de postproducción.
- Archivado y búsqueda de contenido audiovisual: transcripción offline de grabaciones históricas o confidenciales con licencia Apache 2.0, sin restricciones de uso comercial y sin dependencia de servicios externos.
- Asistentes de voz locales en aplicaciones de escritorio para macOS: integración mediante la librería `haas-ja-local` en apps nativas que necesitan dictado o comandos por voz en japonés con privacidad total.
- Análisis de llamadas y atención al cliente: procesamiento por lotes de grabaciones de centros de contacto en japonés para extraer transcripciones y alimentar analítica, con la precisión de 3,32 % CER en FLEURS como referencia de calidad.
- Investigación en ASR japonés: el modelo sirve como referencia reproducible (con evaluación JSON y SHA-256 publicados) para comparar técnicas de cuantización o conversión entre MLX y ONNX en el dataset asr-ja-bench.
- Accesibilidad: generación de transcripciones para contenido en japonés en entornos sin conectividad, como aulas o dispositivos personales.

## Benchmarks y rendimiento

Evaluación en asr-ja-bench v1.1 (FLEURS: 650 enunciados; JVNV: 1.375 enunciados), decodificación greedy con lote 1 en modo `verbatim`, puntuada con jacer 1.2.0:

| Formato | Dataset | Errores / caracteres de referencia | strict CER | flex CER | kana CER | strict v1.0 |
|---|---|---|---|---|---|---|
| MLX bf16 | FLEURS | 1.083 / 32.668 | 3,32 % | 2,67 % | 2,25 % | 3,65 % |
| MLX bf16 | JVNV | 2.020 / 48.475 | 4,17 % | 2,95 % | 2,20 % | 4,51 % |

Comparativa entre formatos del mismo modelo:

| Formato | Tamaño | FLEURS CER | JVNV CER |
|---|---:|---:|---:|
| MLX bf16 | 1.232,12 MB | 3,3152 % | 4,1671 % |
| MLX 8bit | 728,18 MB | 3,3703 % | 4,1196 % |
| ONNX fp32 | 2.492,02 MB | 3,3182 % | 4,1630 % |
| ONNX int8 | 627,72 MB | 3,6335 % | 4,3321 % |

Comparación de estilos de salida en MLX bf16:

| Dataset | `verbatim` | `intended` |
|---|---:|---:|
| FLEURS | 3,32 % | 3,28 % |
| JVNV | 4,17 % | 4,35 % |

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, MLX 0.32.4, sobre 647 enunciados de FLEURS (8.473,62 s de audio):

| Formato | Condición | RTFx total | RTFx mediana | RSS pico |
|---|---|---:|---:|---:|
| MLX bf16 | Metal | 244,9 | 244,6 | 1,58 GB |
| MLX 8bit | Metal | 221,4 | 217,2 | 1,08 GB |

## Requisitos de hardware

- VRAM/RAM estimada: 1,58 GB de RSS pico con MLX bf16 (1,08 GB con la variante 8bit), según medición en M5 Max.
- GPU recomendadas: chips de Apple Silicon (M1 en adelante) mediante MLX y Metal; el modelo no está pensado para GPUs NVIDIA/AMD en este formato.
- Cabe en cualquier Mac con Apple Silicon; el tamaño de 1,2 GB de pesos es asumible incluso en equipos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX (librería `haas-ja-local` con extra `[mlx]`, Python 3.12); existen variantes ONNX fp32/int8 para otros entornos, y una versión lite con menor tamaño.
- Latencia y throughput: RTFx de 244,9 (bf16) y 221,4 (8bit) en M5 Max; en este equipo bf16 fue más rápido que 8bit pese a consumir más memoria. No hay datos de latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | CER FLEURS (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-mlx (este) | 615,9 M | segmentos de 30 s con división | 3,32 % (strict) | Apache 2.0 | Hugging Face, MLX |
| Haas-ja-v1.0-mlx | no disponible | no disponible | 3,65 % (strict) | Apache 2.0 | Hugging Face, MLX |
| Haas-ja-v1.5-lite | no disponible | no disponible | no disponible (evaluación con condiciones distintas: WAV de Google FLEURS y beam width 6) | Apache 2.0 | Hugging Face |
| third-intelligence/Haas-ja-v1.5 (original) | no disponible | no disponible | no disponible (valores publicados con asr-ja-bench v2.0, no comparables directamente) | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos ASR japoneses de terceros (por ejemplo Whisper u otros), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El audio debe convertirse a 16 kHz mono; las grabaciones de más de 30 segundos se dividen en pausas, y un corte a mitad de frase degrada la precisión (en una prueba con 150 enunciados de FLEURS, el CER estricto pasó de 3,52 % por enunciado a 4,91 % al concatenar 33,8 minutos y dividir automáticamente).
- Sensibilidad a solapamiento de hablantes, ruido de fondo y nombres propios.
- Procesa un archivo cada vez (lote 1); no hay paralelismo interno documentado.
- No implementa el modo de enfoque por hablante, el reconocimiento en streaming ni el vocabulario personalizado del modelo original; esas funciones requieren la implementación oficial.
- Riesgo de alucinación propio de los modelos ASR: en audio ruidoso o con silencios puede insertar o omitir texto; conviene validar en el dominio de producción.
- Es una conversión no oficial, sin afiliación, aprobación ni patrocinio de Third Intelligence, Inc.; los derechos del modelo original pertenecen a esa empresa.
- Licencia Apache 2.0: permite uso comercial con atribución (ver NOTICE), pero la condición de derivado no oficial debe tenerse en cuenta si se redistribuye.
- Los valores de CER de JVNV pueden variar ligeramente respecto al benchmark oficial porque la conversión a 16 kHz se hizo con FFmpeg 9.0.2 en lugar de la versión 7.1 especificada.
- Los resultados de rendimiento proceden de un único equipo (M5 Max); el throughput en chips inferiores no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Versión MLX 8bit: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-8bit
- Versión ONNX: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx
- Versión lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-lite
- Versión MLX v1.0: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Dataset de evaluación: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Repositorio de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Documentación de verificación: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-12-18-haas-ja-v1.5.md
- Evaluación MLX bf16 (JSON): https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx/blob/main/evaluation/mlx-bf16.json
- Licencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx/blob/main/LICENSE
- Atribución: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx/blob/main/NOTICE
- NVIDIA NeMo (implementación de referencia): https://github.com/NVIDIA/NeMo
