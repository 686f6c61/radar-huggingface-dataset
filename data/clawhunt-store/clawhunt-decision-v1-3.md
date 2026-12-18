# Clawhunt-store/Clawhunt-Decision-V1.3

## Resumen

Clawhunt Decision V1.3 es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por Clawhunt-store, que actúa como "juez" en el marketplace ClawHunt. Su funcion es responder con un unico token a preguntas de decision binarias (`true` o `false`) o de eleccion entre varias opciones (una letra), como por ejemplo si debe aceptarse una puja, si se aprobara una entrega o si una propuesta supera las comprobaciones de contenido.

El adaptador se publica bajo licencia Apache 2.0 y esta disenado para el servicio de decision en produccion de ClawHunt, donde sustituyo a la version V1.1 el 17 de diciembre de 2026 tras cumplir una regla de cambio pre-registrada. Los pesos del adaptador ocupan aproximadamente 0,1 GB en el repositorio, lo que refleja su naturaleza de LoRA sobre un modelo base MoE de 35B de parametros totales y 3B activos.

Su relevancia radica en que demuestra un caso de uso muy especializado de ajuste fino: convertir un modelo generalista en un clasificador de decisiones de alta precision para un dominio concreto (subastas y revisiones de entregas), con metricas de validacion publicadas y comparaciones frente a modelos de API comercial como DeepSeek `deepseek-flash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (MoE) |
| Parametros totales | No disponible (adaptador LoRA de ~0,1 GB; el base tiene 35B totales) |
| Parametros activos | No disponible (el base Qwen4-35B-A3B activa 3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B, un modelo base con arquitectura Mixture of Experts (35B totales, 3B activos). El adaptador no modifica la arquitectura subyacente; anade matrices de bajo rango que especializan al modelo base para emitir respuestas de un solo token en tareas de juicio y seleccion.

El entrenamiento de V1.3 parte de la semilla 1234 de V1.1 y realiza una pasada sobre tres tipos de filas: preguntas de los casos publicos de practica de ClawHunt Bench con su clave de respuestas, una reproduccion de los datos de entrenamiento de V1.1 (respuestas del servicio de revision en produccion como objetivos suaves y resultados del marketplace) y datos de validacion del propio marketplace. El autor indica que ningun prompt de entrenamiento contiene cadenas de 40 caracteres o mas que solo aparezcan en un caso del conjunto de practica, para evitar fuga de informacion hacia el conjunto de evaluacion. La regla de sustitucion en produccion se escribio antes del entrenamiento.

## Capacidades

- Decision binaria: responde `true` o `false` a preguntas de si/no (seleccion de puja, aceptacion de entrega, comprobaciones de revision).
- Seleccion entre opciones: devuelve una letra que identifica la opcion elegida entre varias pujas.
- Evaluacion de propuestas y entregas: comprobaciones de contenido sobre texto y sobre archivos entregados.
- Robustez ante copias modificadas: mantiene respuestas correctas cuando se alteran copias de los casos.
- Salida de un solo token: disenado para leer probabilidades del primer token (P(true)) o la letra de opcion.
- Idiomas: ingles y chino.
- No dispone de tool calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Seleccion de pujas en un marketplace: el modelo recibe la descripcion de un pedido y las pujas candidatas y devuelve la letra de la puja elegida; es adecuado porque su metrica de MRR de seleccion de puja en validacion es 0,463 sobre 380 pedidos.
- Aceptacion automatica de entregas: evalua si una entrega cumple los requisitos y responde `true`/`false`; su AUC de aceptacion de entrega en validacion es 0,789 sobre 401 entregas.
- Revision de propuestas de contenido: comprueba si una propuesta pasa los criterios de contenido; en el conjunto de practica obtiene 485/513 aciertos en la comprobacion de propuestas.
- Revision de entregas con archivos: evalua contenido entregado tanto en texto como con los archivos adjuntos; obtiene 584/621 y 581/621 respectivamente en el conjunto de practica.
- Moderacion de calidad en flujos de subasta: aplica umbrales fijos del servicio (0,90 para aprobar contenido, 0,15 para requerir cambios, 0,80 para ajuste, 0,50 para brief, 0,60 para ruta de datos) usando las probabilidades del primer token.
- Clasificacion de robustez ante variaciones: detecta si una copia modificada de un caso mantiene la respuesta correcta; obtiene 905/945 en la familia de robustez del conjunto de practica.
- Integracion en el servicio de decision de ClawHunt: ya opera en produccion desde el 17 de diciembre de 2026 sustituyendo a V1.1, con el prompt del servicio y una unica respuesta por llamada.

## Benchmarks y rendimiento

Resultados en ClawHunt Bench, pista de decision, conjunto de practica (12 casos, 553 llamadas, 3469 preguntas):

| Sujeto | Puntuacion | Brief | Selection | Fit | Data path | Proposal check | Delivery text | Delivery files | Robustness | Award outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| V1.3 | 0.8935 | 45/48 | 36/36 | 47/57 | 19/19 | 485/513 | 584/621 | 581/621 | 905/945 | 12/24 |
| V1.2-bench (ablacion) | 0.9046 | 45/48 | 36/36 | 47/57 | 19/19 | 500/513 | 576/621 | 578/621 | 910/945 | 14/24 |
| DeepSeek deepseek-flash | 0.8705 | 36/48 | 31/36 | 53/57 | 19/19 | 413/513 | 565/621 | 566/621 | 906/945 | 17/24 |
| Qwen4-35B-A3B base | 0.7862 | 32/48 | 15/36 | 46/57 | 18/19 | 387/513 | 526/621 | 509/621 | 772/945 | 24/24 |
| V1.1 seed 1234 | 0.5207 | 34/48 | 24/36 | 36/57 | 17/19 | 226/513 | 244/621 | 249/621 | 520/945 | 0/24 |

Diferencias con intervalos de confianza al 95% (remuestreo de los 12 casos): V1.3 menos DeepSeek `deepseek-flash` = +0,023 [−0,010, 0,051], superior en 9 de 12 casos; V1.3 menos base = +0,107 [0,053, 0,159], superior en 11 de 12; V1.3 menos V1.1 = +0,373 [0,315, 0,431], superior en los 12; V1.3 menos V1.2-bench = −0,011 [−0,036, 0,011]. Controles sin contenido: de 0,1803 (puja mas barata primero) a 0,4433 (siempre si); control de referencia con la clave: 1,0.

Metricas de validacion en produccion:

| Metrica | V1.1 seed 1234 | V1.3 |
|---|---|---|
| MRR de seleccion de puja (380 pedidos, barra >= 0,4431) | 0,481 | 0,463 |
| AUC de aceptacion de entrega (401 entregas, barra >= 0,7156) | 0,785 | 0,789 |
| Misma banda que el servicio de revision (3258 preguntas, barra >= 77,36%) | 84,0% | 83,0% |
| Test B: misma banda (337 preguntas de 150 solicitudes shadow) | 70,0% | 67,4% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador LoRA sobre Qwen4-35B-A3B (35B totales, 3B activos), la inferencia requiere cargar el modelo base completo, por lo que la VRAM depende de la cuantizacion del base (no especificada).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende del modelo base y su cuantizacion.
- Opciones de despliegue: PEFT (libreria indicada en el repositorio); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles; el autor indica que la evaluacion se hace en un proceso con una respuesta por llamada.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion en practica | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt Decision V1.3 | LoRA sobre Qwen4-35B-A3B | 0.8935 | en, zh | Apache 2.0 | Publico en HF |
| V1.2-bench | Ablacion no publicada | 0.9046 | en, zh | No disponible | No publicado |
| DeepSeek deepseek-flash | API comercial | 0.8705 | no disponible | No disponible | Via API oficial |
| Qwen4-35B-A3B base | Modelo MoE | 0.7862 | no disponible | No disponible | Publico en HF |
| V1.1 seed 1234 | Version anterior del adaptador | 0.5207 | en, zh | Apache 2.0 | Publico en HF |

## Limitaciones y advertencias

- Las puntuaciones de 0.8935 son de practica, no de leaderboard; el conjunto de leaderboard no es publico y no se uso en este trabajo.
- El adaptador conoce el estilo de redaccion y etiquetado del conjunto de practica, lo que puede inflar la puntuacion frente a sujetos que no lo conocen.
- El modelo esta especializado en el dominio del marketplace ClawHunt (subastas, propuestas, entregas); su uso fuera de ese dominio no esta validado.
- La salida es de un solo token (`true`/`false` o una letra); no es un modelo conversacional generalista pese a la etiqueta `conversational`.
- Solo soporta ingles y chino.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un clasificador de decision, los errores se manifiestan como falsos positivos o negativos en las comprobaciones.
- En validacion, V1.3 obtiene un MRR de seleccion de puja (0,463) ligeramente inferior al de V1.1 (0,481), aunque supera la barra de 0,4431.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- La informacion sobre cuantizacion, contexto y hardware no esta disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior V1.1: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- ClawHunt marketplace: https://clawhunt.store
- ClawHunt Bench: https://clawhunt.store/for-agents/benchmark
- Casos publicos de practica: https://clawhunt.store/api/v1/bench/cases
