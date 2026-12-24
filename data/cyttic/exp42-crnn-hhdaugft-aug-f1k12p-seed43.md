# cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43` es un modelo de reconocimiento automático de texto manuscrito (HTR) basado en una red CRNN con cabeza CTC, desarrollado por el usuario `cyttic` como parte de los experimentos del proyecto Pinkas (run exp42, concreto `crnn_f1k12p_hhdaugft_aug_s43`). Se obtiene mediante fine-tuning de la base `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, usando 374 líneas reales del dataset Pinkas y aumento de datos activado en tiempo de entrenamiento.

El modelo resuelve la transcripción de líneas manuscritas del corpus Pinkas: lectores secuenciales que reciben una imagen de línea y emiten la cadena de caracteres correspondiente. Su relevancia es acotada y experimental: es un checkpoint más de una familia de barridos (cambio de tamaño de filtro, aumento, semillas, particiones de página), no un modelo generalista. Con aproximadamente 5,33 millones de parámetros en pesos safetensors, el modelo cabe con holgura en GPU de consumo.

La ficha se limita a los datos públicos del Hub y de la model card: no hay información de arquitectura detallada, composición de entrenamiento ni benchmarks más allá de las métricas de desarrollo publicadas (CER 0,1157 y WER 0,3737 sobre 3 páginas y 108 líneas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (recurrent convolutional network + CTC) |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no conserva contexto textual) |
| Tipos de cuantización | no disponible (solo `model.safetensors` en formato de precisión original) |
| Idiomas soportados | no disponibles (entrenado sobre líneas manuscritas del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con salida CTC, es decir, una torre convolucional que extrae características de la imagen de línea seguida de una capa recurrente y una cabeza de clasificación por posición de símbolo que se entrena con la pérdida CTC. El checkpoint proviene de un fine-tuning sobre `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43. El nombre del run indica variantes de configuración (`f1k12p`, uso de `hhd` y aumento de datos), pero la model card no detalla los valores exactos de canales, capas recurrentes ni tamaño de vocabulario.

Los datos de ajuste son 374 líneas reales del dataset Pinkas distribuidas sobre 12 páginas de adaptación, con partición de validación por páginas: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El entrenamiento emplea aumento de datos en tiempo de ejecución (`exp42_pinkas/pinkas_augment.py`), con una rotación del pliegue 1. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0). No se indica número de tokens ni uso de RLHF o DPO, algo esperable en un modelo de reconocimiento basado en CTC.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen, con salida de cadena de caracteres mediante decodificación CTC voraz (*greedy*).
- Transcripción de líneas procedentes del dominio Pinkas, incluyendo páginas con contraste realzado (*contrast-stretched*) según la configuración de evaluación publicada.
- Generalización parcial a páginas no vistas del mismo corpus, limitada por el ajuste sobre un subconjunto pequeño de líneas.
- No dispone de tool calling, function calling, agentes ni razonamiento multietapa.
- No dispone de capacidades de generación de texto libre, código, matemáticas, visión natural o audio.
- Idiomas: no disponibles; el modelo no documenta cobertura multilingüe y su vocabulario se deriva del corpus de entrenamiento.

## Casos de uso

- Digitalización de registros históricos del corpus Pinkas: el modelo transcribe líneas manuscritas como primer paso en un pipeline de reconocimiento y búsqueda de actas comunitarias, aprovechando que fue ajustado sobre el estilo de escritura de ese dominio concreto.
- Evaluación de técnicas de aumento de datos en HTR: al ser un run etiquetado (`aug`, semilla 43), sirve como punto de comparación reproducible frente a los checkpoints hermanos de la familia exp42 con las mismas particiones de página.
- Prototipado de pipelines de OCR histórico en investigación: permite validar una torre CRNN + CTC con 5,33 M de parámetros antes de escalar a un modelo mayor o a un corpus más amplio.
- Punto de partida para fine-tuning en colecciones reducidas: con 374 líneas reales y libros de registros de formato similar, el checkpoint ofrece un inicializador más cercano al dominio que un modelo genérico.
- Análisis de errores y estudio de robustez: el repo incluye `dev_predictions.tsv` y `results.json`, lo que facilita comparar predicciones por línea frente a la verdad de referencia y detectar fallos sistemáticos de transcripción.
- Investigación académica sobre patrimonio escrito: dado el dominio y la licencia no comercial, encaja en proyectos de historia, archivística y humanidades digitales que no requieran explotación comercial.
- Pruebas de estrés de transcripción con preprocesado variable: la evaluación con realce de contraste permite estudiar la sensibilidad del modelo a variaciones de nitidez y luminosidad en imágenes escaneadas.

## Benchmarks y rendimiento

La model card publica únicamente métricas de desarrollo sobre 3 páginas y 108 líneas, con decodificación voraz y técnicas de contraste realzado:

| Conjunto | Líneas | Páginas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev | 108 | 3 | Greedy, contrast-stretched | 0,1157 | 0,3737 |

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos similares (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, por debajo de 1 GB en precisión base para 5,33 M de parámetros, más el coste de las activaciones de las capas convolucionales sobre la imagen de línea.
- GPU recomendadas: cualquier GPU de cómputo, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere memoria masiva ni tensor parallelism.
- Cabe en GPU de consumo y también en CPU: por tamaño y perfil de inferencia, es viable en portátiles y máquinas sin GPU acelerada.
- Opciones de despliegue: inferencia con PyTorch o con un runtime ONNX tras exportación; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ninguno de los cuales aplica a un CRNN CTC de imagen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43` | 5,33 M | no aplica | CER 0,1157 / WER 0,3737 en dev | cc-by-nc-sa-4.0 | Hub de Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (base del fine-tuning) | no disponible | no aplica | no disponible | no disponible | Hub de Hugging Face |
| Otros checkpoints de la familia exp42 (variantes `f1k12p`, semillas y activaciones de `aug`) | no disponible | no aplica | no disponible | no disponible | Hub de Hugging Face |

No hay en la información disponible modelos comparables de la literatura / HTR generalista (CRNN clásicos, TrOCR, Kraken, Calamari) con resultados medidos contra este mismo particionado de desarrollo.

## Limitaciones y advertencias

- Entrenamiento y ajuste sobre un conjunto muy pequeño: 374 líneas reales de 12 páginas; la generalización a otros manuscritos, escribas o idiomas es muy improbable sin nuevo ajuste.
- La métrica de desarrollo (CER 0,1157 y WER 0,3737) procede de solo 3 páginas y 108 líneas, por lo que tiene alta varianza y no debe extrapolarse a un corpus completo.
- Dependencia del preprocesado: la evaluación se hizo con *contrast-stretched* y decodificación voraz; resultados con otras condiciones de imagen o decodificación (beam search, diccionario) no están documentados.
- Riesgo de alucinación de caracteres en líneas degradadas: en modelos CTC, los errores de alineación se traducen en sustituciones, inserciones y borrados, sin señal directa de incertidumbre.
- Sesgos: no hay análisis publicado de sesgo por escriba, página o tipo de letra.
- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial; cualquier obra derivada debe distribuirse bajo la misma licencia (ShareAlike), lo que condiciona su integración en productos o servicios propios.
- El repo se publica con tamaño 0,0 GB y cero descargas/likes en el momento de redactar; su estado operativo es de artefacto de investigación reciente (creado el 15 de diciembre de 2026, actualizado el 17 de diciembre de 2026).
- El modelo no documenta pipeline de inferencia ni scripts de carga en el Hub; habría que reconstruir la inferencia a partir del código del experimento (`exp42_pinkas/pinkas_augment.py`) o del checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), https://zenodo.org
- Script de aumento mencionado en la model card: `exp42_pinkas/pinkas_augment.py` (sin enlace público indicado)
- Repositorio de autoría: https://huggingface.co/cyttic (perfil del autor)
