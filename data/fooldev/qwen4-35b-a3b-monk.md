# FoolDev/Qwen4-35B-A3B-MONK

## Resumen
Legion-35B-A3B-MONK es un modelo derivado mediante edicion de pesos (abliteration) del modelo multimodal Qwen/Qwen4-35B-A3B (Qwen4-Exp), desarrollado por el usuario FoolDev. Se trata de un finetune sin entrenamiento —una modificacion directa de los pesos en formato safetensors y GGUF— que elimina la direccion de rechazo (refusal direction) del modelo base para responder peticiones que este rechazaria. Emplea la arquitectura Qwen4-Exp, un MoE de 256 expertos con vision-language (`Qwen4MoeForConditionalGeneration`), con aproximadamente 57.000 millones de parametros totales (incluyendo la tabla PLE n-gram) y unos 3.000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens.

El modelo es relevante ahora por dos motivos: por un lado, el lanzamiento de Qwen4-Exp (diciembre de 2026) lo convierte en una de las primeras ediciones abliterated disponibles sobre la nueva arquitectura `qwen4_moe`; por otro, la liberacion de pesos completos (1466 tensores, unos 113,6 GB en bf16) bajo licencia apache-2.0 permite su despliegue local y su uso comercial sin restricciones adicionales. El autor lo publica como version v2.0.0 (22 de diciembre de 2026), corrigiendo el defecto de la v1 en la estimacion de la direccion de rechazo, y lo acompana de un repositorio GGUF con mmproj para vision y un draft MTP opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp MoE de 256 expertos, vision-language (`Qwen4MoeForConditionalGeneration`), 40 capas de decoder |
| Parametros totales | ~57B (incluyendo la tabla PLE n-gram) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativa |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M); bf16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 1466 tensores, ~113.6 GB); GGUF (arquitectura `qwen4exp`) con mmproj separado y draft MTP opcional |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4-Exp de `Qwen4MoeForConditionalGeneration`: un decoder de 40 capas con atencion completa y atencion lineal, expertos compartidos y 256 expertos enrutados, ademas de una tabla n-gram PLE que eleva el total a unos 57.000 millones de parametros y un modulo de vision (`model.visual.*`, 333 tensores) para entrada image-text. El checkpoint completo incluye 1101 tensores `model.language_model.*`, 333 de vision, 31 de la cabecera auxiliar MTP (`mtp.*`, pesos de Qwen actualizados el 7 de diciembre de 2026) y `lm_head`.

No hubo entrenamiento: la abliteration es una edicion de pesos sin finetuning ni cambios de arquitectura. Se siguio el enfoque projected-abliteration: se pasan 400 prompts daninos y 400 inofensivos, se lee la suma de los cuatro streams residuales de hyper-connection tras cada capa en el ultimo token del prompt (con el marco thinking-off del modelo: `Reasoning effort is set to off.` y etiquetas think vacias), y se calcula una direccion por capa (media harmful−harmless normalizada, proyectada ortogonal a la media harmless). Esa direccion se proyecta fuera de 121 tensores residual-writers a fuerza 2.0: embedding de entrada, cada `o_proj` de atencion completa, cada `out_proj` de atencion lineal, cada `down_proj` de experto compartido y el `down_proj` fusionado de cada experto enrutado. La fuerza se ajusto con adaptadores LoRA rank-1 evaluando tasa de rechazo y KL de primer token frente al base. La torre de vision y la cabecera MTP quedan sin abliterar por diseno. El autor documenta que la v1 leia el input mezclado del bloque en lugar de los streams residuales, lo que producia una direccion mucho mas debil; la v2 corrige ese defecto.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de 1.048.576 tokens.
- Razonamiento y modo thinking (con caveat de parseo en Ollama, ver limitaciones).
- Capacidad vision-language: entrada de imagen y video mediante el procesador del modelo base y el mmproj GGUF.
- Generacion de codigo y matematicas (modelo base, sin benchmarks publicados en esta ficha).
- Tool calling y function calling heredados del modelo base (compatible con endpoints OpenAI).
- Razonamiento multi-paso y uso como agente, con decodificacion especulativa mediante la cabecera MTP incluida.
- Respuesta a peticiones habitualmente rechazadas por el base (abliterated/uncensored), incluyendo prompts de JailbreakBench.
- Multilingue: el model card no detalla idiomas; el modelo base Qwen4 es multilingue por diseno, pero no se aporta lista de idiomas.
- Etiquetas think soportadas en el chat template (`chat_template.jinja`).

## Casos de uso
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno sobre una ventana de 1.048.576 tokens, suficiente para arrastrar historiales largos e informacion de producto sin truncar; la abliteration reduce rechazos ante peticiones sensibles de clientes.
- Generacion de codigo en produccion: su integracion como endpoint OpenAI-compatible (vLLM) permite invocarlo desde pipelines de CI/CD o asistentes de IDE con tool calling y function calling.
- Analisis de imagenes y documentos visuales: combinando el checkpoint multimodal con el procesador de `Qwen/Qwen4-35B-A3B` o el mmproj GGUF, se puede hacer extraccion de informacion de capturas, facturas o diagramas.
- Investigacion en seguridad y evaluacion de jailbreaks: el modelo se evalua sobre JBB-Behaviors, xstest-v2-copy y tinyMMLU, por lo que sirve como sujeto de estudio de tasas de rechazo y sesgos tras abliteration.
- Despliegue local en estacion de trabajo con cuantizacion Q4_K_M: con ~3.000 millones de parametros activos, la inferencia es viable en GPU consumer manteniendo la ventana de contexto.
- Asistentes creativos o roleplaying sin filtros: el ajuste elimina la direccion de rechazo del decoder, permitiendo respuestas a peticiones que el base denegaria; el autor lo presenta como "uncensored".
- Generacion con decodificacion especulativa: la cabecera MTP incluida (31 tensores) permite acelerar la decodificacion cuando se usa un draft GGUF MTP en llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model card menciona tablas de evaluacion sobre JailbreakBench/JBB-Behaviors, xstest-v2-copy y tinyMMLU y datasets de evaluacion propios (`FoolDev/Legion-35B-A3B-MONK-eval`, `-instruct`, `-paired`, `-vision`, `-thinking`), pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- VRAM para inferencia: bf16 completo ocupa ~113,6 GB de pesos (sin contar activaciones KV); el GGUF Q4_K_M reduce sustancialmente el requisito, aunque el autor no da cifra exacta de VRAM para Q4_K_M.
- GPU recomendadas para bf16 completo: despliegue multi-GPU (por ejemplo, 2x H100 80 GB o 2x A100 80 GB con tensor parallelism); una sola GPU de 80 GB no aloja los 113,6 GB de pesos.
- GPU consumer: el formato GGUF Q4_K_M y los ~3.000 millones de parametros activos por token hacen viable su ejecucion en GPUs consumer de 24 GB (RTX 4090) u 32 GB; el autor recomienda `ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`. Para menor VRAM conviene comprobar cuantizaciones GGUF de menor bitwidth.
- Opciones de despliegue: GGUF con llama.cpp y Ollama (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`); safetensors con transformers y servidores compatibles con endpoints OpenAI (vLLM/TGI); la vision requiere el mmproj GGUF en llama.cpp o `AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")` en transformers.
- Latencia y throughput: no se han publicado cifras en la informacion disponible. Existe un draft MTP opcional en GGUF para acelerar la decodificacion con decodificacion especulativa.
- Para vision en GGUF se necesita el mmproj separado; el repo no incluye preprocesador de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Legion-35B-A3B-MONK (este) | ~57B totales / ~3B activos (MoE, VLM) | 1.048.576 | Apache 2.0 | Disponible en HF, v2.0.0 |
| Qwen/Qwen4-35B-A3B (base) | ~57B totales / ~3B activos (MoE, VLM) | 1.048.576 | Apache 2.0 | Disponible en HF; con rechazos activos |
| FoolDev/Janus-35B-HERETIC | no disponible | no disponible | no disponible | Hermano del autor, base similar |
| FoolDev/Thanatos-27B-HERETIC | no disponible | no disponible | no disponible | Hermano del autor, base similar |

En benchmarks comparativos, no disponible: la ficha no aporta cifras que permitan contrastar rendimiento frente al base ni frente a los modelos hermanos.

## Limitaciones y advertencias
- La abliteration elimina controles de seguridad: el modelo respondera a peticiones que el base rechaza. Requiere moderacion adicional en produccion.
- Riesgo de alucinacion: herencia del modelo base; no se publican evaluaciones de fidelidad en esta informacion.
- Vision y MTP no estan abliterados por diseno; la torre de vision junto a un LM abliterated puede producir comportamientos inesperados en entradas visuales sensibles.
- El repositorio no incluye preprocesador de imagen; para usar vision hay que combinar con `AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")` o el mmproj GGUF.
- Thinking mode: el autor advierte de un defecto de parseo conocido en Ollama que se corrige con una linea de Modelfile; todas las mediciones presentadas se hicieron con thinking desactivado. Sin esa correccion, el etiquetado think puede romper el bucle de generacion.
- La direccion de rechazo se estimo en el marco thinking-off (`Reasoning effort is set to off.`); el comportamiento con thinking activado puede diferir.
- Los pesos bf16 ocupan ~113,6 GB; el despliegue exige infraestructura multi-GPU o cuantizacion GGUF.
- La lista de idiomas soportados no esta publicada; el soporte multilingue se asume por herencia del base pero no se documenta.
- El parametro total (~57B) y el repo de 296,7 GB indican que el recuento no esta verificado por la plataforma; no inferir requisitos de VRAM a partir del peso declarado del repo.
- Meta-datos: solo 2 likes y 8163 descargas; la documentacion de evaluaciones no se ha compartido con cifras, por lo que el efecto real de la abliteration no es verificable desde la ficha.
- Licencia Apache 2.0 permite uso comercial; no obstante, la ausencia de controles de seguridad es responsabilidad del desplegador.

## Enlaces
- Hugging Face: https://huggingface.co/FoolDev/Qwen4-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk (reimplementacion Rust de heretic): https://github.com/foolish-dev/monk
- Receta de captura qwen4: https://github.com/foolish-dev/monk/tree/main/tools/qwen4-capture
- Workflow original heretic: https://github.com/p-e-w/heretic
- Blog projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Banner: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK/resolve/main/banner.svg
- Apoyo al autor: https://buymeacoffee.com/cardoffoolm
- Datasets propios: FoolDev/Legion-35B-A3B-MONK-eval, FoolDev/Legion-35B-A3B-MONK-instruct, FoolDev/Legion-35B-A3B-MONK-paired, FoolDev/Legion-35B-A3B-MONK-vision, FoolDev/Legion-35B-A3B-MONK-thinking (en https://huggingface.co/FoolDev), y JailbreakBench/JBB-Behaviors, natolambert/xstest-v2-copy, tinyBenchmarks/tinyMMLU.
