# beyzanurakar/turkce-ner-berturk-crf

## Resumen

Türkçe Varlık İsmi Tanıma (BERTurk-128k + CRF) es un modelo de reconocimiento de entidades nombradas (NER) para turco desarrollado por beyzanurakar. Combina el codificador BERTurk (`dbmdz/bert-base-turkish-128k-cased`, un BERT con vocabulario de 128.000 tokens) con una capa lineal y una capa CRF para la decodificación de secuencias de etiquetas en formato IOB2. Detecta tres tipos de entidad: persona (PER), organización (ORG) y localización (LOC).

El modelo se entrenó sobre el split de entrenamiento de WikiANN-tr con 8 épocas en fp16, usando un learning rate de 5e-5 para el codificador y 1e-3 para la capa CRF y de salida. Alcanza un F1 a nivel de entidad de 94,03 en validación de WikiANN-tr y 93,93 ± 0,12 de media en test (tres semillas), aunque en el corpus independiente Turkish-WikiNER el resultado cae a 63,89 ± 1,01 con criterio estricto y a 74,10 con tolerancia a las diferencias de criterio de etiquetado.

Su relevancia radica en que es un modelo ligero y desplegable (incluye exportación ONNX int8 y una demo en Gradio y en navegador) para extracción de entidades en turco, un idioma con menos recursos que el inglés. Es un proyecto académico de curso de PLN, por lo que su uso en producción debe considerar las limitaciones documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder) + capa lineal + CRF; token-classification IOB2 |
| Parametros totales | no disponible (BERTurk base, aproximadamente 110 M según el modelo base; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERTurk usa 512 tokens; no confirmado en la información) |
| Tipos de cuantizacion | ONNX int8 (versión web incluida en el repo) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, state dict) y ONNX int8 (carpeta `web/`) |

## Arquitectura y entrenamiento

El sistema utiliza el codificador BERTurk `dbmdz/bert-base-turkish-128k-cased` como backbone. Sobre la representación de cada token se aplica un dropout de 0,1, una capa lineal de proyección y una capa CRF para modelar la coherencia de la secuencia de etiquetas. Para cada palabra se toma únicamente el primer sub-token generado por el tokenizador. Las etiquetas siguen el esquema IOB2 con siete clases: O, B-PER, I-PER, B-ORG, I-ORG, B-LOC e I-LOC.

El entrenamiento se realizó con el split de entrenamiento de WikiANN-tr, 8 épocas, precisión fp16, learning rate de 5e-5 para el codificador y 1e-3 para el CRF y la capa de salida. El modelo publicado corresponde a la semilla 44. No se documentan fases de RLHF ni DPO, al tratarse de una tarea supervisada de etiquetado secuencial. El autor indica que la selección de esta arquitectura se hizo tras comparar modelos clásicos, basados en RNN y basados en transformer bajo las mismas condiciones en una práctica de curso.

## Capacidades

- Reconocimiento de entidades nombradas en turco: persona (PER), organización (ORG) y localización (LOC) con etiquetado IOB2.
- Salida a nivel de token y decodificación de secuencias mediante CRF.
- Procesamiento de texto con tokenizador de vocabulario de 128.000 tokens (cased), sensible a mayúsculas y minúsculas.
- Inferencia en PyTorch y en ONNX int8 para navegador.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no; solo turco.

## Casos de uso

- Extracción de entidades en artículos de Wikipedia en turco: el modelo se entrenó sobre WikiANN-tr, por lo que es adecuado para poblar bases de conocimiento con nombres de personas, organizaciones y lugares detectados en texto enciclopédico.
- Enriquecimiento de corpus de noticias en turco: aplicar el modelo a titulares y cuerpo de noticias para indexar entidades y facilitar búsquedas facetadas por persona, organización o lugar, teniendo en cuenta que el rendimiento en dominio de noticias puede degradarse respecto a Wikipedia.
- Demo interactiva y prototipado: el repositorio incluye una aplicación Gradio (`gradio_app/app.py`) y una versión web con ONNX int8 (`web/`), útil para validar extracciones manualmente o integrar en una interfaz de pruebas.
- Preanotación para tareas de etiquetado humano: como primer paso en pipelines de anotación de NER en turco, donde un revisor corrige las entidades detectadas antes de entrenar otro modelo.
- Investigación académica comparativa: el autor documenta la comparación con modelos clásicos, RNN y transformer, por lo que el modelo sirve como referencia baseline reproducible (con semilla 44) para experimentos de NER en turco.
- Análisis de documentos con terminología turca: extracción de nombres de instituciones y lugares en informes o textos administrativos, con verificación posterior dado que el modelo fue entrenado sobre datos de tipo gümüş estándar (silver) generados automáticamente.

## Benchmarks y rendimiento

| Evaluación | F1 (seqeval, nivel de entidad) |
|---|---|
| WikiANN-tr validation (seed 44) | 94,03 |
| WikiANN-tr test (media de 3 semillas ± std) | 93,93 ± 0,12 |
| Turkish-WikiNER, test independiente (3 semillas, estricto) | 63,89 ± 1,01 |
| Turkish-WikiNER, tolerante a diferencias de criterio de etiquetado | 74,10 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es un BERT base (aproximadamente 110 M de parámetros) con capa CRF, lo que en fp16 o int8 es desplegable en GPUs de consumo, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible. El repositorio incluye exportación ONNX int8 orientada a ejecución en navegador, lo que sugiere despliegue en CPU o entornos ligeros.
- Cabe en consumer GPU: previsiblemente sí por el tamaño del backbone BERT base, aunque no hay confirmación ni medidas en la información disponible.
- Opciones de despliegue: PyTorch (`model.pt` y `config.json`), ONNX int8 (`web/`), aplicación Gradio (`gradio_app/app.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea / idioma | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Türkçe NER: BERTurk-128k + CRF (este modelo) | NER turco (PER, ORG, LOC) | no disponible (backbone BERTurk base) | no disponible | MIT | F1 93,93 en WikiANN-tr test; 63,89 en Turkish-WikiNER |
| `dbmdz/bert-base-turkish-128k-cased` | Modelo base de lenguaje turco | no disponible | no disponible | no disponible | Es el backbone del modelo; no es un sistema NER per se |
| Turkish-WikiNER (Altinok, 2023) | Corpus de evaluación NER turco | no aplica (conjunto de datos) | no aplica | CC BY-SA 4.0 | Referencia de evaluación independiente usada por el autor |

No se dispone en la información proporcionada de modelos comparables de NER turco con métricas propias para una comparación numérica directa.

## Limitaciones y advertencias

- Los nombres de persona de una sola palabra se pierden con frecuencia cuando en la frase aparece otro nombre (39 % en prueba controlada); los nombres con apellido se detectan casi siempre.
- El rendimiento baja en texto completamente en mayúsculas (53 % en nombres extranjeros con apellido).
- Nombres que también son palabras comunes (deniz, umut, can) en minúscula suelen no detectarse.
- Las nacionalidades (Japon, Türk) se etiquetan como lugar por la regla del conjunto de entrenamiento.
- Los datos de entrenamiento se generaron automáticamente a partir de Wikipedia (silver standard); el rendimiento puede degradarse en noticias, redes sociales y otros dominios.
- En Turkish-WikiNER la caída es notable (63,89 estricto) por diferencias de criterion de etiquetado y por nombres no vistos en entrenamiento.
- Sesgos conocidos: no disponibles de forma explícita, aunque la dependencia de Wikipedia introduce sesgos de dominio y cobertura.
- Riesgo de alucinación: limitado al formato de etiquetado (falsos positivos y negativos de entidades), no a generación libre de texto.
- Restricciones de licencia: MIT, uso comercial permitido según la licencia declarada, aunque el modelo base y el corpus de evaluación tienen sus propias licencias (WikiANN y Turkish-WikiNER CC BY-SA 4.0) que conviene respetar en la redistribución.
- No debe usarse en sistemas que tomen decisiones automáticas sobre personas sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/beyzanurakar/turkce-ner-berturk-crf
- Demo en Spaces: https://huggingface.co/spaces/beyzanurakar/turkce-ner-demo
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-128k-cased
- Conjunto de datos WikiANN: unimelb-nlp/wikiann (referenciado en la model card)
- Turkish-WikiNER: Altinok (2023), CC BY-SA 4.0 (referenciado en la model card)
