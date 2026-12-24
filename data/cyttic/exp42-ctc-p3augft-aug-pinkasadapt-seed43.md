# cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed43

## Resumen

`exp42-ctc-p3augft-aug-pinkasadapt-seed43` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) basado en un lector CTC con arquitectura ViT (Vision Transformer), desarrollado por el usuario de Hugging Face `cyttic`. Forma parte de una serie experimental denominada "exp42" orientada al reconocimiento de documentos históricos, en concreto del corpus Pinkas (registros comunitarios manuscritos), y se obtiene mediante fine-tuning de un modelo previo (`cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`) sobre 564 líneas reales de 18 páginas adaptadas.

El modelo cuenta con 87.279.756 parámetros (unos 87 millones) almacenados en formato `safetensors`, con un tamaño de repositorio de 0,3 GB. Es un modelo especializado, no un modelo de lenguaje general: su tarea es transcribir líneas de texto manuscrito de imágenes a secuencias de caracteres mediante decodificación CTC. En la partición de desarrollo reportada (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) alcanza un CER de 0,1710 y un WER de 0,5440.

Su relevancia es limitada y de nicho: sirve como experimento reproducible de adaptación de dominio para OCR histórico con aumento de datos, y como referencia técnica para investigadores que trabajen con el dataset Pinkas. La licencia es `cc-by-nc-sa-4.0`, por lo que no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC de reconocimiento de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia, no de texto) |
| Tipos de cuantizacion | No disponible (solo pesos `safetensors`) |
| Idiomas soportados | No disponibles (escritura manuscrita histórica del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en Vision Transformer: recibe una imagen de una línea de texto manuscrito y produce, mediante una cabeza de Connectionist Temporal Classification, la secuencia de caracteres sin necesidad de segmentación previa a nivel de carácter. Se obtiene por fine-tuning del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 43 (`seed43`) sobre 564 líneas reales procedentes de 18 páginas adaptadas del corpus Pinkas. Durante el entrenamiento se aplicó aumento de datos (train-time augmentation), implementado en el módulo `exp42_pinkas/pinkas_augment.py`.

No se dispone de información sobre el número total de tokens/ejemplos vistos, la composición completa del dataset de preentrenamiento, ni sobre el uso de RLHF o DPO (técnicas propias de modelos de lenguaje y no aplicables directamente a un lector CTC). Los datos del corpus Pinkas proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), distribuido bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) a nivel de línea mediante decodificación CTC.
- Transcripción de líneas manuscritas históricas del dominio Pinkas.
- Robustez frente a variaciones de contraste y a transformaciones de aumento de datos similares a las usadas en entrenamiento.
- Decodificación greedy sobre las predicciones del modelo.
- No es un modelo generativo de texto ni un modelo de lenguaje: no realiza razonamiento, generación libre, código ni matemáticas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.
- Capacidades multilingües no documentadas.
- Capacidades de visión general (descripción de imágenes, VQA) no documentadas: la entrada son imágenes de líneas de texto y la salida son transcripciones.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo transcribe líneas del corpus Pinkas, útil para proyectos de archivística que trabajen con documentos comunitarios históricos ya segmentados por líneas.
- Investigación en OCR histórico: sirve como punto de partida reproducible (semilla fijada, hiperparámetros documentados) para experimentar con aumento de datos y adaptación de dominio en lectores CTC.
- Benchmark de referencia para el dataset Pinkas: permite comparar CER/WER frente a otros lectores sobre la partición de desarrollo (3 páginas, 108 líneas).
- Preprocesado de pipelines documentales: integrado como módulo de transcripción de línea tras un detector de líneas (layout analysis), alimentando etapas posteriores de indexación o búsqueda.
- Fine-tuning adicional sobre dominios cercanos: al ser un checkpoint pequeño (87 M de parámetros, 0,3 GB), es viable reentrenarlo en una única GPU para nuevos lotes de páginas manuscritas.
- Evaluación de técnicas de contraste y preprocesado: la partición de desarrollo reportada usa estirado de contraste, por lo que el modelo es adecuado para medir el efecto de estas transformaciones en el CER.
- Docencia y prototipado en visión por computador: ejemplo compacto de un pipeline ViT + CTC completo con pesos y resultados publicados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la partición de desarrollo del propio autor (3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1710 | Dev, 3 paginas, 108 lineas, contrast-stretched, greedy |
| WER | 0,5440 | Dev, 3 paginas, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia del dataset Pinkas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en `safetensors` (precisión no documentada, presumiblemente fp32 o fp16), el peso ocupa entre ~0,17 GB (fp16) y ~0,35 GB (fp32) en memoria, más el coste de activaciones de las imágenes de entrada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; para entrenamiento o fine-tuning, una GPU consumer de gama media (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se documentan requisitos exactos.
- Cabe en GPU consumer: sí, con amplio margen, dada la escala del modelo; modelos como RTX 4090, RTX 3090 o incluso GPUs de gama de entrada pueden ejecutarlo.
- Opciones de despliegue: no se documentan. El formato de pesos es `safetensors`, por lo que se requiere cargar el modelo con PyTorch/transformers o código propio del autor; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a lectores CTC de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros lectores CTC sobre el dataset Pinkas en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3augft-aug-pinkasadapt-seed43 | 87,3 M | No aplica | Dev CER 0,1710 / WER 0,5440 | cc-by-nc-sa-4.0 | Hugging Face (`cyttic`) |
| cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k (checkpoint base) | No disponible | No aplica | No disponible | No disponible | Hugging Face (`cyttic`) |
| Alternativas generales de HWR/OCR | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa con modelos de la misma categoría (lectores CTC para manuscrito histórico) no está disponible en la información suministrada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado y ajustado sobre 564 líneas de 18 páginas del corpus Pinkas; su rendimiento fuera de ese dominio (otros manuscritos, otras lenguas, texto impreso) no está documentado y previsiblemente será pobre.
- Rendimiento moderado incluso en su dominio: WER de 0,5440 en desarrollo indica que más de la mitad de las palabras presentan errores en esa partición; el CER de 0,1710 implica errores a nivel de carácter en una de cada seis posiciones aproximadamente.
- Sesgos: al derivar de un dataset histórico concreto (Pinkas), hereda las particularidades de escritura, grafía y vocabulario de ese corpus; no se documentan análisis de sesgo.
- Riesgo de alucinación: en un modelo CTC no hay generación libre, pero el decodificador puede insertar o sustituir caracteres plausibles cuando la calidad de la imagen es baja; no hay mecanismo de puntuación de confianza documentado.
- Restricción de licencia: `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige atribución y compartir igual; además, el dataset Pinkas (CC-BY-4.0) requiere atribución a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- Datos incompletos: no se documentan idiomas, precisión de los pesos, opciones de cuantización ni compatibilidad con frameworks de despliegue estándar.
- Reproducibilidad: el autor publica `results.json`, `dev_predictions.tsv` y el train log, pero no se detalla el script de inferencia ni la configuración exacta de preprocesado fuera de "contrast-stretched" y "greedy".
- No apto para producción en su estado actual sin validación adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — enlace no disponible en la información proporcionada.
