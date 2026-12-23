# AMAImediacom/OmniVoice-MLX-fp16

## Resumen

OmniVoice-MLX-fp16 es una conversión a FP16 para MLX de OmniVoice, un sistema de síntesis de voz (TTS) zero-shot y multilingüe desarrollado originalmente por k2-fsa. La conversión la firma AMAImediacom (Ilia Bolotnikov) como parte de la plataforma NOESIS de doblaje automatizado, y está pensada para ejecutarse en Apple Silicon (M1 Max y otras series M) mediante MLX y Metal, con el objetivo de reducir la huella de memoria en memoria unificada manteniendo una calidad cercana al original.

El modelo original destaca por cubrir más de 600 idiomas y por emplear una arquitectura NAR (no autorregresiva) de difusión discreta en una sola etapa, con un backbone Qwen3 ejecutado de forma bidireccional y un códec de audio Higgs-audio v2 (wav2vec2 semántico más DAC RVQ acústico). Esta conversión concreta pasa de unos 3,3 GB en FP32 a aproximadamente 1,5 GB en FP16, preservando las claves y formas de los tensores de PyTorch.

Es relevante porque permite ejecutar TTS multilingüe zero-shot de forma local en portátiles y equipos Apple Silicon sin depender de servicios en la nube, algo útil para pipelines de doblaje, accesibilidad y prototipado de aplicaciones de voz. Se trata de una conversión independiente, no de una publicación oficial del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice: backbone Qwen3 bidireccional, NAR de difusión discreta en una etapa, códec Higgs-audio v2 |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (MLX); existe una versión previa del mismo autor en 4-bit U8 |
| Idiomas soportados | 600+ idiomas según la model card del upstream |
| Licencia | no disponible (se remite al archivo LICENSE incluido y a la model card upstream; los autores originales retienen todos los derechos) |
| Formato de pesos | safetensors (MLX, FP16), 45 shards; incluye adaptadores LoRA FP16 por idioma |

Otros datos del paquete: tamaño del repositorio 1,7 GB (carpeta local 1,6 GB), 129 archivos, 10 472 tensores verificados en F16. Archivos principales: `model.safetensors`, `adapters.safetensors`, `audio_tokenizer/model/safetensors`, `config.json`, `tokenizer.json`, `chat_template.jinja`, `LICENSE` y scripts de aplicación/verificación de LoRA. El `config.json` declara `dtype: float32` por herencia del upstream, aunque los pesos almacenados son F16.

## Arquitectura y entrenamiento

OmniVoice es un modelo de TTS zero-shot construido sobre un backbone Qwen3 que se ejecuta de forma bidireccional dentro de un esquema NAR (no autorregresivo) de difusión discreta en una única etapa. La salida de audio se modela mediante 8 cabezas de codebook sobre el códec Higgs-audio v2, compuesto por un componente semántico wav2vec2 y un componente acústico DAC RVQ. El paquete incluye adaptadores LoRA FP16 por idioma para el ajuste multilingüe.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión MLX no altera la arquitectura: conserva la estructura de claves de PyTorch y únicamente convierte los tensores flotantes a FP16. La validación reportada por el autor indica una tasa de error de palabras cercana al 0 % (medida con whisper-base.en) sobre un conjunto de cinco frases en inglés al comparar el original FP32 con esta copia, lo que respalda que la conversión es fiel.

## Capacidades

- Síntesis de voz zero-shot multilingüe con más de 600 idiomas.
- Clonación de voz zero-shot a partir de audio de referencia (implícita en el diseño TTS zero-shot de OmniVoice).
- Generación de audio no autorregresiva en una sola etapa, lo que reduce la latencia frente a esquemas autorregresivos.
- Soporte de adaptadores LoRA por idioma incluidos en el paquete FP16.
- Ejecución local en Apple Silicon mediante MLX y Metal (runtimes `mlx_lm`, `mlx_audio` o el cargador MLX correspondiente para arquitecturas de voz/TTS/aligner).
- No consta soporte de tool calling, agentes, visión ni modo de razonamiento; es un modelo específico de voz.

## Casos de uso

- Doblaje automatizado multilingüe: el modelo permite generar locuciones en cualquiera de los 600+ idiomas soportados a partir de una referencia de voz, integrándose en la plataforma NOESIS de doblaje para la que se preparó esta conversión.
- Accesibilidad y lectura de texto en voz alta en macOS: al ejecutarse en MLX sobre Apple Silicon con ~1,5 GB de pesos en FP16, puede integrarse en aplicaciones de escritorio que lean contenido en varios idiomas sin conexión.
- Prototipado de asistentes de voz locales: un desarrollador puede generar respuestas habladas en su portátil M-series sin depender de APIs de TTS en la nube, usando `mlx_audio` o el cargador MLX adecuado.
- Generación de audiolibros y pódcasts: la clonación zero-shot permite mantener una voz de narrador consistente a lo largo de un texto largo, con adaptadores LoRA por idioma para contenido multilingüe.
- Localización de vídeo y subtitulado: combinado con un pipeline de traducción, el modelo puede sintetizar pistas de audio en el idioma destino conservando el timbre del hablante original mediante la referencia de voz.
- Investigación en TTS y evaluación de códecs: el paquete incluye scripts de aplicación y verificación de LoRA (`apply_omnivoice_lora_mlx_20261221.py`, `verify_omnivoice_rowwise_local_20261221.py`) que facilitan experimentos reproducibles sobre el backbone Qwen3 y el códec Higgs-audio v2.
- Integración en pipelines de CI para regresión de calidad de voz: la validación con whisper-base.en (~0 % WER) puede automatizarse para detectar degradaciones tras cambios en el runtime MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la validación del autor: el modelo FP32 de origen obtiene aproximadamente 0 % de WER (whisper-base.en) sobre un conjunto de 5 frases en inglés, y esta copia FP16 se describe como una copia fiel en media precisión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,5 GB de pesos en FP16 (frente a ~3,3 GB en FP32); el consumo total en inferencia será algo mayor por buffers y el códec de audio.
- GPU recomendadas: Apple Silicon (M1 Max y otras series M) mediante MLX y Metal; es el objetivo declarado de esta conversión.
- Compatibilidad con GPU consumer: está diseñada para memoria unificada de Apple Silicon; no se indica compatibilidad con GPU NVIDIA en este paquete (el autor menciona una RTX 3060 Laptop 6 GB para sus propios cuantizados GGUF/MoE, no para este bundle MLX).
- Opciones de despliegue: MLX (`mlx_lm`, `mlx_audio` o el cargador MLX correspondiente para arquitecturas de voz/TTS/aligner); no se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. La información disponible solo permite señalar que este paquete es una conversión FP16 de `k2-fsa/OmniVoice` y que el mismo autor publicó previamente una versión 4-bit U8 del mismo modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-MLX-fp16 | no disponible | no disponible | ~0 % WER (whisper-base.en, 5 frases EN) | no disponible | Hugging Face (AMAImediacom) |
| OmniVoice (upstream, k2-fsa) | no disponible | no disponible | no disponible | ver LICENSE upstream | Hugging Face (k2-fsa/OmniVoice) |
| Versión 4-bit U8 del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (AMAImediacom) |

## Limitaciones y advertencias

- Es una conversión independiente de terceros, no una publicación oficial de k2-fsa; la responsabilidad de la calidad de la conversión recae en AMAImediacom.
- El `config.json` declara `dtype: float32` aunque los pesos son F16; herramientas que lean ese campo pueden asumir una precisión incorrecta.
- La licencia no está declarada en los metadatos de Hugging Face; antes de uso comercial hay que revisar el archivo `LICENSE` incluido y la model card del upstream, ya que los autores originales retienen todos los derechos sobre pesos y arquitectura.
- No hay información sobre sesgos, cobertura real por idioma ni riesgo de alucinación en la síntesis de voz.
- La validación de calidad se limita a 5 frases en inglés con whisper-base.en; no hay evaluación publicada en otros idiomas ni con métricas perceptuales.
- El paquete está orientado exclusivamente a MLX/Metal en macOS Apple Silicon; no se documenta soporte para CUDA, ROCm ni CPU genérica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- Los scripts auxiliares incluidos llevan fechas en el nombre (`20261221`) y el modelo se publicó en diciembre de 2026; conviene revisar su contenido antes de ejecutarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/OmniVoice-MLX-fp16
- Modelo upstream: https://huggingface.co/k2-fsa/OmniVoice
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
- Soniqo (stack de voz para el que se convirtió): https://soniqo.audio
- Donaciones (Boosty): https://boosty.to/amaimediacom
