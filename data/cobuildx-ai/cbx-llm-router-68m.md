# CobuildX-AI/cbx-llm-router-68M

## Resumen

cbx-llm-router-68M es un clasificador de prompts en ingles desarrollado por CobuildX-AI que decide que tipo de modelo necesita una consulta de usuario. A partir de un unico prompt devuelve una de cuatro etiquetas ordenadas por complejidad: `SIMPLE`, `MEDIUM`, `COMPLEX` o `REASONING`, ademas de una bandera booleana `strong` activa desde `COMPLEX` en adelante. El modelo resuelve el problema del enrutamiento de peticiones entre modelos de distinta capacidad, permitiendo que un sistema con dos LLM (uno fuerte y otro barato) derive las consultas complejas o de razonamiento al modelo grande y el resto al pequeno.

Tecnicamente es un encoder ModernBERT de 68,1 millones de parametros, obtenido por fine-tuning de jhu-clsp/ettin-encoder-68m sobre aproximadamente 42.000 prompts en ingles, reales y generados, etiquetados por LLM. La longitud de contexto por defecto es de 512 tokens, ampliable a 2.048 tokens (longitud de entrenamiento) mediante el parametro `max_len`. Se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con transformers, text-embeddings-inference y endpoints compatibles.

Su relevancia actual radica en que el enrutamiento por complejidad es una tecnica habitual para reducir costes de inferencia en produccion: un clasificador de 68M parametros ejecutado en CPU en decenas de milisegundos puede ahorrar el coste de invocar un modelo grande en peticiones triviales, con un umbral configurable para priorizar el recall de `REASONING`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), fine-tuning de jhu-clsp/ettin-encoder-68m |
| Parametros totales | 68.146.692 (68,1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; hasta 2.048 tokens con `max_len=2048` |
| Tipos de cuantizacion | fp32 (referencia en CPU); no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |
| Etiquetas de salida | `SIMPLE`, `MEDIUM`, `COMPLEX`, `REASONING` (ordenadas) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin 68M de jhu-clsp, una arquitectura ModernBERT orientada a tareas de clasificacion y embeddings, y se somete a fine-tuning supervisado para una tarea de clasificacion de cuatro clases. El conjunto de entrenamiento consta de unos 42.000 prompts en ingles, combinando prompts reales y generados, etiquetados por LLM. No se especifica el numero de tokens totales de entrenamiento ni si se empleo RLHF o DPO, ya que la tarea es puramente discriminativa.

La innovacion destacable no esta en la arquitectura sino en el diseno de la decision: la etiqueta final no sale directamente del argmax, sino de una regla de umbrales definida en `cbx_config.json`. Si la puntuacion de `REASONING` supera un umbral, se asigna esa etiqueta; en caso contrario se elige la mayor de las otras tres. Se ofrecen tres puntos de operacion preconfigurados: `r95` (por defecto, calibrado para alcanzar un 95 % de recall de `REASONING` en validacion), `r90` y `argmax`. Esta calibracion responde a la asimetria de costes: enviar un problema de razonamiento a un modelo debil cuesta mas que lo contrario. Ademas, la truncacion de entradas largas conserva los primeros 384 tokens y los ultimos 128, lo que prioriza el inicio de la instruccion y el final de la consulta.

## Capacidades

- Clasificacion de un prompt en ingles en cuatro niveles de complejidad ordenados: `SIMPLE`, `MEDIUM`, `COMPLEX` y `REASONING`.
- Salida de probabilidades por etiqueta y bandera `strong` (verdadera desde `COMPLEX` en adelante) para enrutamiento binario fuerte/debil.
- Tres puntos de operacion seleccionables (`r95`, `r90`, `argmax`) para ajustar el equilibrio entre recall y precision de `REASONING`.
- Procesamiento por lotes: `classify()` acepta una lista de textos y devuelve una lista de resultados.
- Manejo de prompts largos con truncacion selectiva (primeros 384 + ultimos 128 tokens) y ampliable a 2.048 tokens via `max_len`.
- Ejecucion en CPU y GPU; latencia de unos 11 ms para 11 tokens y unos 100 ms para 512 tokens en CPU de 8 hilos en fp32.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo clasifica.

## Casos de uso

- Enrutamiento entre dos modelos en produccion: el clasificador se coloca delante de un gateway LLM y, segun la etiqueta, envia `COMPLEX` y `REASONING` a un modelo grande y `SIMPLE` y `MEDIUM` a uno pequeno. Con 68M parametros y decenas de milisegundos de latencia, el coste anadido es minimo frente al ahorro de tokens en el modelo caro.
- Control de costes en APIs de chat: integrar el router en un proxy tipo LiteLLM para decidir dinamicamente el modelo destino por peticion, usando el punto de operacion `r95` cuando el coste de un fallo de razonamiento sea alto.
- Filtrado previo de consultas triviales: detectar saludos, definiciones cortas o reescrituras de una linea (`SIMPLE`) para responderlas con reglas, cache o un modelo minimo sin invocar al LLM principal.
- Priorizacion de colas de inferencia: usar la etiqueta para asignar peticiones a colas con distinta prioridad o distintos limites de timeout, reservando capacidad GPU para `COMPLEX` y `REASONING`.
- Analitica de carga de trabajo: clasificar en lote un historico de prompts de usuarios para estimar que porcentaje de trafico es complejo o de razonamiento y dimensionar la infraestructura en consecuencia.
- Enrutamiento en agentes multi-paso: en un pipeline agentico, clasificar cada subtarea generada y decidir si se resuelve con el modelo local o se escala a un modelo de razonamiento, reduciendo el numero de llamadas caras.
- Sanity check de sistemas de routing propios: usar el modelo como referencia para comparar la politica de enrutamiento de un sistema existente frente a una clasificacion independiente.

## Benchmarks y rendimiento

Resultados publicados en la model card. El conjunto "CBX router test" contiene 1.173 prompts nunca vistos en entrenamiento, etiquetados a ciegas por tres LLM con un cuarto como arbitro (kappa de Cohen entre 0,61 y 0,64 entre los tres anotadores).

| Modelo | CBX router test (macro F1) | Generated challenge set (macro F1) | LiteLLM router cases (macro F1) |
|---|---:|---:|---:|
| cbx-llm-router-68M | 0,709 | 0,935 | 0,767 |
| 17M (misma familia) | 0,675 | 0,906 | 0,803 |

F1 por etiqueta en el CBX router test (modelo de 68M):

| Etiqueta | F1 |
|---|---:|
| `SIMPLE` | 0,57 |
| `MEDIUM` | 0,72 |
| `COMPLEX` | 0,69 |
| `REASONING` | 0,85 |

Puntos de operacion en el CBX router test (recall / precision de `REASONING` y porcentaje de textos no-`REASONING` enviados a esa etiqueta):

| Modelo | `r95` | `r90` |
|---|---:|---:|
| cbx-llm-router-68M | 0,91 / 0,80 / 6,4 % | 0,83 / 0,88 / 3,2 % |
| 17M (misma familia) | 0,88 / 0,77 / 7,5 % | 0,82 / 0,85 / 4,1 % |

Precision de la decision fuerte/debil (fuerte = `COMPLEX` o superior) en el CBX router test:

| Modelo | Precision |
|---|---:|
| cbx-llm-router-68M | 0,81 |
| 17M (misma familia) | 0,78 |
| Tamarillo/prompt-complexity-router-small | 0,72 |
| routellm/bert_gpt4_augmented | dato no disponible (truncado en la informacion proporcionada) |

## Requisitos de hardware

- VRAM estimada: unos 0,27 GB en fp32 para los 68,1M de parametros; el repositorio ocupa 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100) es sobredimensionado para esta carga.
- CPU: latencia de referencia de unos 11 ms para un texto de 11 tokens y unos 100 ms para 512 tokens con 8 hilos en fp32.
- Opciones de despliegue: libreria `transformers`, `text-embeddings-inference`, endpoints compatibles, y el wrapper propio `cbx_router` (`LLMRouter`) incluido en el repositorio.
- Throughput: no se publican cifras de throughput por lotes; la latencia por peticion en CPU indica que es viable para enrutamiento en linea de alto volumen con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CBX router test (macro F1) | Decision fuerte/debil | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cbx-llm-router-68M | 68,1M | 512 (hasta 2.048) | 0,709 | 0,81 | Apache 2.0 | Hugging Face |
| cbx-llm-router-17M | ~17M (no disponible exacto) | no disponible | 0,675 | 0,78 | no disponible | misma familia |
| Tamarillo/prompt-complexity-router-small | no disponible | no disponible | no disponible | 0,72 | no disponible | Hugging Face |
| routellm/bert_gpt4_augmented | no disponible | no disponible | no disponible | dato no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; los prompts en otros idiomas no estan cubiertos por el entrenamiento.
- Entrada de un unico turno: no modela conversaciones multi-turno ni historial.
- La truncacion por defecto a 512 tokens puede perder informacion en prompts largos; el modo de 2.048 tokens tiene mayor coste en CPU.
- El F1 de `SIMPLE` es bajo (0,57) y la confusion mas frecuente es entre `MEDIUM` y `COMPLEX`, un paso de diferencia en la escala ordenada.
- El recall de `REASONING` en el conjunto de test (0,91 con `r95`) es inferior al 0,95 de validacion, porque los prompts reales de razonamiento son mas dificiles de detectar.
- Los umbrales se calibraron sobre datos sinteticos y de validacion; en dominios muy distintos puede requerirse recalibracion.
- Es un clasificador, no un generador: no debe usarse para responder prompts ni como filtro de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la seccion "Intended use and disclaimer" antes de usar el modelo; conviene revisarla.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea que derive peticiones al modelo equivocado.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-llm-router-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
