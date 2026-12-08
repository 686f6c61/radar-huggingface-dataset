# Mercity/decision-model-minicpm5-2b-lora

## Resumen

Decision Model 2B es un adaptador LoRA sobre el modelo base openbmb/MiniCPM5-2B, desarrollado por Mercity, que convierte un modelo de lenguaje generativo en un clasificador calibrado de decision. Dado un conjunto de evidencia, un criterio y una lista de opciones, el adaptador devuelve una probabilidad calibrada para cada opcion en un unico forward pass, sin generar texto. Esta disenado para tareas de enrutamiento, clasificacion y decision binaria o multietiqueta en ingles.

El modelo resuelve un problema concreto: los LLM generativos son lentos y caros cuando se usan como clasificadores, y sus salidas no estan calibradas probabilisticamente. Este adaptador aborda ambas cuestiones leyendo directamente los logits del siguiente token correspondiente a las letras de las opciones (A, B, ...), aplicando una temperatura por tipo de pregunta y una softmax. El resultado es una distribucion de probabilidad sobre las opciones en aproximadamente 20 ms sobre una A100.

La propuesta clave es el uso del modelo en dos estados: con el adaptador activado para respuestas rapidas y con el adaptador desactivado para razonamiento paso a paso sobre el modelo base intacto. El fine-tuning dano el razonamiento del MiniCPM5-2B original, por lo que el autor conserva el modelo base sin tocar para el modo thinking y propone un sistema de enrutamiento basado en el margen entre las dos opciones mas probables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniCPM5-2B (arquitectura Llama) |
| Parametros totales | no disponible (adaptador LoRA de 201 MB sobre base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP del modelo base MiniCPM5-2B, que sigue una arquitectura transformer tipo Llama. El entrenamiento es de tipo readout-only: 42.000 preguntas de decision sin cadenas de razonamiento, lo que preserva la capacidad de lectura directa de logits pero degrada el razonamiento generativo del modelo base cuando el adaptador esta activo.

Los datos de entrenamiento provienen de tres fuentes: Mercity/decision-model-data, tasksource/procedural-typed-decisions y tasksource/tasksource-jev-typed-decisions. Se cubren tres tipos de pregunta: choice (elegir 1 entre 2 y 26 opciones), yes/no y score (un nivel en una escala ordenada). La innovacion tecnica principal es el calculo de probabilidades calibradas mediante la division de los logits de las letras de opcion por una temperatura especifica por tipo de pregunta (definida en calibration.json) y una softmax posterior, sin generacion autoregresiva. El sistema de enrutamiento usa el margen entre las dos opciones mas probables para decidir si una pregunta se responde en modo rapido o se deriva al modelo base en modo thinking.

## Capacidades

- Clasificacion de decision calibrada: devuelve una probabilidad por opcion en un unico forward pass.
- Tres formatos de pregunta: choice (1 entre 2-26 opciones), yes/no y score (escala ordenada).
- Modo rapido (adaptador activo): lectura directa de logits, sin generacion, aproximadamente 20 ms en A100.
- Modo thinking (adaptador desactivado): el modelo base genera una cadena de razonamiento con etiquetas think y responde con la letra de la opcion.
- Enrutamiento por margen: derivar a thinking las preguntas con margen pequeno entre las dos mejores opciones.
- Calibracion por tipo de pregunta mediante temperaturas ajustadas en calibration.json.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes multi-paso de forma nativa; el enrutamiento es el unico mecanismo de decision secuencial descrito.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Clasificacion de tickets de soporte: dado el texto de un ticket y un criterio, el modelo devuelve la probabilidad de cada categoria (refund, replace, escalate) en un solo forward pass, lo que permite umbrales de confianza y derivacion a humanos cuando el margen es bajo.
- Verificacion de presupuestos y reglas de negocio: con evidencia como el detalle de un pedido y un criterio como "¿cabe en un presupuesto de 250 $?", el modelo responde yes/no con probabilidad calibrada, adecuado para validaciones automatizadas en pipelines.
- Enrutamiento de consultas en produccion: el margen entre las dos opciones mas probables sirve como senal para decidir si la consulta se resuelve con el modo rapido o se deriva al modelo base en modo thinking, reduciendo coste y latencia en la mayoria de casos.
- Evaluacion de riesgo en acciones: con el tipo de pregunta score, el modelo asigna un nivel en una escala ordenada (benign, low, moderate, high) a una accion descrita, util para sistemas de permisos y politicas de agentes.
- Moderacion y triaje de contenido: clasificacion binaria o multietiqueta de textos con probabilidades calibradas, integrable en colas de revision con umbrales configurables.
- Benchmarking y evaluacion de modelos: el adaptador permite medir la capacidad de decision de modelos de ~2B sobre suites como S1MB o Jevals, con lectura rapida y comparable.
- Sistemas de recomendacion con criterios explicitos: dado un conjunto de opciones y un criterio, obtener una distribucion sobre las opciones para ranking o seleccion con incertidumbre cuantificada.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-2B sin entrenar | Adaptador (rapido) + base (thinking) |
|---|---|---|
| Precision readout rapido | 50,2 % | 66,0 % |
| Precision modo thinking (adaptador off) | 79,4 % | 79,4 % |
| Enrutado: 30 % a thinking | no disponible | 75,6 % con 253 tokens de thinking por pregunta |
| Enrutado: 50 % a thinking | no disponible | 78,0 % con 411 tokens de thinking por pregunta |
| S1MB Task Avg, readout rapido (137 tareas) | 18,1 | 37,3 |

Datos adicionales de la model card: con el adaptador activo durante el thinking, la precision cae al 70,8 %; entrenar sobre las cadenas de razonamiento del modelo de 4B la reduce al 71,7 %. En Jevals (suite 0.1.0, Decision Score), el readout rapido obtiene 44,6 en PubMedQA, 53,9 en Banking77 y -0,4 en HelpSteer2. Entre los modelos publicados de ~2B en S1MB, solo KnowLine-2B-Gen1 (44,8) y unee-2b (44,4) superan su Task Avg.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 201 MB y el modelo base es de 2B parametros, por lo que en bfloat16 el conjunto requiere aproximadamente 4-5 GB de VRAM, aunque esta cifra no la proporciona el autor.
- GPU recomendadas: A100 para la latencia indicada (aproximadamente 20 ms por forward pass); cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutar el modelo base en bfloat16.
- Cabe en GPU de consumo: probablemente si en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, aunque el autor no publica mediciones concretas.
- Opciones de despliegue: transformers + peft + accelerate segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: aproximadamente 20 ms por forward pass en A100 para el modo readout rapido; el modo thinking consume 253-411 tokens por pregunta segun la configuracion de enrutamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | S1MB Task Avg (readout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Model 2B (este) | 2B + LoRA | no disponible | 37,3 | Apache 2.0 | Hugging Face |
| KnowLine-2B-Gen1 | ~2B | no disponible | 44,8 | no disponible | Hugging Face |
| unee-2b | ~2B | no disponible | 44,4 | no disponible | Hugging Face |
| Mercity/decision-model-qwen3.5-4b | ~4B | no disponible | no disponible | no disponible | Hugging Face |

El autor indica que su hermano mayor, decision-model-qwen3.5-4b, es mas preciso, aunque no se publican cifras comparativas en la informacion disponible. KnowLine-2B-Gen1 y unee-2b superan a este adaptador en S1MB Task Avg en modo readout rapido, pero la comparativa no cubre latencia, calibracion ni el modo thinking.

## Limitaciones y advertencias

- El fine-tuning degrada el razonamiento del modelo base: con el adaptador activo durante el thinking, la precision cae del 79,4 % al 70,8 %; es imprescindible desactivarlo para el modo thinking.
- El formato de prompt es fijo y critico: el modelo fue entrenado con un unico formato y debe construirse con decision.py del repositorio.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La calibracion depende de calibration.json y de temperaturas por tipo de pregunta; usar el modelo sin esas temperaturas invalida las probabilidades.
- Rendimiento bajo en HelpSteer2 (Decision Score de -0,4), lo que sugiere limitaciones en ciertos dominios de preferencia o evaluacion humana.
- Riesgo de alucinacion en el modo thinking del modelo base, no corregido por el adaptador.
- No soporta tool calling, function calling ni agentes multi-paso de forma nativa.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-2B debe verificarse por separado.
- El repositorio tiene solo 40 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mercity/decision-model-minicpm5-2b-lora
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Blog de Mercity: https://www.mercity.ai/blog-post/how-to-train-your-own-decision-model/
- Dataset de entrenamiento: https://huggingface.co/datasets/Mercity/decision-model-data
- Dataset tasksource/procedural-typed-decisions: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
- Dataset tasksource/tasksource-jev-typed-decisions: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Hermano mayor (Qwen3.5-4B): https://huggingface.co/Mercity/decision-model-qwen3.5-4b
- Bucket con codigo, logs y checkpoints: https://huggingface.co/buckets/Mercity/Desicion-Model-Custom
- Dataset S1MB: https://huggingface.co/datasets/hotchpotch/S1MB-english-v1
- Jevals: https://jevals.com
