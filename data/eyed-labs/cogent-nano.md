# eyed-labs/cogent-nano

## Resumen

Cogent-Nano es un modelo encoder de tipo ModernBERT disenado especificamente para resolver decisiones de multiples preguntas con tipado. Lo desarrolla eyed-labs (con pesos publicados tambien bajo el espacio glim-oss) y su proposito no es la generacion de texto libre, sino tomar un estado (texto plano o JSON) y un conjunto de preguntas tipadas sobre ese estado, devolviendo una distribucion de probabilidad sobre las opciones de cada pregunta. El modelo codifica el estado una sola vez y lo comparte entre todas las preguntas, lo que reduce el coste computacional en escenarios con muchas consultas sobre el mismo contexto.

Con 31,9 millones de parametros en el backbone y un cabezal lector de menos de 1 millon, Cogent-Nano es la variante mas pequena de una familia de cuatro modelos (Nano, Small, Base, Large). Su interes practico radica en que esta pensado para ejecutarse en CPU, con un formato bf16 por defecto y una copia fp32 para CPUs sin soporte nativo de bfloat16, lo que lo hace adecuado para entornos de produccion sin GPU.

La arquitectura emplea una mascara de atencion en arbol que garantiza una propiedad notable: una pregunta formulada de forma aislada recibe la misma respuesta que si se formula junto a otras, en cualquier orden, salvo por redondeo numerico. Esta invariancia es estructural, no aprendida, lo que aporta previsibilidad en pipelines de decision automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo ModernBERT (10 capas, hidden size 384, 6 cabezas de atencion) con mascara de atencion en arbol y cabezal lector con cross-attention |
| Parametros totales | 31.883.136 (backbone 31,9M; cabezal lector <1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (incluyendo `[CLS]` y `[SEP]`); pregunta: 512 tokens; opcion: 128 tokens. Sin limite en numero de preguntas u opciones |
| Tipos de cuantizacion | bf16 (por defecto) y fp32; no se documentan otros formatos como GGUF o int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (backbone en `model.safetensors`; cabezal en `head.safetensors` en float32 en todos los formatos) |

## Arquitectura y entrenamiento

Cogent-Nano es un encoder ModernBERT de 10 capas con tamano oculto 384 y 6 cabezas de atencion, ejecutado bajo una mascara de atencion en arbol. Una peticion se representa como una unica secuencia de tokens: primero el estado, despues cada pregunta seguida de sus opciones. El estado solo se atiende a si mismo, por lo que se codifica una vez y se comparte entre todas las preguntas de la peticion. Cada pregunta lee el estado y a si misma; cada opcion lee el estado, su propia pregunta y a si misma, nunca otras opciones ni otras preguntas. El cabezal lector agrupa los tokens de cada opcion en un vector, lo hace leer el estado agrupado mediante dos capas de cross-attention y emite un logit por opcion; un softmax sobre las opciones de cada pregunta produce las probabilidades.

El backbone desciende del encoder publico de reranking Ettin de este tamano (`cross-encoder/ettin-reranker-32m-v1`), de licencia Apache-2.0. La model card indica que el metodo de entrenamiento se describe en un paper pendiente de publicacion, por lo que no se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La invariancia respecto al orden y agrupacion de preguntas es una propiedad de la arquitectura, exacta en aritmetica exacta; en fp32 la mayor distancia de variacion total medida en la familia es de 2,5e-6.

## Capacidades

- Clasificacion de texto con tipado de decisiones: devuelve una distribucion de probabilidad sobre las opciones de cada pregunta.
- Tres tipos de pregunta: `choice` (elegir entre opciones con ids arbitrarios), `score` (valorar en una escala ordenada) y `noul` (afirmacion si/no con opciones `false`/`true`).
- Procesamiento de estado en texto plano o JSON: cualquier valor JSON se serializa a texto y es lo que lee el modelo.
- Multiples preguntas por peticion con estado compartido, sin limite en el numero de preguntas ni de opciones.
- Descripciones opcionales por opcion: el id y la descripcion de una opcion son todo lo que el modelo lee sobre ella.
- Invariancia exacta al orden y a la agrupacion de preguntas (propiedad arquitectonica).
- Ejecucion en CPU, sin necesidad de GPU.
- No soporta generacion de texto libre, tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Enrutamiento de trazas de agentes: dado un estado JSON con la tarea y la ultima accion, decidir entre `continue`, `human_review` o `stop` mediante una pregunta `choice`, tal como muestra el ejemplo de la model card.
- Moderacion y revision de contenido: formular varias preguntas `noul` sobre un texto (por ejemplo, si requiere revision humana o si contiene datos sensibles) y usar las probabilidades como umbral de escalado.
- Clasificacion de tickets de soporte: combinar preguntas `choice` sobre categoria y `score` sobre urgencia en una sola peticion, aprovechando que el estado se codifica una vez.
- Evaluacion de calidad en pipelines de datos: puntuar muestras generadas con preguntas `score` ordenadas para filtrar por umbral antes de entrenar o publicar.
- Decisiones de negocio automatizadas: dado un estado con metricas o un registro de transaccion, obtener probabilidades sobre acciones posibles y derivar reglas de actuacion.
- Anotacion asistida para humanos: generar probabilidades por opcion que un revisor humano confirme, reduciendo el coste de etiquetado en tareas de clasificacion multiple.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un modelo de 32M de parametros, encaja en servicios de baja latencia y bajo coste donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. El backbone en bf16 ocupa 63,8 MB y la carpeta completa 70,3 MB; en fp32 el backbone ocupa 127,5 MB y la carpeta 134,1 MB.
- GPU: no se documentan requisitos ni recomendaciones de GPU; el modelo no esta pensado para aceleracion grafica.
- CPU: el formato bf16 requiere una CPU con `avx512_bf16`. En CPUs sin esa extension las respuestas difieren ligeramente y la ejecucion es lenta; en ese caso debe usarse la carpeta `fp32`. La funcion `cogent.cpu_has_bf16()` indica si la CPU soporta bf16, y `dtype="auto"` carga automaticamente la copia fp32 con un aviso.
- Despliegue: paquete `cogent` (repositorio `glim-oss/cogent-infer`), que requiere Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. El modelo no funciona solo con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Nano | 31,9M | Estado 2.048, pregunta 512, opcion 128 | Decisiones multi-pregunta tipadas | GPL-3.0 | Hugging Face + paquete `cogent` |
| Cogent-Small | no disponible | no disponible | Decisiones multi-pregunta tipadas | no disponible | `glim-oss/cogent-small` |
| Cogent-Base | no disponible | no disponible | Decisiones multi-pregunta tipadas | no disponible | `glim-oss/cogent-base` |
| Cogent-Large | no disponible | no disponible | Decisiones multi-pregunta tipadas | no disponible | `glim-oss/cogent-large` |
| Ettin reranker 32M v1 | ~32M | no disponible | Reranking de pares | Apache-2.0 | Hugging Face (`cross-encoder/ettin-reranker-32m-v1`) |

Las tres variantes mayores de la familia Cogent se mencionan en la model card, pero no se detallan sus especificaciones. El modelo base Ettin es un reranker de proposito general, no un modelo de decisiones tipadas, por lo que la comparacion es solo de tamano y origen del backbone.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- No es un modelo generativo: no produce texto, solo probabilidades sobre opciones predefinidas.
- Los datos de estado, pregunta y opcion se truncan por la derecha si superan los limites de 2.048, 512 y 128 tokens respectivamente, lo que puede perder informacion relevante.
- El formato bf16 requiere `avx512_bf16`; en otras CPUs su uso degrada la fidelidad y la velocidad, y debe preferirse fp32.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion; conviene revisar su compatibilidad con el producto antes de integrarlo.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez; al ser un clasificador, el riesgo principal es la calibracion de las probabilidades, no la invencion de contenido.
- No se dispone de paper publicado ni de resultados de benchmarks, lo que limita la validacion independiente del rendimiento.
- El modelo no funciona con `transformers` de forma aislada; requiere el paquete `cogent`, lo que anade una dependencia especifica al stack de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyed-labs/cogent-nano
- Codigo de inferencia: https://github.com/glim-oss/cogent-infer
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
- Variantes de la familia: https://huggingface.co/glim-oss/cogent-small, https://huggingface.co/glim-oss/cogent-base, https://huggingface.co/glim-oss/cogent-large
- Paper: pendiente de publicacion segun la model card (no disponible)
