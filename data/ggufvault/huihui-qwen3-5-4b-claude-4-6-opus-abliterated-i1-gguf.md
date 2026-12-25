# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, publicada por ggufvault el 22 de diciembre de 2026. El modelo subyacente es un derivado de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, un modelo denso de 4.66B parametros con arquitectura Qwen3_5ForConditionalGeneration, destilado con datos de razonamiento de tipo Claude Opus y posteriormente sometido a un proceso de abliteration para eliminar los mecanismos de rechazo.

Esta version concreta aplica cuantizacion no lineal IQ4_XS con proteccion de tensores de salida/embedding en Q8_0, calibrada sobre el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, codigo y chain-of-thought). El resultado es un archivo de aproximadamente 2.8 GB pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de plantilla ChatML lista para modo thinking y tool calling.

Su relevancia practica radica en que permite ejecutar un modelo de razonamiento de clase 4B con capacidad de function calling en GPU de consumo, manteniendo la licencia Apache 2.0. No obstante, el nombre comercial "Claude-4.6-Opus" indica solo la fuente de los datos de destilacion, no que el modelo sea un Claude de Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, Qwen3_5ForConditionalGeneration |
| Parametros totales | 4.66B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS en este repo; Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantized, llama.cpp) |
| Metodo de calibracion | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + Python code instructions) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), con soporte Jinja2 y tool calling |
| Tamano del repo | 2.8 GB |
| Modelo base | huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated |
| Lineage | Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con la clase Qwen3_5ForConditionalGeneration y aproximadamente 4.66B parametros. El tag image-text-to-text presente en la model card sugiere que la arquitectura base soporta entrada de imagen y texto, aunque la informacion disponible no detalla la configuracion del componente de vision.

El linaje de entrenamiento combina tres etapas documentadas: un modelo Qwen3.5-4B base, un proceso de destilacion con datos de razonamiento procedentes de Claude 4.6 Opus llevado a cabo por Jackrong (el modelo Reasoning-Distilled), y una posterior abliteration realizada por huihui-ai para eliminar las direcciones de activacion responsable del comportamiento de rechazo. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. La cuantizacion IQ4_XS aplicada por ggufvault protege tensores de salida y embedding a Q8_0 para reducir perdida de calidad, y utiliza el corpus de calibracion bartowski_v6 con mezcla estratificada de chat, tool calling, matematicas y codigo. La plantilla ChatML incluye etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento en modo thinking (chain-of-thought) gracias a la plantilla thinking-ready del base.
- Tool calling / function calling siguiendo el esquema XML `<tool_call>` y `<tools>` documentado en la plantilla Jinja2.
- Razonamiento multi-paso y uso de herramientas en varios turnos (la plantilla contempla `multi_step_tool`).
- Capacidades de razonamiento matematico y de sentido comun mejoradas frente al baseline segun las cifras de destilacion.
- Generacion de codigo (el corpus de calibracion incluye Python code instructions).
- Multilingue: no disponible en la informacion oficial, aunque el modelo base Qwen3.5 es conocida por su soporte multilingue; no se puede confirmar para esta version.
- Modelo abliterated: sin los mecanismos de rechazo de seguridad entrenados en el base, lo que amplia el rango de respuestas generadas.

## Casos de uso

- Asistentes conversacionales locales: se puede cargar en Ollama o LM Studio y servir como chatbot multi-turno completamente en local, sin llamadas a API, aprovechando la plantilla ChatML embebida en el GGUF.
- Automatizacion de agentes con herramientas: la plantilla Jinja2 documenta el esquema de `<tool_call>` y `<tools>`, lo que permite integrar el modelo en pipelines donde el LLM decide que funcion Python externa invocar, por ejemplo consultas a bases de datos internas.
- Generacion y revision de codigo en IDE: el modelo esta calibrado con datos de codigo Python y puede usarse via completes o chat para autocompletado y explicacion de fragmentos, sin envio de codigo propietario a terceros.
- Investigacion sobre seguridad y comportamiento: al estar abliterated, es util para estudiar el impacto de la eliminacion de direcciones de rechazo en el comportamiento del modelo y en la calidad del razonamiento, comparandolo contra el base.
- Prototipado de razonamiento offline: con 4.66B parametros y cuantizacion IQ4_XS cabe en portatiles con 8 GB de RAM/VRAM, por lo que es adecuado para experimentos de chain-of-thought sin infraestructura cloud.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, se puede distribuir dentro de una organizacion y ejecutarse en maquinas sin acceso a internet, con llama.cpp como unico runtime.
- Evaluacion comparativa de destilacion: el modelo sirve como caso de estudio de hasta que punto un 4B puede aproximar razonamiento de modelos frontier mediante destilacion, con cifras como GPQA Diamond 38.88 y ARC-Challenge 66.38.

## Benchmarks y rendimiento

Cifras copiadas del modelo upstream Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled (referencia pre-cuantizacion):

| Benchmark | Baseline 4B | Distilled 4B |
|---|---|---|
| GPQA Diamond (0-shot) | 33.82 | 38.88 |
| AI2 ARC-Challenge (25-shot) | 64.59 | 66.38 |

No se han publicado en la informacion disponible resultados de benchmark especificos para la version cuantizada IQ4_XS de ggufvault. No se han publicado resultados de MMLU, HumanEval o GSM8K en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 2.8-3.5 GB incluyendo decodificacion; con Q8_0 el peso completo rondaria 4.5-5 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; tambien en GPUs integradas con 8 GB de RAM/VRAM compartida.
- GPU recomendadas para mayor throughput: RTX 4090, L4, A10 o A100 si se sirve en multiples peticiones concurrentes; para un solo usuario basta cualquier GPU moderna.
- Opciones de despliegue: llama.cpp (LLaMA.cpp), Ollama, LM Studio, Jan, Open WebUI, y cualquier servidor compatible con GGUF. No es compatible directamente con vLLM ni TGI en este formato.
- El archivo es de 2.8 GB, por lo que cabe en cualquier SD con espacio libre moderado.
- Latencia y throughput: no disponible en la informacion proporcionada; en GPUs consumer tipicas con modelos de 4B densos en IQ4_XS se suelen superar decenas de tokens por segundo, pero no hay mediciones oficiales publicadas para este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (GPQA Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF | 4.66B | No disponible | 38.88 (base distilled) | Apache 2.0 | Hugging Face, GGUF listo para llama.cpp/Ollama |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 33.82 (referencia en ARC) | Apache 2.0 | Hugging Face, pesos safetensors y GGUF oficiales |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | ~4B | No disponible | 38.88 | Apache 2.0 | Hugging Face, formato transformers |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated | 4.66B | No disponible | 38.88 | Apache 2.0 | Hugging Face, safetensors |

La version GGUF de ggufvault es funcionalmente similar a las anteriores pero con el formato adaptado a llama.cpp/Ollama; el modelo original sin cuantizar exige mayor VRAM y no es desplegable directamente en LM Studio o Jan. No hay informacion sobre el contexto exacto de ninguno de los tres.

## Limitaciones y advertencias

- Es un modelo abliterated, lo que significa que los mecanismos de rechazo han sido eliminados de forma deliberada: puede generar contenido sensible sin filtro y no debe usarse en produccion orientada al publico sin una capa externa de moderacion.
- Riesgo de alucinacion tipico de modelos de 4B: sus respuestas pueden ser plausibles pero incorrectas, especialmente en tareas factuales y matematicas complejas.
- La destilacion a partir de Claude 4.6 Opus no implica que el modelo sea un Claude de Anthropic; el nombre es un identificador de linaje de datos.
- No hay informacion sobre la longitud de contexto soportada; en cuantizaciones GGUF de modelos Qwen 3.5 se suele mantener el contexto nativo, pero deberia verificarse antes de usarlo en aplicaciones que requieran ventanas largas.
- Aptitud multilingue no confirmada; para uso en español deberia validarse empiricamente.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y de cumplir la legislacion aplicable en su jurisdiccion.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; aunque protege embeddings y salida a Q8_0, puede haber degradacion en tareas de razonamiento fino.
- No se han publicado benchmarks post-cuantizacion, por lo que el rendimiento real de esta version concreta no esta verificado.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Repositorio hermano (K-Quants estaticos): https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Modelo base safetensors: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Modelo de destilacion upstream: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
