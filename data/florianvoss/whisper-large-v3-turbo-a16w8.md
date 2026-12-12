# florianvoss/whisper-large-v3-turbo-a16w8

## Resumen

Whisper Large v3 Turbo A16W8 es una versión precompilada y cuantizada de OpenAI Whisper Large v3 Turbo, publicada por el usuario florianvoss y optimizada para ejecutarse en la plataforma de hardware SiMa.ai Modalix. El modelo conserva la arquitectura encoder-decoder Transformer del original, con un encoder de 32 capas y un decoder podado de 4 capas, sumando 809 millones de parámetros. La cuantización aplicada es A16W8: activaciones en 16 bits y pesos en 8 bits.

El modelo resuelve dos tareas clásicas de Whisper: transcripción multilingüe y traducción de voz a inglés, sobre ventanas de audio de hasta 30 segundos y con 448 posiciones máximas de decoder. Su relevancia radica en que permite desplegar un sistema ASR de calidad cercana a Whisper Large en hardware embebido de SiMa.ai, algo que el checkpoint original en precisión completa no permite por requisitos de memoria y cómputo.

Es importante señalar que este repositorio no es un checkpoint estándar de Transformers. Los directorios `elf_files/` y `devkit/` contienen artefactos compilados que consume el runtime Neat de SiMa.ai en Modalix, por lo que no puede cargarse con `transformers` ni con llama.cpp, vLLM u otras herramientas convencionales. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder Transformer (32 capas encoder, 4 capas decoder) |
| Parametros totales | 809 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos; 448 posiciones maximas de decoder |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | 100 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue) |
| Licencia | MIT |
| Formato de pesos | artefactos compilados ELF para SiMa.ai Modalix (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large v3 Turbo: un Transformer encoder-decoder con 32 capas en el encoder y solo 4 capas en el decoder, resultado del podado aplicado por OpenAI sobre Large v3 para acelerar la generación. El encoder procesa espectrogramas mel de 128 bins correspondientes a ventanas de 30 segundos, y el decoder autoregresivo dispone de 448 posiciones máximas. El modelo base suma 809 millones de parámetros, frente a los 1550 millones de Whisper Large v3.

No se dispone de información sobre el proceso de entrenamiento específico de esta build cuantizada más allá de la conversión A16W8 y la compilación para Modalix. Los scripts de compilación (`compile.sh` y `gen_models--openai--whisper.py`) se incluyen por trazabilidad y reproducibilidad, y permiten recompilar desde el checkpoint original `openai/whisper-large-v3-turbo` usando 16 workers por defecto (configurable mediante `NUM_PROCESSES`). No hay datos publicados sobre la composición del dataset de entrenamiento del modelo base en la información disponible.

## Capacidades

- Transcripción automática de voz multilingüe en 100 idiomas.
- Traducción de voz a inglés (speech translation).
- Procesamiento de audio en ventanas de hasta 30 segundos.
- Detección y selección de idioma mediante el parámetro `language` en la petición.
- Integración en aplicaciones C++ mediante la API `ASRModel` del runtime Neat.
- Servicio HTTP mediante `GenAIServer`, con endpoint `/v1/models` y cliente de ejemplo en Python.
- Ejecución en proceso (baja latencia) o como servidor remoto.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos edge: el modelo se ejecuta directamente sobre SiMa.ai Modalix con la API `ASRModel`, lo que permite transcribir audio localmente sin enviar datos a la nube, útil en entornos con requisitos de privacidad o conectividad limitada.
- Subtitulado automático de vídeo multilingüe: gracias al soporte de 100 idiomas y a la tarea de traducción a inglés, puede generar subtítulos tanto en el idioma original como traducidos, procesando el audio en fragmentos de 30 segundos.
- Actas y notas de reuniones: integrado vía `GenAIServer`, un servicio interno puede enviar fragmentos de audio y recibir texto transcrito, aprovechando el endpoint HTTP para desacoplar la captura de audio del procesamiento.
- Asistentes de voz embebidos: en dispositivos con Modalix (kioscos, electrodomésticos, equipamiento industrial), el modelo actúa como front-end de reconocimiento de voz antes de pasar el texto a un LLM o a un sistema de comandos.
- Traducción de contenido audiovisual: la tarea de speech translation permite convertir audio en ruso, chino o español a texto en inglés, adecuado para pipelines de localización de pódcasts o vídeos.
- Cumplimiento y auditoría de llamadas: transcripción por lotes de grabaciones telefónicas o de atención al cliente en el propio dispositivo, reduciendo la exposición de datos personales y el coste de infraestructura en la nube.
- Investigación en ASR de bajo consumo: como referencia cuantizada A16W8 sobre hardware SiMa.ai para estudiar el impacto de la cuantización en la precisión de transcripción frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan métricas de precisión ni de rendimiento para este artefacto compilado A16W8, y que los resultados de la model card del modelo base corresponden al checkpoint sin cuantizar y no deben interpretarse como mediciones de esta build.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix. El modelo no puede ejecutarse en GPU convencional ni en CPU estándar.
- Runtime: SiMa.ai Neat Runtime instalado o actualizado en el dispositivo.
- Almacenamiento: el repositorio ocupa 2,4 GB; se instala por defecto en `/media/nvme/llima/models/whisper-large-v3-turbo-a16w8`.
- VRAM estimada: no aplica en el sentido convencional; el consumo de memoria depende de la configuración del acelerador Modalix y no se detalla en la información disponible.
- GPU recomendadas: no disponible (no es un modelo desplegable en A100, H100 ni RTX 4090).
- Cabe en GPU consumer: no, requiere el acelerador SiMa.ai Modalix.
- Opciones de despliegue: API C++ `ASRModel` en proceso, o `GenAIServer` con el tutorial `tutorial_021_serve_genai_models` para acceso HTTP. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Whisper Large v3 Turbo A16W8 (este) | 809 M | 30 s | 100 | MIT | SiMa.ai Modalix (artefactos ELF) |
| openai/whisper-large-v3-turbo | 809 M | 30 s | 100 | MIT | Transformers, GPU/CPU |
| openai/whisper-large-v3 | 1550 M | 30 s | 100 | MIT | Transformers, GPU/CPU |
| openai/whisper-small | 244 M | 30 s | 100 | MIT | Transformers, GPU/CPU, llama.cpp |

La diferencia principal frente a los checkpoints de OpenAI no está en la arquitectura ni en el número de parámetros, sino en el formato: este repositorio solo es utilizable en hardware SiMa.ai Modalix, mientras que los originales se despliegan con herramientas estándar. No se dispone de datos de precisión comparada entre esta build cuantizada y el modelo base.

## Limitaciones y advertencias

- Los artefactos solo se ejecutan en SiMa.ai Modalix y no pueden cargarse con `transformers`; no hay pesos en safetensors ni GGUF.
- No se han publicado métricas de precisión para esta build A16W8, por lo que se desconoce la degradación introducida por la cuantización de pesos a 8 bits.
- Ventana de audio limitada a 30 segundos por inferencia; para audio más largo es necesario segmentar y gestionar los cortes.
- El decoder de 4 capas del Turbo puede ser menos preciso que el de 32 capas de Large v3 en pasajes ambiguos o con ruido, aunque no hay mediciones disponibles en esta ficha.
- Riesgo de alucinación típico de Whisper en silencios, música o audio de baja calidad; conviene aplicar detección de actividad de voz y filtros posteriores.
- Sesgos heredados del dataset de entrenamiento de OpenAI, no documentados en esta información.
- La licencia MIT permite uso comercial, pero el despliegue está condicionado por el hardware y el runtime propietarios de SiMa.ai.
- Dependencia de la versión del Neat Runtime: actualizaciones del runtime pueden requerir recompilar los artefactos.
- No soporta tool calling, agentes ni razonamiento; es exclusivamente un modelo ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florianvoss/whisper-large-v3-turbo-a16w8
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Documentación de GenAI Model de SiMa.ai: https://developer.sima.ai/software/develop-apps/development-workflow/genai-model
- Tutorial Serve GenAI Models: https://developer.sima.ai/software/tutorials/serve-genai-models
