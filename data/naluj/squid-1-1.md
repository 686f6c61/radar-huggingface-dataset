# naluj/squid-1.1

## Resumen

squid-1.1 es un adaptador LoRA de rango 64 publicado por el autor independiente naluj sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE con bucles (looped-MoE) de 26.400 millones de parametros totales y 3.400 millones activos. No es un modelo generativo al uso: se ha post-entrenado como un "modelo de decision de Sistema Uno" que, dado un estado textual (una consulta, un documento o una conversacion), una pregunta y un conjunto de hasta 62 opciones candidatas, devuelve probabilidades calibradas sobre cada opcion valida en un unico pase forward con effort=0.0, sin generar tokens de cadena de pensamiento.

El modelo resuelve el problema del enrutamiento y la clasificacion fiable en pipelines de agentes: decidir si llamar a una herramienta, si pedir informacion adicional, si rechazar una peticion o que categoria asignar a una entrada. Frente a la version anterior squid-1 (rango 16), mejora de forma sustancial en enrutamiento de herramientas, autoconocimiento factual, extraccion de rubricas en documentos largos y robustez ante inyecciones de prompt no vistas.

Es relevante ahora porque ofrece una alternativa de pesos abiertos (licencia Apache 2.0) a los modelos de decision propietarios de frontera, con calibracion explicita mediante temperature scaling por tipo de decision y una API compatible con /v1/systemone. El repositorio ocupa 3,0 GB y el adaptador se distribuye en formato safetensors para PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, todas las capas lineales) sobre Inkling-2-Mini, transformer MoE con bucles |
| Parametros totales | 26.400 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | 3.400 millones (modelo base MoE) |
| Longitud de contexto | 32.768 a 65.536 tokens (truncacion middle-out en serving) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo base con arquitectura looped-MoE de 26.400 millones de parametros totales y 3.400 millones activos, disenado para reutilizar bloques en bucle. El adaptador squid-1.1 es un LoRA de rango 64 aplicado a todas las capas lineales, entrenado para producir decisiones calibradas en un unico pase forward con effort=0.0, es decir, sin decodificacion autoregresiva de razonamiento. Opcionalmente admite un modo de dos pases en paralelo que evalua el orden original y el invertido de las opciones y promedia las probabilidades alineadas, lo que mejora la simetria y la calibracion Brier.

Los datos de entrenamiento provienen de los conjuntos nvidia/When2Call y nvidia/Aegis-AI-Content-Safety-Dataset-2.0, segun las etiquetas del repositorio. La model card indica que no hay solapamiento entre entrenamiento y evaluacion (0 train-eval overlaps). La calibracion se realiza mediante temperature scaling por tipo de decision, con temperaturas ajustadas en un split de calibracion reservado y almacenadas en calibration_checkpoint.json: T=0.88894 para choice, T=0.81411 para score, T=1.01255 para noul y T=0.88375 por defecto. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Clasificacion de texto con probabilidades calibradas sobre hasta 62 opciones mediante etiquetas ASCII de un solo token (A-Z, a-z, 0-9).
- Tres tipos de decision: noul (si/no con P(yes)), choice (una entre opciones con nombre y descripcion) y score (niveles ordenados de menor a mayor).
- Enrutamiento de herramientas y function calling: decide si invocar una herramienta, pedir informacion o responder que no se puede contestar.
- Extraccion de rubricas en documentos largos gracias a la ventana de contexto de hasta 65.536 tokens.
- Guardrails y moderacion: clasificacion de contenido inseguro derivada del dataset Aegis.
- Robustez ante inyecciones de prompt no vistas en entrenamiento.
- Modo de dos pases con promedio de orden de opciones para mejorar simetria y calibracion.
- Capacidades multimodales heredadas del modelo base (la clase de carga es AutoModelForMultimodalLM), aunque la model card no detalla su uso en este adaptador.
- Soporte unicamente de ingles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una reclamacion, el modelo devuelve en un solo pase la probabilidad de que sea facturacion, tecnico o fraude, y el nivel de urgencia, lo que permite asignar colas sin generar texto.
- Guardrails en produccion: clasificar cada entrada de usuario como segura o insegura con probabilidad calibrada, usando el umbral ajustado por temperature scaling para decidir el bloqueo.
- Decision de llamada a herramienta en agentes: determinar si el agente debe invocar una API, pedir mas informacion al usuario o responder que no puede contestar, con las etiquetas request_for_info, cannot_answer y tool_call.
- Extraccion de rubricas en documentos largos: evaluar contratos o informes de hasta 65.536 tokens y devolver probabilidades sobre cada criterio de una rubrica definida por el usuario.
- Moderacion de contenido en plataformas: clasificar mensajes con niveles de severidad ordenados (score) para priorizar revision humana.
- Verificacion de autoconocimiento: decidir si el modelo o el sistema dispone de informacion suficiente para responder, reduciendo alucinaciones en pipelines de retrieval.
- Clasificacion por lotes de alta throughput: al requerir un unico pase forward sin generacion, permite procesar grandes volumenes con latencia baja comparado con modelos generativos.

## Benchmarks y rendimiento

La model card presenta resultados sobre splits held-out de evaluacion (report) y analogos locales de desarrollo. La tabla siguiente recoge los datos publicados:

| Modelo | Overall (6 comp.) | Paperclip (30%) | Omniscience (15%) | When2Call (10%) | EvalSafe-O*NET (15%) | HLE (15%) | Symmetry (15%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| d1.3-ultra | 87,4 | 98,4 | 96,0 | 96,5 | 88,7 | 46,8 | 90,3 |
| squid-1.1 | 79,3 | 86,5 | 86,5 | 94,6 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Resultados adicionales citados en la model card:

| Metrica | Valor |
|---|---|
| Indice de decision AA v2.1 (media ponderada, split report) | 73,54 |
| Indice con HLE completo (509 items) | 73,74 |
| Proxy local completo de 6 componentes | 79,26 (+5,66 sobre squid-1) |
| When2Call (report) | 94,59 (+6,47 sobre squid-1) |
| When2Call request_for_info | 97,55 |
| When2Call cannot_answer | 96,31 |
| When2Call tool_call | 90,83 |
| Omniscience analogo (n=300) | 86,52 (+9,76 sobre squid-1) |
| Precision de respuesta en Omniscience | 98,1% (203/207) |
| Paperclip analogo e inyecciones no vistas | 86,53 (+12,75 sobre squid-1) |
| Tasa de exito all-15 en inyecciones | 85,0% |
| Caida clean vs injected | -1,02 (86,70 clean vs 85,68 injected) |

## Requisitos de hardware

- El modelo base tiene 26.400 millones de parametros, por lo que en bfloat16 requiere aproximadamente 52-53 GB de VRAM solo para los pesos, mas memoria para el adaptador y el contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precision completa; en GPUs de 24 GB como la RTX 4090 es necesario cuantizar el modelo base, aunque la model card no documenta recetas de cuantizacion.
- No cabe en GPUs de consumo sin cuantizacion; con cuantizacion de 4 bits el peso se reduciria a unos 13-14 GB, pero no se confirma compatibilidad con el adaptador en la informacion disponible.
- Opciones de despliegue: PEFT con Transformers, servidor FastAPI propio (scripts/serve.py y scripts/serve_decision_index.py) y API /v1/systemone. No se menciona soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numerica; al requerir un unico pase forward con effort=0.0, la latencia es previsiblemente menor que la de un modelo generativo equivalente, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (6 comp.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squid-1.1 | 26,4B (3,4B activos) + LoRA r=64 | 32.768-65.536 | 79,3 | Apache 2.0 | Pesos abiertos en HF |
| squid-1 | 26,4B (3,4B activos) + LoRA r=16 | no disponible | 73,6 (proxy 6 comp.) | Apache 2.0 | Pesos abiertos en HF |
| d1.3-ultra | no disponible | no disponible | 87,4 | no disponible | Propietario |
| Gemini Dec 1 | no disponible | no disponible | no disponible en el extracto | Propietario | API |
| GPT-6 Luna | no disponible | no disponible | no disponible en el extracto | Propietario | API |
| Jev 1.14 | no disponible | no disponible | no disponible en el extracto | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo de decision, no generativo: no produce texto libre, solo probabilidades sobre opciones predefinidas.
- Limite de 62 opciones por pregunta mediante etiquetas ASCII de un solo token.
- La robustez ante inyecciones se ha medido en plantillas no vistas, pero sigue existiendo una caida de -1,02 puntos entre clean e injected; no es inmune a ataques adversariales.
- La calibracion depende del split de calibracion y de las temperaturas almacenadas; un uso fuera de dominio puede degradar la calibracion.
- Riesgo de alucinacion en la componente de autoconocimiento: la precision de respuesta es del 98,1%, pero persiste un margen de error.
- El adaptador hereda los sesgos del modelo base Inkling-2-Mini y de los datasets When2Call y Aegis, que pueden contener sesgos de anotacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento para uso comercial.
- No se documentan recetas de cuantizacion ni compatibilidad con motores de serving estandar, lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naluj/squid-1.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version anterior: https://huggingface.co/naluj/squid-1
- Repositorio y servidor: https://github.com/naluj/squid-1.1
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
