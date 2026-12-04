# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s43

## Resumen

exp43-crnn-exp35recipe-allreal-synpunct-s43 es un modelo de reconocimiento optico de caracteres (OCR) manuscrito desarrollado por el usuario cyttic, publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: se trata de una red neuronal recurrente convolucional (CRNN) con decodificacion CTC disenada para leer lineas de texto manuscrito y transcribirlas a caracteres. El identificador del modelo indica que se trata del experimento 43, entrenado con la receta del experimento 35 sobre un conjunto de datos historico en hebreo (HHD), con datos reales y un 20% de lineas sinteticas de digitos y puntuacion por epoca.

El modelo tiene 5.329.926 parametros (aproximadamente 5,3 millones), lo que lo situa en la categoria de modelos ligeros que pueden ejecutarse en CPU o en GPU de consumo. Su relevancia practica esta en la transcripcion automatica de documentos historicos manuscritos, un caso de uso donde los modelos generativos grandes no son adecuados por coste, latencia y falta de especializacion en lineas de texto manuscrito.

La informacion disponible es limitada: la model card es muy escueta y no incluye datos sobre composicion exacta del dataset, idiomas soportados ni resultados de benchmarks comparativos con otros sistemas de OCR. La ficha se completa con los datos tecnicos disponibles y se marcan explicitamente como "no disponible" los campos que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de secuencias largas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (el dataset HHD es de hebreo historico, pero no se declara explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases de salida | 198 (incluye blank en indice 0) |
| Decodificacion | CTC greedy y beam search (beam 12) con modelo de lenguaje de caracteres |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para OCR de lineas: cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de la linea, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con CTC. El modelo predice secuencias de caracteres sin necesidad de segmentacion previa de palabras o glifos, lo que lo hace adecuado para escritura manuscrita con separacion irregular.

El entrenamiento sigue la receta del experimento 35: datos HHD de entrenamiento y test, funcion de perdida SCE (probablemente una variante de cross-entropy), y una mezcla por epoca de lineas reales del corpus Pinkas completa con un 20% de lineas sinteticas de digitos y puntuacion. Se aplica aumentacion de datos Mishkefet. La semilla utilizada es 43 y el mejor epoch fue el 54, seleccionado sobre el 10% de escritores del conjunto HHD. Los resultados reportados son CER 0,0531 con decodificacion greedy y 0,0475 con beam 12 mas modelo de lenguaje de caracteres.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea completa, sin segmentacion previa.
- Transcripcion de caracteres con un vocabulario de 198 clases (incluye blank CTC).
- Manejo de digitos y signos de puntuacion, reforzado mediante el 20% de lineas sinteticas por epoca.
- Decodificacion CTC greedy y beam search con modelo de lenguaje de caracteres para reducir errores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de OCR, no generativo de lenguaje.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues declaradas.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo transcribe lineas de documentos del corpus HHD (Pinkas) con un CER cercano al 5%, adecuado para indexacion y busqueda posterior con revision humana.
- Procesamiento por lotes de manuscritos en proyectos de humanidades digitales: al tener solo 5,3 millones de parametros, puede ejecutarse en CPU sobre miles de imagenes de linea sin coste de GPU.
- Extraccion de digitos y puntuacion en formularios manuscritos: el entrenamiento con lineas sinteticas de digitos y puntuacion lo hace util para campos numericos en documentos escaneados.
- Preprocesado para pipelines de OCR combinados: puede usarse como lector de lineas especializado delante de un corrector ortografico o de un modelo de lenguaje que posprocese la salida.
- Investigacion en reconocimiento de escritura historica: sirve como linea base reproducible (semilla 43, receta documentada) para comparar variantes de aumentacion o decodificacion.
- Transcripcion asistida en entornos con recursos limitados: su tamano permite desplegarlo en dispositivos edge o en contenedores sin GPU dedicada.
- Generacion de datos de entrenamiento: las transcripciones con beam search y modelo de lenguaje pueden servir como pseudoetiquetas para aumentar corpus de OCR.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los del mejor epoch (54) sobre el conjunto de validacion HHD:

| Metrica | Valor |
|---|---|
| CER validacion HHD (greedy) | 0,0531 |
| CER validacion HHD (beam 12 + char LM) | 0,0475 |
| Mejor epoch | 54 |

No se han publicado resultados de benchmarks comparativos con otros sistemas de OCR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 millones de parametros, unos 21 MB de pesos) mas memoria para activaciones de la BiLSTM y los mapas convolucionales, que depende de la altura de la imagen de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El modelo tambien funciona en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos.
- Opciones de despliegue: al ser un modelo CRNN con CTC y no un transformer, no es compatible directamente con vLLM, TGI ni llama.cpp. Requiere un script de inferencia propio (PyTorch con safetensors) o exportacion a ONNX/TorchScript.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp43-crnn-exp35recipe-allreal-synpunct-s43 | 5,3 M | CRNN + CTC para OCR de lineas | no aplica | MIT | Hugging Face |
| TrOCR (variantes base/large) | 62 M - 558 M | Transformer encoder-decoder para OCR | no aplica | MIT | Hugging Face |
| Kraken / Calamari | variable | CRNN + CTC para OCR historico | no aplica | Apache 2.0 / MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estos sistemas en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados; el entrenamiento se realizo sobre el corpus HHD (manuscrito historico hebreo), por lo que el rendimiento fuera de ese dominio es desconocido.
- El CER de validacion (0,0475-0,0531) se mide sobre el 10% de escritores del HHD; en escritores o documentos no vistos el error puede ser mayor.
- No hay informacion sobre sesgos del modelo ni sobre el impacto de la aumentacion sintetica en la diversidad de estilos.
- Riesgo de alucinacion: al ser un modelo CTC discriminativo, no genera texto libre, pero puede producir secuencias plausibles incorrectas en lineas mal segmentadas o de baja calidad.
- No se han publicado versiones cuantizadas ni exportaciones ONNX; la integracion en produccion requiere trabajo adicional de conversion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion externa.
- La fecha de creacion (2026-12-03) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s43
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
