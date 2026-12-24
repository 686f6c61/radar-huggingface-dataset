# emondev/shop-question-intent

## Resumen

Shop Question Intent es un clasificador de intenciones para preguntas enviadas a una tienda online. Lo publica el usuario emondev bajo licencia MIT y se distribuye en formato compatible con transformers.js. El modelo recibe un texto en ingles y devuelve una de once etiquetas: delivery, order_status, returns, payment, discount, stock, product, warranty, human o greeting.

Tecnicamente es un fine-tuning sobre el modelo de embeddings `thenlper/gte-small`, que se mantiene congelado. El clasificador entrenable ocupa solo 28 KB; junto con `gte-small`, el paquete completo ronda los 34 MB, lo que permite ejecutarlo en el navegador con cuantizacion q8 y sin backend dedicado. Con una precision declarada del 85% en 100 preguntas no vistas, su utilidad principal es el enrutado previo de conversaciones en soporte al cliente.

Es relevante ahora para equipos que quieren resolver intent classification de bajo coste y baja latencia en el propio cliente web, sin depender de un LLM generalista, siempre que asuman que el modelo es muy pequeno, solo entiende ingles y ha sido entrenado con datos generados por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ligero sobre encoder transformer `thenlper/gte-small` congelado |
| Parametros totales | No disponible (el clasificador ocupa 28 KB; `gte-small` ronda los 33-34 MB en conjunto) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada de `gte-small`, no declarada en la model card) |
| Tipos de cuantizacion | q8 (declarado en el ejemplo de inferencia en navegador con transformers.js) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No declarado de forma explicita; el ejemplo usa `feature-extraction` de transformers.js y un `model.json` propio del clasificador |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `thenlper/gte-small` (relacion `finetune`). El encoder base no se modifica: se usa para extraer embeddings con pooling de medias y normalizacion L2, y sobre esos vectores se aplica un clasificador muy pequeno de 28 KB entrenado para asignar una de las once categorias de intencion de compra. El autor no detalla la composicion exacta del clasificador ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre el dataset `emondev/online-shop-questions`, con 400 preguntas de entrenamiento y 100 preguntas de test. El autor comparo cuatro encoders base con validacion cruzada de 5 pliegues sobre las 400 preguntas de entrenamiento: `gte-small` (95,2%), `bge-small-en-v1.5` (94,5%), `all-MiniLM-L6-v2` (92,5%) y `multilingual-e5-small` (89,7%). No se menciona RLHF, DPO ni otra fase de alineacion. Tampoco se documentan datos de preentrenamiento propios del clasificador.

## Capacidades

- Clasificacion de intencion en once etiquetas: delivery, order_status, returns, payment, discount, stock, product, warranty, human y greeting.
- Generacion de probabilidades por etiqueta, lo que permite umbrales de confianza y devolver la segunda mejor opcion.
- Ejecucion en navegador mediante transformers.js con cuantizacion q8 y un modelo conjunto de unos 34 MB.
- Procesamiento de texto en ingles unicamente.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales.
- No es un modelo generativo: no redacta respuestas, solo etiqueta intenciones.

## Casos de uso

- Enrutado de tickets en soporte al cliente: clasificar cada mensaje entrante en una de las once categorias y enviarlo al equipo o flujo correcto (por ejemplo, devoluciones frente a incidencias de entrega), aprovechando que el modelo cabe en un bundle web.
- Clasificacion en el propio navegador de la tienda: integrar el modelo en el chat de ayuda para etiquetar la intencion del usuario antes de llamar a un backend, reduciendo el trafico y la latencia de red.
- Priorizacion de consultas: detectar la etiqueta "human" para escalar automaticamente a un agente cuando el usuario solicita atencion humana.
- Analitica de consultas de clientes: etiquetar grandes volumenes de preguntas historicas para medir la distribucion de intenciones y detectar picos en categorias como stock o warranty.
- Prefiltrado en pipelines de RAG: usar la intencion para seleccionar la base documental o el article de FAQ adecuado antes de recuperar contexto.
- Deteccion de baja confianza: con el umbral de 45% de confianza el autor reporta una precision del 92% en 89 de las 100 preguntas, lo que permite pedir aclaraciones al usuario en lugar de clasificar en firme.
- Prototipado rapido de chatbots de comercio electronico: validar una arquitectura de enrutado basada en intenciones con un modelo de 34 MB antes de invertir en uno mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, split de test):

| Metrica | Valor |
|---|---|
| Accuracy en "Online Shop Questions" (test, 100 preguntas) | 0,85 |
| Acierto en la primera o segunda prediccion | 92% |
| Acierto cuando la confianza es >= 45% (89 de 100 preguntas) | 92% |

Comparacion de encoders base con validacion cruzada de 5 pliegues sobre las 400 preguntas de entrenamiento:

| Modelo base | 5-fold check |
|---|---|
| gte-small (usado) | 95,2% |
| bge-small-en-v1.5 | 94,5% |
| all-MiniLM-L6-v2 | 92,5% |
| multilingual-e5-small | 89,7% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion practica; el paquete completo con `gte-small` en q8 ronda los 34 MB.
- Cabe en cualquier GPU consumer, en CPU y directamente en el navegador; no requiere GPU dedicada.
- Opciones de despliegue: transformers.js en navegador (documentado), y en servidor cualquier runtime que cargue modelos transformers con `feature-extraction` (por ejemplo, transformers con PyTorch o un servidor de embeddings como el usado en el space del autor).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Con un encoder de este tamano y textos cortos, se espera una inferencia del orden de milisegundos en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

El autor compara unicamente encoders base para la tarea de embedding; no proporciona comparacion con otros clasificadores de intenciones especificos.

| Modelo | Tipo | Tamano | Contexto | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shop-question-intent (este) | Clasificador sobre gte-small | 28 KB clasificador + ~34 MB encoder | No disponible | 85% en test de 100 preguntas | MIT | Hugging Face y navegador |
| bge-small-en-v1.5 | Encoder base alternativo | No disponible | No disponible | 94,5% en 5-fold del dataset del autor | No disponible | Hugging Face |
| all-MiniLM-L6-v2 | Encoder base alternativo | No disponible | No disponible | 92,5% en 5-fold del dataset del autor | No disponible | Hugging Face |
| multilingual-e5-small | Encoder base alternativo | No disponible | No disponible | 89,7% en 5-fold del dataset del autor | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las preguntas de entrenamiento y test se escribieron con ayuda de IA; el rendimiento sobre mensajes reales de clientes sera distinto.
- El conjunto de test tiene solo 100 preguntas: una pregunta equivocada representa un punto porcentual de accuracy.
- Solo procesa ingles. No hay soporte multilingue declarado.
- El autor recomienda anadir preguntas propias de la tienda antes de usarlo con clientes reales.
- El clasificador asigna una etiqueta pero no genera respuesta; cualquier uso conversacional requiere un componente adicional.
- Las metricas del model-index figuran como no verificadas (`verified: false`) y estan declaradas por el autor.
- La licencia MIT permite uso comercial, pero no se documentan los sesgos ni la composicion completa del dataset de entrenamiento.
- No se documentan el contexto maximo real, los hiperparametros de entrenamiento ni el formato exacto de los pesos, lo que complica reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emondev/shop-question-intent
- Space de demostracion (Ask the Shop): https://huggingface.co/spaces/emondev/ask-the-shop
- Dataset de entrenamiento: https://huggingface.co/datasets/emondev/online-shop-questions
- Modelo base: https://huggingface.co/thenlper/gte-small
