# AlekseyCalvin/UDpipe2-en-poetry-alBERT-onnx

## Resumen

UDpipe2-en-poetry-alBERT-onnx es un paquete de inferencia en formato ONNX de un modelo de análisis sintáctico y morfosintáctico para poesía en inglés, basado en la arquitectura UDpipe2 (tagger y parser de dependencias) y desarrollado por Aleksey Calvin Tsukanov. El modelo parte del checkpoint `English_all-ud-2.17-251125` de ÚFAL, entrenado sobre los 2,17 treebanks ingleses de Universal Dependencies 2.17, y le añade un adaptador afín afinado sobre poemas anotados manualmente y el corpus PoeTreeS.

La innovación principal es el emparejamiento del encoder con ALBERT-base-v2 en lugar del mBERT-base que usa habitualmente UDpipe2, un encoder notablemente más pequeño que, según el autor, alcanza una paridad cercana en rendimiento. El paquete exporta únicamente 8 bloques del transformer con cuantización INT8 (q8) en el encoder y en el clasificador de relaciones, y se distribuye con todos los activos necesarios para inferencia local en Node.js/TypeScript sin dependencias de Python ni de servicios externos.

Es relevante ahora porque demuestra que es posible desplegar anotación morfosintáctica de calidad sobre texto poético en entornos ligeros (onnxruntime-node o onnxruntime-web con WASM), un nicho donde los pipelines estándar de NLP entrenados en prosa rinden peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UDpipe2 (tagger/parser de dependencias) con encoder ALBERT-base-v2 truncado a 8 bloques, adaptador afín de entrada, GRU de caracteres, clasificador de relaciones post-MST |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas independientes de 510 piezas en el encoder; el núcleo de dependencias procesa la oración completa |
| Tipos de cuantizacion | INT8 (q8) en encoder y clasificador de relaciones, con DequantizeLinear estándar de ONNX y activaciones en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (encoder.onnx y clasificador de relaciones en q8); sin operadores ONNX personalizados |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura UDpipe2: un tagger y un parser de dependencias que combinan un encoder contextual con una GRU de caracteres y un clasificador de relaciones posterior al árbol de máxima abarcadura (MST). En esta variante el encoder es ALBERT-base-v2 (commit `8e2f239c5f8a2c0f253781ca60135db913e5c80c`), del que solo se exportan 8 bloques y las capas de características [5, 6, 7, 8]; los bloques posteriores y las cabezas de tarea/pooler se eliminan. El adaptador afín forma parte de `encoder.onnx`.

El entrenamiento parte del checkpoint original `English_all-ud-2.17-251125` de ÚFAL (entrenado sobre los 2,17 treebanks ingleses de UD 2.17). Durante el ajuste del adaptador se congelaron tanto el encoder original como los parámetros del parser; el adaptador se entrenó sobre una mezcla de EWT y un conjunto de poesía curado por el autor (subconjunto de PoeTreeS, su treebank en desarrollo y corpus suplementario PoeTree-en). La tokenización y los límites de oración no se infieren: se espera que el usuario los proporcione en formato CONLLU, y el modelo deriva únicamente dependencias básicas (sin EUD DEPS).

## Capacidades

- Anotación morfosintáctica completa: lema, UPOS, XPOS, FEATS, cabeza y relación de dependencia para cada palabra.
- Análisis de dependencias básicas sobre oraciones en inglés, incluyendo texto poético.
- Inferencia local en Node.js/TypeScript mediante onnxruntime-node 1.22.0, y ejecución vía onnxruntime-web con proveedor WASM (probado en Node sin diferencias de predicción respecto a ONNX nativo).
- Tokenizador incluido (Tokenizers.js 0.2.0, Apache-2.0) y decodificador de árbol en JavaScript.
- Procesamiento de oraciones largas mediante ventanas independientes de 510 piezas en el encoder, manteniendo la oración completa en el núcleo de dependencias.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento; es un modelo exclusivamente de parsing y etiquetado.

## Casos de uso

- Anotación de corpus poéticos para investigación lingüística: el modelo permite generar árboles de dependencias y etiquetas morfosintácticas sobre poemas en inglés, un dominio donde los parsers entrenados en prosa pierden precisión, con un paquete ONNX autónomo que no requiere Python.
- Construcción de treebanks especializados: útil para proyectos como PoeTreeS o LYRICAL, donde se necesita anotación automática previa a la revisión manual, gracias a los scores de acuerdo de anotación (LAS 86,010 en desarrollo y 88,164 en el conjunto de poesía revisada).
- Integración en pipelines web sin backend Python: al ejecutarse con onnxruntime-web y Tokenizers.js, puede embeberse en aplicaciones de navegador o en servicios Node.js para análisis sintáctico bajo demanda.
- Análisis estilístico y métrico asistido: la combinación de POS, FEATS y dependencias permite extraer patrones gramaticales (por ejemplo, estructuras de inversión o hipérbaton frecuentes en poesía) para estudios de estilo o herramientas educativas.
- Preprocesado para tareas posteriores de NLP sobre verso: los lemas y etiquetas UPOS/XPOS generados pueden alimentar sistemas de búsqueda, análisis de rima o clasificación de textos poéticos.
- Validación de anotaciones existentes: comparar las salidas del modelo con anotaciones humanas en formato CONLLU para detectar discrepancias en corpus en construcción, usando los archivos `manifest.json` y `node_validation.json` como controles.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| LAS | 86,010 | Desarrollo (formas y límites de oración preproporcionados) |
| UPOS | 96,318 | Desarrollo (formas y límites de oración preproporcionados) |
| LAS | 88,164 | Test separado de poesía revisada |

Los tests se realizaron sobre formas de palabra y límites de oración CONLLU preproporcionados, derivando solo dependencias básicas (sin EUD DEPS). Son puntuaciones de acuerdo de anotación en desarrollo; los detalles de límites de corpus y controles están en `manifest.json`, `node_validation.json` y `poetry_eval_results.json`. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está cuantizado a INT8 (q8) en encoder y clasificador, con activaciones en FP32, y el autor advierte que no garantiza ejecución fiable de activaciones INT8 ni un ahorro concreto de memoria en vivo.
- GPU recomendadas: no disponible; el diseño está orientado a ejecución local en CPU vía onnxruntime-node o WASM, con batch size 1.
- Cabe en GPU de consumo: no disponible; el paquete está pensado para despliegue ligero en Node.js, no se documentan requisitos de GPU.
- Opciones de despliegue: onnxruntime-node 1.22.0 (probado en Node con proveedor WASM sin diferencias respecto a ONNX nativo), onnxruntime-web con runtime inyectado; no se ha probado la entrega en navegador con bundlers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Encoder | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UDpipe2-en-poetry-alBERT-onnx | ALBERT-base-v2 (8 bloques, q8) | Ventanas de 510 piezas; oración completa en el núcleo | LAS 86,010 / UPOS 96,318 (dev); LAS 88,164 (poesía revisada) | no disponible | ONNX en Hugging Face |
| UDpipe2 English_all-ud-2.17-251125 (ÚFAL) | mBERT-base | no disponible | no disponible en la información proporcionada | no disponible | Modelo original de ÚFAL |
| Modelos UDpipe2 estándar para inglés | mBERT-base | no disponible | no disponible | no disponible | Distribución UDpipe2 de ÚFAL |

El autor afirma que ALBERT-base-v2, siendo un encoder mucho más pequeño que mBERT-base, alcanza una paridad cercana con el modelo original; no se proporcionan cifras del checkpoint base para verificar la comparación.

## Limitaciones y advertencias

- No infiere límites de oración ni expansión de tokens multi-palabra desde texto crudo: es necesario preservar la tokenización UD original (el tokenizador de UDpipe1 debería funcionar).
- Solo deriva dependencias básicas; no genera EUD DEPS.
- El encoder usa ventanas independientes de 510 piezas, por lo que el alcance contextual se reduce cerca de los límites de ventana; la ejecución de ventanas largas solo se ha probado como smoke test, sin garantías de precisión en poemas o textos largos.
- La cuantización INT8 no promete ejecución fiable de activaciones INT8 (depende del hardware) ni un ahorro específico de memoria en vivo.
- La entrega en navegador (UI/bundler) no ha sido probada; solo el proveedor WASM en Node.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial, así como la licencia y procedencia del encoder preentrenado registrada en `manifest.json`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de anotaciones erróneas en construcciones poéticas atípicas; los scores son de acuerdo de anotación en desarrollo, no de producción.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlekseyCalvin/UDpipe2-en-poetry-alBERT-onnx
- Resultados de evaluación en poesía: https://huggingface.co/AlekseyCalvin/UDpipe2-en-poetry-alBERT-onnx/blob/main/poetry_eval_results.json
- Encoder ALBERT-base-v2: https://huggingface.co/albert/albert-base-v2
- UDpipe2 (ÚFAL): https://ufal.mff.cuni.cz/udpipe/2
- Proyecto Universal Dependencies: https://universaldependencies.org/
- Perfil del autor: https://huggingface.co/AlekseyCalvin
- SilverAgePoets.com: https://www.silveragepoets.com/
- Dataset Universal Dependencies: https://huggingface.co/datasets/universal-dependencies/universal_dependencies
