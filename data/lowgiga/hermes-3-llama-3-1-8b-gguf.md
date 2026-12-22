# Lowgiga/Hermes-3-Llama-3.1-8B-GGUF

## Resumen

Hermes-3-Llama-3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo Hermes 3 (8B) de Nous Research, un ajuste fino (fine-tune) del modelo base meta-llama/Meta-Llama-3.1-8B. Esta subida concreta, publicada por el usuario Lowgiga, empaqueta los pesos en GGUF para su uso con llama.cpp y otros motores de inferencia compatibles, manteniendo la plantilla de chat ChatML del modelo original.

El modelo resuelve tareas de asistente generalista: conversacion multi-turno, razonamiento, generacion de codigo, function calling con salida JSON estructurada y roleplaying con control mediante system prompt. Su relevancia radica en que ofrece las capacidades agenticas de Hermes 3 en un tamano de 8.030.261.312 parametros que puede ejecutarse en hardware de consumo, con una licencia Llama 3 que permite uso comercial bajo condiciones.

La arquitectura subyacente es la de Llama 3.1 8B (transformer decoder-only), con una ventana de contexto de 128.000 tokens segun las especificaciones del modelo base. El repositorio ocupa 25,8 GB e incluye multiples niveles de cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.1 8B) |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 25,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (llama3) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de meta-llama/Meta-Llama-3.1-8B, un transformer decoder-only denso de 8.030.261.312 parametros. Hermes 3 se entrena con datos sinteticos y destilacion, segun las etiquetas de la model card, y utiliza Axolotl como framework de entrenamiento. La model card menciona mejoras respecto a Hermes 2 en capacidades agenticas, roleplaying, razonamiento, coherencia multi-turno y contexto largo.

La plantilla de prompt es ChatML, con tokens `<|im_start|>` y `<|im_end|>` y roles system, user y assistant. Esto habilita compatibilidad con endpoints estilo OpenAI y permite control del comportamiento mediante system prompt. Para function calling, el modelo fue entrenado con un formato especifico que incluye las firmas de funciones en JSON dentro de etiquetas `<tools></tools>` en el mensaje de sistema. No se dispone de datos sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y coherencia en contextos largos.
- Generacion de codigo (mejorada respecto a Hermes 2, segun la model card).
- Function calling con firmas JSON en etiquetas `<tools></tools>`.
- Modo JSON y salida estructurada.
- Capacidades agenticas y razonamiento multi-paso.
- Roleplaying y control de estilo mediante system prompt.
- Compatibilidad con endpoints estilo OpenAI gracias a ChatML.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con system prompt para definir tono y reglas, y su ventana de contexto de 128.000 tokens permite mantener historiales largos de cliente sin truncar.
- Generacion de codigo en produccion: soporta function calling y salida JSON, por lo que puede integrarse en pipelines que invocan herramientas (ejecucion de tests, consultas a APIs) y devolver resultados estructurados.
- Agentes autonomos con herramientas: el formato de function calling con `<tools></tools>` permite construir agentes que encadenan llamadas a funciones en varios pasos.
- Asistentes de roleplay y entretenimiento: el entrenamiento especifico en roleplaying y la steerability via system prompt lo hacen adecuado para personajes persistentes en aplicaciones de chat.
- Extraccion de datos estructurados: el modo JSON permite convertir texto libre en esquemas JSON para ingestas de datos o clasificacion.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp en equipos sin GPU dedicada o con GPU de consumo, util para prototipado y entornos con requisitos de privacidad.
- Automatizacion de tareas de desarrollo: como asistente de codigo en IDE o CLI, generando parches y explicaciones en ingles.

## Benchmarks y rendimiento

La model card incluye una comparativa grafica frente a Llama-3.1 Instruct, pero no presenta cifras numericas en texto. El model-index declara una entrada "Hermes-3-Llama-3.1-70B" con `results: []`, es decir, sin resultados. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8B, GGUF): aproximadamente 5-6 GB en cuantizacion Q4_K_M, 8-9 GB en Q8_0 y 16 GB en FP16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizaciones Q4/Q5; en Q4 puede ejecutarse parcialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, vLLM (requiere conversion o version safetensors), TGI (version safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B-GGUF (este) | 8,03B | 128.000 | Llama 3 | GGUF | Fine-tune con function calling y ChatML |
| NousResearch/Hermes-3-Llama-3.1-8B | 8,03B | 128.000 | Llama 3 | safetensors (BF16) | Version completa del mismo modelo |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 | Llama 3 | safetensors | Modelo base instruct oficial |
| Hermes-3-Llama-3.1-70B | 70B | 128.000 | Llama 3 | safetensors | Version mayor de la misma familia |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de modelos de 8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La licencia Llama 3 impone restricciones y obligaciones (politica de uso aceptable, atribucion); revisar antes de uso comercial.
- Es una cuantizacion GGUF: la precision reducida puede degradar ligeramente el rendimiento frente al modelo BF16 original.
- El function calling depende de un formato de system prompt especifico; desviarse de el reduce la fiabilidad de las llamadas.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad.
- El repositorio lo publica un tercero (Lowgiga), no Nous Research; conviene verificar la integridad de los pesos.
- La ventana de 128.000 tokens corresponde al modelo base; el comportamiento efectivo en contextos muy largos tras el fine-tune no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lowgiga/Hermes-3-Llama-3.1-8B-GGUF
- Modelo completo BF16: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B
- Informe tecnico (arXiv): https://arxiv.org/abs/2408.11857
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentacion de chat templates: https://huggingface.co/docs/transformers/main/chat_templating
