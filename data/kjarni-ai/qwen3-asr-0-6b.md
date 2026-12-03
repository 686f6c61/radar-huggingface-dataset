# kjarni-ai/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto, publicado por kjarni-ai, aloja el modelo original sin modificaciones para que pueda ejecutarse localmente a traves de Kjarni, una libreria nativa multiplataforma que no requiere Python, PyTorch, vLLM ni CUDA. El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripcion, y es capaz de identificar automaticamente el idioma detectado entre los 30 soportados.

Con aproximadamente 782 millones de parametros y un tamano de repositorio de 1,6 GB, el modelo esta disenado para transcripcion offline en entornos donde no se dispone de infraestructura GPU tradicional o se prefiere evitar dependencias pesadas. Soporta 30 idiomas, incluidos arabe, cantonés, chino, espanol, ingles, japones, coreano y vietnamita, ademas de 22 dialectos chinos.

La relevancia actual de este repositorio radica en su enfoque de despliegue: al empaquetar los pesos originales de Qwen con la libreria Kjarni, permite transcripcion de voz en aplicaciones de escritorio y moviles con aceleracion GPU via Vulkan, Metal o DirectX 12, sin necesidad de CUDA. Esto amplia el acceso a hardware AMD, Intel y Apple, y simplifica la integracion en lenguajes como Python, Rust, C#, C++ y Go.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transformer) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes: un codificador de audio que procesa la senal de entrada y un modelo de lenguaje Qwen3 que genera la transcripcion textual. Esta estructura es habitual en los sistemas ASR modernos basados en transformers, donde el codificador transforma el audio en representaciones latentes y el decodificador autoregresivo produce el texto. El modelo es capaz de nombrar el idioma que detecta en la senal de audio.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El repositorio indica que los pesos son byte a byte identicos a la release original de Qwen en formato transformers, por lo que los detalles de entrenamiento deben consultarse en la model card original de Qwen. Una innovacion destacable del ecosistema Kjarni es la segmentacion automatica de grabaciones largas en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio, y la posibilidad de generar marcas de tiempo con segmentos de hasta 15 segundos.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas, con deteccion automatica del idioma de entrada.
- Soporte de 22 dialectos chinos adicionales.
- Identificacion explicita del codigo de idioma detectado junto con la transcripcion.
- Procesamiento de audio en formatos WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Segmentacion automatica de grabaciones largas en fragmentos de hasta un minuto.
- Generacion de subtitulos en formato SRT.
- Fijacion manual del idioma de entrada mediante parametro (`language="zh"` o `--language zh`).
- Ejecucion en CPU y en GPU mediante Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA).
- Integracion nativa en Python, Rust, C#, C++ y Go a traves de la libreria Kjarni.
- No realiza traduccion: solo transcribe.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo procesa grabaciones largas dividiendolas en fragmentos de hasta un minuto cortados en los silencios, lo que permite generar actas o resumenes a partir de audio sin depender de servicios en la nube.
- Generacion de subtitulos para video: con la opcion de marcas de tiempo y salida en formato SRT, se puede integrar en pipelines de postproduccion para crear subtitulos en 30 idiomas de forma local.
- Aplicaciones de escritorio offline: al no requerir Python, PyTorch ni CUDA, el modelo puede embeberse en herramientas nativas de escritorio escritas en Rust, C# o C++ que necesiten transcripcion sin conexion.
- Atencion al cliente y centros de llamadas: la transcripcion local de llamadas permite analizar conversaciones y generar registros sin enviar audio sensible a terceros, cumpliendo requisitos de privacidad.
- Investigacion linguistica y sociolinguistica: la deteccion automatica de idioma y el soporte de 30 lenguas y 22 dialectos chinos facilitan el analisis de corpus orales multilingues.
- Accesibilidad: integracion en aplicaciones de subtitulado en tiempo real para personas con discapacidad auditiva, aprovechando la ejecucion en GPU consumer y la baja latencia (aproximadamente un segundo para un clip de 15 segundos en una RTX A2000).
- Archivado y digitalizacion de contenido audiovisual: transcripcion masiva de archivos de audio historicos o grabaciones de campo en entornos sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa aproximadamente 1,6 GB en safetensors, por lo que la huella en memoria es reducida.
- GPU recomendadas: el modelo funciona con Vulkan, Metal o DirectX 12, por lo que es compatible con GPUs NVIDIA, AMD, Intel y Apple. En una NVIDIA RTX A2000, un clip de 15 segundos tarda aproximadamente un segundo.
- CPU: en un Intel Core i7-13700, el mismo clip de 15 segundos tarda aproximadamente cuatro segundos.
- Cabe en GPU consumer: si, dado el reducido tamano del modelo (menos de 800 millones de parametros) y su formato de pesos.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 1 segundo por clip de 15 segundos en RTX A2000 y 4 segundos en Intel Core i7-13700 (CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (este repo) | 782 M | no disponible | 30 + 22 dialectos | Apache 2.0 | Hugging Face, Kjarni |
| Qwen3-ASR (modelo mayor de la familia) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes de OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce; no debe usarse para traduccion automatica.
- No genera marcas de tiempo precisas a nivel de palabra: con timestamps activados, los segmentos son de hasta 15 segundos.
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.
- No se han publicado resultados de benchmarks que permitan evaluar su precision frente a alternativas.
- El repositorio es un alojamiento de terceros (kjarni-ai) no afiliado a Alibaba ni al equipo Qwen; la licencia Apache 2.0 se mantiene, pero el soporte y las actualizaciones dependen del mantenedor del repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje que generan la transcripcion, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se recomienda verificar la model card original de Qwen para condiciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Release en formato transformers: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio GitHub de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Documentacion de Kjarni: https://kjarni.ai
- Ejemplos ejecutables: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
