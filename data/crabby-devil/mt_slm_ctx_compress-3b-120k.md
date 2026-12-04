# crabby-devil/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario crabby-devil a partir de ibm-granite/granite-4.0-h-micro. Su tarea concreta es la compresion de contexto: lee sesiones de agentes de programacion de hasta 120.000 tokens y produce un resumen estructurado en nueve secciones, copiando literalmente rutas de fichero, nombres de funciones y tipos de excepcion tal como aparecen en la sesion original. No es un modelo de proposito general, sino una pieza de infraestructura para pipelines de agentes que necesitan reducir el historial de interaccion sin perder referencias tecnicas exactas.

El modelo parte de la arquitectura GraniteMoHybrid de IBM, una variante hibrida de transformer con componentes de mezcla de expertos, y se ha ajustado mediante LoRA de rango 64 fusionado en los pesos base en bf16. El resultado es un checkpoint de 3.191.396.096 parametros (aproximadamente 3,2 mil millones) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que aborda un cuello de botella practico de los sistemas agenticos: la gestion de ventanas de contexto largas. En lugar de truncar el historial o recurrir a resumenes genericos que pierden precision, este modelo esta entrenado especificamente para preservar identificadores exactos, algo critico cuando el agente debe retomar una tarea de depuracion o refactorizacion. El checkpoint es muy reciente (creado el 1 de diciembre de 2026) y cuenta con un volumen de descargas muy bajo (5), por lo que debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoHybrid (hibrida, derivada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 (aproximadamente 3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (ventana de entrada declarada para la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo no lista variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoHybrid del checkpoint base ibm-granite/granite-4.0-h-micro (revision d5f01a3ea75f), una familia que combina capas de atencion con mecanismos de mezcla de expertos. El ajuste se realizo mediante LoRA de rango 64, posteriormente fusionado en los pesos base y guardado en bf16, segun el fichero training/recipe.json referenciado en la model card. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el objetivo de entrenamiento: el modelo se ha especializado en una tarea de compresion de contexto con formato fijo de nueve encabezados, evaluada en el arena "ctx_compress-3b-120k". El prompt utilizado es el slm_prompt propio del arena, con decodificacion greedy y parada en el token `<|end_of_text|>`. Esta configuracion determinista es coherente con una tarea de extraccion y resumen donde la reproducibilidad importa mas que la variedad creativa. La instruccion explicita de copiar rutas, nombres de funciones y tipos de excepcion sugiere que el dataset de ajuste contenia sesiones reales de agentes de codigo con anotaciones de referencia.

## Capacidades

- Compresion de contexto de sesiones de agentes de programacion de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Extraccion literal de identificadores tecnicos: rutas de fichero, nombres de funciones y tipos de excepcion, copiados tal como aparecen en la sesion.
- Generacion de resumenes deterministas mediante decodificacion greedy, adecuada para pipelines reproducibles.
- Procesamiento de entradas de contexto largo (hasta 120.000 tokens), heredado de la ventana del modelo base.
- Capacidades generales de generacion de texto y razonamiento heredadas de Granite 4.0 h-micro, aunque no estan documentadas ni garantizadas tras el ajuste especializado.
- Soporte de tool calling, function calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Compactacion de historial en agentes de codigo: cuando una sesion de depuracion supera los 120.000 tokens, el modelo genera un resumen de nueve secciones que el agente puede reinyectar como contexto reducido, preservando rutas y nombres de funciones para no romper referencias.
- Traspaso de sesiones entre turnos o entre modelos: el resumen estructurado sirve como estado intermedio que otro agente o un modelo mayor puede consumir sin arrastrar todo el historial original.
- Registro y auditoria de sesiones: el resumen con encabezados fijos facilita indexar y buscar en historiales de agentes por fichero afectado, funcion modificada o excepcion encontrada.
- Generacion de informes de incidentes: a partir de una sesion larga de debugging, el modelo produce un resumen que alimenta plantillas de post-mortem con las excepciones y ficheros implicados citados literalmente.
- Preprocesado para sistemas RAG sobre historiales de desarrollo: los resumenes compactos se pueden embeder y almacenar, reduciendo el coste de recuperacion frente a trocear la sesion completa.
- Control de costes en produccion: al sustituir historiales de 120.000 tokens por resumenes compactos antes de llamar a modelos mayores, se reduce el consumo de tokens de entrada en pipelines multi-agente.
- Integracion en CI/CD para agentes de revision de codigo: el modelo puede resumir la traza de un agente que analiza un pull request y adjuntar el resumen al informe de la build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas del arena ctx_compress-3b-120k ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 120.000 tokens la cache KV puede dominar el consumo y requerir tecnicas de atencion eficiente o cuantizacion de la cache.
- GPU recomendadas: A100 40/80 GB o H100 para contextos completos de 120.000 tokens sin compromisos; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: los pesos en bf16 caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB) para contextos moderados; para ventanas cercanas a 120.000 tokens sera necesario cuantizar pesos (por ejemplo, a 8 o 4 bits) y reducir la cache KV.
- Opciones de despliegue: vLLM o TGI para servir con atencion eficiente y contextos largos; llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas en el repo, habria que convertirlas).
- Latencia y throughput: no disponible. La decodificacion greedy con parada en `<|end_of_text|>` limita la longitud de salida al resumen, lo que mantiene el coste de generacion bajo frente al coste de prefill del contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,2 B | 120.000 tokens (entrada) | Compresion de contexto de agentes de codigo | Apache 2.0 | Hugging Face (crabby-devil) |
| ibm-granite/granite-4.0-h-micro | no disponible en la informacion | no disponible en la informacion | Proposito general | Apache 2.0 | Hugging Face (IBM) |
| Alternativas de resumen generico de misma talla | no disponible | no disponible | Resumen generalista | variable | no disponible |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compresion de contexto de agentes de codigo no esta documentado y probablemente sea inferior al del modelo base.
- El formato de salida esta fijado a nueve encabezados y al prompt slm_prompt del arena; desviarse de ese formato puede degradar la calidad del resumen.
- Riesgo de alucinacion en identificadores: aunque el entrenamiento prioriza copiar rutas, funciones y excepciones literalmente, no hay garantia formal de que no se introduzcan o alteren nombres en sesiones muy largas o ambiguas.
- Idiomas soportados no documentados; el ajuste parece orientado a sesiones de codigo, mayoritariamente en ingles tecnico.
- Volumen de uso muy bajo (5 descargas, 0 likes) y fecha de publicacion muy reciente: sin validacion independiente de la comunidad.
- No se publican cuantizaciones ni datos de evaluacion, lo que dificulta estimar el coste real de despliegue con contexto completo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crabby-devil/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Receta de entrenamiento referenciada en la model card: training/recipe.json dentro del repositorio del modelo (https://huggingface.co/crabby-devil/mt_slm_ctx_compress-3b-120k/tree/main/training)
- Paper, blog, repositorio o demo del arena ctx_compress-3b-120k: no disponible en la informacion proporcionada.
