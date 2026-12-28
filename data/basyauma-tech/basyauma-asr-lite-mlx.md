# basyauma-tech/Basyauma-ASR-Lite-MLX

## Resumen

Basyauma-ASR-Lite-MLX es la conversión a MLX del modelo de reconocimiento automático de voz (ASR) en japonés Basyauma-ASR-Lite, desarrollado por basyauma-tech. Está diseñado para transcribir reuniones y lecturas en japonés de forma local en Macs con Apple Silicon, y funciona completamente sin conexión una vez descargados los pesos. La conversión a MLX no implica reentrenamiento: es una transformación del modelo PyTorch original.

El modelo es un transductor autorregresivo con un codificador acústico de 24 capas y anchura 1.024, estado de historial de caracteres de anchura 1.152 y proyección conjunta de anchura 640 sobre un vocabulario de 3.072 tokens. La arquitectura está optimizada para conservar el contenido de las intervenciones reduciendo muletillas y repeticiones mecánicas.

Su relevancia actual reside en que ofrece inferencia offline en hardware de consumo Apple (MLX con matrices cuantizadas a 6 bits) con un peso de 467 MB, lo que facilita despliegues privados de transcripción de reuniones sin enviar audio a servidores externos. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor autorregresivo (codificador acústico de 24 capas, anchura 1.024; estado de historial de caracteres de anchura 1.152; proyección conjunta de anchura 640; vocabulario de 3.072) |
| Parametros totales | 557.409.094 (según model card); los metadatos del Hub indican 129.614.662 en pesos completos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en segmentos; divide audios de más de 30 s en tramos de 24-29 s) |
| Tipos de cuantizacion | Matrices acústicas principales a 6 bits con escala por bloques de 128 elementos; en GPU Apple Silicon usa multiplicación de matrices cuantizada |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 0,5 GB |

## Arquitectura y entrenamiento

El codificador acústico tiene 24 capas de anchura 1.024. Las características espectrales se procesan con un desplazamiento de unos 10 ms con los mismos coeficientes hasta la capa 8, se promedian las dos salidas y las 16 capas restantes se calculan una sola vez. Las 193 matrices acústicas principales usan formato de 6 bits con una escala cada 128 coeficientes. El decodificador es un transductor autorregresivo que combina características acústicas e historial de caracteres (anchura 1.152, usando los 4 instantes de historial más recientes) mediante una proyección de anchura 640, y predice sobre un vocabulario de 3.072 tokens junto con el avance temporal sobre el audio.

El entrenamiento utilizó audio público de lectura y frases cortas en japonés, combinaciones de estos y ruido sintético. Se aprovecharon representaciones intermedias de un modelo profesor y las probabilidades de siguiente carácter y avance temporal (destilación). El profesor incluye un modelo interno ajustado con audio no público, por lo que su conocimiento se refleja de forma indirecta; ni las fuentes, ni las transcripciones de referencia, ni los pesos del profesor se distribuyen con el modelo. Los conjuntos de datos declarados en el Hub son google/fleurs y fixie-ai/common_voice_17_0. La versión MLX se obtuvo por conversión de la versión PyTorch (SHA-256 `69acf51ee033a180e8f5eb0cf6956e2d38c41ae55ea8a8cf3b6884986192064d`) sin reentrenamiento.

## Capacidades

- Transcripción de voz en japonés desde archivo de audio o array `numpy.float32` mono a 16 kHz (amplitud aproximada de -1 a 1).
- Detección de actividad de voz: devuelve cadena vacía si no se detecta habla.
- Procesamiento por lotes con `transcribe_batch` y control del tamaño de lote (`batch_size`), manteniendo orden de entrada.
- Transcripción con segmentos y hablantes conocidos (`transcribe_segments`): agrupa segmentos cercanos del mismo hablante y añade el campo `text`; la estimación de hablante y de tiempos es responsabilidad de quien llama.
- Conversión automática de audio multicanal a mono (promedio de canales) y remuestreo a 16 kHz.
- Segmentación automática de audios de más de 30 s buscando zonas de bajo volumen entre 24 y 29 s.
- Funcionamiento completamente offline tras la descarga de los pesos.
- No dispone de soporte documentado de tool calling, agentes, visión ni audio de entrada distinto de voz.

## Casos de uso

- Transcripción local de reuniones en japonés: el modelo está ajustado para conservar el contenido de las intervenciones en reuniones, por lo que es adecuado para generar actas en Macs con Apple Silicon sin enviar audio a la nube.
- Actas con separación previa de hablantes: combinado con un sistema de diarización externo, `transcribe_segments` transcribe cada intervención etiquetada por hablante y facilita la generación de actas estructuradas.
- Lecturas y narraciones offline: la evaluación sobre FLEURS japonés da CER de 2,609 % en audio limpio y 3,147 % con ruido blanco a 10 dB en CPU MLX, lo que lo hace apto para transcribir lecturas en dispositivos sin conexión.
- Subtitulado o indexación de archivos de audio: el procesamiento por lotes y la segmentación automática de audios largos permiten indexar repositorios de grabaciones en japonés de forma por lotes y sin red.
- Aplicaciones de accesibilidad en macOS: la integración en MLX y el peso de 467 MB permiten incrustar transcripción en tiempo casi real (hasta 94,9x tiempo real en Metal en M5 Max) dentro de apps locales de escritorio.
- Documentación interna de reuniones con privacidad estricta: al no requerir conexión ni profesor externo en inferencia, es adecuado para entornos donde el audio no puede salir del dispositivo.
- Prototipado de pipelines ASR en Python sobre Apple Silicon: la API `BasyaumaASRLiteMLX.from_pretrained` y los scripts incluidos permiten validar flujos de transcripción sin montar infraestructura CUDA.

## Benchmarks y rendimiento

Evaluación en reuniones en japonés (DGX, 4 núcleos de CPU; CER normal, CER con ruido y tiempo de proceso):

| Entrada y modelo | CER normal (%) | CER con ruido (%) | CER media (%) | Segundos de proceso | Factor tiempo real |
|---|---:|---:|---:|---:|---:|
| Modelo comparativo sin ajuste, CUDA | 20,943 | 24,833 | 22,888 | 16,73 | 853,5 |
| Versión original PyTorch, CUDA | 18,973 | 23,654 | 21,313 | 14,72 | 969,9 |
| Versión original PyTorch, CPU | 18,964 | 23,693 | 21,329 | 1.678,38 | 8,5 |
| MLX, CPU | 18,964 | 23,693 | 21,329 | 1.233,08 | 11,6 |

Evaluación sobre FLEURS japonés (266 muestras, 3.389,52 s por condición; CER y factor de tiempo real, mediana de 3 ejecuciones con lotes de 8):

| Entorno | CER normal (%) | Factor tiempo real normal | CER con ruido (%) | Factor tiempo real con ruido |
|---|---:|---:|---:|---:|
| MLX, CPU | 2,609 | 10,9 | 3,147 | 10,9 |
| MLX, Metal | 2,609 | 94,9 | 3,139 | 91,8 |

Comparación adicional en PyTorch con CUDA (ejecución sobre otros dos conjuntos de lectura pública, CER con normalización de números):

| Modelo | 236 lecturas cortas, CER (%) | 650 lecturas, CER (%) |
|---|---:|---:|
| Modelo comparativo sin ajuste | 9,8156 | 3,5075 |
| Lite primera versión | 11,7172 | 4,4012 |
| Lite versión reuniones | 10,9105 | 3,2565 |

Nota: todas las cifras provienen de la model card; no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares, que no aplican a un modelo ASR.

## Requisitos de hardware

- Peso en disco: 467,0 MB (repositorio de 0,5 GB).
- Ejecución prevista en Apple Silicon con MLX; la versión original PyTorch también puede ejecutarse en CUDA (referencias en DGX GB10 y en CPU de 4 núcleos).
- Memoria de ejecución: el modelo necesita más memoria que el tamaño del archivo; con `--batch-size 1` se reduce el consumo. Se limita la caché de búferes libres de MLX a 384 MiB durante la inferencia (sin contar pesos ni arrays de cálculo).
- Rendimiento en M5 Max (Metal, FLEURS, lotes de 8): 94,9x tiempo real en audio limpio y 91,8x con ruido; en CPU (DGX): 10,9x en ambas condiciones; en CPU para reuniones: 11,6x.
- Despliegue: runtime Python incluido (`basyauma_asr_lite_mlx.py`) y librería MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no aplicables a este ASR).
- No se especifican GPU CUDA recomendadas concretas más allá de la medición de referencia en DGX GB10.

## Comparativa con modelos similares

La información disponible solo permite comparar con la familia del propio autor y con el modelo comparativo sin ajuste mencionado en la model card (identidad no revelada):

| Modelo | Datos disponibles | Licencia | Disponibilidad |
|---|---|---|---|
| Basyauma-ASR-Lite-MLX (este) | 557.409.094 parámetros (model card); 467 MB cuantizado a 6 bits; CER 2,609 % en FLEURS limpio | Apache-2.0 | Hugging Face, formato MLX |
| Basyauma-ASR-Lite (PyTorch) | Mismo modelo base; CER 21,329 % en reuniones (reproducción idéntica en CPU) | Apache-2.0 | Hugging Face |
| Basyauma-ASR-Lite-ONNX | No disponible detalle | Apache-2.0 (según familia) | Hugging Face |
| Modelo comparativo sin ajuste | CER 22,888 % en reuniones; 2,531 % en las 266 muestras FLEURS limpias | No disponible | No disponible |

No se dispone de datos de otros modelos ASR japoneses (Whisper, por ejemplo) en la información proporcionada, por lo que no se puede realizar una comparativa cuantitativa fiable con ellos.

## Limitaciones y advertencias

- El modelo está pensado para conservar contenido legible de reuniones: puede omitir muletillas, interjecciones, respuestas breves de asentimiento, reformulaciones y expresiones repetidas. En una comprobación auxiliar con PyTorch en CUDA, de 1.464 respuestas breves de 2 s o menos, solo 4 coincidieron en la comparación de la cadena completa. Para transcripción literal o detección de respuestas, verificar contra el audio.
- Errores previsibles con solapamiento de hablantes, silencios largos, ruido intenso, terminología especializada, nombres propios, cifras y negaciones; confirmar decisiones y montos con el audio original.
- La evaluación de reuniones se realizó sobre audio interno no público; no se garantiza el mismo rendimiento con otros hablantes, micrófonos o dominios.
- El profesor de entrenamiento incluye un modelo interno ajustado con audio no público, cuyos efectos se trasladan de forma indirecta al modelo.
- Diferencias de redondeo según entorno y tamaño de lote pueden alterar ligeramente las cadenas de salida.
- Los metadatos del Hub indican 129.614.662 parámetros en pesos completos, mientras que la model card declara 557.409.094; discrepancia no resuelta.
- Aunque la licencia es Apache-2.0, conviene revisar el archivo NOTICE por las condiciones de origen y cambios del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX
- Modelo base (PyTorch): https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Variante ONNX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX
- Versión fijada de la primera PyTorch: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/tree/45807d81d2a2ad8b96d5c5c85316782531eb6dfa
- Licencia: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX/blob/main/LICENSE
- NOTICE: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX/blob/main/NOTICE
