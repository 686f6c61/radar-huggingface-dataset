# cyttic/exp42-crnn-p0augft-aug-k3p

## Resumen

`exp42-crnn-p0augft-aug-k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el usuario de Hugging Face `cyttic`. Se trata de un experimento (denominado "Pinkas pilot", run `crnn_k3p_p0augft_aug_s42`) orientado al reconocimiento de líneas de texto en manuscritos históricos del conjunto de datos Pinkas.

El modelo es un fine-tuning del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con 83 líneas reales del conjunto Pinkas procedentes de 3 páginas de adaptación, semilla 42 y aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`). Con 5.329.926 parámetros, es un modelo pequeño diseñado para investigación en reconocimiento de escritura histórica más que para despliegue general.

Su relevancia es acotada: se publica como artefacto experimental reproducible con predicciones de validación incluidas (`dev_predictions.tsv`, `results.json`), lo que permite auditar el comportamiento del fine-tuning sobre un dominio muy específico (documentos Pinkas). No hay pipeline declarado ni idiomas etiquetados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas contiene manuscritos historicos; el autor no declara idiomas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN-CTC habitual para reconocimiento de líneas de texto: un extractor de características convolucional procesa la imagen de la línea y una capa recurrente modela la secuencia antes de aplicar una cabeza de clasificación por carácter con pérdida CTC (Connectionist Temporal Classification), que permite alinear secuencias sin segmentación previa a nivel de carácter.

El entrenamiento consiste en un fine-tuning desde `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42 sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación. Se activó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0). No se documenta en la información disponible el número de tokens, la composición completa del dataset, ni si hubo etapas de RLHF o DPO (poco habitual en OCR).

## Capacidades

- Reconocimiento de líneas de texto manuscrito en imágenes (OCR/HWR) mediante decodificación CTC.
- Decodificación greedy según la evaluación reportada por el autor.
- Fine-tuning especializado en el dominio Pinkas (documentos manuscritos históricos).
- Aumento de datos integrado en el proceso de entrenamiento (`pinkas_augment.py`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de manuscritos históricos del corpus Pinkas: el modelo está ajustado específicamente sobre líneas de este dataset, por lo que su uso más directo es la transcripción automática de páginas de Pinkas para proyectos de humanidades digitales.
- Investigación reproducible en OCR histórico: al publicarse junto a `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sirve como línea base auditable para comparar estrategias de aumento de datos (augmentation on/off) en un dominio concreto.
- Evaluación de fine-tuning con datos escasos: con solo 83 líneas de adaptación, el modelo es un caso de estudio sobre cuánto puede adaptarse un CRNN preentrenado a un dominio nuevo con pocos ejemplos etiquetados.
- Integración en pipelines de digitalización de archivos: puede encadenarse tras un detector de líneas para transcribir documentos escaneados de características similares a Pinkas, siempre que se acepten los errores reportados (CER 0.1979, WER 0.6049).
- Generación de datos sintéticos o aumentados: el script de augmentación y el checkpoint permiten reproducir experimentos de robustez frente a variaciones de contraste (las páginas de validación se evaluaron con contraste estirado).
- Prototipado académico de HTR (Handwritten Text Recognition): útil como componente de bajo coste computacional (5,3 M de parámetros) en entornos de investigación con recursos limitados.
- Análisis comparativo de semillas y configuraciones: al estar etiquetado con `seed 42` y un run concreto, facilita estudios de variabilidad entre ejecuciones.

## Benchmarks y rendimiento

Los únicos datos de rendimiento reportados por el autor corresponden al conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas) | 0.1979 |
| WER (dev, 3 paginas, 108 lineas) | 0.6049 |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos OCR en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con 5,3 M de parámetros; en fp32 el peso ocupa aproximadamente 21 MB, por lo que puede ejecutarse en CPU y en cualquier GPU con unos pocos cientos de MB de memoria (estimación a partir del número de parámetros, no reportada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada, e incluso CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: no documentadas; al ser un CRNN-CTC con pesos en safetensors, requeriría cargar el checkpoint con el código de inferencia del autor (no incluido en la información disponible). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a CRNN de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han documentado comparativas en la información proporcionada. Como referencia estructural, el checkpoint del que deriva (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) es el único modelo relacionado mencionado explícitamente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0augft-aug-k3p | 5.329.926 | no disponible | CER 0.1979 / WER 0.6049 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR/HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia (ShareAlike), lo que condiciona cualquier integración en productos.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas, contraste estirado, decodificación greedy), por lo que las métricas reportadas tienen alta varianza y no garantizan generalización.
- El WER es elevado (0.6049) pese al CER moderado (0.1979), lo que indica errores frecuentes a nivel de palabra completa.
- Modelo especializado en el dominio Pinkas; el rendimiento fuera de ese dominio o con otros estilos de manuscrito no está documentado.
- Sin pipeline declarado, sin idiomas etiquetados y sin código de inferencia en la información disponible: la reproducibilidad de la inferencia depende del repositorio del autor.
- No se documentan sesgos, riesgos de alucinación específicos ni procedimientos de seguridad; en OCR los errores se manifiestan como transcripciones incorrectas, no como contenido inventado en sentido generativo, pero el riesgo de introducir texto erróneo en documentos históricos es real.
- 0 descargas y 0 likes en el momento de la consulta: es un artefacto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p
- Checkpoint base (fine-tuning): `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (referenciado en la model card; URL no verificada en la información proporcionada)
- Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — referencia citada en la model card, sin URL directa en la información disponible.
