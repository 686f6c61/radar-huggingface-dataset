# cyttic/exp42-crnn-p0ft-k3p-seed44

## Resumen

`cyttic/exp42-crnn-p0ft-k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro del proyecto experimental `exp42`. El modelo está afinado (fine-tuning) a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 44 y entrenado sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación. Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción de líneas manuscritas en documentos históricos.

Su relevancia radica en el dominio específico: el corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) contiene manuscritos históricos en hebreo, un nicho con recursos escasos donde los modelos genéricos rinden mal. El modelo reporta CER 0.3191 y WER 0.8204 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy), lo que lo convierte en una referencia experimental útil para evaluar pipelines de transcripción manuscrita en ese dominio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia de imagen, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el corpus Pinkas contiene manuscritos históricos; el autor no declara idiomas) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imágenes: un extractor convolucional de características seguido de una capa recurrente que modela la secuencia y una cabeza de salida CTC para alinear secuencia de imagen y etiquetas sin segmentación explícita. El nombre del run (`crnn_p0ft_k3_s44`) indica fine-tuning (`ft`) desde el checkpoint previo `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con `k3` probablemente referido a las 3 páginas de adaptación y semilla 44.

El entrenamiento de adaptación se realizó sobre 83 líneas reales de 3 páginas del corpus Pinkas, partiendo de un modelo preentrenado en un conjunto mayor (`human10bi-hhdgeom-llmgen-50k`). No se dispone de información sobre el número de tokens, composición detallada del dataset, ni uso de RLHF/DPO (no aplicable en un modelo CTC). El corpus fuente es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante decodificación CTC.
- Transcripción de manuscritos históricos del dominio Pinkas.
- Salida a nivel de secuencia de caracteres (CER/WER evaluables).
- Decodificación greedy (según la model card).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- No se declara soporte multilingüe explícito.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de documentos Pinkas para construir índices de búsqueda, aprovechando el ajuste al dominio del corpus.
- Investigación en HCR (Handwritten Character Recognition): línea base reproducible (semilla 44, 5,3M parámetros) para comparar técnicas de fine-tuning con pocas páginas de adaptación.
- Evaluación de pipelines de preprocesado: el modelo se entrenó con imágenes contrast-stretched, por lo que sirve para medir el impacto de técnicas de realce de contraste en el CER.
- Prototipado en recursos limitados: con 5,3M parámetros, puede ejecutarse en CPU o GPUs de gama baja para validar ideas antes de escalar a modelos mayores.
- Anotación asistida: generar transcripciones iniciales (`dev_predictions.tsv`) que revisores humanos corrigen, reduciendo el coste de etiquetado en nuevos lotes de páginas.
- Benchmark interno de adaptación con pocos datos: cuantificar cuánto mejora un modelo preentrenado al añadir solo 3 páginas (83 líneas) de un nuevo estilo documental.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contrast-stretched, greedy):

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.3191 | Dev (108 líneas) |
| WER | 0.8204 | Dev (108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3M parámetros en float32 el peso ocupa aproximadamente 21 MB, por lo que la memoria dominante será la de las activaciones de imagen.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU son suficientes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: no se especifican; al ser un CRNN con safetensors, requeriría un runtime compatible con la arquitectura del proyecto `exp42` (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (CRNN CTC para el corpus Pinkas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de cualquier despliegue productivo.
- Rendimiento modesto: CER 0.3191 y WER 0.8204 indican que la transcripción requiere revisión humana sustancial, especialmente a nivel de palabra.
- Entrenado con solo 83 líneas reales de 3 páginas: alto riesgo de sobreajuste al estilo y al preprocesado (contrast-stretched) de esas páginas.
- Evaluación limitada a 3 páginas de desarrollo (108 líneas): las métricas tienen alta varianza y no garantizan generalización a otras páginas o manuscritos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede generar secuencias plausibles pero incorrectas en líneas degradadas.
- Idiomas no declarados explícitamente: aunque el corpus Pinkas es de manuscritos históricos, no se confirma el conjunto de alfabetos cubiertos.
- Repo con tamaño 0.0 GB según el Hub: verificar la integridad de los archivos antes de descargar.
- Sin pipeline declarado en el Hub: la integración requiere código propio del proyecto `exp42`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
