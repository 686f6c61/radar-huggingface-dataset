# cyttic/hmt-htrvt-elastic4-s42

## Resumen

`cyttic/hmt-htrvt-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo, desarrollado por el usuario cyttic dentro de un estudio de aumento de datos denominado htr-metrics-transfer (oleada 1). El modelo combina una arquitectura de tipo Vision Transformer / HTR-VT con una cabeza de decodificación CTC, y se distribuye en formato safetensors con 13 821 574 parámetros totales y un tamaño de repositorio de 0,1 GB.

El modelo resuelve la transcripción de imágenes de texto manuscrito en hebreo (idioma `he`), devolviendo secuencias de caracteres sin necesidad de un modelo de lenguaje auxiliar: la evaluación publicada usa decodificación greedy sin LM, con un CER de 0,0886 y un WER de 0,3728 sobre el conjunto de test HHD Option-B. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental de investigación reproductible que sirve para medir el efecto de una aumentación de datos concreta (`elastic4`) frente a otras variantes del mismo estudio, con la semilla 42 fijada.

El modelo se entrenó con el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo, lo que permite evaluar la generalización a escritores no vistos. La licencia es CC-BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR de tipo Vision Transformer (htrvt) con cabeza CTC |
| Parametros totales | 13 821 574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sobre imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tags del Hub | htr, ctc, he |
| Tamano del repositorio | 0,1 GB |
| Semilla de entrenamiento | 42 |
| Augmentation | elastic4 |

## Arquitectura y entrenamiento

El nombre del modelo y sus tags indican una arquitectura de reconocimiento de texto manuscrito basada en Vision Transformer (`htrvt`) con decodificación CTC (`ctc`), un esquema habitual en HTR que evita la necesidad de alineaciones carácter a carácter durante el entrenamiento y permite decodificar la secuencia de salida de forma greedy directamente sobre las logits del encoder. Con 13,8 millones de parámetros, se trata de un modelo compacto pensado para investigación sobre datos de escritura manuscrita más que para despliegue a gran escala.

El entrenamiento forma parte del estudio `htr-metrics-transfer`, oleada 1, y corresponde a la variante de aumento de datos `elastic4` con semilla 42. Los datos de entrenamiento provienen de `cyttic/hhd-optionb-split`, concretamente del split de train menos los escritores del split de desarrollo, lo que convierte al modelo en una prueba de transferencia entre escritores. La evaluación se realizó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0886 y WER 0,3728. No se dispone de información sobre el número de tokens de imagen, la composición completa del dataset ni el uso de técnicas de ajuste posteriores como RLHF o DPO (no aplicables en un modelo CTC de transcripción).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes.
- Decodificación CTC greedy sin modelo de lenguaje externo, tal como se documenta en la evaluación publicada.
- Entrenamiento orientado a transferencia entre escritores: se excluyeron los escritores de desarrollo del conjunto de train.
- Reproducibilidad experimental mediante semilla fija (42) y augmentación documentada (`elastic4`).
- Evaluación con métricas estándar de HTR: CER (0,0886) y WER (0,3728).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking, audio ni multilingüismo más allá del hebreo.

## Casos de uso

- Transcripción de manuscritos hebreos digitalizados: el modelo recibe imágenes de páginas o líneas manuscritas y produce la secuencia de caracteres correspondiente mediante decodificación CTC, adecuado para proyectos de digitalización de archivos históricos o colecciones documentales en hebreo.
- Investigación en aumentación de datos para HTR: al ser una variante concreta (`elastic4`, semilla 42) de un estudio controlado, sirve como punto de comparación reproducible frente a otras augmentations del mismo pipeline.
- Evaluación de transferencia entre escritores: el split excluye los escritores de desarrollo, por lo que el modelo es útil para medir la degradación de CER/WER cuando el escritor de test no aparece en entrenamiento.
- Línea base en experimentos de reconocimiento de escritura: con 13,8 millones de parámetros y decodificación sin LM, ofrece una referencia ligera para comparar arquitecturas HTR o tamaños de modelo.
- Filtrado y priorización de páginas en pipelines de digitalización: su coste reducido (repo de 0,1 GB) permite ejecutarlo en hardware modesto para pretranscribir y detectar páginas problemáticas antes de un paso de revisión humana.
- Validación de métricas CER/WER en entornos académicos: el repositorio incluye `results.json` según la model card, lo que facilita reproducir las cifras publicadas y auditar el protocolo de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,0886 | HHD Option-B test | Greedy, sin LM |
| WER | 0,3728 | HHD Option-B test | Greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de transcripcion de manuscritos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,8 millones de parámetros en safetensors, el peso en fp32 ronda los 55 MB y en fp16 los 28 MB, por lo que la memoria necesaria la determina principalmente el tamaño de las imágenes de entrada y el batch.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se publican recomendaciones específicas (A100, H100, RTX 4090 u otras).
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (13,8 M de parámetros) y del repositorio (0,1 GB), siempre que la resolución de imagen procesada no sea excesiva.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo safetensors de visión/HTR, requeriría cargarlo con PyTorch o un framework compatible con la arquitectura htrvt.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic4-s42 | 13,8 M | no aplica (imagen) | CER 0,0886 / WER 0,3728 en HHD Option-B test | CC-BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos HTR generales para hebreo | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables publicados en la misma categoría (HTR en hebreo con cabeza CTC) dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas con la misma licencia; no es apta para productos comerciales sin permiso adicional.
- Ámbito lingüístico restringido a hebreo (`he`); no se documenta soporte para otros idiomas.
- Modelo experimental de un estudio de aumentación de datos, no un sistema de producción: no hay pipeline de inferencia, tokenizador ni instrucciones de uso publicadas en la model card.
- El WER de 0,3728 indica una tasa de error por palabra elevada; el CER de 0,0886 se obtuvo en decodificación greedy sin LM, por lo que un LM podría mejorar o empeorar según el dominio.
- Sesgos conocidos: no disponibles. Al entrenarse excluyendo los escritores de desarrollo, el rendimiento puede degradarse con estilos de escritura alejados del conjunto HHD Option-B.
- Riesgo de alucinación: en un modelo CTC la salida es una secuencia de caracteres, no texto generado; el riesgo principal es la sustitución o inserción errónea de caracteres, no la fabricación de contenido semántico.
- No se publican datos sobre composición del dataset, preprocesado de imágenes ni requisitos de resolución, lo que dificulta reproducir el entorno de inferencia.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic4-s42
- Dataset de entrenamiento referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados mencionado en la model card: `results.json` dentro del repositorio
