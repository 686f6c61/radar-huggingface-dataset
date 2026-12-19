# ConwayResearch/Underdog-Bark-3.0

## Resumen

Underdog Bark 3.0 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por ConwayResearch (Loyal AI), afinado a partir de `nvidia/parakeet-tdt-0.6b-v3`. Con 0,6 mil millones de parámetros, se distribuye en un paquete de solo 163 MB gracias a una cuantización de baja precisión, y alcanza un error de palabra medio del 4,94 % en los siete conjuntos en inglés del Open ASR Leaderboard. Su propuesta es ofrecer precisión de modelos mucho mayores en un tamaño apto para ejecución local y en dispositivo.

El modelo está orientado a Apple Silicon mediante MLX, con un formato propietario `model.bark` que se desempaqueta en memoria y se ejecuta con un runtime nativo en Swift. En un portátil Apple M2 transcribe un minuto de audio en aproximadamente 1,5 segundos (41x tiempo real). Compite directamente con modelos de 1 a 9 GB, superando a Whisper large-v3 (6,04 %, 9,3 GB) y a Parakeet TDT 0.6B v3 (4,941 % frente a 4,937 % con tres decimales) con una fracción del tamaño de descarga.

Su relevancia actual radica en que demuestra que la cuantización agresiva combinada con un ajuste fino cuidadoso permite igualar o superar el estado del arte en ASR dentro de un presupuesto de memoria mínimo, lo que habilita dictado y transcripción privada sin salida de audio del dispositivo. La licencia es CC BY-NC 4.0, por lo que el uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de NVIDIA Parakeet TDT (modelo de transcripción con decodificación TDT) |
| Parametros totales | 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Low-bit (pesos empaquetados en `model.bark`, 163 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | `model.bark` (formato propietario empaquetado), MLX (`mlx/*`), loaders Python (`bark_loader.py`, `bark_mlx.py`); no se indica GGUF ni safetensors |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Tamano del repo | 0,6 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `nvidia/parakeet-tdt-0.6b-v3`, un modelo ASR de 0,6B parámetros con decodificación TDT (Token-and-Duration Transducer). La model card no detalla la composición del dataset de ajuste, el número de tokens de audio ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura base sino en el empaquetado: los pesos se almacenan en un fichero `model.bark` de 163 MB con cuantización de baja precisión, que se desempaqueta de forma exacta y bit-idéntica en memoria (unos 2 segundos en Apple silicon) antes de ejecutarse sobre MLX.

La ejecución se apoya en un runtime nativo en Swift que lee `model.bark` sin Python, con verificación de tamaño y SHA-256 de cada fichero descargado. También se ofrecen loaders en Python (`bark_loader.py` para PyTorch en CUDA/CPU/MPS y `bark_mlx.py` para MLX), lo que permite reproducir exactamente los pesos medidos en los benchmarks. No se documentan datos sobre el proceso de entrenamiento, la composición del corpus ni técnicas de regularización.

## Capacidades

- Reconocimiento automático del habla en inglés, con transcripción literal que incluye muletillas ("um", "uh") y reinicios, sin limpiar el discurso.
- Buen rendimiento en habla espontánea y conversacional: 3,15 % de WER en DisfluencySpeech y 7,82 % en reuniones (AMI).
- Transcripción de audio de reuniones, discursos parlamentarios (VoxPopuli, 2,05 %) y corpus de dominio general (GigaSpeech, 7,95 %).
- Ejecución en dispositivo con MLX en Apple Silicon y soporte de CUDA, CPU y MPS mediante el loader de PyTorch.
- Procesamiento rápido: 41x tiempo real en Apple M2 con `mlx-audio`.
- Variante complementaria "Bark 3.0 Clean" para dictado que elimina muletillas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en dispositivo en macOS: el modelo se ejecuta con un runtime nativo Swift sobre MLX sin Python, transcribiendo en local con un rendimiento de 41x tiempo real en M2 y sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Transcripción de reuniones: con 7,82 % de WER en AMI y manejo literal de muletillas, es apto para generar actas de reuniones grabadas en inglés manteniendo fidelidad al discurso original.
- Subtitulado y transcripción de contenido parlamentario o institucional: su 2,05 % de WER en VoxPopuli lo hace idóneo para archivos de discursos formales en inglés.
- Aplicaciones móviles o de escritorio con presupuesto de almacenamiento reducido: el paquete de 163 MB cabe en aplicaciones distribuidas y permite transcripción offline sin descargas adicionales.
- Procesamiento por lotes en CPU o GPU de bajo perfil: el loader de PyTorch permite ejecutar en CUDA, CPU o MPS, útil para pipelines de transcripción masiva donde el coste de memoria es crítico.
- Integración en herramientas de accesibilidad: dictado y transcripción en tiempo real para usuarios con dificultades motoras, aprovechando la baja latencia en Apple Silicon.
- Evaluación comparativa de ASR en investigación: al estar empaquetado en 163 MB con pesos verificables por SHA-256, sirve como referencia reproducible en estudios de eficiencia de modelos ASR.

## Benchmarks y rendimiento

Word error rate (%) en los siete conjuntos en inglés del Open ASR Leaderboard (menor es mejor):

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| Bark 3.0 Plus | 180 MB | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| **Bark 3.0** | **163 MB** | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | 4,94 |
| Phonon-2 | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Parakeet TDT 0.6B v3 | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Qwen3-ASR-0.6B | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3 | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

En DisfluencySpeech (250 clips de conversación no guionizada, con muletillas contadas):

| Modelo | WER (%) |
|---|---:|
| Bark 3.0 Pro | 2,95 |
| Bark 3.0 | 3,15 |
| Bark 3.0 Plus | 3,21 |
| Phonon-2 | 3,39 |

Con tres decimales y el promedio propio del leaderboard, Bark 3.0 Pro obtiene 4,286 frente a 4,291 de Hojo-ASR-V1. Las filas de Bark usan el código de puntuación del leaderboard pero aún no están publicadas en él.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 163 MB; los pesos desempaquetados en memoria ocupan más, pero no se proporciona la cifra exacta. Con 0,6B parámetros, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Apple Silicon (M1/M2 y posteriores) mediante MLX; también CUDA, CPU y MPS mediante `bark_loader.py`.
- Cabe en GPU consumer: sí, con amplio margen; no se especifican modelos concretos de NVIDIA.
- Opciones de despliegue: runtime nativo Swift con MLX (aplicación Loyal), `mlx-audio` en Apple Silicon, y `bark_loader.py` con PyTorch en CUDA/CPU/MPS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M2, un minuto de audio en aproximadamente 1,5 segundos (41x tiempo real) con `mlx-audio`. Tiempo de desempaquetado en memoria: unos 2 segundos en Apple silicon.
- Dependencias declaradas: `transformers==5.19.0`, `torch==2.8.0`, `constriction==0.5.0`, `numpy==2.4.6`, `soundfile==0.14.0`, `soxr==1.1.0`, `librosa==0.11.0`; para MLX: `mlx==0.32.2`, `mlx-audio==0.5.3`.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | Contexto | WER medio (7 sets EN) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Underdog Bark 3.0 | 0,6B | 163 MB | No disponible | 4,94 | CC BY-NC 4.0 | Hugging Face, runtime Loyal |
| Phonon-2 | No disponible | 164 MB | No disponible | 5,21 | No disponible | No disponible |
| Parakeet TDT 0.6B v3 | 0,6B | 2.508 MB | No disponible | 4,94 | No disponible | Hugging Face (nvidia) |
| Qwen3-ASR-0.6B | 0,6B | 1.876 MB | No disponible | 5,16 | No disponible | No disponible |
| Whisper large-v3 | No disponible | 9.261 MB | No disponible | 6,04 | No disponible | Hugging Face (openai) |

Bark 3.0 iguala en precisión a Parakeet TDT 0.6B v3 con aproximadamente una quinceava parte del tamaño de descarga, y supera a Phonon-2 y Qwen3-ASR-0.6B en el mismo rango de tamaño. Frente a Whisper large-v3, reduce el WER medio en 1,10 puntos con una descarga 57 veces menor. La contrapartida principal es la licencia no comercial, frente a las alternativas cuyas condiciones no se detallan en la información disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización; supone una restricción importante para producción.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Transcripción literal: incluye muletillas y reinicios, por lo que no es adecuado para dictado limpio sin usar la variante Bark 3.0 Clean.
- Riesgo de alucinación y errores en dominios no representados en los benchmarks: no se documentan sesgos específicos ni análisis de robustez ante ruido o acentos.
- La longitud de contexto no está especificada, lo que dificulta dimensionar transcripciones de audio muy largas.
- El formato `model.bark` es propietario y requiere los loaders o el runtime de Loyal; no hay soporte documentado en ecosistemas estándar como llama.cpp u Ollama.
- Los resultados de Bark 3.0 aún no están publicados en el Open ASR Leaderboard; los datos proceden de la model card del autor y usan su código de puntuación.
- Dependencias con versiones fijadas (`transformers==5.19.0`, `torch==2.8.0`, `mlx==0.32.2`) que pueden complicar la integración en entornos existentes.
- No se detallan datos de entrenamiento, composición del dataset ni sesgos demográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0
- Variante Clean: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Overview de Loyal AI: https://loyal.ai/bark
- Sitio de Loyal AI: https://loyal.ai/
