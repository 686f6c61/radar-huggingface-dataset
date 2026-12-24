# cyttic/exp42-crnn-hhdaugft-aug-k12p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-k12p-seed43` es un modelo OCR especializado en lectura de lineas de texto manuscrito historico del dataset Pinkas, desarrollado por el usuario cyttic como parte de una serie experimental de lectores CRNN (red convolucional recurrente) con capa CTC. El modelo parte de un ajuste fino sobre `cyttic/optionb-crnn-hhdonly-aug-s42` y se entrena sobre 326 lineas reales procedentes de 12 paginas de adaptacion del corpus Pinkas, con aumento de datos activado durante el entrenamiento.

El modelo resuelve la transcripcion de lineas manuscritas en escritura hebrea historica (Pinkas es un corpus de registros comunitarios judios) mediante un pipeline de vision por computador: una red convolucional extrae caracteristicas de la imagen de la linea y una capa recurrente con decodificacion CTC produce la secuencia de caracteres. Con aproximadamente 5,33 millones de parametros, es un modelo compacto orientado a investigacion academica y prototipado rapido, no a produccion general.

Su relevancia actual es limitada pero concreta: representa un punto de control reproducible (seed 43) dentro de una linea experimental de adaptacion de dominios de OCR historico, con resultados de desarrollo publicados (CER 0,1175; WER 0,3832 sobre 3 paginas y 108 lineas) y artefactos auxiliares (predicciones de dev y log de entrenamiento) que facilitan la comparacion entre variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision OCR por lineas; no gestiona contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no disponibles (entrenado sobre lineas manuscritas del corpus Pinkas, escritura hebrea historica) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN clasica para reconocimiento de texto en imagenes: un extractor convolucional procesa la imagen de la linea manuscrita y una capa recurrente modela la secuencia temporal antes de una cabeza de salida con perdida CTC, que permite alinear secuencias sin segmentacion previa a nivel de caracter. No se dispone de detalle sobre el numero de capas, canales, unidades recurrentes ni tipo de celda (LSTM/GRU) en la informacion proporcionada.

El entrenamiento parte de un ajuste fino sobre el checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, utilizando 326 lineas reales de 12 paginas de adaptacion del corpus Pinkas. Se aplica aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se indica si hubo entrenamiento por refuerzo ni tecnicas de calibracion posteriores.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de lineas completas) con salida de secuencia de caracteres.
- Decodificacion CTC codiciosa (greedy), segun la evaluacion de desarrollo reportada.
- Aprendizaje por ajuste fino desde un modelo base especifico (`optionb-crnn-hhdonly-aug-s42`) con aumento de datos.
- Orientado a dominios de escritura historica (corpus Pinkas, documento comunitario judio).
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al corpus citado.

## Casos de uso

- Transcripcion asistida de registros historicos: el modelo convierte imagenes de lineas manuscritas de Pinkas en texto, reduciendo el trabajo manual de indexacion en archivos comunitarios.
- Investigacion en OCR historico: sirve como punto de comparacion reproducible (seed 43) frente a otras variantes de la serie exp42 para medir el efecto del aumento de datos y del ajuste fino.
- Prototipado de pipelines de digitalizacion: al ser un modelo de 5,3 millones de parametros, puede integrarse en scripts de procesamiento por lotes de bajo coste computacional.
- Generacion de pseudoetiquetas: las predicciones sobre paginas no etiquetadas pueden usarse como datos debiles para ampliar el corpus de entrenamiento.
- Evaluacion de tecnicas de aumento de datos: el modulo `pinkas_augment.py` y el log de entrenamiento permiten reproducir experimentos controlados de aumento sobre OCR manuscrito.
- Estudio de errores CER/WER: las predicciones de desarrollo (`dev_predictions.tsv`) permiten analisis cualitativo de confusiones de caracteres en escritura historica.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1175 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,3832 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (5,33 M de parametros, pesos en safetensors de repo practicamente vacio en disco, 0,0 GB reportado); cabe ampliamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna consumer (RTX 3060, RTX 4090) o incluso inferencia en CPU; no requiere A100/H100.
- Cabe en consumer GPU: si, en todas las gamas actuales, y tambien en CPU para procesamiento por lotes.
- Opciones de despliegue: no se documentan frameworks especificos; al ser safetensors de una CRNN, requeriria cargar los pesos en PyTorch u otro runtime compatible. No hay versiones GGUF, Ollama, vLLM ni TGI publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas).

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la atribucion y compartir igual; cualquier derivado debe mantener la misma licencia.
- Entrenado sobre un corpus muy pequeno (326 lineas, 12 paginas) y especifico (Pinkas), por lo que la generalizacion a otras escrituras, idiomas o dominios no esta garantizada.
- El rendimiento de desarrollo (CER 0,1175, WER 0,3832) se mide sobre solo 3 paginas y 108 lineas con contraste estirado: alta varianza y posible sobreajuste al conjunto de desarrollo.
- Riesgo de errores de transcripcion y confusiones de caracteres en escritura historica; no hay datos de calibracion de confianza.
- No se especifican idiomas soportados ni detalles de arquitectura (capas, unidades, tipo de celda), lo que dificulta la reproducibilidad completa.
- Sin versiones cuantizadas ni soporte de herramientas de despliegue estandar (vLLM, llama.cpp, Ollama), la integracion en produccion requiere trabajo adicional.
- No se han publicado benchmarks comparativos ni evaluacion en conjuntos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p-seed43
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles.
