# alphaXiv/localflow

## Resumen

LocalFlow es un paquete de dos modelos de reconocimiento automático del habla (ASR) ajustados por alphaXiv para su aplicación de dictado en macOS y su motor de línea de comandos. El repositorio contiene dos pesos: un Qwen3-ASR-1.7B convertido a MLX en 8 bits y un Whisper large-v3-turbo convertido a MLX en 16 bits, ambos adaptados al inglés de un miembro del equipo de desarrollo.

El sistema funciona en dos etapas: Qwen genera texto en vivo y transcripciones candidatas, y cuando los candidatos difieren en la redacción, Whisper puntúa cada uno contra el audio. LocalFlow combina las puntuaciones de ambos modelos para seleccionar el texto final. El repositorio ocupa 4,1 GB e incluye pesos, configuración, tokenizador, sumas de comprobación y avisos legales, pero no grabaciones ni transcripciones de entrenamiento.

El modelo es relevante como ejemplo de pipeline ASR híbrido orientado a inferencia local en Apple Silicon (requiere macOS 26.2 o posterior y librería MLX), con licencias permisivas (Apache 2.0 para Qwen, MIT para Whisper) que facilitan su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos ASR: Qwen3-ASR-1.7B (transformer) y Whisper large-v3-turbo (encoder-decoder transformer), ambos convertidos a MLX |
| Parametros totales | No disponible (modelo base Qwen3-ASR-1.7B; Whisper large-v3-turbo con parámetros no especificados en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Qwen en 8 bits MLX; Whisper en 16 bits MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (qwen/) y MIT (whisper/) |
| Formato de pesos | MLX safetensors (10 archivos, 4,1 GB totales) |

## Arquitectura y entrenamiento

El repositorio agrupa dos modelos ajustados (fine-tuned) sobre bases conocidas: Qwen3-ASR-1.7B y Whisper large-v3-turbo. Ambos fueron adaptados al inglés de dictado de un único miembro del equipo de desarrollo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es el esquema de puntuación combinada: Qwen produce transcripciones candidatas en tiempo real y Whisper actúa como verificador acústico cuando hay discrepancias entre candidatos. Las puntuaciones de ambos modelos se fusionan para elegir la transcripción final. La conversión a MLX (8 bits para Qwen, 16 bits para Whisper) está orientada a ejecución local en Apple Silicon.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con generación de texto en vivo.
- Generación de transcripciones candidatas múltiples mediante Qwen3-ASR.
- Verificación y puntuación acústica de candidatos mediante Whisper.
- Fusión de puntuaciones de dos modelos para seleccionar la transcripción final.
- Dictado en tiempo real con actualización progresiva del borrador a medida que llega más audio.
- Motor de línea de comandos (`Engine/recognize.py`) para procesar archivos de audio.
- Integración en aplicación de escritorio para macOS.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Dictado en macOS para usuarios individuales: la aplicación LocalFlow captura voz y produce transcripciones en local sin enviar audio a la nube, usando Qwen para el borrador en vivo y Whisper para verificar los candidatos.
- Transcripción de notas de voz en línea de comandos: el script `Engine/recognize.py --file sample.wav` procesa grabaciones locales y devuelve la transcripción final, útil para automatizar la conversión de archivos de audio en scripts personales.
- Evaluación de pipelines ASR híbridos en investigación: el esquema de fusión de puntuaciones entre dos modelos de distinta familia (Qwen y Whisper) sirve como referencia para estudiar sistemas de verificación cruzada en reconocimiento de voz.
- Prototipado de aplicaciones de dictado en Apple Silicon: al estar en formato MLX, el modelo se integra en proyectos que aprovechan la aceleración de chips Apple M-series para inferencia local.
- Procesamiento por lotes de grabaciones en inglés en un Mac: el motor CLI permite transcribir múltiples archivos sin depender de servicios externos, con verificación SHA-256 de los pesos descargados.
- Base para ajuste adicional (fine-tuning) en dominios específicos: al publicarse pesos, configuración y tokenizador con licencias permisivas, es posible reentrenar sobre vocabulario técnico o acentos concretos partiendo de los modelos adaptados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,1 GB en disco; la inferencia requiere cargar ambos modelos (Qwen en 8 bits y Whisper en 16 bits), por lo que se estima un uso de memoria unificado en torno a varios GB, aunque no se proporciona cifra exacta.
- GPU recomendadas: Apple Silicon (chips M-series) con macOS 26.2 o posterior; el formato MLX está diseñado para memoria unificada de Apple.
- Compatibilidad con GPU consumer: no se documenta soporte para GPU NVIDIA ni AMD; el requisito explícito es Apple Silicon.
- Opciones de despliegue: motor de línea de comandos con `uv run --locked Engine/recognize.py --file sample.wav`; aplicación de escritorio para macOS desde el repositorio de código fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La descarga inicial es de aproximadamente 4,08 GB y se verifica contra sumas SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalFlow (alphaXiv) | Qwen3-ASR-1.7B + Whisper large-v3-turbo | No disponible | Sin benchmarks publicados | Apache 2.0 + MIT | Hugging Face, MLX, solo Apple Silicon |
| Qwen3-ASR-1.7B (base) | 1,7B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face, múltiples formatos |
| Whisper large-v3-turbo (base) | No disponible | No disponible | No disponible en esta ficha | MIT | Hugging Face, múltiples formatos |

Los modelos base ofrecen soporte multilingüe y despliegue en múltiples plataformas, mientras que LocalFlow está restringido a inglés, Apple Silicon y un pipeline de dos etapas específico de la aplicación.

## Limitaciones y advertencias

- Entrenado y ajustado al inglés de dictado de un único miembro del equipo; no hay estimación de precisión para otras voces, acentos o condiciones de grabación.
- Los resultados pueden variar según voz, acento, vocabulario y condiciones acústicas; se recomienda revisar nombres, números y negaciones en las transcripciones.
- El borrador puede cambiar a medida que llega más audio, lo que afecta a flujos que esperan texto estable.
- Solo soporta inglés; no hay evidencia de capacidades multilingües en esta versión.
- Requiere macOS 26.2 o posterior y Apple Silicon; no es desplegable en GPU NVIDIA ni en entornos Linux estándar.
- El repositorio no incluye grabaciones ni transcripciones de entrenamiento, pero los modelos ajustados podrían reproducir detalles de los datos de entrenamiento.
- Licencias permisivas (Apache 2.0 y MIT) permiten uso comercial, pero cada componente tiene su propia licencia y debe respetarse por separado.
- Sin benchmarks publicados, no es posible comparar objetivamente su calidad frente a los modelos base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alphaXiv/localflow
- Archivos del repositorio: https://huggingface.co/alphaXiv/localflow/tree/main
- Código fuente de LocalFlow: https://github.com/alphaXiv/localflow
- Sumas de comprobación de modelos: https://github.com/alphaXiv/localflow/blob/main/Engine/models.sha256
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo base Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Documentación de uv: https://docs.astral.sh/uv/
