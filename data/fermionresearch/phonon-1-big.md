# FermionResearch/Phonon-1-Big

## Resumen

Phonon-1-Big es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FermionResearch. Se trata de la variante más grande de su familia Phonon-1 y es una cuantización del modelo base Qwen/Qwen3-ASR-0.6B, redistribuido en formato MLX para ejecución en Apple Silicon y con soporte adicional para Linux (CPU) y Windows.

El modelo ocupa 581 MB en descarga (repositorio de 0.6 GB) y está orientado a la transcripción on-device y en streaming. Su propuesta de valor es ofrecer reconocimiento de voz con una ventana de contextos habituales de ASR y licencia Apache 2.0, lo que permite uso comercial sin restricciones, con despliegue local mediante la librería `fermion-research` y un endpoint compatible con la API de OpenAI.

Es relevante ahora porque combina una huella reducida con resultados publicados en ocho benchmarks de ASR, con un error de palabra (WER) macro de 7.604, y porque su ecosistema permite usarlo igual en un Mac, en GPU NVIDIA o en CPU, simplificando el despliegue en productos de voz sin dependencia de servicios en la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base: Qwen/Qwen3-ASR-0.6B; cuantización MLX) |
| Parametros totales | 0.6B (según el modelo base Qwen3-ASR-0.6B); tamaño de pesos no especificado |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantización MLX (formato del modelo base no especificado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (tamaño de repo 0.6 GB; 581 MB en descarga) |

## Arquitectura y entrenamiento

No se dispone de detalles propios de arquitectura en la información proporcionada. El modelo se presenta como una cuantización de `Qwen/Qwen3-ASR-0.6B` (relación `quantized` en los metadatos), una familia de modelos de ASR de Qwen con aproximadamente 0,6 GB de parámetros nominales. La librería declarada es MLX, con tags de Apple Silicon, speech-to-text, on-device y streaming.

No constan número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. Los resultados reportados se obtuvieron con decodificación greedy y normalización de texto Whisper English sobre los conjuntos de test completos.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con salida de texto.
- Transcripción on-device en Apple Silicon mediante MLX.
- Despliegue en GPU NVIDIA y en CPU sin cambios de pesos.
- Soporte de streaming según los tags del modelo (no se detallan parámetros de latencia).
- Servidor con API compatible con OpenAI (`/v1/audio/transcriptions`).
- Línea de comandos (`fermion transcribe`) para transcripción de ficheros de audio.
- No se describe soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Transcripción de reuniones en local: usar el endpoint compatible con OpenAI para procesar grabaciones de audio en Mac o Linux, con la ventaja de no enviar datos a la nube.
- Subtitulado de vídeo en pipelines de edición: ejecuta la CLI `fermion transcribe` sobre ficheros WAV monolíticos o por lotes; el tamaño de 581 MB facilita integrar el modelo en runners de CI sin GPU dedicada.
- Asistentes de voz embebidos en aplicaciones de escritorio para macOS: la ejecución con MLX aprovecha Apple Silicon y evita dependencias externas.
- Servicios de transcripción en CPU para entornos sin GPU: la instalación de Linux con índice CPU permite desplegar en contenedores ligeros.
- Análisis de llamadas de atención al cliente: la salida de transcripción en inglés puede alimentar sistemas de búsqueda o analítica, aunque el modelo no ofrece diarización ni semántica.
- Evaluación comparativa de ASR: usar los mismos ocho benchmarks publicados como referencia interna para validar pipelines de voz.
- Procesamiento de audio de dominio específico (finanzas, medianza) con el modelo como componente base antes de post-procesos textuales.

## Benchmarks y rendimiento

WER (word error rate), menor es mejor. Medido por el autor sobre test sets completos, con normalización Whisper English y decodificación greedy.

| Benchmark | Phonon-1 Big (581 MB) |
|---|---:|
| LibriSpeech test-clean | 2.667 |
| LibriSpeech test-other | 5.722 |
| TED-LIUM | 3.400 |
| SPGISpeech | 4.156 |
| VoxPopuli | 8.369 |
| GigaSpeech | 11.291 |
| Earnings-22 | 12.417 |
| AMI | 12.812 |
| Macro (ocho benchmarks) | 7.604 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. Con un repositorio de 0.6 GB y 581 MB de descarga, el peso de los pesos es reducido; cabe razonablemente en tarjetas consumer, aunque no se aportan cifras oficiales de VRAM.
- GPU recomendadas: no disponibles. La ingesta menciona explícitamente Apple Silicon (MLX), GPU NVIDIA y CPU.
- Cabe en GPU consumer: presumiblemente sí por el tamaño de los pesos, pero no se detalla una lista de GPUs soportadas.
- Opciones de despliegue: librería `fermion-research` (extras `mlx` y `speech`), CLI `fermion transcribe`, servidor `fermion serve` con API OpenAI-compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tag `streaming` indica soporte, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-1-Big | 0.6B (base) | no disponible | Macro 7.604 (8 benchmarks) | Apache 2.0 | MLX/HF |
| Qwen/Qwen3-ASR-0.6B | 0.6B | no disponible | no disponible en la información | Apache-2.0 (según la model card) | HF |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se identifica el modelo base como referencia directa; no se dispone de datos de benchmarks de otras alternativas para comparar.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Es una cuantización del modelo base: la cuantización puede introducir degradación frente al original, aunque no se cuantifica.
- El autor proporciona sus propios benchmarks y no se reporta comparación independiente.
- No se especifican longitud de contexto, latencia ni límites de duración de audio.
- Riesgo de alucinación en ASR: no se documentan comportamientos ante silencio, ruido o audio fuera de dominio.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar la licencia del modelo base (declarada Apache-2.0) y las dependencias de la librería `fermion-research`.
- Para producción: el modelo es monolítico en tareas (solo transcripción); si se requiere diarización, timestamps o traducción hay que añadir componentes externos.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Phonon-1-Big
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentación de la CLI y servidor: https://www.fermionresearch.com/docs/speech/
- Paquete en PyPI: https://pypi.org/project/fermion-research/
