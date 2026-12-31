# ggufvault/Qwen3.5-0.8B-Base-GGUF

## Resumen

Qwen3.5-0.8B-Base-GGUF es un repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario ggufvault. El modelo subyacente pertenece a la familia Qwen3.5 de Alibaba y, segun los metadatos del repositorio, se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration y 772.845.888 parametros en pesos completos (el autor indica 873M en la model card). El paquete incluye ficheros en Q8_0, Q6_K, Q5_K_M y Q4_K_M, listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de menos de mil millones de parametros en hardware de consumo, con cuantizaciones de 4 a 8 bits y soporte de proyeccion visual (mmproj). Es una opcion interesante para prototipado local de tareas de vision-lenguaje y para pipelines donde el coste de inferencia y la huella de memoria son criticos.

El repositorio fue creado el 15 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con 1.889 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 772.845.888 segun metadatos del Hub; 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). El repositorio incluye etiquetas y plantilla de chat compatibles con vision, con tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y con soporte de video mediante `<|video_pad|>`. La plantilla Jinja2 embebida en el GGUF gestiona contenido multimodal en mensajes de usuario y bloquea imagenes o videos en mensajes de sistema.

Las cuantizaciones se generaron con llama.cpp mediante K-Quants estaticos. El corpus de calibracion declarado es bartowski_v6, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO. La model card indica que la plantilla de chat es ChatML con soporte de modo thinking, pero no se detallan los detalles del procedimiento de entrenamiento.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Procesamiento de imagenes y texto (image-text-to-text) mediante proyeccion visual mmproj.
- Soporte de video segun la plantilla Jinja2 embebida (tokens `<|video_pad|>`).
- Tool calling y function calling con formato `<tool_call>` y `<function=...>` documentado en la plantilla.
- Modo thinking (la plantilla se describe como "Thinking-Ready").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no documentado explicitamente, aunque la plantilla y el corpus de calibracion incluyen chain-of-thought y tool calling.

## Casos de uso

- Prototipado local de vision-lenguaje: el modelo puede describir imagenes, responder preguntas sobre capturas o diagramas y generar texto a partir de ellas en un portatil con GPU de consumo, gracias a las cuantizaciones Q4_K_M y Q5_K_M y al proyector mmproj incluido.
- Asistentes conversacionales en local: con plantilla ChatML y ventana de contexto no especificada, es adecuado para chatbots de un solo turno o conversaciones cortas en entornos sin conexion mediante Ollama o LM Studio.
- Clasificacion y extraccion de informacion de imagenes: en pipelines de procesamiento documental donde se necesita extraer texto o campos de capturas y formularios, el modelo puede ejecutarse en CPU o GPU modesta con Q4_K_M.
- Automatizacion con tool calling: la plantilla soporta el formato `<tool_call>` con funciones y parametros, lo que permite integrarlo en agentes ligeros que invocan APIs o scripts locales.
- Educacion y demos interactivas: su tamano reducido (menos de 1.000 millones de parametros) permite desplegarlo en aulas, talleres o entornos de formacion con recursos limitados usando llama.cpp o Jan.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, lo que facilita medir el impacto de la cuantizacion en calidad y latencia sobre una carga multimodal concreta.
- Preprocesado de video en local: la plantilla admite tokens de video, por lo que puede emplearse en tareas exploratorias de resumen o etiquetado de clips cortos en entornos de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de menos de 1.000 millones de parametros, las cuantizaciones Q4_K_M y Q5_K_M ocupan del orden de 0,5 a 0,7 GB de pesos, mas el proyector visual mmproj y la cache KV; el repositorio completo ocupa 3,0 GB. Las cifras exactas de VRAM no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPU de consumo, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: si, por el tamano de pesos (menos de 1.000 millones de parametros en cuantizaciones de 4 a 8 bits); no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El repositorio tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base (GGUF, este repo) | 772.845.888 (873M segun model card) | no disponible | Si (image-text-to-text, video en plantilla) | Apache 2.0 | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.5-0.8B-Base | mismo modelo base | no disponible | Si | Apache 2.0 | Hugging Face (safetensors) |
| ggufvault/Qwen3.5-0.8B-Base-i1-GGUF | mismo modelo base | no disponible | Si | Apache 2.0 | Hugging Face (iMatrix IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos de menos de 1.000 millones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo base cuantizado, hereda los sesgos del modelo Qwen/Qwen3.5-0.8B-Base.
- Riesgo de alucinacion: no se cuantifica; en modelos de menos de 1.000 millones de parametros el riesgo de alucinacion en tareas factuales y de vision compleja es habitualmente elevado, aunque no hay datos publicados en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el repositorio no anade restricciones adicionales segun la model card.
- Caveats para produccion: el modelo es un modelo base (no instruct), por lo que puede requerir ajuste o instrucciones cuidadosas para tareas de chat; la cuantizacion K-Quant introduce perdida de precision frente a safetensors; el soporte multimodal depende de que el runtime cargue correctamente el mmproj; la plantilla de chat y el formato de tool calling deben respetarse estrictamente para evitar salidas malformadas.
- El repositorio tiene 0 likes y 1.889 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
