# Mohamed-almansop/arabic-news-intelligence

## Resumen

Arabic News Intelligence es un modelo de clasificación de texto en árabe desarrollado por Mohamed-almansop que asigna articulos de prensa a una de siete categorias (economia, tecnologia, cultura, religion, deporte, politica y salud). Emplea una arquitectura hibrida CNN + BiLSTM implementada en TensorFlow/Keras, con una capa de embedding de dimension 128 sobre un vocabulario de 75.000 tokens y una longitud maxima de secuencia de 300 tokens.

El modelo se entrena sobre el Arabic Multidomain News Dataset, un corpus de 111.902 noticias etiquetadas, y reporta un 96,07% de accuracy y un macro F1 de 96,06% en el conjunto de test. No es un modelo generativo ni un LLM: es un clasificador discriminativo ligero (repositorio de 0,2 GB) orientado a tareas de categorizacion de noticias y experimentacion en NLP arabe.

Su interes practico radica en que ofrece una solucion lista para produccion de bajo coste computacional para el enrutado y la organizacion de contenido informativo en arabe, un idioma con menos recursos que el ingles en el ecosistema open source, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D + doble BiLSTM (TensorFlow/Keras) |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB, mayoritariamente pesos del embedding de 75.000 x 128 y tokenizer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 300 tokens de entrada (ventana fija de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras nativo (`cnn_bilstm_model.keras`) mas `tokenizer.json` y `label_encoder.json` |

## Arquitectura y entrenamiento

La red procesa dos entradas: `text_input`, con secuencias de enteros de hasta 300 tokens, y `mask_input`, una mascara booleana de longitud 298 que conserva las posiciones validas tras la convolucion. Sobre la secuencia se aplica una capa de embedding (vocabulario 75.000, dimension 128), seguida de una Conv1D de 128 filtros con kernel de tamano 3 y padding valido, un MaxPooling de tamano y stride 2, y dos capas BiLSTM encadenadas de 64 y 32 unidades respectivamente. La segunda BiLSTM devuelve solo la representacion final, que pasa por un dropout de 0,2 antes de la capa densa de salida con 7 clases.

El entrenamiento usa el optimizador Adam con learning rate 0,001, funcion de perdida Sparse Categorical Crossentropy, tamano de batch 32 y un maximo de 10 epocas con early stopping (paciencia 3) y restauracion de los mejores pesos. No se documenta preentrenamiento, fine-tuning de embeddings preentrenados, RLHF ni tecnicas de aumento de datos; el pipeline de preprocesado incluye limpieza y normalizacion del texto arabe, eliminacion de stop words, tokenizacion a nivel de palabra con el tokenizer guardado y padding/truncado a 300 tokens.

## Capacidades

- Clasificacion de texto en arabe en 7 categorias: economia, tecnologia, cultura, religion, deporte, politica y salud.
- Salida de etiqueta unica (single-label): predice una sola categoria por documento.
- Procesamiento de articulos de noticias de hasta 300 tokens tras el preprocesado.
- Integracion con el ecosistema TensorFlow/Keras para inferencia y reintrenamiento.
- Preprocesado de texto arabe incluido en el repositorio (`preprocessing.py`), con normalizacion y eliminacion de stop words.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Enrutado automatico de noticias en redacciones: cada articulo entrante se clasifica en una de las siete secciones para asignarlo al editor correspondiente, con un coste de inferencia muy bajo al ser un modelo ligero.
- Organizacion de archivos historicos de prensa arabe: procesado por lotes de decenas de miles de articulos para etiquetar y estructurar un corpus existente, aprovechando el vocabulario de 75.000 tokens y la ventana de 300 tokens.
- Filtrado y curaduria de corpus para investigacion en NLP arabe: separar noticias por dominio antes de construir datasets de entrenamiento o evaluacion para modelos mayores.
- Sistemas de agregacion de contenido y newsletters: clasificar feeds RSS en arabe para generar boletines tematicos sin intervencion manual.
- Moderacion y monitorizacion de medios: agrupar noticias por tematica (por ejemplo, politica o salud) para paneles de seguimiento de medios en tiempo real.
- Clasificacion previa en pipelines de analisis de sentimiento o resumen: usar la categoria como metadato para seleccionar el modelo o la plantilla adecuada en etapas posteriores.
- Analisis de tendencias por seccion: contar la distribucion de categorias a lo largo del tiempo en un flujo de noticias para detectar cambios de cobertura tematica.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test (11.191 registros) del Arabic Multidomain News Dataset:

| Metrica | Valor |
|---|---|
| Test accuracy | 96,07% |
| Macro F1-score | 96,06% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con modelos de terceros. Los datos provienen del test del propio dataset del autor, no de un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria una vez cargados modelo y tokenizer.
- GPU recomendadas: cualquier GPU con TensorFlow compatible; no requiere A100, H100 ni RTX 4090. Una GPU consumer basica o incluso CPU es suficiente para volúmenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 10xx en adelante) y tambien en CPU.
- Opciones de despliegue: TensorFlow Serving, Keras directamente en Python, exportacion a TFLite o ONNX (no documentada por el autor). No hay soporte nativo de vLLM, llama.cpp ni Ollama al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles; por el tamano y la arquitectura (secuencias de 300 tokens, capas ligeras) se espera inferencia en milisegundos por documento en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic News Intelligence | No disponible (repo 0,2 GB) | 300 tokens | CNN + BiLSTM, clasificacion 7 clases | Apache 2.0 | Hugging Face (0 descargas) |
| AraBERT (variantes) | ~110M-136M (BERT-base) | 128-512 tokens | Transformer encoder preentrenado, fine-tuning | Apache 2.0 | Hugging Face |
| CAMeLBERT | ~110M-136M | 512 tokens | BERT preentrenado en arabe | Apache 2.0 | Hugging Face |
| MarBERT | ~110M-136M | 512 tokens | BERT preentrenado en arabe dialectal y MSA | Apache 2.0 | Hugging Face |

Los modelos tipo BERT arabe (AraBERT, CAMeLBERT, MarBERT) son alternativas genericas que requieren fine-tuning para clasificacion de noticias; Arabic News Intelligence ya viene ajustado a la tarea y es mucho mas ligero, pero carece de la representacion contextual profunda de un transformer preentrenado y no permite reutilizacion en otras tareas sin reintrenar. No se dispone de comparaciones de rendimiento entre este modelo y esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Diseñado exclusivamente para clasificacion de noticias en arabe; el rendimiento puede degradarse fuera de la distribucion del dataset de entrenamiento.
- Solo admite clasificacion de etiqueta unica; no es multi-label.
- Textos cortos, ambiguos, ruidosos o no relacionados pueden producir predicciones poco fiables.
- Obliga a reproducir exactamente el pipeline de preprocesado (limpieza, eliminacion de stop words, tokenizer guardado, padding a 300 tokens y mascara booleana de 298 posiciones); cualquier desviacion, incluido un tokenizer o mapeo de etiquetas distinto, degrada la precision.
- Riesgo de sesgo derivado de la composicion del dataset de entrenamiento (fuente y epoca de las noticias), no analizado en la model card. No se documentan evaluaciones de alucinacion, sesgo de genero, sesgo politico o sesgo religioso, categorias especialmente sensibles en este caso.
- La licencia Apache 2.0 cubre el modelo, pero no otorga derechos automaticamente sobre datasets o contenido de terceros; debe revisarse la licencia del Arabic Multidomain News Dataset.
- Las metricas reportadas (96,07% accuracy, 96,06% macro F1) proceden del test del propio autor y no constituyen garantia de rendimiento en datos reales.
- No hay informacion sobre cuantizacion, exportacion a formatos moviles o servidores de inferencia estandar, y el repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohamed-almansop/arabic-news-intelligence
- Dataset: https://huggingface.co/datasets/Mohamed-almansop/Arabic-Multidomain-News-Dataset
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
