# HojoAI/Hojo-ASR-V2

## Resumen

Hojo-ASR-V2 es un modelo de reconocimiento automático del habla (ASR) conversacional desarrollado por HojoAI, diseñado para transcribir audio en entornos reales complejos. Se construye sobre el marco clásico Encoder-Adapter-LLM, con un decodificador basado en Qwen3 y una arquitectura personalizada de fusión acústica multifotograma que combina características acústicas de grano fino con las capacidades semánticas del LLM. El modelo está entrenado con un enfoque modular en varias etapas y aprendizaje por refuerzo.

Destaca por su especialización en escenarios adversos: ambientes ruidosos, pronunciación informal, correcciones orales y cambio de código chino-inglés. Según la model card, reconoce con precisión mandarín, inglés, cantonés y dialecto de Sichuan, y está orientado al despliegue industrial equilibrando precisión y eficiencia de inferencia. Frente a Hojo-ASR-V1.5, incorpora normalización del texto de salida (puntuación, mayúsculas y formato), un modo limpio seleccionable mediante `transcript_mode=1` y mejoras en grabaciones ruidosas y de campo lejano.

El repositorio ocupa 12,0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso académico, personal y desarrollo comercial derivado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-Adapter-LLM con decodificador Qwen3 y fusión acústica multifotograma personalizada |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Mandarín, inglés, cantonés y dialecto de Sichuan (tags: zh, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema Encoder-Adapter-LLM: un codificador acústico procesa la señal de audio, un adaptador alinea las representaciones acústicas con el espacio del LLM y un decodificador basado en Qwen3 genera el texto transcripto. La innovación principal reside en una arquitectura de fusión acústica multifotograma personalizada que explota características acústicas de grano fino junto con las capacidades semánticas del LLM, lo que permite manejar correcciones orales, ruido y cambio de código.

El entrenamiento se realizó mediante un enfoque modular en varias etapas combinado con aprendizaje por refuerzo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO, por lo que esos datos se consideran no disponibles. Se citan como trabajos de referencia Qwen, WenetSpeech-Yue y WenetSpeech-Chuan. La versión V2 incorpora normalización del texto de salida (puntuación, mayúsculas y formato) y un modo limpio activable con `transcript_mode=1`.

## Capacidades

- Reconocimiento automático del habla en mandarín, inglés, cantonés y dialecto de Sichuan.
- Manejo de entornos ruidosos, pronunciación informal y grabaciones de campo lejano.
- Reconocimiento de cambio de código chino-inglés y correcciones orales en la transcripción.
- Normalización del texto de salida: puntuación, mayúsculas y formato consistente.
- Modo limpio (clean mode) seleccionable mediante `transcript_mode=1`.
- Inferencia por lotes con entrada en rutas de audio, ficheros scp o bytes WAV.
- Decodificación de audio mediante FFmpeg y aceleración con Flash Attention.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- **Atención al cliente automatizada**: transcripción de llamadas multi-turno en mandarín e inglés con ruido de fondo, usando la salida normalizada para alimentar sistemas de análisis de sentimiento o búsqueda de motivos de contacto.
- **Subtitulado y actas de reuniones**: generación de transcripciones de reuniones en sala con hablantes con acento o dialecto, aprovechando la resistencia a ruido y campo lejano.
- **Transcripción de medios de comunicación**: procesado por lotes de vídeos y pódcast en inglés y chino; el modo limpio produce texto listo para publicación con puntuación normalizada.
- **Entrevistas y encuestas telefónicas**: grabaciones de calidad variable (Earnings22, URGENT24) transcritas con WER entre 5,9 y 9,89 en los benchmarks publicados.
- **Análisis de dialectos en atención pública**: soporte de cantonés y dialecto de Sichuan para servicios de organismos situados en regiones con esas lenguas.
- **Pipelines de datos para entrenamiento de ASR**: uso del modelo para transcribir corpus masivos y generar etiquetas de alta calidad con normalización consistente.
- **Accesibilidad en aplicaciones móviles y web**: transcripción en tiempo real de audio de usuario en dispositivos con GPU NVIDIA Ampere, Ada u Hopper.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WER (menor es mejor) en datasets públicos en inglés:

| Dataset | Hojo-ASR-V2 (WER ↓) |
|---|---|
| AMI-Cleaned | 7,26 |
| Earnings22-Cleaned | 5,90 |
| Gigaspeech-Cleaned | 7,33 |
| LibriSpeech Clean | 1,15 |
| LibriSpeech Other | 2,62 |
| SPGISpeech | 1,70 |
| URGENT24 | 9,89 |
| Voice Arena Monsoon | 3,47 |
| Voxpopuli-AA-Cleaned | 2,03 |

No se han publicado resultados de benchmarks para mandarín, cantonés ni dialecto de Sichuan, ni comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- Entorno de ejecución: Python 3.10 o superior, Linux, GPU NVIDIA Ampere, Ada u Hopper (se requiere Flash Attention, con CUDA 12.0+ para compilarlo).
- VRAM estimada: no disponible en la model card; el repositorio de 12,0 GB en safetensors sugiere una huella de pesos considerable, por lo que se recomienda GPU de alta capacidad.
- GPU recomendadas: NVIDIA Ampere, Ada u Hopper; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Opciones de despliegue: paquete Python `hojo_asr_fa==0.2.0` con PyTorch 2.9.x, TorchAudio y Flash Attention 2.8.x; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia se realiza por lotes con `batch_size` configurable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Hojo-ASR-V2 | no disponible | no disponible | Apache 2.0 | zh, en, cantonés, sichuanés | ASR conversacional con decodificador Qwen3 |
| Hojo-ASR-V1.5 | no disponible | no disponible | Apache 2.0 | zh, en | Predecesor; V2 añade normalización y modo limpio |
| Hojo-ASR-Multi-V1 | no disponible | no disponible | Apache 2.0 | multilingüe y multidialecto | Variante multilingüe mencionada en la roadmap |
| Qwen3 (decodificador base) | no disponible | no disponible | no disponible | multilingüe | LLM de referencia sobre el que se construye V2 |

No se dispone de comparativas cuantitativas frente a otros sistemas ASR (Whisper, paraformer, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Los datos de parámetros totales, longitud de contexto y cuantizaciones no están publicados; planificar el despliegue requiere validación propia de memoria y latencia.
- Los benchmarks publicados cubren solo inglés en datasets públicos; no hay métricas oficiales para mandarín, cantonés ni dialecto de Sichuan.
- La model card no detalla riesgos de sesgo, tasas de alucinación ni errores típicos por dominio; se recomienda evaluar en datos propios antes de producción.
- Requiere GPU NVIDIA Ampere/Ada/Hopper con Flash Attention y CUDA 12.0+, lo que excluye hardware de consumo no NVIDIA o GPUs más antiguas.
- Dependencia de Python 3.10+ con versiones específicas de PyTorch (2.9.x) y Flash Attention (2.8.x), lo que puede complicar la integración en entornos existentes.
- La licencia Apache 2.0 permite uso comercial, pero HojoAI ofrece soporte comercial adicional con contacto `developer@hojoai.com`; no hay restricciones adicionales documentadas.
- La versión V2 se publicó en diciembre de 2026 y no tiene descargas ni likes en Hugging Face al momento de redactar la ficha; la comunidad de usuarios es aún reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HojoAI/Hojo-ASR-V2
- Hojo-ASR-Multi-V1: https://huggingface.co/HojoAI/Hojo-ASR-Multi-V1
- Qwen (organización): https://huggingface.co/Qwen
- WenetSpeech-Yue: https://github.com/ASLP-lab/WenetSpeech-Yue
- WenetSpeech-Chuan: https://github.com/ASLP-lab/WenetSpeech-Chuan
- Contacto comercial: developer@hojoai.com
