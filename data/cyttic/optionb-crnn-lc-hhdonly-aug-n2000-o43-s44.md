# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-o43-s44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red CRNN con entrenamiento CTC y decodificación voraz (*greedy*), diseñada para la lectura de líneas de texto manuscrito sobre el conjunto de datos HHD (*Historical Handwritten Documents*) en su partición "Option-B" (`cyttic/hhd-optionb-split`).

El modelo tiene aproximadamente 5,33 millones de parámetros y sigue un esquema de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, al estilo de la herramienta PyLaia. Se entrenó desde cero con 2000 líneas de entrenamiento procedentes de 174 escritores (subconjuntos anidados de escritores con semilla 43) y una mejora selectiva en el conjunto de validación del 20 % de escritores.

Su relevancia es experimental más que de producción: forma parte de una curva de aprendizaje sobre el tamaño del conjunto de entrenamiento (run `lc_hhdonly_n2000_o43_s44`, semilla 44, mejor época 51, sin fase 2) y evalúa cuánto rinde un modelo HTR con muy pocos datos. Los resultados reportados en test son un CER de 0,0826 y un WER de 0,3546 sobre 955 líneas, con aumentado de datos activado en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas), cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen de línea, no de texto generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye además `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional recurrente (CRNN) clásica para HTR de línea: cinco bloques convolucionales que extraen mapas de características de la imagen de la línea, seguidos de una BiLSTM de tres capas que modela la secuencia y una capa final de salida CTC. La decodificación utilizada es voraz (*greedy*) y el autor indica explícitamente que el estilo es "PyLaia", el framework de referencia para HTR histórica.

El entrenamiento se realizó desde cero con 2000 líneas de entrenamiento procedentes de 174 escritores, extraídas mediante subconjuntos anidados de escritores (con `SUBSET_SEED 43`). Se empleó un 20 % de escritores fijo como conjunto de validación (dev), con mejor época en la iteración 51 y sin fase 2 de ajuste. El aumento de datos estuvo activo y corresponde a `exp42_pinkas/pinkas_augment.py`. No se menciona el uso de RLHF/DPO, algo esperable en un modelo discriminativo de reconocimiento. En la evaluación, el texto de entrada se preprocesa mediante estirado de contraste (*contrast-stretched input*), y se reporta un CER de 0,0826 y un WER de 0,3546 sobre 955 líneas de test.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción secular, sin espacio entre palabras a nivel de token).
- Salida alineada mediante CTC y decodificación voraz.
- Aumentado de datos durante entrenamiento (específico de este modelo, no capacidad de inferencia).
- Preprocesamiento de entrada con estirado de contraste.
- No es un modelo generativo de lenguaje: no dispone de ventana de contexto textual, no soporta tool calling, ni agentes, ni razonamiento multilingüe.
- No se han documentado capacidades de visión general (detección, segmentación, VQA) ni de audio.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas con un CER de ~8,3 % en el dominio HHD, útil como línea base para proyectos de OCR/HTR de bajo coste computacional.
- Experimentos de curva de aprendizaje en HTR: sirve como punto de referencia (2000 líneas, 174 escritores) para comparar cómo escala el CER al aumentar los datos, con semillas reproducibles (SUBSET_SEED 43, seed 44).
- Investigación en reconocimiento de manuscritos con bajo presupuesto: 5,3 M de parámetros permiten entrenar y volver a evaluar en una sola GPU sin infraestructura pesada.
- Prototipado de pipelines de transcripción línea a línea: combinado con un detector de líneas previo (p. ej. Kraken o un layout analysis), se puede integrar en un pipeline completo de digitalización.
- Validación de técnicas de aumento de datos (`pinkas_augment`) frente a muestras pequeñas de escritores, midiendo el impacto en CER/WER antes de invertir en modelos mayores.
- Docencia y formación en CTC: al ser una CRNN-PyLaia pequeña, útil para enseñar cómo funcionan las capas CTC y cómo se interpreta el CER.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.0826 | Test (955 líneas, greedy, contrast-stretched) |
| WER | 0.3546 | Test (955 líneas, greedy, contrast-stretched) |
| Mejor época | 51 | Dev (20 % escritores) |
| Líneas de entrenamiento | 2000 | 174 escritores |
| Semillas | SUBSET_SEED 43, seed 44 | — |

No se han publicado en la información disponible comparaciones directas con otros modelos de la misma categoría (p. ej. Kraken, PyLaia full, TrOCR, Pareto) sobre este mismo split. Los resultados deben tomarse como referencia interna de la citada curva de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 M de parámetros (~21 MB en FP32, ~11 MB en FP16), la inferencia cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas o CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060/RTX 4090 o incluso A100/H100 sólo aportaría mejor throughput en lotes grandes.
- Cabe en consumer GPU: sí, en cualquier GPU con más de 1 GB de VRAM (RTX 3050, GTX 1060, incluso iGPU).
- Despliegue: exportación a ONNX o TorchScript recomendable; también se puede servir con FastAPI + PyTorch o mediante TensorFlow Serving si se reexporta. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; se puede estimar en decenas de milisegundos por línea en GPU consumer con batch pequeño, pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | CER reportado | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s44` | 5.33 M | Imagen de línea (tamaño variable) | MIT | 0.0826 (test HHD, 955 líneas) | Hugging Face |
| PyLaia (baseline oficial) | Depende de configuración (≈8-15 M típicos) | Imagen de línea | MIT | No disponible en esta ficha | GitHub / PyPI |
| Kraken (modelos generales) | Variable (típicamente >10 M) | Imagen de línea | Apache 2.0 / AGPL según componente | No disponible | Kraken/GitHub |
| TrOCR (base/large) | 62 M – 334 M | Imagen (píxeles) → texto | MIT | No disponible | Hugging Face |

La comparación es cualitativa: en igualdad de entrenamiento, este modelo destaca por su tamaño mínimo y por una licencia permisiva (MIT), lo que lo hace especialmente adecuado para reprocesado en pipelines embebidos, aunque con un WER aún alto (~35 %) por el escaso volumen de datos de entrenamiento.

## Limitaciones y advertencias

- Entrenado desde cero con solo 2000 líneas y 174 escritores: la generalización a escritores y documentos no vistos será limitada; el WER de 0,3546 lo evidencia.
- Riesgo alto de errores en palabras largas y raras, y de confusiones entre caracteres similares (o/O, 1/l, 5/s), típicas de modelos CTC pequeños.
- Alineado a la partición `cyttic/hhd-optionb-split` y a un preprocesamiento concreto (contrast-stretched input); los resultados no son directamente trasladables a otros corpus.
- No se documentan sesgos específicos, pero al entrenarse en un dominio histórico (HHD) puede fallar en escritura contemporánea o en alfabetos no cubiertos.
- Sin información sobre idiomas soportados: no se garantiza cobertura multilingüe ni de escrituras no latinas.
- Licencia MIT permite uso comercial y modificación; no obstante, la autoría del split de datos y de las muestras originales subyacentes debería revisarse antes de comercializar transcripciones.
- En producción, la combinación con un detector de líneas introduce errores adicionales (segmentación incorrecta), no medidos en la ficha.
- No es un modelo de lenguaje: no genera texto libre ni mantiene un contexto textual; su uso como "asistente" no es válido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s44
- Split de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card; disponibilidad no verificada)
- Script de aumentado citado: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; sin URL pública)
- PyLaia (framework base): https://github.com/jpuigcerver/PyLaia (referencia de estilo arquitectónico)
