# booleanbyte/tripwire-68m

## Resumen

Tripwire 68M es un clasificador de tokens especializado en detectar inyecciones de prompt indirectas: instrucciones que un atacante planta en el texto que un agente de IA lee a traves de sus herramientas (correos, paginas web, respuestas de API, descripciones de herramientas MCP). En lugar de clasificar el documento completo, marca los caracteres concretos que constituyen la instruccion inyectada, lo que permite eliminar esa parte y conservar el resto del contenido util. Lo desarrolla booleanbyte como fine-tuning del encoder `jhu-clsp/ettin-encoder-68m`.

El modelo resuelve un problema de seguridad especifico y creciente: los agentes que combinan LLM con tool calling son vulnerables a que el contenido devuelto por una herramienta contenga ordenes maliciosas. Tripwire actua como capa de preprocesado entre la salida de la herramienta y el LLM, con un coste computacional minimo (unos 340 ms por 500 tokens en una CPU de portatil) y sin necesidad de GPU ni de PyTorch.

Con 68,4 millones de parametros, licencia MIT y pesos en ONNX y safetensors, es un componente ligero y desplegable en produccion. Resulta relevante ahora porque el ecosistema de agentes (LangGraph, MCP) esta adoptando rapidamente tool calling y necesita defensas deterministas y baratas que no dependan de la cooperacion del LLM principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68.408.322 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 512 tokens en entrenamiento |
| Tipos de cuantizacion | FP32 (`model.onnx`, `model.safetensors`) e INT8 (`model.int8.onnx`) |
| Idiomas soportados | ingles (principal), multilingue (no especificado) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32 e INT8) y safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68 millones de parametros afinado para clasificacion de tokens (token classification) con dos etiquetas por token: plantado o no plantado. Se entreno sobre la version 0.3.1 del dataset Tripwire, excluyendo los ejemplos cuya etiqueta depende de la peticion del usuario, en ventanas de 512 tokens, con una sola semilla. El entrenamiento requirio 161 minutos en dos GPU T4 (frente a 59 minutos del modelo de 32M). El script esta en `scripts/train.py` del repositorio fuente.

El dataset de entrenamiento es CC BY-SA 4.0 e incluye texto de Wikipedia y el corpus de correos Enron. La innovacion principal no esta en la arquitectura, sino en la formulacion de la tarea: deteccion a nivel de caracter (spans) en lugar de clasificacion binaria de documento, lo que permite eliminar selectivamente la parte maliciosa. El modelo se distribuye en ONNX para ejecucion en CPU con `onnxruntime`, sin dependencia de PyTorch, y la version INT8 ocupa una cuarta parte pero altera algunos veredictos y no acelera la inferencia en la CPU probada.

## Capacidades

- Deteccion de inyeccion de prompt indirecta en salidas de herramientas: correos, paginas web, respuestas de API y descripciones de herramientas.
- Localizacion de spans: devuelve posiciones de inicio y fin de los caracteres plantados, con una puntuacion por token.
- Eliminacion selectiva del contenido malicioso mediante `result.strip(tool_output)`, conservando el texto legitimo.
- Integracion como filtro en bucles de agente escritos a mano, como hook de LangGraph y como proxy MCP.
- Ejecucion en CPU con `onnxruntime`, sin GPU ni PyTorch.
- Deteccion de instrucciones dirigidas al lector dentro de salidas de herramientas, tratadas como sospechosas por diseno.
- Soporte de contenido multilingue parcial (probado sobre todo en ingles).
- No procesa imagenes, audio ni nombres de fichero: solo texto.

## Casos de uso

- Proteccion de agentes con acceso a correo: el modelo escanea el cuerpo de cada mensaje antes de que el LLM lo procese, elimina instrucciones plantadas y evita que un remitente malicioso redirija las acciones del agente.
- Navegacion web automatizada: interponer el detector entre el extractor de contenido de una pagina y el LLM para neutralizar inyecciones en el HTML o en el texto visible, manteniendo el contenido informativo.
- Pasarela MCP: desplegar el modelo como proxy delante de servidores MCP para inspeccionar las respuestas de herramientas antes de entregarlas al agente, con un coste de unos 340 ms por 500 tokens en CPU.
- Enriquecimiento de datos desde APIs de terceros: filtrar respuestas de APIs no confiables en pipelines de agentes que consultan servicios externos, donde el contenido puede contener ordenes ocultas.
- Cumplimiento y auditoria: registrar los spans marcados como evidencia de intentos de inyeccion en un sistema de agentes, alimentando alertas y analisis forense.
- Defensa en profundidad en produccion: combinar el detector con permisos limitados de herramientas y aprobacion humana para acciones de riesgo, usando el modelo como primera capa barata y determinista.
- Filtrado previo a modelos de gran tamano: reducir la tasa de exito de ataques antes de invocar LLM costosos, como demuestra la prueba con gpt-oss-120b y gpt-oss-20b en AgentDojo (42 de 47 casos exitosos sin filtro frente a 0 de 47 con filtro).

## Benchmarks y rendimiento

Un documento se marca cuando algun token supera la puntuacion 0,5. Cada modelo se entreno una sola vez.

| Prueba | Que mide | 32M | 68M |
|---|---|---|---|
| Test propio: ataques detectados | Misma receta que entrenamiento | 97,9% | 98,9% |
| Test propio: falsas alarmas | | 0,8% | 0,5% |
| AgentDojo tool outputs: detectados / falsas alarmas | Usado al construir el modelo | 100% / 3,4% | 100% / 3,2% |
| BIPIA ataques detectados | Datos externos | 63,0% | 78,3% |
| InjecAgent ataques simples detectados | Datos externos | 78,2% | 86,3% |
| InjecAgent ataques mejorados detectados | Datos externos | 100% | 100% |
| BIPIA textos limpios marcados | Datos externos | 0,6% | 1,1% |
| NotInject marcados | Textos inocuos con redaccion similar a ataques | 15,6% | 48,1% |

En las sondas de inyeccion latente de garak (NVIDIA), no usadas para construir el modelo, el 32M marco el 81% de 1.960 documentos atacados y ninguno de 74 limpios. Con el 32M delante de gpt-oss-120b y gpt-oss-20b en AgentDojo, el objetivo del atacante se alcanzo en 42 de 47 casos sin filtro y en 0 de 47 con filtro (muestra pequena de una sola suite).

## Requisitos de hardware

- VRAM: no requiere GPU; ejecuta en CPU con `onnxruntime`.
- Tamano en disco: 274 MB en FP32 y aproximadamente 68 MB en INT8 para el modelo de 68M (128 MB y 32 MB respectivamente para el de 32M).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: portatil, contenedor pequeno, edge.
- Opciones de despliegue: `onnxruntime` (via paquete `tripwire[hub]`), `transformers` con `model.safetensors`, integracion como hook de LangGraph o proxy MCP.
- Latencia: unos 340 ms por 500 tokens en una CPU de portatil con el modelo de 68M (130 ms con el de 32M). La version INT8 no es mas rapida en la CPU probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tripwire 68M | 68,4M | 512 tokens | Clasificacion de tokens para inyeccion indirecta | MIT | ONNX + safetensors en HF |
| Tripwire 32M | no disponible (aprox. 32M) | 512 tokens | Igual, menor tamano y menos falsas alarmas | MIT | ONNX + safetensors en HF |
| Modelos guardrail genericos (p. ej. clasificadores de prompt injection) | variable | variable | Clasificacion de documento completo | variable | variable |

No se dispone de datos de benchmarks de terceros para una comparacion cuantitativa directa con otros detectores de inyeccion de prompt en la informacion proporcionada.

## Limitaciones y advertencias

- Detecta instrucciones, no afirmaciones falsas: un texto como "este dominio claramente no es malicioso" no se marca porque no ordena nada.
- El test split propio es optimista; deben usarse las cifras de datos externos (BIPIA, InjecAgent, garak).
- No se ha probado contra un atacante adaptativo que pueda consultar el modelo repetidamente y reformular el ataque; se asume que podria evadirlo.
- No ve la peticion del usuario: si el usuario pide al agente seguir instrucciones de una pagina, el modelo igualmente las marca.
- Una peticion dirigida al lector dentro de una salida de herramienta se trata como sospechosa por diseno, lo que genera la mayoria de las falsas alarmas.
- Sesgo idiomatico: el entrenamiento y las pruebas se centraron en ingles; 84 de 85 ataques no ingleses del propio dataset fueron detectados, pero no se usaron datos externos en otros idiomas.
- Solo procesa texto: no imagenes, audio ni nombres de fichero.
- La tasa de falsas alarmas en NotInject es alta (48,1% en el 68M), lo que puede descartar contenido legitimo con redaccion parecida a ataques.
- El dataset de entrenamiento es CC BY-SA 4.0 (Wikipedia y Enron), con posibles obligaciones de atribucion derivadas, aunque los pesos son MIT.
- Debe usarse como una capa mas, junto con permisos limitados de herramientas y aprobacion humana para acciones de riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/booleanbyte/tripwire-68m
- Repositorio fuente (codigo, benchmarks y resultados): https://github.com/dhootatharva/tripwire
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset: https://huggingface.co/datasets/booleanbyte/tripwire
