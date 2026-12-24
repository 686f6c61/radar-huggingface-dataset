# cyttic/exp42-ctc-b1-pinkasreal-adapt-seed43

## Resumen

`exp42-ctc-b1-pinkasreal-adapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en un Vision Transformer (ViT) con cabecera CTC, publicado por el usuario `cyttic` en Hugging Face. El modelo está entrenado para leer líneas de texto de manuscritos históricos del dataset Pinkas (libros de registro de comunidades judías), un dominio de escritura manual con grafías hebreas cursivas, y ha sido ajustado sobre 564 líneas reales procedentes de 18 páginas de adaptación con la semilla 43.

El problema que resuelve es el reconocimiento de texto en línea en documentos históricos con alta variabilidad de escritura, tinta y soporte. Se trata de un experimento aislado (run `b1_k18_s43`) con un resultado modesto: CER 0,3670 y WER 0,8907 sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación voraz (greedy). Es relevante como referencia reproducible de una línea de trabajo concreta (adaptación de un lector ViT+CTC a datos reales del Pinkas), no como un modelo de producción.

El repo pesa 0,3 GB y contiene 87.279.756 parámetros según los metadatos del Hub. La model card no documenta arquitectura detallada, datos de entrenamiento ni hiperparámetros, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT con cabecera CTC (según la model card: "vit CTC reader") |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (dominio: manuscritos históricos del Pinkas, escritura hebrea) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

La model card describe un "vit CTC reader", es decir, un codificador de tipo Vision Transformer seguido de una decodificación CTC para la secuencia de caracteres. El modelo se ha ajustado completamente desde cero ("finetune from scratch") con la semilla 43 sobre 564 líneas reales de 18 páginas del split de adaptación. No se especifican el tamaño del patch, la profundidad del ViT, el vocabulario de tokens ni la función de pérdida más allá de la referencia a CTC.

El conjunto de datos procede de *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo, 2019, publicado bajo CC-BY-4.0). La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas) con preprocesado de estirado de contraste y decodificación greedy, obteniendo CER 0,3670 y WER 0,8907. El log de entrenamiento y las predicciones de desarrollo están incluidos en el repo (`results.json`, `dev_predictions.tsv`). No hay información sobre el uso de RLHF, DPO, aumentos de datos, congelación de capas ni la estrategia exacta de "adaptación" al dominio.

## Capacidades

- Reconocimiento de texto en líneas de imágenes de manuscritos históricos del Pinkas (dominio específico en escritura hebrea cursiva).
- Decodificación de secuencias con CTC (salida de log-probabilidades por carácter y alineamiento greedy).
- Evaluación reproducible: el repo incluye predicciones de desarrollo y métricas (CER/WER).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingüe general ni capacidades de visión más allá del OCR de líneas.
- No se documentan capacidades de generación de texto libre, código ni matemáticas.

## Casos de uso

- Digitalización de libros de registro de comunidades históricas: aplicar el modelo a líneas segmentadas de páginas del Pinkas para obtener transcripciones automatizadas y pasarlas a revisión humana posterior, aprovechando que el modelo está ajustado específicamente al estilo de escritura de este corpus.
- Investigación en OCR histórico: utilizar el modelo como línea base (seed 43, CER 0,3670) para comparar nuevas técnicas de adaptación de dominio sobre los mismos 3 splits de desarrollo.
- Segmentación de pipelines archivísticos: integrar el modelo como módulo de reconocimiento de líneas tras un detector de líneas, con salida CTC que no requiere alineamientos a nivel de carácter.
- Análisis cuantitativo de colecciones documentales: generar transcripciones preliminares para búsqueda aproximada de términos en archivos, aceptando la tasa de error como paso previo a indexación.
- Biblioteca digital con revisión asistida: usar la salida del modelo como borrador en una interfaz de corrección, aprovechando `dev_predictions.tsv` para calibrar la tasa de corrección manual esperada (WER 0,8907 implicaría revisión casi completa).
- Benchmark de robustez a preprocesados: emplear el modelo como sujeto de pruebas para medir el impacto de estirado de contraste y otras normalizaciones en el CER sobre manuscritos históricos.

## Benchmarks y rendimiento

| Dataset / split | Métrica | Valor | Condiciones |
|---|---|---|---|
| Pinkas dev (3 páginas, 108 líneas) | CER | 0,3670 | Contraste estirado, decodificación greedy |
| Pinkas dev (3 páginas, 108 líneas) | WER | 0,8907 | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay resultados de test ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: los 87,3 M de parámetros ocupan aproximadamente 350 MB solo de pesos, más buffers de activación que dependen de la resolución de las líneas (no documentada); cómodo en cualquier GPU con ≥2 GB.
- VRAM estimada en fp16: ~175 MB de pesos; cabe en GPUs consumer muy básicas (GTX 1060 6 GB, RTX 3050, etc.).
- GPU recomendadas: no hay recomendación del autor; por tamaño, cualquier GPU consumer moderna (RTX 2060 o superior) es suficiente; A100/H100 no aportan nada para este tamaño.
- Despliegue: no hay instrucciones ni scripts de inferencia publicados; al estar en safetensors, se requiere el código de definición del modelo (no incluido explícitamente en la model card) o un `transformers` compatible con ViT+CTC, que no se documenta.
- Opciones tipo llama.cpp, Ollama o vLLM no son aplicables sin una conversión y un runtime compatible con OCR/CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-adapt-seed43 | 87,3 M | no disponible | OCR de líneas Pinkas (ViT+CTC) | CC-BY-NC-SA 4.0 | Hugging Face (repo pequeño, 0 descargas, 0 likes) |
| Modelos OCR genéricos tipo TrOCR / Kraken / Calamari | variable (decenas a cientos de M) | no disponible | OCR de manuscritos / impresos | variable (MIT, Apache 2.0, etc.) | Disponibles en Hugging Face, GitHub y PyPI |
| Modelos de OCR histórico específicos para hebreo (líneas de investigación) | no disponible | no disponible | Manuscritos hebreos históricos | variable | Publicaciones y datasets, disponibilidad de pesos variable |

No hay comparaciones de rendimiento publicadas entre este modelo y las alternativas citadas; la tabla refleja solo categoría y disponibilidad, no resultados medidos.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe uso comercial y exige compartir bajo la misma licencia cualquier obra derivada; inadecuado para productos comerciales.
- Rendimiento bajo: CER 0,3670 y WER 0,8907 implican que cerca de 9 de cada 10 palabras requieren corrección; el modelo no es apto para transcripción automática sin revisión humana.
- Evaluación muy limitada: solo 3 páginas y 108 líneas de desarrollo, con una única semilla (43); no hay intervalo de confianza ni conjunto de test.
- Dominio muy estrecho: entrenado y evaluado solo sobre el Pinkas; no se documenta generalización a otros documentos, alfabetos o estilos.
- Sin información sobre sesgos: al no describirse el dataset más allá de la referencia, se desconocen sesgos por escriba, época o tipo de página.
- Riesgo de alucinación: en OCR, la decodificación CTC greedy puede producir caracteres espurios en zonas de baja legibilidad; no hay componente de abstención documentado.
- No hay idiomas soportados declarados; la model card sugiere escritura hebrea del Pinkas, pero el metadato del Hub marca idiomas como "no disponibles".
- No se incluye código de inferencia ni tokenizador documentado en la model card; reproducción requiere inspeccionar el repo o el log de entrenamiento.
- Metadatos de evaluación dependientes del preprocesado (estirado de contraste): el rendimiento puede degradarse si se aplica otro preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-adapt-seed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0). No se proporciona URL directa en la model card; buscar en Zenodo.
- Repo del modelo: incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento (accesibles desde la página del modelo en Hugging Face).
