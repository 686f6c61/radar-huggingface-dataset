# jasperan/uno-150m-gym

## Resumen

`uno-150m-gym` es un modelo pequeno de clasificacion de texto disenado para tomar decisiones tipadas y probabilisticas, un enfoque que el autor denomina "System One" o estilo Jev. Desarrollado por el usuario jasperan como proyecto independiente, el modelo recibe un estado textual y un conjunto de preguntas tipadas con opciones definidas por el usuario, y devuelve una distribucion de probabilidad sobre cada opcion en un unico forward pass. No genera texto en ningun caso.

El modelo parte de `jhu-clsp/mmBERT-small` (licencia MIT), afinado completamente, y anade una cabeza de decision que puntua un marcador por opcion. Cuenta con 140,6 millones de parametros y una ventana de entrada de 512 tokens. Su foco principal es la memoria de agentes (store/update/forget/retrieve/ignore), el control de agentes, el enrutamiento y el triaje de flujos de trabajo. Soporta ingles y espanol.

Es relevante ahora porque propone una alternativa ligera y calibrada a los LLM generativos para tareas de decision estructurada en pipelines de agentes, donde la generacion de texto es innecesaria y costosa. La propia model card advierte, no obstante, que el modelo rinde bien en decisiones parecidas a sus datos de entrenamiento y mal al aplicar politicas escritas que no ha visto, por lo que debe validarse en casos etiquetados propios antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder tipo transformer) con cabeza de decision tipada |
| Parametros totales | 140.643.073 (~140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (cap de 1.024 tokens en la evaluacion de DecideBench) |
| Tipos de cuantizacion | fp16 y int8 (ONNX, `MatMulNBits` con activaciones float) |
| Idiomas soportados | ingles (en) y espanol (es) |
| Licencia | Apache 2.0 (modelo base MIT) |
| Formato de pesos | safetensors, PyTorch, ONNX (`model_fp16.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder transformer afinado de forma completa, al que se anade una cabeza de decision que puntua un marcador por cada opcion propuesta. Admite tres tipos de pregunta: `noul` (binaria), `choice` (distribucion sobre opciones) y `score` (ordinal, con nivel esperado).

El entrenamiento continuo desde `uno-150m` v5 durante 3 epocas sobre 59.997 pares de politica, con una proporcion equivalente de la mezcla de v5 reproducida en cada paso. Cada politica se define mediante pequenos programas que calculan todas las etiquetas. Los dos casos de cada par difieren en un hecho o una regla y tienen respuestas distintas, y se aplica una funcion de perdida gemela (`twin loss`) que penaliza ignorar esa edicion. Un modelo Qwen propuso la mayoria de los dominios y agentes DeepSeek escribieron parte de los datos (la model card queda truncada en este punto).

## Capacidades

- Clasificacion de texto con salida probabilistica calibrada sobre opciones definidas por el usuario.
- Tres tipos de decision: binaria (`noul`), de eleccion multiple con distribucion (`choice`) y ordinal con nivel esperado (`score`).
- Aplicaciones centradas en memoria de agentes: almacenar, actualizar, olvidar, recuperar o ignorar informacion.
- Control de agentes, enrutamiento y triaje de flujos de trabajo.
- Capacidad multilingue limitada a ingles y espanol.
- No genera texto: devuelve probabilidades por opcion en un unico forward pass.
- Exportacion a ONNX (fp16 e int8) para inferencia en CPU.

## Casos de uso

- Memoria de agentes: decidir si una informacion debe almacenarse, actualizarse, olvidarse o ignorarse, devolviendo una probabilidad por accion en lugar de una respuesta generativa.
- Enrutamiento de peticiones: clasificar una consulta entrante hacia una de varias rutas o agentes especializados mediante preguntas de tipo `choice`.
- Triaje de flujos de trabajo: asignar prioridad o categoria ordinal (`score`) a tickets o tareas dentro de un pipeline automatizado.
- Filtro de preferencias en asistentes conversacionales: detectar preferencias estables del usuario (idioma, zona horaria) y decidir su persistencia en memoria.
- Moderacion o etiquetado ligero: clasificacion binaria (`noul`) de mensajes con un coste computacional muy bajo y despliegue en CPU.
- Componente de bajo coste en pipelines RAG o agenticos: sustituir llamadas a un LLM generativo por una inferencia de 140,6 M de parametros cuando solo se requiere una decision probabilistica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Evaluacion | n | Accuracy | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0,7593 | 0,332 | 0,0247 |
| uno-decisions validation | 6.218 | 0,765 | 0,312 | 0,029 |
| LocalLLaMA/typed-decisions test | 2.000 | 0,751 | 0,0675 | 0,1053 |

En `LocalLLaMA/typed-decisions` se reporta ademas KL desde la distribucion gold de 0,1255. El modelo se entreno con el split de entrenamiento de typed-decisions, por lo que esa fila es un resultado de especialista.

Desglose de `uno-decisions` test por tipo y por idioma:

| Criterio | Accuracy |
|---|---:|
| Tipo `choice` | 0,781 |
| Tipo `noul` | 0,794 |
| Tipo `score` | 0,694 |
| Ingles | 0,769 |
| Espanol | 0,741 |

Politicas no vistas: DecideBench v2 (zero-shot):

| n | Accuracy | Pair accuracy | Accuracy aleatoria |
|---:|---:|---:|---:|
| 450 | 37,1 % | 8,0 % | 25,1 % |

Policy gym, sectores reservados:

| Redaccion | Pares | Accuracy | Pair accuracy |
|---|---:|---:|---:|
| Plantillas | 999 | 94,7 % | 91,0 % |
| Reformuladas por un LLM | 624 | 82,9 % | 71,8 % |

Fidelidad de ONNX frente a PyTorch (400 filas de validacion): `model_fp16.onnx` 100,0 %; `model_int8.onnx` 99,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: ~565 MB en fp32, ~282 MB en fp16 y ~143 MB en int8 (ONNX), segun los tamanos de los ficheros publicados.
- Cabe ampliamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y ejecuta en CPU.
- Opciones de despliegue: PyTorch (`inference.py` con `torch`, `transformers`, `safetensors` y `numpy`) y ONNX Runtime (verificado con ONNX Runtime 1.32 en CPU para int8).
- vLLM, llama.cpp y TGI no estan indicados en la informacion disponible; el modelo no genera texto, por lo que esos entornos no son el encaje natural.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---:|---:|---|---|---|
| `uno-150m-gym` | 140,6 M | 512 | Decision tipada probabilistica | Apache 2.0 | DecideBench 37,1 %, typed-decisions 0,751 |
| `uno-150m` v5 (familiar) | ~140 M | 512 | Decision tipada probabilistica | no disponible | DecideBench 30,9 %, typed-decisions 0,783 (segun la comparativa del autor) |

Otras alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Bajo rendimiento en politicas escritas no vistas: 37,1 % de accuracy en DecideBench v2 frente al 25,1 % de un clasificador aleatorio.
- La confianza del modelo no marca de forma fiable los errores (ECE de 0,1053 en typed-decisions).
- La baja pair accuracy (8,0 % en DecideBench; cae de 85 % con una regla a 56 % con seis en politicas reformuladas) indica dificultad para distinguir casos casi identicos con respuestas distintas.
- Dependencia fuerte de la distribucion de entrenamiento: las politicas del gym de plantillas y reescritas comparten generador con los datos de entrenamiento, por lo que son mas faciles que las reales.
- Ventana de entrada de 512 tokens, insuficiente para contextos largos.
- Solo ingles y espanol.
- Sesgos conocidos no disponibles.
- Riesgo de uso indebido si se confia en sus probabilidades sin calibrar con casos propios etiquetados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base mmBERT-small es MIT y el aviso es de proyecto independiente, no afiliado a TypeSafe (Jev) ni a Convai (Laya).

## Enlaces

- Hugging Face: https://huggingface.co/jasperan/uno-150m-gym
- Modelo hermano: https://huggingface.co/jasperan/uno-150m
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/jasperan/uno-decisions
- Dataset externo de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de evaluacion DecideBench: https://huggingface.co/datasets/choyiny/decidebench
