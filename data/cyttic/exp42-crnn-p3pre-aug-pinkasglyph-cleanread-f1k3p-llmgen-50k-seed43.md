# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43`, publicado por el usuario `cyttic`, es un reconocedor de texto manuscrito (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. Forma parte del "Pinkas pilot (exp42)", una serie de experimentos orientados al reconocimiento de texto en documentos manuscritos del dataset Pinkas (texto hebreo historico). El modelo se entrena desde cero (pretrain from scratch) sobre un conjunto sintetico de 50.000 muestras denominado `cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k`, con aumentacion de datos activada en tiempo de entrenamiento.

Con 5.329.926 parametros, el modelo esta disenado para tareas de lectura de lineas manuscritas en alfabeto hebreo, no para generacion de texto libre. Es relevante como referencia tecnica para quienes investigan HTR sobre documentos historicos, ya que publica metricas concretas de desarrollo (CER 0,2357 y WER 0,7004 sobre 3 paginas y 108 lineas) y libera artefactos reproducibles (pesos, `results.json`, predicciones y log de entrenamiento) bajo licencia MIT.

El modelo no es un LLM conversacional pese a la presencia de "llmgen" en el identificador del conjunto de datos sintetico; el identificador hace referencia a la generacion sintetica de datos, mientras que la arquitectura es un lector CRNN con salida CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre glifos manuscritos en hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una red CRNN (convolutional recurrent neural network) con salida CTC, pensada para lectura de lineas de texto, no para generacion autoregresiva. El modelo se inicializa desde cero ("pretrain from scratch") con semilla 43, sobre el conjunto sintetico `cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k` (50.000 muestras). El entrenamiento incluye aumentacion de datos implementada en `exp42_pinkas/pinkas_augment.py`, con una configuracion de rotacion identificada como "A1 rotation fold 1".

La evaluacion en desarrollo reportada (greedy decoding, paginas con contraste estirado) se realizo sobre 3 paginas y 108 lineas, con un CER de 0,2357 y un WER de 0,7004. El particionado del conjunto de datos es por paginas completas: se mantienen fuera del entrenamiento las paginas `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. Los datos de origen provienen del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0).

No se han publicado detalles sobre numero total de tokens o caracteres procesados, composicion interna del conjunto sintetico, ni sobre el uso de tecnicas de alineacion o refinamiento posteriores al entrenamiento (RLHF, DPO u otras), improvables en esta arquitectura.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de documentos historicos (alfabeto hebreo, segun la nomenclatura del dataset y del experimento).
- Decodificacion CTC greedy sobre secuencias de caracteres.
- Clasificacion/lectura de glifos con aumentacion de entrenamiento (rotacion A1) para robustness frente a variaciones geometricas.
- No tiene capacidad de generacion de texto libre, razonamiento, programacion ni matemolicas.
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multietapa.
- Multilingue: no disponible; el entrenamiento se restringe a glifos del conjunto Pinkas.
- Capacidades especiales: no disponible (sin vision de alto nivel fuera del propio reconocimiento OCR/HTR).

## Casos de uso

- Digitalizacion de documentos hebraicos historicos: procesar lineas manuscritas segmentadas extraidas de paginas del dataset Pinkas o de colecciones con tipografia similar, generando transcripciones automaticas para archivo y busqueda.
- Etiquetado asistido en proyectos de humanidades digitales: usar las transcripciones con CER ~0,24 como borrador inicial que revisores humanos corrigen en menos tiempo que la transcripcion manual completa.
- Generacion de conjuntos de datos sinteticos en pipelines de investigacion: el modelo puede servir como linea base para comparar frente a generadores sinteticos (como el usado en `heb-pinkasglyph-cleanread-f1k3p-llmgen-50k`).
- Reconocimiento de lineas en archivos con contraste variable: la augmentation de rotacion y el entrenamiento con contraste estirado favorecen el uso sobre capturas historicas con iluminacion desigual.
- Evaluacion de modelos HTR competidores: al publicarse `dev_predictions.tsv` y `results.json`, es util como referencia reproducible en el benchmark interno de desarrollo (3 paginas, 108 lineas).
- Extraccion de texto en aplicaciones de investigacion sobre genealogia y registros comunitarios (pinkasim), donde el texto hebreo manuscrito predomina.
- Prototipado de sistemas de lectura con decodificacion greedy: util para pipelines educativos o de prototipo donde se prioriza ligereza (5,3 M parametros) frente a la calidad maxima.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Notas |
|---|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,2357 | Reportado por el autor |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,7004 | Reportado por el autor |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) porque el modelo pertenece a una categoria distinta (OCR/HTR) y no se ha reportado comparativa frente a otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros los pesos en fp32 ocupan alrededor de 21 MB, por lo que la inferencia cabe con holgura en cualquier GPU con al menos unos cientos de MB de memoria libre.
- GPU recomendadas: cualquiera, desde GTX 1050 en adelante; para lotes grandes se recomienda RTX 2060/3060 o superiores. No se dispone de mediciones especificas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: no disponibles (no se especifica soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de OCR con pesos safetensors, el despliegue habitual seria mediante PyTorch u ONNX exportado por el usuario).
- Latencia y throughput estimados: no disponible; no se han reportado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43 | 5,33 M | OCR/HTR hebreo (lineas) | no disponible | MIT | Hugging Face (0 descargas) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada modelos comparables publicados del mismo autor o con la misma configuracion experimental. Alternativas genericas de OCR/HTR (como los sistemas clasicos basados en CRNN) existen en la literatura, pero no se han incluido datos concretos de comparacion porque no figuran en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentacion de sesgos; al entrenarse sobre glifos de un corpus manuscrito concreto (Pinkas), el rendimiento caera sobre otras manos, alfabetos o estilos fuera de la distribucion.
- Riesgo de alucinacion: los resultados devueltos por un CRNN con CTC no generan texto inventado autoregresivamente, pero pueden producir transcripciones incorrectas (sustituciones, omisiones, inserciones) con una tasa estimada de ~24% de caracteres y ~70% de palabras en el conjunto de desarrollo.
- Limitaciones de contexto o idioma: el modelo se asume especializado en hebreo manuscrito; no se declaran otros idiomas en los metadatos (campo de idiomas "no disponible").
- Restricciones de licencia: la licencia del modelo es MIT (permite uso comercial, modificacion y redistribucion con atribucion). Los datos de origen (Pinkas, Zenodo 2019) estan bajo CC-BY-4.0, por lo que cualquier redistribucion derivada del entrenamiento debe mantener atribucion.
- Caveats para produccion: el modelo no ha sido publicado con pipeline en el Hub (campo pipeline "no disponible"), con 0 descargas y 0 likes; no consta validacion fuera del conjunto de desarrollo. El WER de 0,70 indica que su uso en produccion sin revision humana requeriria un post-procesado o un modelo de lenguaje que corrija sobre la salida.
- El nombre del repositorio incluye "llmgen", que puede llevar a confusion: el modelo no es un LLM, sino un CRNN de reconocimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed43
- Conjunto de datos sintetico: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k
- Dataset Pinkas original (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible (referencia citada en la model card, sin URL directa en la informacion proporcionada)
