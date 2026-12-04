# mangaba-ai/Mangaba-Flash-Ferramentas-1B

## Resumen

Mangaba-Flash-Ferramentas-1B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base ibm-granite/granite-4.0-1b de IBM. Su proposito es especializar un modelo pequeno (1.000 millones de parametros) en la tarea de function calling o llamada de herramientas: seleccionar la herramienta correcta entre las disponibles, rellenar los argumentos con el formato adecuado y abstenerse de llamar a ninguna cuando ninguna resulta aplicable. Resuelve un problema concreto en pipelines de agentes: los modelos pequenos tienden a invocar herramientas de forma indiscriminada o a alucinar nombres y argumentos.

La relevancia de esta version radica en dos factores. Primero, sustituye a una version anterior (Mangaba-Flash-Ferramentas-1.2B, basada en LFM2.5) cuya licencia limitaba el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares. Esta version emplea una base Apache-2.0 sin esa restriccion. Segundo, segun los datos del autor, mejora los resultados de la version anterior y de la base sin ajustar en tareas de seleccion y formato de llamadas, alcanzando un 100% de abstención correcta en los casos de prueba donde no debe invocarse ninguna herramienta.

El modelo esta pensado para entornos con recursos limitados: al ser un adaptador LoRA sobre una base de 1B, el coste de almacenamiento e inferencia es bajo, y el adaptador en si ocupa aproximadamente 0,1 GB. Los idiomas declarados son ingles y portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Granite 4.0 1B) con adaptador LoRA |
| Parametros totales | 1B (modelo base) + adaptador LoRA (rank 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende de la base) |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere la base ibm-granite/granite-4.0-1b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre ibm-granite/granite-4.0-1b, un transformer decoder-only de IBM. El adaptador se entrena con rank 16, alpha 32, aplicado a las capas de atencion y MLP, durante 2 epocas con tasa de aprendizaje 2e-4 en precision fp32 sobre una unica GPU T4. El formato de salida objetivo es `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.

Los datos de entrenamiento consisten en 7.844 ejemplos construidos por Mangaba AI a partir de conjuntos abiertos de licencia permisiva: Hermes Function Calling (Apache-2.0) y ejemplos de irrelevancia de xLAM (CC BY 4.0). El dataset incluye tres tipos de casos: llamadas con herramienta adecuada, llamadas sin herramienta adecuada (abstencion) y casos de irrelevancia. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado mediante LoRA.

## Capacidades

- Function calling: selecciona la herramienta correcta entre un conjunto dado y rellena sus argumentos en formato JSON dentro de etiquetas tool_call.
- Abstención controlada: no invoca ninguna herramienta cuando ninguna resulta adecuada, comportamiento reforzado en el entrenamiento.
- Generacion de texto general: hereda las capacidades del modelo base Granite 4.0 1B.
- Soporte multilingue limitado a ingles y portugues segun la model card.
- Integracion con el ecosistema PEFT/Transformers: se carga como adaptador sobre la base mediante PeftModel.
- No se documentan capacidades de vision, audio, thinking mode ni razonamiento multi-paso explicito mas alla del propio function calling.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo decide que herramienta invocar en cada paso de un flujo (consultas a APIs, operaciones CRUD, busquedas) y rellena los argumentos, con la ventaja de abstenerse cuando la peticion del usuario no encaja con ninguna herramienta disponible.
- Enrutamiento de peticiones en backend: clasificar la intencion del usuario y despachar a la funcion o microservicio adecuado, usando el formato tool_call como contrato de salida parseable.
- Asistentes de atencion al cliente con herramientas: conectar el modelo a funciones de consulta de pedidos, estado de cuenta o tickets, de modo que responda con llamadas estructuradas en lugar de texto libre.
- Pipelines de CI/CD y automatizacion DevOps: interpretar instrucciones en lenguaje natural y traducirlas a invocaciones de herramientas (despliegues, consultas de estado, ejecucion de scripts) con argumentos validados.
- Prototipado rapido en hardware modesto: al ser un adaptador sobre una base de 1B, permite iterar en una unica GPU consumer o incluso en CPU con cuantizacion de la base, util para equipos con presupuesto limitado.
- Sistemas de agentes en portugues e ingles: atender mercados lusofonos con un modelo que declara soporte para pt y en, algo poco comun en adaptadores de function calling de este tamano.
- Evaluacion y benchmarking interno: servir como baseline ligero para comparar estrategias de function calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a 150 casos de prueba fuera del conjunto de entrenamiento (100 con llamada y 50 sin herramienta adecuada), generacion gulosa, comparando tres modelos:

| Modelo | Herramienta correcta | Llamada exacta | No llamo cuando no debia |
|---|---|---|---|
| Mangaba-Flash-Ferramentas-1.2B (LFM2.5) | 93% | 79% | 80% |
| Granite 4.0 1B sin ajuste | 96% | 87% | 86% |
| Mangaba-Flash-Ferramentas-1B (este) | 96% | 88% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo; la base de 1B en fp16 requiere aproximadamente 2 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una T4, que es suficiente tambien para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU con llama.cpp u Ollama si se convierte la base.
- Opciones de despliegue: Transformers + PEFT (via PeftModel), y la base puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador o cargarlo como LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Flash-Ferramentas-1B | 1B + LoRA | no disponible | Especializado, 96% herramienta correcta / 100% abstencion | Apache-2.0 | Hugging Face |
| Mangaba-Flash-Ferramentas-1.2B (anterior) | 1.2B | no disponible | 93% / 80% abstencion | LFM2.5 (limite comercial) | Hugging Face |
| Granite 4.0 1B (base sin ajuste) | 1B | no disponible | 96% / 86% abstencion | Apache-2.0 | Hugging Face (IBM) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros adaptadores de function calling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo declara soporte para ingles y portugues; el rendimiento en castellano no esta documentado.
- La evaluacion se basa en 150 casos construidos por el propio autor, con generacion gulosa; no hay validacion independiente ni benchmarks publicos estandar.
- Riesgo de alucinacion en nombres de herramientas o argumentos fuera del conjunto de entrenamiento, aunque el entrenamiento refuerza la abstencion.
- El modelo base es pequeno (1B), por lo que su capacidad de razonamiento general y de conversacion multi-turno compleja es limitada en comparacion con modelos mayores.
- La licencia Apache-2.0 del adaptador y de la base permite uso comercial, pero la model card indica que los pesos del ajuste son propiedad intelectual de Mangaba AI (con titularidad transitoria en nombre del fundador hasta la constitucion de la empresa); conviene revisar este punto antes de un uso comercial.
- Los datos de terceros usados en el entrenamiento (Hermes Function Calling, Apache-2.0; xLAM, CC BY 4.0) requieren atribucion segun sus licencias.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- El modelo se distribuye unicamente como adaptador LoRA; requiere descargar y cargar la base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Flash-Ferramentas-1B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Sitio de Mangaba AI: https://mangaba.ia.br
- Dataset Hermes Function Calling (Apache-2.0): no disponible en la informacion proporcionada
- Dataset xLAM (CC BY 4.0): no disponible en la informacion proporcionada
