# cyttic/exp45-vit-pinkas-ft-k3p-p0-high

## Resumen

`cyttic/exp45-vit-pinkas-ft-k3p-p0-high` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) basado en un Vision Transformer con cabeza CTC. Lo publica el usuario `cyttic` en Hugging Face y corresponde al experimento 45 de una serie de ajustes finos sobre el modelo base `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 42.

El objetivo declarado en la model card es especializar el reconocedor en las líneas manuscritas del corpus Pinkas (dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). El ajuste fino se realizó sobre 83 líneas reales de Pinkas pertenecientes a 3 páginas del conjunto de adaptación, manteniendo activada la ampliación de datos (*augment*) en tiempo de entrenamiento.

Es relevante como punto de referencia reproducible de un pipeline de la serie `exp42`/`exp45`, con métricas publicadas en dev sobre 3 páginas (108 líneas, con estirado de contraste y decodificación voraz): CER 0,2730 y WER 0,7682. Con apenas 10 likes y 0 descargas en el momento de la extracción, se trata de un artefacto experimental de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de reconocimiento CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión por imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un lector ViT-CTC: el codificador es un Vision Transformer y la salida se produce mediante *Connectionist Temporal Classification* (CTC) sobre las líneas de manuscrito. Está inicializado desde el checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y ajustado fino en la ejecución `ft_k3p_P0_high_s42` con semilla 42. Los detalles exactos del encoder (número de capas, parcheado, resolución de entrada) no están disponibles en la información proporcionada.

El ajuste fino utiliza 83 líneas reales de la colección Pinkas de 3 páginas de adaptación, con ampliación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`. No se documenta el número de tokens ni la composición completa del dataset de preentrenamiento del checkpoint base, ni si hubo etapas de RLHF o DPO (en una tarea CTC pura de reconocimiento no serían esperables). El autor tampoco documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea en imágenes de documentos históricos (corpus Pinkas).
- Transcripción sin segmentación previa a nivel de carácter, gracias a la cabeza CTC.
- Robustez parcial ante variaciones mediante ampliación de datos aplicada en entrenamiento.
- Decodificación voraz (*greedy*) disponible; la model card reporta los resultados con este modo y con estirado de contraste previo en las páginas de dev.
- Soporte de tool calling o function calling: no disponible; el modelo es un reconocedor de imágenes, no un modelo conversacional.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Otras capacidades (modo *thinking*, visión general, audio): no disponibles. Solo se documenta la transcripción de líneas manuscritas del dominio Pinkas.

## Casos de uso

- Transcripción de manuscritos históricos hebreos del dominio Pinkas: sirve como lector de líneas dentro de un pipeline HTR que primero segmenta la página en líneas y luego aplica este ViT-CTC para obtener la cadena de caracteres.
- Evaluación reproducible de experimentos HTR: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, por lo que puede usarse como referencia para comparar variantes de la serie `exp42`/`exp45`.
- Generación de transcripciones de validación en proyectos de humanidades digitales: con CER 0,2730 en dev, es útil para preanotación que después revisa un humano, reduciendo el tiempo de tecleo de documentos.
- Búsqueda sobre archivos manuscritos: las transcripciones permiten indexar y recuperar contenido textual de páginas digitalizadas de la colección Pinkas.
- Punto de partida para ajuste fino propio: su licencia MIT y el checkpoint base identificado permiten reentrenar con más datos (las 83 líneas de adaptación son un ejemplo mínimo de este flujo).
- Investigación en aprendizaje con pocos datos para HTR: al documentarse explícitamente un ajuste fino sobre un conjunto reducido con ampliación activada, es un caso de estudio para medir la sensibilidad del lector a la cantidad de datos etiquetados.
- Pruebas de robustez a preprocesado: la métrica se reporta con estirado de contraste, de modo que el modelo puede emplearse para evaluar el impacto del preprocesado de imagen en el reconocimiento.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son sobre el conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación voraz):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev Pinkas (3 paginas, 108 lineas) | CER | 0,2730 |
| Dev Pinkas (3 paginas, 108 lineas) | WER | 0,7682 |

No se han publicado en la información disponible resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parámetros, los pesos en precisión nativa ocupan aproximadamente 0,35 GB (4 bytes por parámetro) y cerca de 0,17 GB en FP16; con activaciones y procesado por lotes, la demanda realista se sitúa en torno a 1–2 GB de VRAM. Es una estimación derivada del tamaño de parámetros, no un dato publicado por el autor.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo cabe en cualquier GPU con más de 2 GB de memoria, incluidas tarjetas consumer como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o RTX 4090, además de A100, H100, L4 o T4 en entornos de servidor.
- Cabe en GPU consumer: sí; el tamaño del repositorio (0,3 GB) refuerza que el artefacto puede cargarse en tarjetas de gama de entrada.
- Opciones de despliegue: pesos en `safetensors`, habituales para `transformers` con `AutoModel`/`AutoImageProcessor`. No hay conversión a GGUF publicada, por lo que llama.cpp u Ollama no están soportados de serie; vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no identifica modelos comparables de la misma categoría ni ofrece métricas de otros sistemas HTR (por ejemplo, TrOCR u otros lectores ViT-CTC) para situar este checkpoint.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-k3p-p0-high | 87.279.756 | no disponible | CER 0,2730 / WER 0,7682 en dev Pinkas (108 lineas) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino se hizo con 83 líneas de 3 páginas de Pinkas; fuera de ese dominio (otros estilos manuscritos, otras colecciones o tipografías) el rendimiento no está medido.
- WER de 0,7682 en dev: la tasa de error por palabra es muy alta, lo que indica que las transcripciones necesitan una revisión humana antes de darse por definitivas.
- CER de 0,2730 en dev sobre solo 108 líneas: la muestra es pequeña y las métricas tienen alta varianza, por lo que no deben extrapolarse a otros conjuntos.
- Sensibilidad al preprocesado: los resultados publicados se obtienen con estirado de contraste, así que cambios en el preprocesado pueden alterar el rendimiento.
- No hay información sobre sesgos, cobertura de idiomas ni comportamiento con texto no vinculado al corpus Pinkas.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de ajuste (Pinkas, Zenodo 2019) es CC-BY-4.0, por lo que se debe mantener la atribución al usar datos derivados.
- No existen datos de evaluación en producción, comparativas ni soporte técnico documentado; se trata de un artefacto experimental.
- El modelo no es conversacional ni soporta tool calling; no debe emplearse en tareas de generación de texto abierto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p0-high
- Checkpoint base: `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` (referenciado en la model card; URL exacta no disponible en la información proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL exacta no disponible en la información proporcionada
