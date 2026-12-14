# CobuildX-AI/cbx-llm-router-17M

## Resumen

cbx-llm-router-17M es un clasificador de prompts en ingles desarrollado por CobuildX-AI que asigna a cada consulta de usuario una de cuatro etiquetas ordenadas de complejidad: `SIMPLE`, `MEDIUM`, `COMPLEX` y `REASONING`. Su proposito es servir como enrutador previo a la inferencia: dado un prompt, decide si conviene enviarlo a un modelo pequeno y barato o a uno grande y capaz, reduciendo coste sin degradar la calidad en las consultas que realmente requieren razonamiento.

El modelo parte del encoder Ettin 17m de jhu-clsp (familia ModernBERT) y lo afina sobre datos propios de enrutamiento. Cuenta con 16,8 millones de parametros, una ventana de entrenamiento de 2.048 tokens (por defecto lee 512, conservando los primeros 384 y los ultimos 128) y salida de clasificacion multietiqueta con probabilidades por clase. Incluye una regla de umbral configurable (`r95`, `r90`, `argmax`) que prioriza la exhaustividad en la deteccion de `REASONING`, bajo la premisa de que enviar un problema de razonamiento a un modelo debil cuesta mas que el error inverso.

Su relevancia practica esta en el coste: con 16,8M de parametros y unos 3 ms por prompt corto en CPU (8 hilos, fp32), puede colocarse delante de cualquier pipeline de inferencia LLM para enrutar trafico entre modelos sin anadir latencia apreciable. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-17m) |
| Parametros totales | 16.798.468 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; 512 por defecto (384 iniciales + 128 finales) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; el modelo es lo bastante pequeno para cuantizacion int8/fp16 sin documentar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | SIMPLE, MEDIUM, COMPLEX, REASONING (ordenadas; flag `strong` desde COMPLEX) |
| Puntos de operacion | `r95` (por defecto), `r90`, `argmax` |
| Tamano del repositorio | 0,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (Ettin 17m de jhu-clsp) afinado para clasificacion de prompts en cuatro clases ordenadas. La cabeza de clasificacion devuelve una probabilidad por etiqueta y la decision final no es un argmax puro, sino una regla de umbral definida en `cbx_config.json`: si la puntuacion de `REASONING` supera el umbral configurado, se asigna esa etiqueta; en caso contrario, se elige la mayor de las tres restantes. Esto permite ajustar el compromiso entre recall y precision del enrutamiento de razonamiento sin reentrenar.

El conjunto de evaluacion (CBX router test, 1.173 prompts) proviene de sesiones de Arena retenidas y de preguntas de SCOPE, OpenThoughts, DeepMath y STREAM, etiquetadas a ciegas por tres LLM con un cuarto como arbitro; el acuerdo entre los tres anotadores es de kappa de Cohen 0,61-0,64. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (en un clasificador de este tipo no seria el mecanismo habitual). Existe una variante de 68M de la misma familia con la misma receta.

## Capacidades

- Clasificacion de prompts en ingles en cuatro niveles de complejidad ordenados: `SIMPLE`, `MEDIUM`, `COMPLEX`, `REASONING`.
- Salida de probabilidades por etiqueta y flag booleano `strong` (verdadero desde `COMPLEX` en adelante) para configuraciones de dos modelos.
- Reglas de umbral ajustables (`r95`, `r90`, `argmax`) para modular recall y precision de la etiqueta `REASONING`.
- Procesamiento por lotes: `classify` acepta una lista de textos y devuelve una lista de resultados.
- Truncado controlado de entradas largas (primeros 384 + ultimos 128 tokens con `max_len=512`; hasta 2.048 tokens con `max_len=2048`).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento coste-calidad en produccion: colocar el modelo delante de un endpoint que expone dos LLM (uno pequeno y uno grande) y usar el flag `strong` para decidir a cual enviar cada prompt. Con 3 ms por prompt corto en CPU, el sobrecoste de latencia es despreciable frente a la inferencia del LLM.
- Pasarela de modelos (router tipo LiteLLM): integrar la clasificacion como paso previo en una pasarela que seleccione modelo segun complejidad, usando los puntos de operacion `r95` o `r90` para calibrar cuanta carga se desvia al modelo fuerte.
- Control de gasto en aplicaciones de chat: desviar saludos, definiciones y reescrituras (`SIMPLE`) a un modelo pequeno y reservar el grande para diseno de sistemas, analisis largos y depuracion compleja.
- Triaje de tickets o consultas de soporte: clasificar la consulta entrante para asignarla a un flujo automatizado (respuesta directa) o a un flujo con razonamiento (analisis multi-paso), usando la etiqueta `REASONING` como disparador de revision humana o de modelo avanzado.
- Enrutamiento de tareas de codigo: distinguir tareas de codigo cotidianas con enfoque conocido (`MEDIUM`) de problemas de depuracion o algoritmos que exigen deduccion paso a paso (`REASONING`), y asignar en consecuencia un modelo de codigo ligero o uno de razonamiento.
- Filtrado previo en pipelines de evaluacion o benchmark: etiquetar un lote de prompts para estratificar por dificultad antes de ejecutar evaluaciones costosas, aprovechando el procesamiento por lotes.
- Clasificacion de consultas para analitica de producto: agregar la distribucion de complejidad del trafico real de una aplicacion para dimensionar la mezcla de modelos y presupuesto.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro F1; el CBX router test usa el punto de operacion por defecto `r95`):

| Modelo | CBX router test (macro F1) | Generated challenge set (macro F1) | LiteLLM router cases (macro F1) |
|---|---:|---:|---:|
| 68M (misma familia) | 0,709 | 0,935 | 0,767 |
| cbx-llm-router-17M | 0,675 | 0,906 | 0,803 |

F1 por etiqueta en el CBX router test:

| Etiqueta | F1 |
|---|---:|
| SIMPLE | 0,53 |
| MEDIUM | 0,71 |
| COMPLEX | 0,64 |
| REASONING | 0,82 |

Puntos de operacion sobre el CBX router test (recall / precision de `REASONING` / porcentaje de prompts no-`REASONING` etiquetados como `REASONING`):

| Modelo | `r95` | `r90` |
|---|---:|---:|
| 68M (misma familia) | 0,91 / 0,80 / 6,4 % | 0,83 / 0,88 / 3,2 % |
| cbx-llm-router-17M | 0,88 / 0,77 / 7,5 % | 0,82 / 0,85 / 4,1 % |

Precision de la decision fuerte/debil (strong = `COMPLEX` o superior) en el CBX router test:

| Modelo | Precision |
|---|---:|
| 68M (misma familia) | 0,81 |
| cbx-llm-router-17M | 0,78 |
| Tamarillo/prompt-complexity-router-small | 0,72 |
| routellm/bert_gpt4_augmented (RouteLLM) | 0,67 |

Nota del autor: el acuerdo entre anotadores (kappa 0,61-0,64) implica que una puntuacion perfecta no es alcanzable. El conjunto generado es claro por construccion y mide cambio de tema, no dificultad.

## Requisitos de hardware

- VRAM estimada: menos de 0,1 GB en fp32 (16,8M de parametros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) o incluso integrada es suficiente.
- CPU: 8 hilos en fp32 procesan un texto de 11 tokens en unos 3 ms y uno de 512 tokens en unos 15 ms. Con `max_len=2048` el coste en CPU aumenta.
- Opciones de despliegue: libreria `transformers` (pipeline `text-classification`), wrapper propio `cbx_router.LLMRouter`, y `text-embeddings-inference` segun los tags del Hub; tambien es compatible con endpoints de inferencia del Hub.
- Throughput: no disponible de forma explicita; por los tiempos por texto en CPU se infiere capacidad de cientos de clasificaciones por segundo en un solo hilo de CPU para textos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CBX router test (macro F1) | Precision fuerte/debil | Licencia |
|---|---:|---:|---:|---:|---|
| cbx-llm-router-17M | 16,8M | 2.048 (512 por defecto) | 0,675 | 0,78 | Apache 2.0 |
| cbx-llm-router-68M (misma familia) | 68M | No disponible | 0,709 | 0,81 | Apache 2.0 |
| Tamarillo/prompt-complexity-router-small | No disponible | No disponible | No disponible | 0,72 | No disponible |
| routellm/bert_gpt4_augmented (RouteLLM) | No disponible | No disponible | No disponible | 0,67 | No disponible |

La variante de 68M obtiene mejor macro F1 y mejor recall de `REASONING`, mientras que la de 17M gana en los 29 casos publicos de LiteLLM (0,803 frente a 0,767) y es mas rapida. Frente a los routers comparados en la tabla de decision fuerte/debil, el modelo de 17M supera a Tamarillo por 6 puntos y a RouteLLM por 11 puntos.

## Limitaciones y advertencias

- Solo ingles: los prompts en otros idiomas no estan soportados y pueden clasificarse de forma poco fiable.
- Entrada de un solo turno: no modela conversaciones multi-turno; el prompt debe ser el mensaje de usuario aislado.
- Ventana por defecto de 512 tokens con truncado a primeros 384 + ultimos 128; prompts mas largos pueden perder informacion relevante salvo que se use `max_len=2048`.
- F1 bajo en `SIMPLE` (0,53) y confusiones frecuentes entre `MEDIUM` y `COMPLEX` (errores de una sola clase adyacente).
- El recall real de `REASONING` en trafico de usuario (0,88 con `r95`) es inferior al 0,95 de validacion, porque los prompts reales son mas dificiles de detectar.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si de clasificacion erronea; un falso negativo en `REASONING` envia un problema de razonamiento a un modelo debil.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar la seccion "Intended use and disclaimer" de la model card antes de desplegar.
- El modelo es de diciembre de 2026 segun metadatos del Hub; sin descargas ni likes registrados en el momento de la consulta, por lo que la comunidad de usuarios es inexistente y el soporte a largo plazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-llm-router-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Repositorio de referencia RouteLLM (comparativa): https://github.com/lm-sys/RouteLLM
- Router de complejidad Tamarillo (comparativa): https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Casos publicos del router de LiteLLM (evaluacion): https://github.com/BerriAI/litellm
