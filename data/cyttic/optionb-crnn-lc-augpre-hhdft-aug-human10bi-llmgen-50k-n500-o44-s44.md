# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s44

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) en linea/disposicion de linea, desarrollado por el usuario `cyttic` de Hugging Face. Se trata de una red CRNN con decoder CTC: cinco bloques convolucionales seguidos de una BiLSTM de 3 capas, en el estilo clasico de la libreria PyLaia. Con 5,3 millones de parametros, esta disenado para leer imagenes de lineas de texto y transcribirlas a caracteres.

El modelo resulta relevante porque forma parte de un experimento de *learning curve* (curva de aprendizaje) sobre el *split* `cyttic/hhd-optionb-split`: se entrena con solo 500 lineas manuscritas de 50 escritores y alcanza un CER de 0,0920 y un WER de 0,3936 sobre un conjunto de test de 955 lineas. Su interes principal es metodologico: permite evaluar cuanta calidad de transcripcion se obtiene con muy pocos datos etiquetados y con aumento de datos en entrenamiento, partiendo de un modelo preentrenado.

El modelo es de uso libre segun la licencia MIT y se distribuye en `safetensors` junto con `results.json`, predicciones de test (`test_predictions.tsv`) y registros de entrenamiento. No dispone de descargas ni likes en el Hub a la fecha de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo HTR por lineas; no es un LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline de la Hub | no disponible |
| Tamano del repo | 0.0 GB (segun metadatos del Hub) |
| Fecha de creacion | 2026-12-27 |
| Fecha de actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR de lineas: cinco bloques convolucionales que reducen la resolucion de la imagen y extraen mapas de caracteristicas, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una cabeza de salida entrenada con la funcion de perdida CTC. Este esquema (identico al usado por PyLaia) no requiere segmentacion a nivel de caracter, lo que simplifica el etiquetado y permite transcribir lineas completas de longitud variable.

El entrenamiento parte del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El experimento se ejecuto sobre la particion `cyttic/hhd-optionb-split` con el identificador de ejecucion `lc_wgsaug_n500_o44_s44` y semilla 44. El conjunto de entrenamiento consta de 500 lineas procedentes de 50 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 44), y el *dev* corresponde a un 20% fijo de los escritores. Se activo aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). La mejor epoca fue la 59 sobre el *dev* y no se aplico una segunda fase de entrenamiento. En la evaluacion sobre test (955 lineas, decodificacion greedy, entrada con expansion de contraste) se obtienen CER 0,0920 y WER 0,3936.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a partir de imagenes de lineas, emitiendo una secuencia de caracteres mediante decodificacion CTC (en la evaluacion se uso decodificacion greedy).
- Modelado secuencial de caracteres y contexto local/mixto mediante la BiLSTM de 3 capas, que captura dependencias entre caracteres adyacentes.
- Tolerancia a entrada con expansion de contraste (la evaluacion se realizo sobre input contrast-stretched).
- Aumento de datos integrado en la fase de entrenamiento, que el autor documenta y hace reutilizable.
- Capacidad de entrenar y evaluar en regimen de muy pocos datos (500 lineas, 50 escritores).
- No dispone de tool calling, capacidad de agentes, vision general, audio ni modo de razonamiento: es un modelo especializado en HTR.
- No hay informacion sobre capacidades multilingues; los metadatos de idiomas de la Hub estan vacios.

## Casos de uso

- Reconocimiento de lineas de manuscrito en proyectos de digitalizacion de archivos con pocos datos etiquetados: el modelo demuestra CER 0,0920 con solo 500 lineas de entrenamiento, por lo que es util como punto de partida cuando no se dispone de corpus grandes.
- Evaluacion de curvas de aprendizaje en HTR: reproduce el experimento `lc_wgsaug_n500_o44_s44` para estudiar como escala la calidad (CER/WER) al aumentar el numero de escritores y lineas.
- Linea base de referencia (baseline) para experimentos de aumento de datos: con la configuracion `exp42_pinkas/pinkas_augment.py` activa, sirve para comparar variantes de augmentation frente a esta configuracion de 500 lineas.
- Integracion en pipelines de transcripcion por lineas mediante bibliotecas de tipo PyLaia/laia: el modelo se carga en safetensors y expone una secuencia de caracteres por linea, lo que permite encadenarlo con detectores de linea.
- Benchmark interno en entornos con recursos de computo limitados: 5,3 millones de parametros implican un modelo pequeno, adecuado para experimentar en una sola GPU de consumo.
- Estudios de recuperacion y post-procesado de texto manuscrito: el archivo `test_predictions.tsv` proporciona predicciones por linea utiles para analizar errores (por ejemplo, el WER 0,3936 indica errores de palabra completa) y disenar correctores.
- Investigacion en reconocimiento de escritura con escritores no vistos: el particionado por subconjuntos anidados de escritores permite analizar generalizacion cross-writer.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0.0920 | Test (955 lineas) | Decodificacion greedy, input contrast-stretched |
| WER | 0.3936 | Test (955 lineas) | Decodificacion greedy, input contrast-stretched |
| Mejor epoca (dev) | 59 | Dev (20% fijo de escritores) | Sin fase 2 |

No se han publicado resultados de benchmarks en la informacion disponible en otros conjuntos ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.329.926 parametros en precision completa (32 bits) los pesos ocupan en torno a 21 MB; en precision media (16 bits) unos 11 MB. La memoria real en inferencia vendra dominada por las activaciones de la CRNN y el tamano de la imagen de entrada.
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo, cualquier GPU con al menos unos pocos GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100) puede cargarlo.
- Cabe en GPU de consumo: si, dado que el modelo tiene 5,3 millones de parametros; la limitacion practica sera el batching y la resolucion de las imagenes de linea.
- Opciones de despliegue: no disponibles en la informacion proporcionada; por la arquitectura PyLaia-style, las herramientas compatibles serian las de ese ecosistema (laia/PyLaia), y no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una CRNN-CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos HTR. No se puede contrastar con alternativas como modelos PyLaia publicos, CRNN de otros autores o modelos transformer de HTR porque no hay datos de benchmarks de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponible |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s44 | 5.329.926 | no aplica | CER 0.0920 / WER 0.3936 (test 955 lineas) | MIT | Si (Hub, 0 descargas) |
| Alternativas HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se ha entrenado con solo 500 lineas de 50 escritores, por lo que su generalizacion a escritores, dominios y estilos fuera de la particion `hhd-optionb-split` es incierta y probablemente limitada. El WER de 0,3936 indica una tasa alta de errores a nivel de palabra.
- Calidad dependiente del preprocesado: la evaluacion publicada se hizo con entrada con expansion de contraste (`contrast-stretched`) y decodificacion greedy; sin ese preprocesado los resultados pueden degradarse.
- Es un modelo especializado en lectura de lineas manuscritas y no en texto general ni en tareas de lenguaje, por lo que no debe usarse fuera de HTR.
- Los idiomas soportados no se documentan en los metadatos de la Hub.
- Los sesgos y riesgos de alucinacion propios de modelos generativos de lenguaje no aparecen documentados para HTR, pero en este caso el riesgo principal es la produccion de transcripciones erroneas sin aviso de confianza.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` del que depende y las del dataset/split `cyttic/hhd-optionb-split`.
- El repositorio se reporta como 0.0 GB en metadatos y tiene 0 descargas, por lo que su mantenimiento y soporte no estan garantizados.
- No hay informacion sobre cuantizacion, pipeline declarado en la Hub ni latencia, lo que complica estimar el rendimiento en produccion sin benchmarking propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s44
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado usado como punto de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `test_predictions.tsv`, registros de entrenamiento (`train logs`)
