# cyttic/exp45-vit-pinkas-ft-k3p-p1-high

## Resumen

`cyttic/exp45-vit-pinkas-ft-k3p-p1-high` es un modelo de vision por computador especializado en reconocimiento de texto manuscrito (lectura CTC) sobre manuscritos históricos del dataset Pinkas. Lo desarrolla el usuario `cyttic` y consiste en un ViT (Vision Transformer) ajustado mediante fine-tuning a partir de un checkpoint previo del mismo autor (`cyttic/exp45-vit-pinkas-pre-k3p-p1`), con la semilla 42 y 83 líneas reales de Pinkas distribuidas en 3 páginas de adaptación.

El modelo resuelve la tarea de transcripción automática línea a línea de documentos manuscritos históricos (registros de la comunidad judía conocidos como Pinkas), un problema clásico de HTR (Handwritten Text Recognition) donde los modelos genéricos rinden mal por la caligrafía cursiva, el desgaste del papel y la variabilidad de los escribas. Es relevante ahora porque publica métricas de validación reproducibles (CER 0,2439, WER 0,7073 sobre 3 páginas de desarrollo) y todos los artefactos de evaluación (log de entrenamiento, predicciones de dev, `results.json`), lo que permite auditar el ajuste.

Los pesos suman 88.496.664 parámetros en formato `safetensors`, con un tamaño de repositorio de 0,4 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para transcripcion de lineas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizacion) |
| Idiomas soportados | no disponible (el dataset de origen es de manuscritos hebreos/arameos historicos) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repositorio | 0,4 GB |
| Dataset de ajuste | 83 lineas reales de Pinkas en 3 paginas de adaptacion |

## Arquitectura y entrenamiento

El modelo es un ViT con decodificador CTC: recibe imagenes de lineas manuscritas y emite una secuencia de caracteres sin necesidad de etiquetado a nivel de caracter, lo que simplifica el entrenamiento sobre transcripciones de linea. Es un fine-tuning del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p1` (run `ft_k3p_P1_high_s42`, semilla 42) sobre 83 lineas reales del conjunto Pinkas, extraidas de 3 paginas de adaptacion.

Durante el entrenamiento se activo la aumentacion de datos implementada en `exp42_pinkas/pinkas_augment.py`, que amplia artificialmente la variabilidad de las lineas de entrada para mitigar el sobreajuste con un conjunto tan pequeno. La evaluacion se hizo con decodificacion greedy sobre 3 paginas de desarrollo (108 lineas, con contraste estirado), obteniendo CER 0,2439 y WER 0,7073. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset, ni el uso de RLHF o DPO (no aplica a una tarea CTC supervisada).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea mediante decodificacion CTC.
- Transcripcion de manuscritos historicos del dominio Pinkas, con caligrafia cursiva y documentos degradados.
- Prediccion de secuencias de caracteres de longitud variable sin segmentacion previa por caracter.
- Evaluacion reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- Fine-tuning adicional sobre nuevas lineas o paginas del mismo dominio.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de archivos comunitarios historicos: pasar imagenes de lineas de Pinkas por el modelo para obtener transcripciones preliminares sobre las que un transcriptor corrige, reduciendo el coste frente a teclear desde cero.
- Indexacion y busqueda de registros historicos: transcribir paginas de registros de nacimientos, matrimonios o defunciones de comunidades judias para construir un indice buscable por nombre y fecha.
- Investigacion genealogica: procesar lotes de imagenes de un mismo escriba y extraer nombres y fechas con revision humana posterior, aprovechando el ajuste al dominio Pinkas.
- Prototipado de pipelines HTR: servir como baseline publico con metricas de referencia (CER 0,2439) frente al que comparar otros ajustes o arquitecturas.
- Evaluacion de robustez ante degradacion documental: el modelo se ha evaluado con contraste estirado en las paginas de desarrollo, por lo que es util para probar preprocesados de imagen en documentos de bajo contraste.
- Punto de partida para fine-tuning: los 83 lineas de adaptacion demuestran que un ajuste pequeño sobre una pagina del dominio objetivo es viable, por lo que puede reentrenarse rapidamente para otro tipo de registro historico con una caligrafia similar.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2439 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |
| WER | 0,7073 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (88,5 M de parametros); en bf16/fp16, unos 0,18 GB. Con activaciones de un ViT y lotes pequenos, cabe holgadamente por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para reentrenar el modelo completo se recomienda una A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, incluida cualquier GPU con 4 GB o mas, y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al distribuirse como `safetensors` sin pipeline declarado, el despliegue requiere cargar el checkpoint con PyTorch/Transformers o el codigo del autor; no hay GGUF publicado para llama.cpp ni Ollama, y no se documenta integracion con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-k3p-p1-high | 88,5 M | Linea de imagen | CER 0,2439 / WER 0,7073 (dev) | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-k3p-p1 | no disponible | Linea de imagen | no disponible | MIT (mismo autor) | Hugging Face (checkpoint base) |
| Modelos HTR genericos (p. ej. TrOCR) | no disponible | Linea de imagen | no disponible | MIT / otros | Hugging Face |

No hay datos publicados que permitan comparar este ajuste con alternativas genericas de HTR en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- El ajuste usa solo 83 lineas reales de 3 paginas, por lo que el riesgo de sobreajuste al dominio y al escriba concreto es alto.
- El WER de 0,7073 indica que mas de dos tercios de las palabras tienen al menos una sustitucion, insercion o delecion; la salida requiere correccion humana en cualquier uso de produccion.
- Las metricas se han medido sobre solo 3 paginas de desarrollo (108 lineas) con preprocesado especifico (contraste estirado), por lo que no son extrapolables a otras colecciones.
- No se documentan los idiomas soportados; el dominio del dataset Pinkas es hebreo/arameo historico y no consta validacion en otras lenguas.
- No se han publicado sesgos, curvas de calibracion ni analisis de errores mas alla de los ficheros de prediccion.
- Aunque la licencia del modelo es MIT, el dataset Pinkas empleado es CC-BY-4.0, por lo que la atribucion a los autores del dataset debe mantenerse en usos derivados.
- No hay datos de latencia, throughput ni coste de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p1-high
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p1
- Pinkas Dataset, Zenodo 2019 (Rabaev, Kurar Barakat, El-Sana), CC-BY-4.0: no disponible enlace directo en la informacion proporcionada.
