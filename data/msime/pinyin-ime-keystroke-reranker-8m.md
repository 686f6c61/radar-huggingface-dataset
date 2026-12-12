# msime/pinyin-ime-keystroke-reranker-8M

## Resumen

`pinyin-ime-keystroke-reranker-8M` es un modelo de lenguaje a nivel de caracter de 7,96 millones de parametros desarrollado por el proyecto `msime` (metasequoiaime) para una tarea muy concreta: reordenar los candidatos que un motor de entrada de pinyin chino ya ha generado, en cada pulsacion de tecla. No es un decodificador de pinyin: recibe una lista de candidatos ya construida por el motor y decide cual de ellos encaja mejor con el contexto previo. Esta pensado para telefonos antiguos y dispositivos con recursos limitados.

La version publicada es la segunda (`rerank-v2`), que parte de la primera y se especializa en contexto de chat: el modelo aprende a usar como contexto las ultimas lineas que el mismo usuario ha enviado, algo que la v1 no habia visto durante el entrenamiento. Se distribuye como un grafo ONNX Runtime en formato ORT con pesos cuantizados a uint8, ocupando 8,2 MB, acompanado de dos ficheros JSON de configuracion.

Su relevancia radica en la eficiencia: 7,96M de parametros, inferencia por pulsacion en menos de 10 ms en el peor dispositivo medido, y una mejora medible en la tasa de acierto del primer candidato en pantalla respecto a la version anterior y a modelos mas pequenos (4,25M) o mas grandes (24,9M) de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador a nivel de caracter (6 capas, 256 de anchura segun nomenclatura `6x256`), con cache de clave/valor y mascara de visibilidad; exportado como grafo ONNX Runtime |
| Parametros totales | 7,96M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres (`context_chars` en `model.json`) |
| Tipos de cuantizacion | Pesos uint8 (cuantizacion dinamica); no se publican otros formatos |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime `.ort` (grafo optimizado, 8.220.336 bytes) mas `model.json`, `vocab.json` y `required_operators_and_types.config` |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador a nivel de caracter con 6 capas y anchura 256, entrenado como modelo de lenguaje autorregresivo. En inferencia se exporta como el grafo `lm_step` (definido en `neural/choice/model.py` y exportado con `neural/choice/export_step.py`), que mantiene cache de clave/valor (`cache_k`, `cache_v`), cache de estados ocultos (`cache_h`) y un vector de normalizacion (`cache_z`). El modelo es auto-normalizado: la prediccion de cada caracter candidato se obtiene con un unico producto escalar, sin softmax sobre todo el vocabulario, lo que reduce el coste por candidato.

El entrenamiento se realizo sobre corpus de texto chino (allenai/c4, HuggingFaceFW/fineweb-2 y silver/lccc segun los metadatos) y se continuo desde la v1 con 1.352 segmentos sinteticos de chat de un solo hablante generados por DeepSeek `deepseek-v4-pro`, con 39.410 pools de candidatos puntuados por un modelo profesor de 9B. Para evitar la degradacion en evaluaciones generales, el modelo final es una interpolacion de pesos con la v1 al 50 % (con el 70 % de pesos nuevos, la metrica ctx-v1 con contexto no alcanzaba el 90 %). Los ficheros `vocab.json` y `required_operators_and_types.config` son identicos byte a byte a los de la v1, por lo que el modelo puede sustituir a la v1 sin cambios en el host.

## Capacidades

- Puntuacion y reordenacion de candidatos de entrada pinyin a nivel de caracter, en cada pulsacion de tecla.
- Uso de contexto conversacional: aprovecha hasta 64 caracteres previos, incluyendo multiples mensajes de chat separados por saltos de linea.
- Prediccion incremental con cache: solo procesa los prefijos de candidatos que aun no estan en cache; el ultimo caracter de cada candidato nunca se procesa.
- Manejo de caracteres fuera de vocabulario mediante mapeo a `unk`, y de inicio de secuencia mediante `bos`.
- Inferencia determinista entre CPUs con y sin extension I8MM (gracias al uso de pesos uint8 en lugar de int8).
- No realiza decodificacion de pinyin: no convierte una cadena de pinyin en caracteres chinos.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue limitado al chino.

## Casos de uso

- Teclados pinyin en telefonos de gama baja: el modelo cabe en 8,2 MB y mantiene la latencia por pulsacion por debajo de 10 ms en el dispositivo mas lento medido, por lo que es adecuado para telefonos antiguos donde un modelo mayor no cumpliria el presupuesto de tiempo.
- Reordenacion en conversaciones de chat: al usar como contexto los mensajes previos del mismo usuario, mejora la eleccion del primer candidato en pantalla en chats de una sola persona (85,5 % frente a 83,3 % de la v1 en la evaluacion MSIME con contexto).
- Integracion en motores de entrada existentes: el host puede cargar primero el modelo de 25M y degradar a este si una pagina de inferencia supera 10 ms, manteniendo la experiencia en dispositivos lentos.
- Correccion de ambiguedades por contexto corto: con contexto previo como "妈", el modelo elige candidatos coherentes con la frase en lugar de opciones que solo encajan por fonetica.
- Despliegue embebido con ONNX Runtime recortado: al usar solo 27 operadores entre los dos modelos de la familia, se puede compilar un runtime estatico de aproximadamente 1,5 MB, adecuado para aplicaciones moviles con restricciones de tamano.
- Evaluacion y regression testing de motores IME: el script `export_step.py --golden` genera `golden.jsonl` con candidatos y puntuaciones por pulsacion, reutilizable como suite de pruebas del runtime.

## Benchmarks y rendimiento

Resultados de la evaluacion `eval/sentences-ctx-v1` (6.317 casos, candidatos recogidos de un IME real, criterio: elegir el candidato correcto del pool):

| Modelo | Con contexto (5.468) | Sin contexto (849) |
|---|---|---|
| pinyin-ime-keystroke-reranker-25M | 91,4 % (4.997) | 82,7 % (702) |
| pinyin-ime-keystroke-reranker-8M (este) | 90,1 % (4.929) | 83,0 % (705) |
| pinyin-ime-keystroke-reranker-8M v1 | 90,4 % | 83,0 % |
| pinyin-ime-reranker-4M | 79,5 % | 76,1 % |

Resultados en el conjunto MSIME (mismo motor y recursos, pool de 32 candidatos, correccion pinyin activada, criterio: primer candidato tras pulsar espacio):

| Prueba | v1 | v2 (este) |
|---|---|---|
| MSIME chat de una persona con contexto (330 segmentos) | 83,3 % | 85,5 % |
| MSIME chat sin contexto (330 segmentos) | 82,7 % | 84,8 % |
| MSIME sentences, cuatro conjuntos (1.580 frases) | 84,5 % | 83,8 % |
| ctx-v1 con contexto (5.468) | 90,4 % | 90,1 % |
| ctx-v1 sin contexto (849) | 83,0 % | 83,0 % |

Prueba en el IME real sobre macOS, 220 segmentos de chat, 143 ms por pulsacion, correccion activada: v1 85,0 % (MSIME c70b16174f), v2 87,3 % (MSIME develop 7b3d59dad2, con correccion adicional de comparacion "caracter + coma" al inicio de frase); el autor advierte que los motores no son el mismo build y la diferencia no es atribuible solo al modelo.

Latencia p95 por pulsacion medida en el runtime real de MSIME (643 casos, unas 8.100 pulsaciones, dos rondas): los datos de la tabla de latencia estan truncados en la informacion disponible; solo se confirma que en el dispositivo mas lento medido este modelo mantiene la pulsacion dentro del presupuesto de 10 ms, mientras que el modelo de 4,25M se usa como referencia comparativa.

## Requisitos de hardware

- VRAM/RAM: el fichero de pesos ocupa 8,2 MB; la cache de clave/valor y estados ocultos anaden un consumo adicional pequeno no cuantificado en la informacion disponible.
- GPU: no requiere GPU; el grafo esta optimizado para CPU mediante ONNX Runtime.
- CPU: funciona en telefonos antiguos; el autor lo selecciona automaticamente cuando una pagina de inferencia supera 10 ms en el dispositivo.
- Cabe en cualquier GPU de consumo, aunque no es su objetivo; el despliegue tipico es CPU en movil.
- Opciones de despliegue: ONNX Runtime, incluyendo builds recortados con `--include_ops_by_config` y `--enable_reduced_operator_type_support` a partir de `required_operators_and_types.config` (runtime estatico de aproximadamente 1,5 MB con los 27 operadores de la familia).
- Latencia: por debajo de 10 ms por pulsacion en el dispositivo mas lento medido; 143 ms por pulsacion en la prueba automatizada sobre macOS (incluye el resto del pipeline del IME, no solo el modelo).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Fichero (uint8) | ctx-v1 con contexto | ctx-v1 sin contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pinyin-ime-keystroke-reranker-8M (este) | 7,96M | 8,2 MB | 90,1 % | 83,0 % | Apache-2.0 | Hugging Face + GitHub release `rerank-v2` |
| pinyin-ime-keystroke-reranker-25M | 24,9M | 30,8 MB | 91,4 % | 82,7 % | no disponible en la informacion | Hugging Face |
| pinyin-ime-reranker-4M | 4,25M | no disponible | 79,5 % | 76,1 % | no disponible en la informacion | Hugging Face + GitHub release `model-v1` |

El modelo de 25M obtiene mejor resultado con contexto pero peor sin contexto y ocupa casi cuatro veces mas; el de 4M es claramente inferior en ambas metricas. La eleccion entre 8M y 25M es por velocidad del dispositivo, no por calidad.

## Limitaciones y advertencias

- No decodifica pinyin: alimentarlo con una cadena de pinyin no produce texto chino; solo puntua candidatos ya generados.
- Solo soporta chino; no hay capacidades multilingues.
- Ventana de contexto de 64 caracteres, insuficiente para documentos largos.
- Ligera regresion respecto a la v1 en el conjunto MSIME sentences (83,8 % frente a 84,5 %, diferencia no significativa, p = 0,13) y en ctx-v1 con contexto (90,1 % frente a 90,4 %).
- El entrenamiento con chat sintetico generado por un modelo profesor introduce dependencia de la calidad y los sesgos de ese profesor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de eleccion incorrecta de candidato cuando el contexto es ambiguo o poco representativo.
- Los pesos uint8 se eligieron para garantizar resultados identicos entre CPUs con y sin I8MM; usar int8 puede producir elecciones distintas segun la CPU.
- El fichero NOTICE con la atribucion del corpus debe acompanar a los pesos.
- No sustituye a `sentence-model.safetensors` del crate `chinese-ime-lm`; la API de llamada es distinta.
- Uso comercial permitido por Apache-2.0, manteniendo el aviso de licencia y la atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msime/pinyin-ime-keystroke-reranker-8M
- Modelo hermano de 25M: https://huggingface.co/msime/pinyin-ime-keystroke-reranker-25M
- Modelo de frases de 4M: https://huggingface.co/msime/pinyin-ime-reranker-4M
- Repositorio de entrenamiento y evaluacion: https://github.com/metasequoiaime/chinese-ime-lm
- Release `rerank-v2`: https://github.com/metasequoiaime/chinese-ime-lm/releases/tag/rerank-v2
- Release `rerank-v1`: https://github.com/metasequoiaime/chinese-ime-lm/releases/tag/rerank-v1
- Documentacion del modelo de eleccion: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/choice-model.md
- Mediciones comparativas: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/measurements.md
- Conjunto de evaluacion: https://github.com/metasequoiaime/chinese-ime-lm/tree/main/eval/sentences-ctx-v1
- Resultados de evaluacion: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/eval/sentences-ctx-v1/results.json
- Codigo del modelo: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/model.py
- Script de exportacion: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/export_step.py
- Crate de Rust `chinese-ime-lm`: https://crates.io/crates/chinese-ime-lm
