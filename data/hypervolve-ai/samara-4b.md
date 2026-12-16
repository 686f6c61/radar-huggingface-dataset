# hypervolve-ai/Samara-4B

## Resumen

Samara-4B es un modelo multimodal de 4.547 millones de parámetros desarrollado por Hypervolve AI, diseñado específicamente para responder preguntas tipadas sobre un estado compartido de texto o imagen. A diferencia de un modelo generativo convencional, produce en un único forward pass decisiones estructuradas (opciones, valoraciones y bounding boxes) para todas las preguntas incluidas en una petición, lo que lo orienta a tareas de decisión y extracción más que a generación de lenguaje libre.

El modelo se distribuye en formato safetensors bajo la librería transformers, con código personalizado (`samara_engine:Samara64K`) para su ejecución. El perfil evaluado utiliza 65.536 tokens compilados de contexto y hasta 1.638.400 píxeles por imagen, mientras que la configuración empaquetada por defecto limita el contexto a 16.384 tokens. La model card reporta un Decision Index Public v0.3 de 70,04 en texto y 78,22 en visión, con 140.178 y 12.210 peticiones exitosas respectivamente.

Su relevancia actual radica en una aproximación poco común: en lugar de generar texto autoregresivamente, el modelo emite probabilidades de decisión nativas a temperatura 1.0 sobre preguntas estructuradas, lo que reduce la ambigüedad de salida en pipelines de agentes y automatización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con código personalizado, `samara_4b`) |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el perfil evaluado; 16.384 por defecto en la config empaquetada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en metadatos del Hub; la model card indica Apache 2.0 para componentes upstream de texto, pero el snapshot de pesos SingVL no declara licencia |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Pipeline | feature-extraction |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atención o fusión multimodal). Los metadatos indican que se trata de un modelo multimodal con código personalizado y un motor de inferencia propio denominado `samara_engine:Samara64K`, que acepta un directorio de modelo, imágenes ordenadas y el conjunto completo de preguntas para un estado compartido. El modelo está adaptado a partir de componentes upstream: la configuración e interfaz se modificaron para Samara-4B y se incorpora un snapshot de pesos de SingVL (inclusionAI/SingVL_S1_4B).

En cuanto al entrenamiento, la model card indica que la etapa final de entrenamiento del checkpoint utilizó 512 actualizaciones de optimizador y 2.048 presentaciones de ejemplos. Una auditoría a nivel de entrada del recetario de entrenamiento encontró coincidencias exactas con 424 peticiones Text y 453 peticiones Vision del conjunto Public, sin contar checkpoints ancestros, coincidencias parciales ni casi duplicados. El proceso de investigación de Hypervolve exploró 26 líneas de experimentos y produjo 96 checkpoints congelados a lo largo de 1.427,87 GPU-horas acumuladas. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado compartido de texto o imagen en un único forward pass.
- Salidas estructuradas de decisión: selección de opciones, valoraciones (ratings) y bounding boxes.
- Procesamiento multimodal con soporte de imágenes de hasta 1.638.400 píxeles por imagen en el perfil evaluado.
- Decisiones con probabilidades nativas a temperatura 1.0, orientadas a pipelines deterministas.
- Capacidades de toma de decisiones (decision-making) y extracción de información en documentos y vídeo.
- Soporte de múltiples preguntas por petición sobre el mismo estado, evitando reprocesar la entrada.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Edición automática de vídeo (Video Cut): dado un brief como seguir a Artemis I desde el despegue hasta la órbita, el modelo selecciona planos, decide puntos de corte y los coloca en una línea de tiempo editable. Es adecuado porque emite decisiones discretas (selección y trim) sobre un estado visual compartido.
- Agente de oficina (Office Agent): rellenar una hoja de cálculo en blanco a partir de un registro de recepción, localizar cifras en un estado financiero usando los encabezados existentes y sumar gastos de tres recibos. El modelo responde preguntas tipadas sobre el documento sin necesidad de generar texto libre.
- Control de calidad documental (Filing Check): verificar que un expediente cumple campos obligatorios mediante preguntas de opción y bounding boxes que localizan cada dato en la página.
- Preguntas y respuestas sobre vídeo (Video QA): responder cuestiones sobre clips subidos usando el estado visual compartido y el contexto de 65.536 tokens del perfil evaluado.
- Detección y localización de elementos en imágenes: las salidas de bounding box permiten tareas de grounding y verificación visual en flujos de inspección.
- Evaluación comparativa en entornos tipo arena (Beacon Arena): el modelo puede actuar como juez emitiendo ratings sobre pares de respuestas o estados.
- Automatización de mesa de decisión en tiempo real (Live Decision Desk): puntuación y clasificación de solicitudes entrantes con probabilidades nativas, útil cuando se requiere trazabilidad de la decisión.

## Benchmarks y rendimiento

| Benchmark | Texto | Vision |
|---|---:|---:|
| Decision Index Public v0.3 | 70,04 | 78,22 |
| Peticiones exitosas | 140.178 / 140.178 | 12.210 / 12.210 |

La model card señala que el leaderboard v0.4 utiliza el conjunto Public v0.3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las curvas Broad y Broadv2 corresponden a evaluaciones internas y no se ofrecen valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.547 millones de parámetros en safetensors (repositorio de 9,1 GB), la inferencia en precisión completa requiere del orden de 9-10 GB solo para pesos, más el estado de atención para 65.536 tokens, que puede ser sustancial.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en precisión reducida, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: el autor indica usar el motor `samara_engine:Samara64K` suministrado con los resultados de evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Samara-4B | 4.547 M | 65.536 (evaluado) | Multimodal de decisión, salidas tipadas | No disponible (Apache 2.0 parcial en componentes) | Hugging Face, código personalizado |
| inclusionAI/SingVL_S1_4B | no disponible | no disponible | Multimodal (snapshot upstream de pesos) | No declara licencia de pesos | Hugging Face |
| Modelos generativos multimodales de ~4B | no disponible | no disponible | Generación de texto y visión | Variable | Amplia |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; la categoría de modelos de decisión multimodal con salidas tipadas es poco común y no se han identificado comparables directos en la información proporcionada.

## Limitaciones y advertencias

- Licencia ambigua: los metadatos del Hub no declaran licencia y el snapshot de pesos SingVL upstream no declara licencia de pesos, lo que supone un riesgo legal para uso comercial.
- La auditoría de entrenamiento detectó coincidencias exactas con 424 peticiones Text y 453 Vision del conjunto Public, lo que puede inflar las métricas reportadas; la elegibilidad y las puntuaciones privadas las determinan los mantenedores.
- El modelo está orientado a decisión sobre preguntas tipadas, no a generación de texto libre; no debe esperarse comportamiento de chatbot.
- El contexto por defecto de la configuración empaquetada es de 16.384 tokens, inferior a los 65.536 del perfil evaluado; es necesario usar el motor suministrado para alcanzar el límite evaluado.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera de dominio.
- El código personalizado (`custom_code`) implica dependencia de implementaciones no estándar y posibles problemas de reproducibilidad o mantenimiento.
- No hay información sobre cuantización, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypervolve-ai/Samara-4B
- Playground interactivo: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Resultados y runner de reproducción: https://huggingface.co/datasets/OrilinZ/Samara-4B-Decision-Index-results
- Snapshot de pesos upstream (SingVL): https://huggingface.co/inclusionAI/SingVL_S1_4B/tree/c0846efa6a53bd21537f0f78e262dadcdabf39f7
- Linaje de candidatos (investigación): https://hypervolve.ai/research/system-architecture-for-autonomous-research-and-harness-evolution/?lang=en#track-decision
- Texto de licencia Apache 2.0: licenses/Samara-Apache-2.0.txt (dentro del repositorio del modelo)
- Demo Video Cut: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/demos/cut/index.html?lang=en
- Demo Office Agent: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/workspace/index.html?office=receiving&lang=en
