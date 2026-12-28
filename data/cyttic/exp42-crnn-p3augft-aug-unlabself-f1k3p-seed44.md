# cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-unlabself-f1k3p-seed44` es un modelo de reconocimiento de texto manuscrito (OCR/handwriting recognition) desarrollado por el usuario `cyttic`, basado en una arquitectura CRNN (red convolucional recurrente) con capa de decodificacion CTC. Se trata de un checkpoint de ajuste fino (finetune) de la serie experimental `exp42`, entrenado con semilla 44 sobre 83 lineas reales del corpus Pinkas (3 paginas adaptadas) mas 145 lineas de otras paginas etiquetadas por un modelo previo de 3 paginas, sin transcripciones humanas adicionales.

El modelo resuelve el problema concreto de transcribir lineas de manuscrito historico del dataset Pinkas (Rabaev et al., Zenodo 2019) en un escenario de bajo recursos: pocas lineas etiquetadas, aumento de datos en tiempo de entrenamiento y autoetiquetado de lineas no etiquetadas. Con 5.329.926 parametros totales es un modelo ligero, pensado para ejecutarse en hardware modesto y para iterar rapidamente sobre pipelines de reconocimiento de escritura historica.

Su relevancia actual es acotada pero clara: demuestra una receta reproducible (aumento + pseudoetiquetado + finetune por semilla) que consigue un CER del 0,1424 y un WER del 0,4686 sobre 3 paginas de desarrollo (108 lineas) en modo greedy, un resultado util como linea base para manuscritos historicos con pocas anotaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas contiene manuscrito historico; el README no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (archivos adjuntos: `results.json`, `dev_predictions.tsv`, log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN-CTC: un extractor convolucional procesa la imagen de una linea de texto manuscrito, una pila recurrente modela la secuencia de rasgos y una cabeza CTC produce la transcripcion sin alineamiento caracter a caracter. El contexto de inferencia es la linea completa, no un contexto de lenguaje; el "contexto" efectivo depende de la anchura de la imagen de entrada, dato que no consta en la informacion disponible.

El entrenamiento parte de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44` y aplica finetune con semilla 44 sobre 83 lineas reales de 3 paginas adaptadas del corpus Pinkas mas 145 lineas de otras paginas cuyas etiquetas fueron leidas por el modelo de 3 paginas (pseudoetiquetado, sin transcripciones humanas). El aumento de datos en tiempo de entrenamiento esta activo (`exp42_pinkas/pinkas_augment.py`) e incluye rotacion A1 fold 1. Las paginas reservadas son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. Los datos provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se reporta RLHF, DPO ni otros ajustes por preferencias.

## Capacidades

- Reconocimiento de texto manuscrito por linea (transcripcion de imagen a cadena de caracteres) mediante decodificacion CTC.
- Decodificacion greedy en inferencia, segun la evaluacion publicada.
- Entrenamiento con aumento de datos de imagen (rotacion A1 fold 1) para robustez ante variabilidad de escritura.
- Autoetiquetado de lineas no etiquetadas (pseudoetiquetado) como parte de la receta de entrenamiento.
- Capacidad de ajuste fino sobre paginas adicionales del mismo dominio documental.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje generativo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision general, audio): no disponibles; la entrada es imagen de linea de manuscrito.

## Casos de uso

- Transcripcion de archivos historicos con pocas anotaciones: el modelo esta entrenado con solo 83 lineas reales mas 145 pseudoetiquetadas, por lo que sirve como linea base cuando no hay transcripciones humanas suficientes para un OCR convencional.
- Procesado de manuscritos de la coleccion Pinkas: la evaluacion sobre 3 paginas de desarrollo (108 lineas) da CER 0,1424 y WER 0,4686, cifras de referencia para medir mejoras posteriores en el mismo dataset.
- Pipelines de digitalizacion de registros comunitarios historicos: el checkpoint recibe lineas segmentadas y devuelve transcripciones, integrable en un flujo de segmentacion de pagina, transcripcion y revision humana.
- Generacion de pseudoetiquetas para nuevos lotes: al ser un modelo ligero de 5,33 millones de parametros, puede ejecutarse en CPU/GPU modestas para etiquetar lineas no supervisadas y alimentar la siguiente iteracion de entrenamiento.
- Iteracion de investigacion reproducible: el nombre del checkpoint fija la receta (semilla 44, aumento A1 fold 1, `both_f1`), lo que permite comparar variantes de aumento o de pseudoetiquetado manteniendo constantes el resto de factores.
- Prototipado de lectura de lineas en entornos con restricciones de memoria: con 5,33 M de parametros el modelo ocupa un espacio minimo y es adecuado para pruebas en portatiles o GPUs de gama baja.
- Evaluacion de tecnicas de aumento en OCR de manuscritos: los archivos `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten reproducir la curva de desarrollo del run `both_f1_s44`.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1424 |
| WER | 0,4686 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares (no hay MMLU, HumanEval, GSM8K ni equivalentes, dado que el modelo no es de lenguaje).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Por el tamano (5,33 M de parametros), los pesos ocupan del orden de decenas de megabytes en precision FP32 y aproximadamente la mitad en FP16, aunque el consumo real depende de las activaciones de la CRNN, dato no reportado.
- GPU recomendadas: no disponibles. Dado el tamano, cualquier GPU consumer (incluso integrada) es suficiente para inferencia, pero no hay cifras oficiales.
- Cabe en GPU consumer: si, por su reducido numero de parametros; no obstante, no se especifica un modelo concreto de GPU validado.
- Opciones de despliegue: no disponibles. El repositorio solo entrega `model.safetensors`, lo que permite cargarlo en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed44` (este) | 5,33 M | reconocimiento por linea | CER 0,1424 / WER 0,4686 en 3 paginas dev | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44` | no disponible | reconocimiento por linea | no disponible | no disponible | Hugging Face (checkpoint base del finetune) |
| Otros OCR de manuscrito comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de informacion del checkpoint base mencionado en el README; no se han encontrado modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre lineas del corpus Pinkas con aumento y pseudoetiquetado; el rendimiento fuera de ese tipo de manuscrito no esta documentado.
- Riesgo de alucinacion de transcripcion: al ser un modelo CTC autoregresivo sobre imagen, puede producir caracteres plausibles pero incorrectos, especialmente con el WER de 0,4686 reportado.
- Sesgos conocidos: no disponibles; no hay analisis de sesgo ni de subgrupos de escritura.
- Idiomas soportados: no disponible; no se declara el conjunto de alfabetos o lenguas cubiertos.
- Licencia MIT del modelo, pero los datos del corpus Pinkas son CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que la atribucion del dataset es necesaria en derivados.
- Resultados de evaluacion limitados a 3 paginas de desarrollo (108 lineas); la generalizacion a otras paginas no se ha reportado.
- No es un modelo de lenguaje: no debe utilizarse para generacion, razonamiento ni tool calling.
- Sin informacion sobre cuantizacion, latencia ni guias de despliegue en produccion; el integrador debe validar el flujo de preprocesado de imagen (incluido el contraste estirado usado en evaluacion).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed44
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, DOI no disponible en la informacion proporcionada.
