# AMAImediacom/gemma-4-E2B-it-FP16-MLX-4bit

## Resumen

`AMAImediacom/gemma-4-E2B-it-FP16-MLX-4bit` es una cuantizacion en 4 bits del modelo `google/gemma-4-E2B-it` empaquetada para MLX sobre Apple Silicon (macOS con chips M1 y posteriores). El trabajo lo publica la organizacion AMAImediacom (fundada por Ilia Bolotnikov) como parte de la plataforma NOESIS de doblaje multilingue automatizado, y no es un modelo nuevo: es una conversion de pesos del modelo original de Google, con los pesos no cuantizados, escalas y sesgos almacenados en FP16 y los pesos cuantizados en grupos afines de 4 bits con `group_size=128`.

La relevancia de este repositorio es de infraestructura, no de investigacion: permite ejecutar Gemma 4 E2B instruct en local sobre Mac con una huella de memoria reducida, mediante `mlx_lm` (o `mlx_audio` si el pipeline es de voz/TTS), sin necesidad de GGUF ni de una segunda copia del modelo. La arquitectura declarada es `Gemma4ForConditionalGeneration`, lo que indica un modelo multimodal condicional, aunque la model card no detalla la composicion exacta de pesos por modalidad.

El repositorio ocupa 2.5 GB (2.3 GB declarados como tamano de carpeta), contiene un unico shard `model.safetensors` y 12 archivos de nivel superior, entre ellos `config.json`, `tokenizer.json`, `chat_template.jinja` y `processor_config.json`. La licencia declarada en la model card es Apache 2.0, heredada del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (modelo de lenguaje condicional multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group_size=128, con almacenamiento afin; pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponibles (la model card menciona "multilingual" en el contexto de la plataforma, sin lista de idiomas) |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | safetensors (1 shard, `model.safetensors`), biblioteca `mlx` |
| Precision declarada en `config.json` | float16 |
| Recuento de tensores (cabeceras safetensors) | F16=818, U32=278 |
| Tamano del repositorio | 2.5 GB (carpeta: 2.3 GB) |
| Runtime objetivo | `mlx_lm` (causal/translation), `mlx_audio` (speech/TTS) |
| Plataforma | macOS sobre Apple Silicon (M1 y posteriores), MLX / Metal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original de Google, `Gemma4ForConditionalGeneration`, un modelo condicional que combina un backbone de lenguaje con un procesador multimodal (de ahi la presencia de `processor_config.json` en el paquete). La model card de esta conversion no aporta informacion sobre el numero de capas, dimension oculta, mecanismo de atencion, datos de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO; todos esos datos son responsabilidad del repositorio upstream.

La innovacion tecnica de este paquete es exclusivamente el esquema de cuantizacion: los pesos no cuantizados, las escalas y los sesgos se conservan en FP16 (818 tensores F16), y los pesos cuantizados se almacenan en grupos de 4 bits con `group_size=128` en enteros afines compactos (278 tensores U32), con descompresion al vuelo dentro de MLX. El autor indica que esto no es una conversion generica BF16 a 4 bits, sino una ruta FP16 especifica para Metal, orientada a reducir memoria manteniendo calidad cercana al original en inferencia local.

## Capacidades

- Generacion de texto condicional a partir de un prompt de chat, con plantilla de chat incluida (`chat_template.jinja`).
- Soporte multimodal a nivel de arquitectura (`Gemma4ForConditionalGeneration` y `processor_config.json`), aunque la model card no detalla que modalidades concretas estan activas en esta conversion.
- Ejecucion de pipelines de voz/TTS mediante `mlx_audio`, segun indica el autor como runtime objetivo.
- Traduccion y modelos causales mediante `mlx_lm`, segun el mismo apartado de runtime.
- No se documenta en la informacion disponible soporte de tool calling, function calling, ejecucion de agentes, modo de razonamiento con etiquetas think, ni capacidades de codigo o matematicas verificadas.
- No se documenta lista de idiomas soportados ni evaluacion multilingue.

## Casos de uso

- Inferencia local en Mac para desarrollo de asistentes conversacionales: cargando la carpeta directamente con `mlx_lm.load` y `generate`, el modelo puede atender conversaciones de chat en un portatil Apple Silicon sin depender de la nube ni de una GPU dedicada.
- Prototipado de pipelines de doblaje y locucion: es el uso declarado por el autor, que empaqueta esta cuantizacion para la plataforma NOESIS de doblaje multilingue automatizado; el modelo se emplearia como componente de generacion de texto o de voz dentro de ese flujo, cargado con `mlx_audio` cuando la arquitectura lo requiera.
- Traduccion asistida en local: el autor indica `mlx_lm` como runtime para modelos causales/de traduccion, de modo que el paquete sirve para experimentar con traduccion de texto sin salida a red.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad de 4 bits frente al modelo original `google/gemma-4-E2B-it` en un entorno Apple Silicon, ya que el paquete conserva escalas y sesgos en FP16.
- Integracion en aplicaciones de escritorio macOS: al no requerir GGUF ni una segunda copia del modelo, se puede embarcar en apps nativas que usen MLX/Metal como backend de inferencia.
- Experimentos de multimodalidad condicional: la arquitectura `Gemma4ForConditionalGeneration` y el `processor_config.json` permiten explorar entradas condicionadas, aunque el autor no documenta que modalidades estan operativas en esta conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El repositorio pesa 2.5 GB en disco y la cuantizacion es de 4 bits con escalas y sesgos en FP16, por lo que el consumo en memoria deberia ser del orden de los pesos en disco mas la cache KV, pero el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: Apple Silicon (M1 y posteriores) con MLX/Metal, segun la model card. No se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: si, en el sentido de que esta pensado para chips Apple M-series; no hay datos sobre tarjetas graficas dedicadas.
- Opciones de despliegue: `mlx_lm` (`mlx_lm.load` / `generate`) para modelos causales y de traduccion; `mlx_audio` u otros cargadores compatibles con MLX para arquitecturas de voz/TTS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMAImediacom/gemma-4-E2B-it-FP16-MLX-4bit | no disponible | no disponible | 4 bits MLX, group_size=128, escalas/sesgos FP16 | Apache 2.0 (heredada) | Hugging Face, biblioteca `mlx` |
| google/gemma-4-E2B-it (upstream) | no disponible | no disponible | pesos originales (FP16/BF16 segun el repo) | Apache 2.0 | Hugging Face, repositorio oficial de Google |
| Otras conversiones MLX 4 bits de Gemma 4 E2B | no disponible | no disponible | 4 bits MLX genericas (BF16 de partida, segun el autor) | no disponible | no disponible |

La unica diferencia documentada frente al modelo original es el formato y la cuantizacion: el paquete de AMAImediacom reduce el peso en disco a 2.5 GB y anade el esquema FP16 + grupos de 4 bits, mientras que el repositorio de Google conserva los pesos sin cuantizar. No hay datos publicados de rendimiento que permitan comparar calidad entre ambos.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones de calidad publicadas para esta cuantizacion; la afirmacion de "calidad cercana al original" es del autor y no esta verificada.
- El recuento de parametros no esta verificado y la model card no lo declara; no se debe inferir el tamano del modelo ni los requisitos de memoria a partir del tamano del repositorio.
- La cuantizacion a 4 bits introduce degradacion potencial en tareas sensibles a precision (matematicas, codigo, razonamiento largo), no medida en este paquete.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma; se heredan las del modelo original de Google, no detalladas aqui.
- La licencia declarada es Apache 2.0 heredada del repositorio original, pero la model card remite al archivo `LICENSE` incluido; conviene verificar los terminos de uso del modelo upstream antes de un despliegue comercial.
- El repositorio incluye un archivo `.DS_Store` en el nivel superior, un artefacto de macOS sin funcion tecnica.
- La model card contiene llamadas a donaciones y enlaces externos de terceros; no forman parte de la ficha tecnica del modelo.
- El paquete esta orientado exclusivamente a macOS sobre Apple Silicon con MLX; no es portable a otros backends sin reconversion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no se debe asumir su disponibilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/gemma-4-E2B-it-FP16-MLX-4bit
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- Donatex: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
