# kroonen-ai/kai-decider-30b-glimmer

## Resumen

kai-decider-30b-glimmer es un modelo de decisión especializado desarrollado por kroonen-ai, obtenido mediante ajuste fino con LoRA (r=64, alpha=128) sobre el modelo base meta-models/Muse-Glimmer-30B (revisión `1297fd7`) y fusionado posteriormente. No es un modelo generativo al uso: lee un estado (texto o JSON) y una o más preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción, una probabilidad extraída directamente de la distribución del siguiente token sobre las etiquetas de las opciones, sin escribir texto libre. Está pensado para el concurso White Circle Halo y se distribuye bajo la licencia muse-spark-open.

El modelo se entrenó con 117.870 filas de datos en seis familias de tareas (decisiones tipadas, veredictos de política, gating de llamadas a herramientas, enrutamiento, decisiones tipadas sintéticas y severidad ordinal), con etiquetas procedentes de anotaciones gold o por construcción, nunca de juicios de modelos. Su relevancia actual radica en que ofrece probabilidades calibradas por tipo de pregunta (temperaturas `choice` 1.01, `noul` 0.856, `score` 1.16) para aplicaciones de decisión estructurada, en lugar de generación de texto abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de meta-models/Muse-Glimmer-30B; detalles internos no disponibles) |
| Parametros totales | 30B nominales por el nombre del modelo; recuento exacto no verificado (el campo de parametros de HF esta sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (nativo); GGUF (via rob-x-ai/kai-decider-30b-glimmer-GGUF); MLX 4-bit y 8-bit (via rob-x-ai/kai-decider-30b-glimmer-MLX-4bit y -MLX-8bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors (repo principal); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-30B en la revision `1297fd7` y se ajusta con LoRA (r 64, alpha 128) sobre las proyecciones de atencion y MLP, durante 1 epoca con tasa de aprendizaje 0.0001, con la perdida aplicada unicamente sobre el turno de respuesta. Tras el ajuste, los pesos LoRA se fusionan en el modelo base. El modelo no genera texto: la salida se obtiene leyendo la distribucion del siguiente token sobre las etiquetas de opcion (A-Z, AA-ZZ, hasta 255 opciones por pregunta), lo que permite obtener probabilidades para preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).

El entrenamiento usa 117.870 filas en seis familias: `typed_public` (30.000 filas, decisiones tipadas recastadas de 420 datasets publicos), `policy_verdict` (23.999, veredictos de politica con pares policy-swap), `tool_gating` (23.998, gating de llamadas a herramientas con errores de argumento, llamadas fuera de tarea e instrucciones inyectadas en resultados de herramientas), `routing` (20.000, enrutamiento de mensajes con ~10% de intenciones no vistas en entrenamiento), `typed` (13.879, decisiones tipadas sinteticas) y `policy_severity` (5.994, severidad ordinal de niveles 2 a 10). Las etiquetas provienen de anotaciones gold o de construccion; el profesor (Muse Spark Open en Baseten) redacta el texto de escenarios sinteticos a partir de una especificacion, y una segunda llamada descarta escenarios cuyo texto no coincide con la especificacion. Se reservan 6.726 filas de test y 1.886 de calibracion, divididas por grupo, con tipos de escenario e intenciones no vistos en entrenamiento.

## Capacidades

- Decisiones tipadas `choice`: probabilidad para cada criterio de una pregunta de opcion multiple.
- Decisiones `noul`: probabilidad de verdadero/falso para preguntas booleanas.
- Decisiones `score`: probabilidad por nivel en escalas ordinales y valor esperado.
- Soporte de hasta 255 opciones por pregunta (etiquetas A-Z, AA-ZZ).
- Procesamiento de estados en texto plano o JSON.
- Probabilidades calibradas por tipo de pregunta mediante temperaturas ajustadas en un split de calibracion reservado.
- Veredictos de politica: deteccion de contenido que infringe una politica escrita en el estado, con robustez a cambios de politica (pares policy-swap).
- Gating de llamadas a herramientas: decision de ejecutar, corregir o bloquear una llamada propuesta, incluyendo deteccion de instrucciones inyectadas en resultados de herramientas.
- Enrutamiento de mensajes a equipos o escalado, con tabla de enrutamiento en el estado.
- Clasificacion de severidad en escalas ordinales.
- No genera texto libre ni razonamiento en cadena; su salida es exclusivamente distribucional sobre etiquetas.

## Casos de uso

- Clasificacion de facturas y estados financieros: el modelo recibe un JSON con datos de factura (proveedor, importe, estado de pago, vencimiento) y devuelve probabilidades de estado (`paid`, `overdue`, `draft`) junto con una decision booleana de alerta y un nivel de urgencia; es adecuado porque las probabilidades calibradas permiten fijar umbrales de negocio directamente.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, se pasa la llamada junto con el estado y las reglas del operador para obtener la probabilidad de que sea correcta, requiera correccion o deba bloquearse; util para evitar ejecuciones erroneas o inyecciones via resultados de herramientas.
- Moderacion de contenido con politicas variables: el modelo evalua un texto bajo una politica escrita en el estado y devuelve la probabilidad de infraccion, permitiendo cambiar la politica sin reentrenar (pares policy-swap) y asignar severidad en una escala ordinal.
- Enrutamiento de tickets y mensajes de soporte: con la tabla de enrutamiento incluida en el estado, el modelo devuelve la probabilidad de cada equipo destino o de escalado, incluyendo intenciones no vistas en entrenamiento (~10% en el dataset de routing).
- Triage de incidencias con nivel de urgencia: para un estado de incidencia, el modelo produce un `score` ordinal (por ejemplo, "puede esperar" hasta "ahora") y su valor esperado, util para priorizar colas.
- Evaluacion de riesgo en pipelines de revision: combinando preguntas `choice` y `noul` sobre un mismo estado JSON, se obtienen probabilidades por criterio y una probabilidad de alerta que puede integrarse en un flujo de aprobacion automatica con umbrales.
- Clasificacion de severidad en contenido de usuario: usando la cabeza `score` sobre escalas de 2 a 10 niveles, el modelo asigna probabilidad a cada nivel de severidad para priorizar revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en OpenDecisions, JevBench y Typed Decisions para verificar el comportamiento de vLLM y SGLang, pero no reporta cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 30B parametros en bfloat16 se requiere aproximadamente 60 GB de VRAM (el repo ocupa 59,6 GB), y con cuantizacion GGUF o MLX 4-bit/8-bit el requisito se reduce proporcionalmente, aunque no se publican cifras exactas.
- GPU recomendadas: no se especifican; por tamano, encajan A100 80GB, H100 80GB o configuraciones multi-GPU para bfloat16.
- Cabe en GPU de consumo: no hay datos confirmados; las variantes GGUF y MLX 4-bit/8-bit estan pensadas para CPU, Apple silicon y GPU NVIDIA, lo que sugiere que las cuantizaciones reducidas podrian caber en GPUs de consumo de gama alta, pero no se confirma.
- Opciones de despliegue: transformers 5.26 o superior (pipeline `decision`, `transformers serve` en `POST /v1/systemone`), Ollama (`ollama pull kroonen-ai/kai-decider-30b-glimmer`), llama.cpp (GGUF), MLX en Apple silicon, y vLLM/SGLang con caveats (vLLM 0.35.0 no soporta aun esta arquitectura en su endpoint de decision; SGLang 1.0.0 carga el modelo pero sus respuestas de decision son incorrectas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables publicados en la informacion proporcionada. Como referencia estructural, el modelo base es meta-models/Muse-Glimmer-30B (30B, licencia muse-spark-open, solo ingles), pero no se ofrecen cifras comparativas de rendimiento. Otras alternativas de la misma categoria (modelos de decision/clasificacion calibrada) no estan identificadas en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No es un modelo generativo: no produce texto libre ni razonamiento explicito, solo probabilidades sobre etiquetas de opcion.
- Riesgo de alucinacion no aplica en el sentido clasico, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento; la calibracion se ajusto en un split reservado y podria no generalizar a dominios nuevos.
- El modelo se entreno con etiquetas de anotacion gold o por construccion, pero los escenarios sinteticos fueron redactados por un profesor (Muse Spark Open); posibles sesgos heredados de los datasets fuente (tasksource-jev-typed-decisions, DynaBench, measuring-hate-speech, civil_comments, Aegis-AI-Content-Safety-Dataset-2.0, xlam-function-calling-60k, clinc_oos, banking77).
- La licencia muse-spark-open es "other": es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md para conocer las restricciones de uso comercial antes de desplegar en produccion.
- El recuento de parametros de Hugging Face esta sin verificar; el tamano de 30B proviene del nombre del modelo y no de una medicion confirmada.
- vLLM 0.35.0 no soporta esta arquitectura en su endpoint de decision y SGLang 1.0.0 produce respuestas incorrectas; en GPU NVIDIA se recomienda Ollama o llama.cpp.
- El modelo depende de transformers 5.26 o superior para leer `decision.json` y `decision_template.jinja`; versiones anteriores no funcionaran correctamente.
- No se publican datos de longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Writeup: https://huggingface.co/spaces/kroonen-ai/kai-decider-writeup-glimmer
- Codigo (rama `work`, carpeta `kai-decider/`): https://github.com/rob-x-ai/halo/tree/work/kai-decider
- Repositorio Halo: https://github.com/whitecircle/halo
- Variantes GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Variante MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Ollama: https://ollama.com/kroonen-ai/kai-decider-30b-glimmer
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer/blob/main/LICENSE-MUSE-SPARK-OPEN.md
