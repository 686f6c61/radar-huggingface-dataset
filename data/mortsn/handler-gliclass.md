# mortsn/handler-gliclass

## Resumen

Handler-gliclass es un modelo de clasificación zero-shot derivado de knowledgator/gliclass-v4-edge, que a su vez se construye sobre microsoft/deberta-v3-large. Lo publica el usuario mortsn y su propósito es muy concreto: interpretar las órdenes habladas de los dos espías que el jugador controla en Handler, un videojuego en el que se guían misiones mediante diálogo. El modelo traduce lenguaje natural (las instrucciones del jugador) a una de las 25 opciones disponibles por pregunta, funcionando como un enrutador semántico dentro de la lógica del juego.

La relevancia de esta ficha no está en el modelo base, sino en el formato de despliegue: se distribuye como grafos ONNX ejecutables en el navegador con onnxruntime-web sobre WebGPU, con una variante de pesos de 8 bits (MatMulNBits, solo pesos, activaciones fp16) y los embeddings de palabras extraídos a un fichero aparte. Esto permite inferencia local en el cliente sin servidor, algo poco habitual en clasificadores zero-shot de este tamaño.

El repositorio ocupa 1,5 GB y la licencia es Apache 2.0. No se declaran idiomas soportados en la model card, aunque el modelo base DeBERTa-v3 está entrenado principalmente en inglés y el juego parece operar en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large como base, pipeline uni-encoder de GLiClass 0.1.22) |
| Parametros totales | no disponible (derivado de DeBERTa-v3-large, ~435 M en el base; el export cuantizado no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos 8 bits (MatMulNBits, weight-only) con activaciones fp16; export fp16 completo |
| Idiomas soportados | no disponible (base DeBERTa-v3 entrenado principalmente en ingles) |
| Licencia | Apache 2.0 (DeBERTa-v3: MIT) |
| Formato de pesos | ONNX (`model_q8f16.onnx`, `model_fp16.onnx`) + embeddings en binario (`embed_tokens_fp16.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GLiClass v4 Edge, un clasificador zero-shot basado en un encoder DeBERTa-v3-large. El pipeline es de tipo uni-encoder: se concatenan todas las opciones de una pregunta con el formato `<<LABEL>>clave: descripción`, se separan con `<<SEP>>` y a continuación se añaden las instrucciones de la pregunta y el estado del juego. La salida son logits calibrados para 25 slots de opción; para una pregunta con n opciones se conservan los n primeros y se aplica la temperatura de `calibration.json` mediante softmax(logits / T).

El ajuste fino se realizó sobre las órdenes habladas del juego Handler, por lo que el dominio de entrenamiento es estrecho: frases de mando dirigidas a dos espías en una misión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de una tarea de clasificación, lo habitual sería entrenamiento supervisado con pares pregunta-opción.

La innovación técnica destacable está en el empaquetado para el navegador: el grafo q8f16 elimina la capa de embeddings de palabras y recibe `inputs_embeds` (fp16, forma [batch, length, 1024]) junto a `input_ids`, con los embeddings consultados desde `embed_tokens_fp16.bin` (128.004 filas de 1024 valores fp16, fila = id de token). El grafo fp16 original solo acepta `input_ids`.

## Capacidades

- Clasificación zero-shot de texto en un conjunto cerrado de opciones por consulta (hasta 25 slots).
- Interpretación de órdenes en lenguaje natural dentro del dominio del juego Handler.
- Ejecución en navegador mediante onnxruntime-web sobre WebGPU, sin backend servidor.
- Inferencia con pesos de 8 bits y activaciones fp16 para reducir huella de memoria en cliente.
- Calibración de probabilidades mediante temperatura configurable.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de órdenes en videojuegos: el modelo recibe la frase del jugador y la instrucción de la pregunta, y devuelve la opción más probable entre las n disponibles; es exactamente el escenario para el que se entrenó.
- Diálogo con NPC controlados por el jugador: permite que dos espías respondan a mandatos hablados sin un servidor de inferencia, manteniendo la lógica del juego en el cliente.
- Clasificación zero-shot en el navegador para formularios o asistentes ligeros: el pipeline uni-encoder admite definir opciones en tiempo de ejecución, útil para menús dinámicos.
- Prototipado de interfaces de voz: combinado con Web Speech API, puede mapear transcripciones a acciones del juego con latencia local.
- Filtrado de intenciones en dominios acotados: con un conjunto de etiquetas bien definido y calibración ajustada, sirve para descartar entradas fuera de guion.
- Demostraciones de inferencia ONNX en WebGPU: el par de grafos q8f16/fp16 y el fichero de embeddings sirven como referencia para empaquetar clasificadores en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,5 GB y el grafo q8f16 con embeddings fp16 separados sugiere una huella en el orden de cientos de MB a ~1 GB en memoria del navegador.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (el modelo está pensado para ejecución cliente, no para A100/H100).
- Cabe en GPU de consumo: sí, al ser un encoder de ~435 M de parámetros cuantizado a 8 bits; también puede ejecutarse en GPUs integradas compatibles con WebGPU.
- Opciones de despliegue: onnxruntime-web sobre WebGPU (diseño previsto); los grafos ONNX también pueden cargarse con onnxruntime en Python u otros runtimes compatibles.
- Latencia y throughput: no disponibles; la model card indica una ejecución por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mortsn/handler-gliclass | no disponible (~435 M base) | no disponible | Clasificacion zero-shot en navegador | Apache 2.0 | Hugging Face (ONNX) |
| knowledgator/gliclass-v4-edge | no disponible | no disponible | Clasificacion zero-shot | Apache 2.0 | Hugging Face |
| microsoft/deberta-v3-large | ~435 M | 512 tokens (estandar en DeBERTa-v3) | Encoder general | MIT | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre las órdenes de un juego concreto; su rendimiento fuera de ese vocabulario y esas 25 opciones no está validado.
- Sin datos de benchmarks ni de evaluación publicados; no hay evidencia cuantitativa de precisión.
- Idiomas no declarados; el base DeBERTa-v3 está orientado al inglés, por lo que el uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en el sentido de asignar una opción aunque la entrada no corresponda a ninguna; la calibración por temperatura mitiga pero no elimina este comportamiento.
- El grafo q8f16 requiere gestionar manualmente `inputs_embeds` y el fichero `embed_tokens_fp16.bin`; un uso incorrecto de los ids de token produce salidas inválidas.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a Knowledgator y a Microsoft (MIT para DeBERTa-v3).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin comunidad ni soporte, con riesgo de abandono.

## Enlaces

- Hugging Face: https://huggingface.co/mortsn/handler-gliclass
- Modelo base: https://huggingface.co/knowledgator/gliclass-v4-edge
- Base de DeBERTa-v3: https://huggingface.co/microsoft/deberta-v3-large
