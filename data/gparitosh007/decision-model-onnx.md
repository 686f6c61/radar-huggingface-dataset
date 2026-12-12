# gparitosh007/decision-model-onnx

## Resumen

Open Decision Model 150M (ONNX fp16) es la exportación a formato ONNX en precisión fp16 del modelo gparitosh007/Open-Decision-Model-150M, un clasificador de decisiones de tamano reducido (150M de parametros) construido sobre una arquitectura tipo ModernBERT. No es un modelo generativo: recibe un estado (una descripcion textual de la situacion) y una lista de opciones o criterios, y devuelve una probabilidad calibrada para cada opcion. Esto lo convierte en una pieza especializada para enrutamiento de LLMs, evaluacion de riesgo de herramientas y comprobaciones de si/no dentro de pipelines de agentes.

La relevancia de esta version ONNX radica en que elimina la dependencia de PyTorch. Con un peso de 299 MB en fp16 y ejecucion sobre ONNX Runtime, el modelo cabe en funciones serverless (el autor cita Vercel como destino) y en entornos de CPU sin GPU. El autor reporta una diferencia maxima de probabilidad de 0,000277 frente al modelo original en PyTorch sobre 50 registros, lo que indica una fidelidad numerica alta en la cuantizacion a fp16.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y se acompana de un endpoint MCP publico y sin estado para probarlo sin descarga ni clave de API. Su proposito no es competir con LLMs generales, sino actuar como capa de decision barata y determinista que reduce coste y latencia en sistemas multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT con cabeza de span (clasificacion de opciones) |
| Parametros totales | 150M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (ONNX); el modelo base admite otras segun el repositorio PyTorch |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`, 299 MB) + `tokenizer.json` + `decision_config.json` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 150M de parametros con una cabeza de prediccion de span que puntua cada opcion o criterio proporcionado en la entrada. La salida es una distribucion de probabilidad sobre las opciones, calibrada mediante una temperatura de calibracion almacenada en `decision_config.json`. La exportacion ONNX conserva el encoder y la cabeza de span en fp16, y el autor verifica la equivalencia numerica con el modelo PyTorch original (diferencia maxima de 0,000277 en 50 registros).

La model card de esta version remite explicitamente al repositorio del modelo base para los detalles de entrenamiento, composicion del dataset y evaluacion, por lo que en la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del corpus ni si hubo tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta ficha concreta es la exportacion sin PyTorch y el diseno de una API MCP con herramientas especializadas (`choice`, `score`, `noul`, `decide`, `build_preferences`, `feedback`) que estructuran el uso del modelo en flujos de agentes.

## Capacidades

- Clasificacion multiple-choice: dado un estado y una lista de opciones con descripciones, devuelve una probabilidad por opcion y una medida de confianza.
- Puntuacion en escala ordinal: la herramienta `score` evalua un estado en niveles ordenados (por ejemplo, de trivial a muy dificil) y devuelve la probabilidad por nivel y el nivel esperado.
- Respuestas si/no calibradas: la herramienta `noul` devuelve `p_yes` para preguntas binarias.
- Multiples preguntas sobre un mismo estado: la herramienta `decide` procesa varias preguntas (choice, score, noul) en una sola llamada con el formato Jev/Laya.
- Enrutamiento de LLMs: seleccion entre modelos de distinta capacidad (por ejemplo, haiku, sonnet, opus) segun la dificultad de la tarea.
- Evaluacion de riesgo de herramientas: comprobaciones de guardarrail antes de ejecutar una accion o tool.
- Entrevista de preferencias: `build_preferences` genera un fichero de preferencias por dominio para personalizar decisiones.
- Registro de resultados: `feedback` anota si una decision fue aceptada o rechazada, para trazabilidad.
- Integracion MCP: servidor MCP remoto por HTTP y endpoint HTTP directo (`/v1/decide`).
- No genera texto: es exclusivamente un clasificador de decision.

## Casos de uso

- Enrutamiento de peticiones entre LLMs: el modelo recibe la descripcion de la tarea y las opciones de modelo disponibles, y devuelve la probabilidad de que cada uno sea adecuado. Permite reducir coste enviando tareas simples a modelos pequenos sin invocar un LLM enrutador.
- Guardarrail de riesgo de herramientas en agentes: antes de ejecutar una tool (borrado de ficheros, envio de correo, despliegue), el agente consulta `noul` o `score` para obtener una probabilidad calibrada de riesgo y decidir si requiere confirmacion humana.
- Triaje de tickets de soporte: con `score` se clasifica la dificultad o urgencia de un ticket en una escala ordinal, y con `choice` se asigna a la cola o al equipo correspondiente.
- Clasificacion de intencion en asistentes: dado el mensaje del usuario y un conjunto de intenciones descritas, `choice` devuelve la intencion mas probable con una confianza explicita, util para derivar a flujos deterministas.
- Despliegue serverless de bajo coste: al ejecutarse en ONNX Runtime en CPU y pesar 299 MB, encaja en funciones serverless (Vercel u otras) donde PyTorch no es viable, con latencia inferior a 1 s tras el arranque en frio.
- Filtro previo en pipelines RAG: decidir si una consulta requiere recuperacion documental o puede responderse directamente, evitando llamadas innecesarias al modelo generativo.
- Entrevista de preferencias para personalizacion: `build_preferences` recoge preferencias por dominio y las aplica en llamadas posteriores a `choice` o `score` para alinear decisiones con el criterio del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la fidelidad de la exportacion: diferencia maxima de probabilidad de 0,000277 frente al modelo PyTorch sobre 50 registros. El autor indica que la primera llamada tras un periodo de inactividad tarda unos 50 s por la descarga del modelo en la instancia publica, y las posteriores menos de 1 s.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para CPU y no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU con soporte ONNX Runtime podria ejecutarlo, pero no es necesario.
- Cabe en GPU de consumo: si, aunque su destino es CPU; el peso fp16 de 299 MB es trivial para cualquier GPU consumer.
- Opciones de despliegue: ONNX Runtime (principal), funciones serverless (Vercel), servidor MCP propio, endpoint HTTP directo. No se menciona soporte de vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput: menos de 1 s por llamada tras el arranque en caliente en la instancia publica; el arranque en frio con descarga del modelo ronda los 50 s.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de enrutamiento o decision calibrada (por ejemplo, clasificadores de enrutamiento de otros autores). La comparativa con alternativas queda como no disponible. Como referencia interna, el propio modelo base gparitosh007/Open-Decision-Model-150M en PyTorch es la alternativa directa cuando se necesita fine-tuning, mientras que esta version ONNX es preferible para inferencia en CPU y serverless.

## Limitaciones y advertencias

- Solo ingles: el tag de idioma es `en`; el rendimiento en castellano u otros idiomas no esta documentado.
- No genera texto: no puede usarse como LLM; su funcion es exclusivamente puntuar opciones.
- Riesgo de calibracion fuera de distribucion: las probabilidades calibradas pueden degradarse si el estado o las opciones se alejan de los datos de entrenamiento del modelo base.
- Dependencia de la calidad de las descripciones: la precision depende de que las opciones o criterios esten bien descritos; descripciones ambiguas producen distribuciones poco informativas.
- Instancia publica sin estado: el endpoint MCP publico no guarda ficheros ni registra cuerpos de peticion, por lo que las preferencias deben enviarse en linea y el feedback no persiste; para conservarlos hay que desplegar un servidor propio.
- Arranque en frio: en serverless, la primera llamada puede tardar decenas de segundos por la descarga del modelo.
- Detalles de entrenamiento y evaluacion no disponibles en esta ficha: la model card remite al repositorio del modelo base, por lo que no se pueden verificar sesgos ni limites de contexto desde esta fuente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento en su repositorio.

## Enlaces

- Hugging Face (esta version ONNX): https://huggingface.co/gparitosh007/decision-model-onnx
- Modelo base en PyTorch: https://huggingface.co/gparitosh007/Open-Decision-Model-150M
- Endpoint MCP publico: https://decision-model.vercel.app/mcp
- Endpoint HTTP directo: https://decision-model.vercel.app/v1/decide
- Papers, blogs o repos adicionales: no disponibles en la informacion proporcionada.
