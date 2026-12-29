# Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP

## Resumen

Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP es un ajuste fino (finetune) multimodal del modelo base Qwen/Qwen3.8-27B, publicado en Hugging Face por el usuario Malte0621 el 27 de diciembre de 2026. El nombre y las etiquetas indican que se trata de una variante "MultiTuned" orientada al ámbito del desarrollo de software y la ingeniería ("Swift", "coding", "agentic", "reverse-engineering", "cybersecurity", "gamedev", "luau"), con modificaciones "uncensored" y "abliterated" que eliminan o atenúan los mecanismos de rechazo del modelo original. Incluye la etiqueta "MTP", que corresponde a Multi-Token Prediction, técnica de decodificación especulativa integrada en la familia Qwen3.

El modelo procesa texto e imágenes (pipeline image-text-to-text) y cuenta con 27.781.427.952 parámetros, ~27,8 mil millones, en pesos safetensors con un tamaño de repositorio de 55,6 GB (compatible con pesos en precisión bf16). Se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face. Con 4 descargas y 0 likes en el momento de la consulta, es un modelo recién publicado y de baja adopción, por lo que debe tratarse como un artefacto experimental.

Su relevancia radica en combinar un modelo base de última generación con capacidades de razonamiento agéntico, uso de herramientas (MCP, function calling) y visión, más un ajuste sin restricciones de censura, lo que lo hace atractivo para investigadores que necesitan evaluar comportamientos sin rechazo en tareas de seguridad ofensiva, ingeniería inversa o generación de código en dominios especializados (Luau, gamdev), pero también plantea riesgos importantes de uso indebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5/Qwen3.8; MTP (Multi-Token Prediction) segun etiquetas |
| Parametros totales | 27.781.427.952 (~27,8 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (tag en; no se detalla lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.8-27B: un transformer multimodal de la familia Qwen3.5/3.8 con capacidad de entrada de imagen y texto, e integración de Multi-Token Prediction (MTP) como mecanismo de decodificación especulativa, que permite generar varios tokens por paso de inferencia y acelerar la decodificación. El modelo tiene ~27,8 mil millones de parámetros totales; no se dispone de datos sobre el tamaño exacto del componente de visión ni de si se trata de una arquitectura híbrida o MoE parcial (no disponible en la información).

El proceso de entrenamiento documentado es minimalista: se trata de un finetune del base model Qwen/Qwen3.8-27B (etiqueta `base_model:finetune`), con ajustes "MultiTuned" y "Swift". Las etiquetas "uncensored" y "abliterated" sugieren una modificación de las direcciones de activación que producen el rechazo (abliteration), pero no se documentan detalles del dataset, número de tokens, uso de RLHF/DPO ni método exacto de abliteración. Tampoco se especifica qué es "Swift" en el contexto del ajuste (posible referencia a Swift/Apple o a un pipeline propio del autor; no disponible). El repositorio no incluye model card descriptiva con hiperparámetros.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas (implícito en la familia Qwen3).
- Generación y asistencia de código de programación, con etiquetas específicas para "coding", "gamedev" y "luau" (el lenguaje embebido de Roblox).
- Capacidades agénticas y de uso de herramientas: etiquetas "agentic" y "mcp" (Model Context Protocol), lo que sugiere soporte de function calling y ejecución de acciones en entornos agénticos.
- Visión multimodal: entrada de imágenes junto con texto (pipeline image-text-to-text).
- Dominios especializados según etiquetas: "reverse-engineering", "cybersecurity", "music", "stem".
- Comportamiento sin censura ("uncensored"/"abliterated"): se reduce o elimina el rechazo del modelo base ante solicitudes sensibles.
- Decodificación acelerada mediante MTP (etiqueta "MTP").
- Idiomas: tag "en" en metadatos; no se documentan otras lenguas.

## Casos de uso

- **Asistencia en desarrollo de videojuegos y scripting Luau**: el ajuste incluye etiquetas "gamedev" y "luau", por lo que es adecuado para generar, depurar y optimizar scripts de Luau para Roblox y sistemas de juego; el modelo puede integrarse en IDE mediante API compatible con OpenAI (`endpoints_compatible`).
- **Análisis de seguridad y reversing**: las etiquetas "reverse-engineering" y "cybersecurity" junto con el ajuste "uncensored" lo orientan a tareas de análisis de binarios, revisión de vulnerabilidades y explicación de código ofuscado en entornos autorizados (pentesting, CTF, auditorías).
- **Agentes autónomos con MCP**: la etiqueta "mcp" y "agentic" indican que el modelo puede orquestar herramientas externas vía Model Context Protocol, útil para asistentes de automatización que ejecutan comandos, consultan APIs y encadenan pasos multi-turno.
- **Generación de código en pipelines CI/CD**: soporta tool calling y puede integrarse como componente de revisión de código, generación de tests o parcheo automático en flujos de integración, siempre que el entorno controle el comportamiento sin censura.
- **Procesamiento de documentos con imagen**: el pipeline image-text-to-text permite extraer información de capturas de pantalla, diagramas de arquitectura o documentos escaneados, útil para asistentes de soporte técnico que reciben capturas de error.
- **Asistencia en música y STEM**: las etiquetas "music" y "stem" sugieren uso en tareas de análisis musical, física, matemáticas o ingeniería, donde un modelo de 27,8 B con razonamiento puede servir como tutor o generador de explicaciones técnicas.
- **Investigación sobre comportamiento sin censura**: útil para estudios de alineación y evaluación de mecanismos de rechazo, comparando el comportamiento del modelo abliterado frente al Qwen3.8-27B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base, y no se han localizado evaluaciones independientes del ajuste.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 27,8 mil millones de parámetros, en bf16/fp16 se requieren aproximadamente 55-56 GB solo para pesos (el repo ocupa 55,6 GB), más KV cache y overhead, lo que supera una sola A100 40 GB y queda cerca del límite de una A100 80 GB o H100 80 GB. En cuantización 8 bits (~28-30 GB) cabe en una RTX 4090 24 GB solo parcialmente (offload requerido) y en A100 40 GB/RTX 6000 Ada; en 4 bits (~15-16 GB) cabe en RTX 4090/RTX 5090 con overhead de contexto.
- **GPU recomendadas**: H100/A100 80 GB para bf16; A100 40 GB, L40S 48 GB o RTX 6000 Ada para 8 bits; RTX 4090 24 GB o RTX 5090 para 4 bits con contexto moderado.
- **Consumer GPU**: sí en cuantización 4-5 bits sobre RTX 4090 24 GB o RTX 5090; en bf16 no cabe en ninguna GPU de consumo actual.
- **Opciones de despliegue**: dado el formato safetensors y la etiqueta `endpoints_compatible`, es compatible con vLLM, TGI y Transformers (pipeline image-text-to-text); para llama.cpp/Ollama sería necesario convertir a GGUF, no disponible en el repo actualmente.
- **Latencia y throughput**: no disponible. La inclusión de MTP podría mejorar la tasa de decodificación respecto a decodificación estándar, pero no se publican mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP | ~27,8 B | no disponible | Texto + imagen | Apache 2.0 | Gated, 4 descargas |
| Qwen/Qwen3.8-27B (modelo base) | ~27,8 B | no disponible | Texto + imagen | Apache 2.0 (según metadatos del ajuste) | Público en Hugging Face |
| Qwen2.5-VL-32B-Instruct | 32 B | hasta 128K según versión | Texto + imagen | Apache 2.0 | Público en Hugging Face |
| Qwen3-32B (texto) | 32 B | 128K (según ficha oficial) | Texto | Apache 2.0 | Público en Hugging Face |

La diferencia clave del modelo evaluado es el ajuste "uncensored/abliterated" y las especializaciones declaradas (Luau, gamedev, MCP), que el modelo base y los Qwen cercanos no ofrecen. No se dispone de benchmarks que permitan afirmar si el ajuste degrada el rendimiento respecto al base.

## Limitaciones y advertencias

- **Sesgos y alineación**: el ajuste "uncensored"/"abliterated" elimina o reduce los mecanismos de rechazo; el modelo puede generar contenido dañino, ilegal o peligroso (explotación, malware, instrucciones de ingeniería inversa abusiva) sin fricción. No es apto para producción expuesta a usuarios no supervisados.
- **Riesgo de alucinación**: no hay evaluaciones publicadas del ajuste; el abliteration y los finetunes sin RLHF documentado suelen incrementar la tasa de alucinaciones respecto al modelo alineado original.
- **Licencia**: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y el usuario debe aceptar condiciones; el uso comercial debe evaluarse legalmente por el comportamiento sin censura.
- **Contexto e idiomas**: no se documentan la longitud de contexto ni la lista de idiomas; el tag "en" indica que el ajuste se centró en inglés, por lo que el rendimiento en castellano es incierto.
- **Estado experimental**: 4 descargas y 0 likes; sin model card técnica, sin benchmarks, sin cuantizaciones GGUF. Considerar como artefacto de investigación, no industrial.
- **Multimodalidad**: el pipeline es image-text-to-text, pero no se especifica el componente de visión ni si se entrenó o modificó junto al backbone de texto.
- **Compatibilidad**: la etiqueta `qwen3_5` sugiere arquitectura Qwen3.5 bajo branding Qwen3.8; puede requerir versiones recientes de transformers/vLLM aún no validadas en despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
