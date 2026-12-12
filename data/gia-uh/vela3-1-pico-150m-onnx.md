# gia-uh/vela3.1-pico-150m-ONNX

## Resumen

Vela 3.1 pico 150M — ONNX decisions es la exportacion ONNX de la ruta de decision del modelo `vllm-sr/vela3.1-pico-150m`, el miembro mas pequeno de la familia Vela 3.1 desarrollada por vLLM Semantic Router / KR Labs. No es un modelo generativo: recibe un estado (texto de contexto) y un conjunto de opciones etiquetadas, y devuelve una distribucion de probabilidad sobre esas opciones en una sola pasada de encoder. Con 153M parametros y una cola de decision ligera, esta pensado para tomar decisiones tipadas (eleccion entre alternativas y preguntas si/no) con latencia de decenas de milisegundos en CPU.

El modelo base emplea una arquitectura UltraBERT-150M como backbone encoder y anade una cabeza de lectura tipo cosine/MLP que puntua cada opcion a partir de posiciones marcadas en la secuencia (`[Q]`, `[O]`, `[SEG_user]`). Esta exportacion concreta, realizada por GIA-UH / decision-toolkit, publica dos variantes: un grafo fp32 fusionado de 588 MB y un layout int8 dividido (encoder + cabeza) de 211 MB, con paridad verificada frente a PyTorch.

Su relevancia practica esta en el enrutamiento y la clasificacion de bajo coste: permite sustituir heuristicas o clasificadores ad hoc por un unico modelo multilingue (15 idiomas) que devuelve decisiones calibradas y tipadas, integrable via ONNX Runtime en pipelines de produccion sin GPU. La licencia Apache-2.0 y el contexto de hasta 32.768 tokens lo hacen adecuado para entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltraBERT-150M (encoder transformer) + cabeza de decision (cosine/MLP) exportada a ONNX |
| Parametros totales | 153M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (el adaptador lanza error si se supera) |
| Tipos de cuantizacion | int8 (encoder del paquete fuente) y fp32; fp16 descartado por perdida de paridad |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, hu, ru, ar, hi, ja, ko, zh (15) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); tokenizer.json; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un encoder UltraBERT-150M con tokenizer de 49.160 entradas. La ruta de decision representa cada peticion como una secuencia con marcadores estructurales: `[BOS] [Q] instructions [O] opt0 [O] opt1 … [SEP_SCHEMA] [SEG_user] state [EOS]`. El encoder produce estados ocultos de dimension 768 y la cabeza de decision lee las posiciones de los marcadores `[Q]` y `[O]`, junto con el span `[SEG_user] … state` delimitado por `pool_start`/`pool_end`, para emitir un logit por opcion. Una pregunta si/no (`noul`) se modela como una eleccion de dos opciones `{no, yes}`.

La exportacion distingue dos layouts. El fp32 es un unico grafo fusionado que recibe `input_ids`, `attention_mask`, `q_pos`, `opt_pos`, `opt_mask`, `pool_start` y `pool_end`, y devuelve `logits`. El int8 conserva dos grafos: el encoder int8 del paquete fuente (`encoder_q8_xdown.onnx`, entrada `input_ids`/`attention_mask`, salida `hidden`) y una cabeza exportada de 6,8 MB. La paridad se verifico contra PyTorch: error maximo de logit de 2,4e-6 en fp32 y 5/5 coincidencias de argmax en int8 sobre cinco peticiones (soporte, vuelo, tecnica, inyeccion de prompt y reembolso en espanol). El fp16 se probo y se descarto porque desplazaba probabilidades hasta 0,89.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Decision tipada entre opciones etiquetadas (choice): devuelve una distribucion de probabilidad sobre las alternativas dadas, sin generar texto.
- Preguntas si/no (noul): decision binaria modelada como eleccion `{no, yes}`.
- Clasificacion de texto y enrutamiento de intenciones en una sola pasada de encoder.
- Multilingue en 15 idiomas (europeos, arabe, hindi, japones, coreano y chino).
- Manejo de contexto largo de hasta 32.768 tokens para estados extensos.
- Inferencia en CPU con latencia de decenas de milisegundos (69,2 ms p50 en int8, 98,0 ms p50 en fp32 sobre i7-13620H).
- No soporta tool calling, agentes multi-paso, generacion de texto, vision ni audio; no es un modelo de razonamiento ni de chat.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: dado el mensaje del usuario como estado y un conjunto de intenciones como opciones, el modelo devuelve la intencion mas probable con su probabilidad, permitiendo derivar la conversacion al flujo adecuado sin un LLM generativo.
- Clasificacion de tickets de soporte: usar preguntas choice (por ejemplo, categoria del problema) y noul (por ejemplo, si requiere respuesta urgente) en una sola llamada de `decide`, aprovechando el ejemplo de la model card sobre un cargo duplicado.
- Filtrado de inyeccion de prompt: el modelo se evaluo en un caso de prompt injection dentro del conjunto de paridad, por lo que puede emplearse como clasificador previo que marque entradas sospechosas antes de llegar a un modelo mayor.
- Moderacion y triaje de contenido: decidir entre categorias de politica con opciones etiquetadas, beneficiandose de la calibracion del variante fp32 cuando las probabilidades importan.
- Enrutamiento multilingue en produccion: al cubrir 15 idiomas, un mismo despliegue ONNX puede clasificar peticiones en espanol, aleman, japones o arabe sin modelos separados por idioma.
- Pre-filtro barato delante de un LLM: decidir si una consulta requiere un modelo grande o puede resolverse con reglas o respuestas cacheadas, reduciendo coste y latencia en pipelines con GPU limitada.
- Extraccion de decisiones en sistemas de formularios o asistentes de voz: mapear la transcripcion a opciones predefinidas (confirmar, cancelar, cambiar) con latencia inferior a 100 ms en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento publicados son de latencia y paridad:

| Medicion | int8 (encoder + cabeza) | fp32 (grafo fusionado) |
|---|---|---|
| Tamano en disco | 211 MB | 588 MB |
| Latencia CPU p50 | 69,2 ms | 98,0 ms |
| Entorno de medida | ONNX Runtime 1.31.0, Intel Core i7-13620H, 4 hilos, sesiones calientes | mismo entorno |
| Paridad con PyTorch | 5/5 argmax; desvio maximo de probabilidad 0,178 (caso en espanol) | error maximo de logit 2,4e-6; eleccion `refund` con 0,9972 |

El paquete fuente reporta 250 ms por decision en su propio runtime para el encoder int8.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU via ONNX Runtime.
- Memoria RAM estimada: en torno a 0,5-1 GB para el variante int8 y 1-1,5 GB para fp32, incluyendo el runtime.
- GPU recomendadas: no aplica de forma nativa; puede ejecutarse en GPU con el execution provider de CUDA de ONNX Runtime, pero no hay datos publicados de throughput en GPU.
- Cabe en cualquier equipo consumer: la medida de referencia usa un Intel Core i7-13620H (CPU de portatil) con 4 hilos.
- Opciones de despliegue: ONNX Runtime (1.31.0 probado), con el paquete `decision-toolkit` como adaptador de alto nivel; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 69,2 ms p50 en int8 y 98,0 ms p50 en fp32 en el hardware de referencia; throughput no publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `vllm-sr/vela3.1-pico-150m` es la alternativa directa en PyTorch, y el resto de la familia Vela 3.1 incluye adaptadores de span y router que esta exportacion no cubre. No hay comparativa publicada frente a clasificadores encoder como DeBERTa o XLM-R en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vela3.1-pico-150m-ONNX (este) | 153M | 32.768 | Apache-2.0 | ONNX | Solo ruta de decision |
| vllm-sr/vela3.1-pico-150m | 153M | 32.768 | Apache-2.0 | PyTorch | Incluye adaptadores span y router |
| Otros clasificadores encoder | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- Solo decisiones: no genera texto, no razona y no mantiene conversaciones; devuelve una distribucion sobre las opciones que se le pasan.
- Los adaptadores de span y router del paquete fuente no forman parte de esta exportacion.
- Limite estricto de 32.768 tokens; el adaptador lanza una excepcion si se supera.
- El encoder int8 puede desplazar probabilidades hasta 0,18 en entradas multilingues; usar fp32 cuando la calibracion importe mas que el tamano.
- El benchmark del modelo fuente es English-first; la calidad multilingue varia y el mayor desvio observado en paridad fue precisamente en un caso en espanol.
- fp16 no esta disponible por perdida de paridad (hasta 0,89 de desplazamiento en probabilidades).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: una opcion mal definida o ambigua puede recibir alta probabilidad.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un clasificador, hereda los sesgos de los datos de entrenamiento del modelo base, no detallados.
- Licencia Apache-2.0 permite uso comercial; conservar los avisos de `NOTICE` y `provenance.json` por la atribucion a vLLM Semantic Router / KR Labs y a UltraBERT-150M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gia-uh/vela3.1-pico-150m-ONNX
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- Repositorio de conversion: carpeta `conversion/` dentro del repositorio del modelo
- Paquete `decision-toolkit`: referenciado en la model card, sin URL publicada en la informacion disponible
- Paper, blog o demo: no disponible
