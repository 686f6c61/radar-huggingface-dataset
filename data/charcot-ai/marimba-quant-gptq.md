# charcot-ai/marimba-quant-gptq

## Resumen
Marimba-quant-gptq es una versión cuantizada del codificador de audio de Marimba, publicado por el laboratorio Charcot-AI. El modelo empaqueta los 109 pesos `nn.Linear` del encoder de audio mediante GPTQ a 8 y 4 bits, generando múltiples variantes de almacenamiento (per-channel, group 128, group 64, group 32 y group 16, con esquemas simétricos y asimétricos). Los ficheros contienen únicamente la torre de audio de Qwen/Qwen3-ASR-0.6B, no el modelo completo.

La relevancia de esta ficha se centra en un matiz técnico: la cuantización es un formato de almacenamiento, no de inferencia. Al cargar los pesos, los enteros se convierten de vuelta a punto flotante, por lo que la latencia y el consumo de VRAM coinciden con los del encoder en bf16 (373 MB). El ahorro real está en el tamaño de los ficheros del repositorio (3,1 GB en total), no en el despliegue en producción.

El modelo resuelve tareas de extracción de características sobre audio y voz, como detección de actividad de voz, cambio de hablante y fin de turno, con métricas AUROC publicadas para cada variante de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio tipo transformer (procedente de Qwen/Qwen3-ASR-0.6B) |
| Parametros totales | No disponible (no se indica el número exacto del encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la demo usa ventanas de 8 s a 16 kHz mono, 128.000 muestras) |
| Tipos de cuantizacion | GPTQ y RTN, W8 (per-channel / group 128) y W4 (per-channel / group 16, 32, 64, 128, simétrico y asimétrico, con variantes de dampening, observer MSE y capas sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `encoder.safetensors` + `quantize.json` (librería `marimba`) |
| Modelo base | charcot-ai/marimba (relación: quantized) |
| Etiqueta de pipeline | feature-extraction |
| Tamaño del repositorio | 3,1 GB totales, distribuidos en 25+ variantes |
| Modelo de referencia | Encoder en bf16: 373 MB |
| Herramienta de cuantización | llm-compressor 0.10.0.5 |
| Ventana de calibración | 256 ventanas públicas de 8 s (320 para `w4g32_n320`), no coincidentes con el conjunto de evaluación |

## Arquitectura y entrenamiento
El modelo es un paquete de cuantización del encoder de audio de Marimba, que a su vez reutiliza la torre de audio de Qwen/Qwen3-ASR-0.6B (commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`). Se cuantizan 109 capas `nn.Linear` mediante GPTQ y, como contraste, mediante RTN (round-to-nearest, sin corrección de error). El proceso genera variantes de precisión (W8, W4), de agrupación (per-channel, group 16, 32, 64, 128), de simetría (symmetric/asymmetric) y de ajustes finos (dampening 0.05/0.1, observer MSE, capas 13-18 sin cuantizar o en W8).

El procedimiento de calibración utiliza 256 ventanas públicas de 8 segundos procedentes de Smart Turn v3.2 train, VoxConverse dev, AMI train y FLEURS train. Para la variante `w4g32_n320` se emplean 320 ventanas. Las ventanas de evaluación no se solapan con las de calibración. La evaluación se realiza en bf16 sobre una NVIDIA A40, con AUROC para preguntas binarias (actividad de voz, cambio de hablante, fin de turno) y exactitud para el recuento de hablantes. El uso de GPTQ frente a RTN mejora la estabilidad: por ejemplo, `w4g32` con GPTQ obtiene 0,9322 en fin de turno frente a 0,9152 de `w4g128_rtn`.

## Capacidades
- Extracción de características de audio a nivel de capa: la API devuelve `batch.layer(layer)` para las capas 9, 12 y 18, con forma (lote, 104, 896).
- Detección de actividad de voz (voice activity) mediante AUROC, con valores entre 0,9963 y 0,9970 en todas las variantes.
- Detección de cambio de hablante (speaker change) con AUROC en torno a 0,95-0,96.
- Detección de fin de turno (turn-end) con AUROC en el rango 0,90-0,934.
- Recuento de hablantes (speaker count) como tarea multiclase, con exactitud entre 0,75 y 0,79 según la variante.
- Evaluación por lotes (`encode_batch`), con soporte para procesar varias ventanas de audio en paralelo.
- No incluye generación de texto, decodificación ni la API de preguntas completa: el modelo solo almacena la torre de audio.

## Casos de uso
- Detección de actividad de voz en pipelines de diarización: el encoder produce representaciones por capa capaces de identificar segmentos con voz frente a silencio, con AUROC ≥ 0,9963, lo que resulta útil como etapa previa al reconocimiento de habla.
- Segmentación por turnos en grabaciones de reuniones: la tarea de fin de turno permite dividir transcripciones de audio en intervenciones individuales, usando las capas 9, 12 o 18 como entrada a clasificadores aguas abajo.
- Diarización de hablantes en audio conversacional: la tarea de cambio de hablante y el recuento de hablantes permiten etiquetar segmentos en llamadas o entrevistas, con AUROC ~0,95-0,96 en detección de cambio.
- Investigación sobre cuantización de encoders de audio: el repositorio incluye 25+ variantes con métricas por variante (AUROC, flips de decisión), lo que permite analizar el impacto de la cuantización en tareas concretas sin reentrenar.
- Reproducción de experimentos de evaluación de Marimba: el modelo permite reproducir el protocolo de evaluación descrito en la model card original cargando cualquiera de las variantes y comparando con la referencia fp32.
- Reducción del tamaño de repositorios de modelos en entornos con almacenamiento limitado: las variantes W4 (por ejemplo `w4ch` con 99,2 MB frente a los 373 MB del bf16) permiten almacenar y distribuir modelos más pequeños, aunque la inferencia siga en bf16.
- Selección de variante según compromiso precisión/tamaño: en entornos donde el espacio de almacenamiento del despliegue es crítico, `w8ch` (189,4 MB) mantiene métricas muy próximas a la referencia (0,9313 en fin de turno frente a 0,9310) con más de 100 MB de ahorro.

## Benchmarks y rendimiento

Se presentan las métricas publicadas para la referencia fp32 y las variantes representativas (AUROC para tareas binarias, exactitud para el recuento de hablantes):

| Variante | Tamaño (MB) | Fin de turno | Mismo hablante | Cambio de hablante | Recuento de hablantes |
|---|---:|---:|---:|---:|---:|
| fp32 (referencia PyTorch) | — | 0,9310 | 0,9926 | 0,9557 | 0,7862 |
| `w8ch` | 189,4 | 0,9313 | 0,9927 | 0,9555 | 0,7874 |
| `w8ch_convfp` | 196,2 | 0,9308 | 0,9929 | 0,9558 | 0,7885 |
| `w8ch_rtn` | 189,4 | 0,9302 | 0,9931 | 0,9559 | 0,7851 |
| `w8g128` | 191,9 | 0,9304 | 0,9929 | 0,9557 | 0,7874 |
| `w4g128` | 101,7 | 0,9275 | 0,9927 | 0,9539 | 0,7678 |
| `w4g32` | 110,2 | 0,9322 | 0,9919 | 0,9535 | 0,7828 |
| `w4g32_s3` | 110,2 | 0,9342 | 0,9917 | 0,9547 | 0,7954 |
| `w4g32_rtn` (equivalente RTN de group 128) | 101,7 | 0,9152 | 0,9888 | 0,9534 | 0,7598 |
| `w4ch` | 99,2 | 0,9029 | 0,9926 | 0,9523 | 0,7517 |
| `w4g32_mse` | 110,2 | 0,9285 | 0,9890 | 0,9546 | 0,7885 |
| `w4g16` | 121,5 | 0,9328 | 0,9921 | 0,9536 | 0,7655 |

La actividad de voz mantiene AUROC entre 0,9963 y 0,9970 en todas las variantes. Los "flips" (decisiones distintas respecto a la referencia) se mueven también entre variantes: `w8ch` tiene 16 flips en fin de turno y 3 en recuento de hablantes, mientras que `w4g128` tiene 78 y 59, y `w4g128_rtn` llega a 181 y 81.

## Requisitos de hardware
- Toda la inferencia se ejecuta en bf16 (los enteros se reconvierten en carga), por lo que los requisitos de VRAM coinciden con los del encoder de audio en bf16, con 373 MB de pesos.
- La evaluación publicada se realizó en una NVIDIA A40 (48 GB de VRAM); la referencia emplea `dtype="bfloat16"` sobre CUDA.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM disponible para los pesos del encoder (por ejemplo, RTX 3060, RTX 4070, RTX 4090). El repositorio ocupa 3,1 GB, pero solo se cargan los pesos de una variante concreta.
- El procedimiento de carga (`Marimba.from_pretrained(backend="torch", device="cuda", dtype="bfloat16")` seguido de `load_state_dict`) requiere la librería `marimba-audio[torch]` instalada desde un commit específico de GitHub.
- No hay optimizaciones de throughput propias de la cuantización: la latencia y el consumo de memoria son los del encoder bf16 original.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un encoder de audio y no un modelo de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| charcot-ai/marimba-quant-gptq | No disponible (encoder de Qwen3-ASR-0.6B) | Ventanas de 8 s en la demo | Apache-2.0 | Cuantización GPTQ de 109 capas `nn.Linear`, formato de almacenamiento |
| charcot-ai/marimba | No disponible | No disponible | Apache-2.0 (según la ficha base) | Modelo base completo; incluye API de preguntas y encoder sin cuantizar (373 MB en bf16) |
| Qwen/Qwen3-ASR-0.6B | 0,6B (aproximado por el nombre) | No disponible | No disponible en esta ficha | Modelo de ASR del cual proviene la torre de audio |
| Encoder bf16 de Marimba | No disponible | No disponible | Apache-2.0 | Referencia de precisión y memoria; mismas prestaciones en inferencia |

## Limitaciones y advertencias
- No hay inferencia nativa en enteros: la latencia y el uso de memoria en GPU son idénticos a los del encoder en bf16. La cuantización no acelera la inferencia.
- Los resultados a 4 bits no son estables entre calibraciones: las variantes `w4g32`, `w4g32_s1`, `w4g32_s2` y `w4g32_s3` difieren solo en la ventana de calibración y muestran diferencias en exactitud de recuento de hablantes de hasta ~0,04.
- La tarea más sensible a la cuantización es el recuento de hablantes, con exactitudes que caen desde ~0,79 (referencia) hasta ~0,75 en las variantes W4 más agresivas (`w4ch`, `w4g128`).
- Las variantes W4 con RTN son especialemente inestables: `w4g128_rtn` produce 181 flips en fin de turno y 81 en recuento de hablantes, frente a 17 y 6 de la referencia.
- La cuantización se limita a 109 capas `nn.Linear`; las capas convolucionales y otras operaciones no están cuantizadas, lo que explica que el encoder en bf16 (373 MB) supere en tamaño a algunas variantes W4 (99-110 MB) pero no reduzca la huella en memoria de inferencia.
- El modelo contiene solo la torre de audio: no dispone del modelo completo de Marimba ni de la API de preguntas descrita en la ficha base. El uso requiere cargar el modelo completo `marimba` y sustituir la torre de audio mediante `engine.thinker.audio_tower.load_state_dict(state, strict=False)`.
- La terminación de la model card está truncada ("`Marimba.f`"), por lo que el resto de limitaciones declaradas por el autor no está completamente disponible en la información proporcionada.
- No se especifican idiomas soportados, tamaño exacto de parámetros ni longitud de contexto más allá de las ventanas de 8 segundos usadas en la demo.
- Ausencia total de descargas y "likes" en el momento de la consulta (0 y 0), lo que sugiere un uso muy incipiente y sin validación comunitaria extensa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-gptq
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Ficha de evaluación de encoders cuantizados: https://huggingface.co/charcot-ai/marimba#quantized-encoders
- Torre de audio origen (Qwen3-ASR-0.6B, commit concreto): https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Repositorio de la API marimba: https://github.com/Charcot-AI/marimba-api
- Commit de instalación de la API: https://github.com/Charcot-AI/marimba-api/commit/f58980ab80a54943929074aff23159caa026c7cf
- Herramienta de cuantización: llm-compressor 0.10.0.5 (referenciada en la model card)
