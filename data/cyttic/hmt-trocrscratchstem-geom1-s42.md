# cyttic/hmt-trocrscratchstem-geom1-s42

## Resumen

`cyttic/hmt-trocrscratchstem-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. La variante corresponde al modelo base `trocrscratchstem` con la estrategia de *augmentation* `geom1` y semilla 42, y está especializada en hebreo (`he`), por lo que se plantea como una pieza de investigación para transcripción automática de documentos manuscritos en ese idioma.

El modelo parte de la arquitectura TrOCR (encoder de visión tipo ViT y decoder de texto transformer), adaptada a un esquema de entrenamiento CTC y publicada en formato safetensors con 24,93 millones de parámetros. Su relevancia es acotada pero clara: aporta un punto de comparación reproducible sobre cómo distintas transformaciones geométricas de aumento afectan a las métricas de reconocimiento en un corpus controlado, con resultados declarados de CER 0,0616 y WER 0,2831 en el conjunto de test HHD Option-B.

No obstante, no se trata de un modelo listo para producción: no hay pipeline asignado en el Hub, cero descargas y una licencia CC BY-NC-SA 4.0 que restringe el uso comercial. Su interés reside en la reproducibilidad del experimento y en servir como referencia para quienes trabajan en HTR en hebreo o en metodologías de aumento de datos para OCR manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión + decoder transformer) con cabeza CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseño TrOCR, un esquema encoder-decoder en el que un backbone de visión procesa la imagen del documento manuscrito y un decoder transformer genera la secuencia de caracteres. En esta variante, según las etiquetas del repositorio (`ctc`), la decodificación se realiza con una cabeza Connectionist Temporal Classification, lo que permite alinear secuencias de imagen y texto sin segmentación previa a nivel de carácter.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo a los escritores que componen el conjunto de desarrollo, una decisión metodológica orientada a medir transferencia entre escritores. La variante concreta combina el checkpoint `trocrscratchstem` (entrenado desde cero sobre el *stem* de la partición) con la política de aumento `geom1` y semilla 42. Las métricas se evalúan con decodificación voraz (*greedy*) y sin modelo de lenguaje de rescoring, lo que explica un WER relativamente alto pese a un CER bajo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de documentos.
- Decodificación CTC sin necesidad de un modelo de lenguaje externo.
- Evaluación reproducible mediante los ficheros del estudio (`results.json`).
- Exportación en safetensors para carga con frameworks estándar de Hugging Face.
- No se documenta soporte de *tool calling*, agentes, visión general más allá de OCR ni capacidades multilingües adicionales.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- **Transcripción de archivos manuscritos en hebreo**: procesar digitalizaciones de documentos históricos o administrativos en hebreo para obtener texto plano indexable, aprovechando la cabeza CTC que no requiere segmentación manual por carácter.
- **Investigación en aumento de datos para HTR**: servir como baseline reproducible (semilla 42, política `geom1`) para comparar el impacto de técnicas de *augmentation* geométrica sobre CER y WER.
- **Validación de transferencia entre escritores**: el diseño del split excluye escritores de dev, por lo que el modelo es útil para estudiar generalización a escritores no vistos.
- **Construcción de pipelines de OCR con rescoring opcional**: al haberse evaluado sin modelo de lenguaje, el checkpoint puede integrarse en sistemas donde un LM posterior corrija errores de palabra (WER 0,2831 frente a CER 0,0616).
- **Prototipado de herramientas de accesibilidad**: transcripción de notas manuscritas en hebreo en entornos de investigación o educativos con fines no comerciales.
- **Evaluación comparativa de modelos TrOCR**: punto de referencia frente a variantes del mismo estudio (`hmt-trocrscratchstem-*`) para medir sensibilidad a la semilla y a la política de aumento.

## Benchmarks y rendimiento

| Metrica | Conjunto | Decodificacion | Valor |
|---|---|---|---|
| CER | HHD Option-B test | greedy, sin LM | 0,0616 |
| WER | HHD Option-B test | greedy, sin LM | 0,2831 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en pesos safetensors en precisión nativa (24,9 M de parámetros); el pico real dependerá de la resolución de imagen de entrada y del tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Ejecución en CPU viable para prototipos y documentos de baja resolución.
- Opciones de despliegue: carga directa con `transformers` (VisionEncoderDecoder/TrOCR); no hay conversión a GGUF ni soporte documentado de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-geom1-s42 | 24,9 M | no disponible | he | CC BY-NC-SA 4.0 | Publicado, 0 descargas |
| cyttic/hmt-trocrscratchstem-* (otras variantes del estudio) | no disponible | no disponible | he | CC BY-NC-SA 4.0 | Variantes del mismo autor |
| Microsoft TrOCR (base/large) | ~62 M / ~334 M | no disponible | en (mayoritariamente) | MIT / Apache-2.0 según variante (no verificado en la información) | Ampliamente usado |
| Modelos OCR multilingües generalistas (p. ej. Tesseract) | n/a | n/a | múltiple | Apache-2.0 (no verificado) | Herramienta clásica |

Los datos de modelos comparables no se han confirmado en la información proporcionada; se listan únicamente como referencia de categoría.

## Limitaciones y advertencias

- **Licencia no comercial**: CC BY-NC-SA 4.0 impide el uso comercial y obliga a compartir derivados bajo la misma licencia, lo que descarta despliegues productivos sin permisos adicionales.
- **Cobertura idiomática restringida**: solo hebreo (`he`); no está documentado soporte para otros idiomas.
- **Riesgo de alucinación en OCR**: como todo modelo generativo de texto, puede producir caracteres o palabras plausibles no presentes en la imagen, especialmente con caligrafía ambigua o baja calidad.
- **WER elevado**: 0,2831 con decodificación greedy y sin LM; para aplicaciones sensibles a errores de palabra conviene añadir un modelo de lenguaje de rescoring o validación humana.
- **Pipeline no configurado en el Hub**: el campo `pipeline` no está disponible, por lo que hay que cargar el modelo manualmente.
- **Adopción nula**: 0 descargas y 0 likes, sin evidencia comunitaria de robustez en producción.
- **Sesgos**: no hay información disponible sobre sesgos por tipo de escritura, género o demografía de los escritores.
- **Reproducibilidad limitada**: aunque se indica semilla 42, depende de versiones de librerías y del acceso al dataset `cyttic/hhd-optionb-split`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-geom1-s42
- Dataset asociado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- Fichero de resultados: `results.json` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
