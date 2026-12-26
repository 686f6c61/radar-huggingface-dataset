# AATensorPlay/SoulPlay-27B

## Resumen

SoulPlay-27B es un modelo conversacional multimodal de 27.781.427.952 parametros (27,8B) desarrollado por AATensorPlay, afinado a partir de Qwen/Qwen3.8-27B y entrenado con el stack TensorPlay Mega (TensorPlay, MegaInfer, MegaTrain, MegaRL) sobre GPU domesticas MetaX C550. Su objetivo es el dialogo cotidiano bilingue chino-ingles con un tono natural, empatia fundamentada y limites de seguridad fiables, alejandose de respuestas tipo plantilla o rol-play entre corchetes.

El modelo conserva la comprension de imagenes nativa del modelo base (pipeline image-text-to-text) y anade un ajuste orientado a inteligencia emocional, con un valor declarado de EQ-Bench de 74,3. Se publica bajo licencia Apache-2.0 en tres formatos: pesos BF16 completos (51,75 GiB), una edicion W4A16 en formato `.mega` de 18,12 GiB pensada para una unica GPU de 24 GB, y una edicion GGUF con vision (`mmproj-F16`) para Ollama y llama.cpp.

Su relevancia actual radica en que combina pesos abiertos, licencia permisiva y despliegue en hardware de consumo (24 GB de VRAM en cuantizacion W4A16) con capacidades multimodales, lo que facilita prototipado de asistentes conversacionales en entornos con recursos limitados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un lanzamiento reciente sin validacion comunitaria acumulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.8-27B; tag de arquitectura `qwen3_5` |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos completos, 51,75 GiB); W4A16 en formato `.mega` (18,12 GiB); GGUF Q4-Q8 con vision `mmproj-F16` |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio principal), `.mega` (W4A16), GGUF (edicion con vision) |

## Arquitectura y entrenamiento

SoulPlay-27B es un fine-tune del modelo Qwen/Qwen3.8-27B, etiquetado con la arquitectura `qwen3_5` y con pipeline multimodal de entrada imagen-texto y salida de texto. El ajuste se realizo con el stack propietario TensorPlay Mega, que incluye las herramientas MegaInfer (inferencia), MegaTrain (entrenamiento) y MegaRL (aprendizaje por refuerzo), ejecutadas sobre GPU MetaX C550. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO, por lo que esos datos no estan disponibles.

El ajuste se orienta a tres ejes declarados por el autor: ritmo conversacional natural (respuestas breves, en primera persona, sin plantillas ni Markdown no solicitado), comprension emocional fundamentada (empatia atenta con limites claros y derivacion a profesionales en situaciones de crisis) y valores por defecto equilibrados de razonamiento (`reasoning_effort="medium"`). Se mantiene la comprension de imagenes nativa del modelo base. El servicio con vLLM expone el parser de razonamiento `qwen3`, lo que implica que el modelo puede emitir etiquetas think, aunque la model card no describe en detalle el mecanismo.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con respuestas concisas y tono humano en primera persona.
- Comprension de imagenes (image-text-to-text): descripcion y dialogo sobre contenido visual, con soporte de vision tambien en la edicion GGUF mediante `mmproj-F16`.
- Razonamiento configurable mediante `reasoning_effort`, con valor por defecto `medium` y parser de razonamiento `qwen3` en vLLM (etiquetas think).
- Inteligencia emocional: empatia contextual, mantenimiento de limites y derivacion calmada ante angustia aguda (EQ-Bench 74,3 declarado).
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Despliegue como API compatible con OpenAI mediante `megainfer-server` o `vllm serve`.
- No se declara soporte de tool calling, function calling ni flujos de agentes autonomos; la model card indica explicitamente que el modelo no esta disenado para uso autonomo de herramientas.

## Casos de uso

- Asistente conversacional de acompanamiento en aplicaciones de bienestar: el modelo mantiene intercambios multi-turno en chino o ingles con respuestas breves y tono empatico, adecuado para chat diario donde se prioriza naturalidad sobre densidad informativa.
- Atencion al cliente en primera linea: puede gestionar conversaciones rutinarias con pacing humano y respuestas concisas; su ventana de contexto no esta publicada, por lo que habria que validar la longitud de historial soportada antes de desplegarlo en produccion.
- Moderacion asistida con derivacion: ante mensajes de angustia, el ajuste incluye limites de seguridad y referencias a profesionales, util como capa de primera respuesta en plataformas comunitarias (siempre acompanado de escalado humano).
- Descripcion y dialogo sobre imagenes en aplicaciones moviles: la capacidad image-text-to-text permite flujos de accesibilidad (describir una foto enviada por el usuario) o asistencia visual sencilla en apps con backend de 24 GB de VRAM usando la edicion W4A16.
- Prototipado local en una unica GPU de consumo: la edicion W4A16 `.mega` (18,12 GiB) o los GGUF Q4 permiten ejecutar el modelo en tarjetas de 24 GB con Ollama o MegaInfer, util para equipos que evaluan modelos conversacionales sin infraestructura de centro de datos.
- Base para fine-tuning conversacional en dominios acotados: al estar bajo Apache-2.0 y en safetensors BF16, se puede reentrenar sobre Qwen3.8-27B para nichos como soporte interno o educacion, partiendo de un modelo ya alineado a estilo conversacional.
- Despliegue en infraestructura china con GPU MetaX: el entrenamiento nativo en MetaX C550 y el soporte de MegaInfer permiten servir el modelo en entornos donde no hay GPU NVIDIA, un nicho relevante para integradores locales.

## Benchmarks y rendimiento

| Benchmark | SoulPlay-27B | Notas |
|---|---|---|
| EQ-Bench | 74,3 | Dato declarado en la model card |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos similares. Tampoco se publican metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: pesos BF16 completos de 51,75 GiB requieren al menos 64 GB de VRAM (o varias GPU); la edicion W4A16 `.mega` ocupa 18,12 GiB y cabe en una GPU de 24 GB; los GGUF Q4-Q8 permiten rangos aproximados de 16-30 GB segun cuantizacion (estimacion por tamano, no publicada por el autor).
- GPU recomendadas: para BF16, A100 80 GB, H100 o MetaX C550 en configuracion multi-GPU; para W4A16, una RTX 4090 (24 GB) o similar; MegaInfer declara soporte para NVIDIA Ampere+ y MetaX C550.
- Cabe en GPU de consumo: si, en la edicion W4A16 con 24 GB (RTX 4090, RTX 3090) y en GGUF Q4 con tarjetas de 16-24 GB.
- Opciones de despliegue: `transformers` (BF16), vLLM (`vllm serve`, con `--reasoning-parser qwen3`), Ollama (`ollama run hf.co/AATensorPlay/SoulPlay-27B-GGUF:Q4_K_M`), llama.cpp via GGUF, y MegaInfer / `megainfer-server` con API compatible OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulPlay-27B | 27,8B | No disponible | Conversacional multimodal zh/en con enfasis en empatia | Apache-2.0 | Hugging Face, ModelScope; ediciones BF16, W4A16 y GGUF |
| Qwen/Qwen3.8-27B (modelo base) | No disponible en la informacion | No disponible | Modelo generalista multimodal | No disponible en la informacion | Hugging Face |
| Alternativas de 27B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con el modelo base Qwen/Qwen3.8-27B, del que no se detallan parametros de contexto ni licencia. No hay datos de rendimiento de terceros para establecer comparativas numericas.

## Limitaciones y advertencias

- Alcance restringido: la model card indica que el modelo esta disenado para conversacion cotidiana emocionalmente consciente, no para programacion especializada, demostraciones matematicas ni flujos autonomos de uso de herramientas. No debe esperarse rendimiento competitivo en tareas de codigo o matematicas.
- No es un sustituto clinico: aunque se alinea para ofrecer derivacion ante angustia aguda, es un sistema de IA y no reemplaza a profesionales medicos o de salud mental; en produccion debe combinarse con protocolos de escalado humano.
- Idiomas limitados a chino e ingles; el comportamiento fuera de esos idiomas no esta documentado.
- Longitud de contexto no publicada: no se puede planificar el coste de KV cache ni el tamano del historial de conversacion sin medirlo con el propio despliegue.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de fidelidad, tasas de alucinacion ni evaluaciones independientes.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo, seguridad o toxicidad.
- Validacion nula en el Hub: 0 descargas y 0 likes en la fecha de actualizacion, sin informes de la comunidad que confirmen calidad o estabilidad en produccion.
- Dependencia de tooling propietario: la edicion W4A16 usa el formato `.mega` y MegaInfer, lo que anade una dependencia de software del fabricante si se opta por esa ruta de despliegue.
- Licencia Apache-2.0 permisiva para uso comercial, siempre que se respeten las condiciones de atribucion y aviso de licencia; el modelo base Qwen/Qwen3.8-27B se distribuye bajo la licencia que figure en su propio repositorio, no detallada en la informacion disponible.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/AATensorPlay/SoulPlay-27B
- Hugging Face W4A16 (`.mega`): https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- Hugging Face GGUF + Vision: https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- ModelScope BF16: https://modelscope.cn/models/TensorPlay/SoulPlay-27B
- ModelScope W4A16: https://modelscope.cn/models/TensorPlay/SoulPlay-27B-W4A16
- ModelScope GGUF: https://modelscope.cn/models/TensorPlay/SoulPlay-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- TensorPlay: https://www.tensorplay.cn/
- GitHub TensorPlay: https://github.com/ohtensorplay
- MegaInfer: https://github.com/ohtensorplay/megainfer
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
