# AMAImediacom/Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Muse-Glimmer-1.5-30B-Uncensored, una variante "uncensored" (sin filtros de seguridad) del modelo base meta-models/Muse-Glimmer-1.5-30B. La ha empaquetado AMAImediacom, una organizacion que publica cuantizaciones de terceros como parte de su plataforma NOESIS de doblaje multilingue automatizado. El modelo esta pensado para ejecutarse en macOS sobre Apple Silicon (M1 y posteriores) mediante MLX y Metal.

El repositorio contiene una conversion especifica en FP16 con pesos cuantizados a 4 bits en grupos de 64 (group_size=64), manteniendo los pesos no cuantizados, escalas y sesgos en FP16. El autor indica que esta configuracion preserva una calidad cercana al original con una huella de memoria reducida. El repo ocupa 19,8 GB repartidos en cuatro shards de safetensors.

La relevancia de esta ficha es limitada: se trata de una cuantizacion derivada, no de un modelo original, y la informacion tecnica disponible es escasa. La model card no documenta el numero de parametros, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. La arquitectura declarada es MuseGlimmerForConditionalGeneration, y el autor menciona compatibilidad con pipelines de audio (mlx_audio) ademas de texto y traduccion (mlx_lm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer; detalles internos no disponibles) |
| Parametros totales | no disponible (el nombre sugiere 30B, pero no se ha verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group_size=64, almacenamiento afino; pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del repositorio original, segun la model card) |
| Formato de pesos | safetensors (4 shards), MLX (mlx_lm / mlx_audio) |

Datos adicionales del repo: tamano de 19,8 GB, 17 archivos en el nivel superior, 1854 tensores en F16 y 418 tensores en U32 segun las cabeceras de safetensors. Incluye config.json, generation_config.json, processor_config.json, tokenizer.json, tokenizer_config.json y chat_template.jinja.

## Arquitectura y entrenamiento

La arquitectura declarada es MuseGlimmerForConditionalGeneration, un modelo de tipo conditional generation (generacion condicionada), lo que encaja con el uso previsto en pipelines de audio y traduccion mencionados por el autor. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, si emplea atencion lineal o mecanismos hibridos, ni sobre el esquema de atencion.

No hay datos sobre el entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o tecnicas similares. El sufijo "Uncensored" indica que el modelo upstream ha sido ajustado para eliminar o reducir filtros de seguridad, pero no se documenta el metodo empleado. La cuantizacion MLX en 4 bits con group_size=64 es la unica innovacion tecnica documentada, y consiste en almacenar los pesos cuantizados en grupos afinos enteros (U32/U8) con descompresion al vuelo en MLX.

## Capacidades

- Generacion de texto y traduccion, segun el uso previsto con mlx_lm.
- Capacidades de audio y TTS, segun el autor, mediante mlx_audio y pipelines compatibles.
- Generacion condicionada (conditional generation), segun el nombre de la clase de arquitectura.
- Modo "uncensored": el modelo upstream esta ajustado para reducir rechazos y filtros de seguridad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el nombre de la plataforma NOESIS menciona doblaje multilingue, pero no se detalla el soporte de idiomas del modelo).
- Otras capacidades especiales (vision, thinking mode, audio nativo): no disponibles.

## Casos de uso

- Doblaje y traduccion local en macOS: el modelo se integra en la plataforma NOESIS de doblaje multilingue automatizado y puede ejecutarse en Apple Silicon sin GPU dedicada, usando MLX para inferencia local de traduccion y generacion de voz.
- Generacion de voz (TTS) en local: el autor indica compatibilidad con mlx_audio, lo que permite sintetizar voz en equipos Mac sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales sin filtros: al tratarse de una variante "uncensored", encaja en entornos de investigacion donde se necesita explorar respuestas sin rechazos, con la advertencia de que requiere revision humana.
- Inferencia privada en portatiles Apple: al caber en memoria unificada de equipos M1 Max y posteriores, permite procesar texto y audio sin enviar datos a terceros.
- Traduccion de contenido en pipelines de medios: el modelo puede usarse como etapa de traduccion dentro de un flujo de postproduccion de audio y video ejecutado localmente.
- Investigacion sobre cuantizacion MLX: el repo sirve como referencia para evaluar el impacto de la cuantizacion 4-bit FP16 con group_size=64 frente a conversiones BF16, gracias a la verificacion de dtypes incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 19,8 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 24 GB de RAM unificada para dejar margen al runtime (estimacion basada en el tamano del repo, no verificada por el autor).
- GPU recomendadas: Apple Silicon M1 Max o superior, segun la model card; no se mencionan GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: mlx_lm (texto y traduccion) y mlx_audio (audio y TTS) sobre macOS con Metal; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit (este) | no disponible | no disponible | MLX 4-bit safetensors | apache-2.0 (heredada) | Hugging Face, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (upstream directo) |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | Hugging Face (base original) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la procedencia y el formato.

## Limitaciones y advertencias

- Es una cuantizacion derivada, no un modelo original: la calidad final depende del modelo upstream y del proceso de cuantizacion, que no esta documentado en detalle.
- La naturaleza "uncensored" implica que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es apto para produccion sin moderacion adicional.
- Licencia apache-2.0 heredada del repositorio original, pero la model card remite al archivo LICENSE incluido; conviene verificar los terminos antes de uso comercial.
- Solo funciona en macOS con Apple Silicon mediante MLX; no hay versiones para CUDA, ROCm ni CPU generica.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-22), lo que indica que no ha sido validado por la comunidad.
- El autor incluye enlaces de donacion y un banner promocional en la model card; el contenido de la card no debe tratarse como documentacion tecnica verificada.
- La fecha de creacion (2026-12-22) y la del modelo base (2026-12-10) son posteriores a la fecha actual de referencia habitual; conviene comprobar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit
- Repositorio upstream: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Enlaces de donacion presentes en la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
