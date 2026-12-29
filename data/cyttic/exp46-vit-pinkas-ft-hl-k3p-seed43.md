# cyttic/exp46-vit-pinkas-ft-hl-k3p-seed43

## Resumen

`exp46-vit-pinkas-ft-hl-k3p-seed43` es un modelo de visión por computador desarrollado por el usuario `cyttic` dentro de una serie experimental de lectura de texto histórico. Se trata de un lector CTC basado en Vision Transformer (ViT) ajustado por fine-tuning a partir del checkpoint `cyttic/exp46-vit-pre-hhd-k3p`, con semilla 43, entrenado sobre 83 líneas reales del dataset Pinkas (manuscritos históricos de registros comunitarios judíos).

El modelo resuelve el problema de reconocimiento óptico de escritura manuscrita histórica (HTR) mediante una arquitectura de codificación visual con decodificación CTC, sin necesidad de un decoder autorregresivo. Su relevancia es acotada: es un artefacto experimental de un pipeline de investigación, no un modelo de propósito general.

El entrenamiento incluyó aumento de datos específico del dominio (Pinkas) y evaluación greedy sobre 3 páginas de desarrollo (108 líneas) con contraste estirado, obteniendo un CER de 0,1908 y un WER de 0,5867.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificación CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura ViT con decodificación CTC (Connectionist Temporal Classification), un esquema habitual en HTR que permite alinear secuencias de caracteres sin segmentación previa. El backbone ViT procesa la imagen de la línea manuscrita y produce una secuencia de tokens que la cabeza CTC traduce a la transcripción. No hay un decoder de lenguaje autorregresivo, lo que reduce el coste de inferencia pero también limita el modelado de contexto lingüístico y facilita errores de alucinación a nivel de carácter.

El entrenamiento parte del checkpoint `cyttic/exp46-vit-pre-hhd-k3p` y aplica fine-tuning sobre 83 líneas reales del Pinkas, repartidas en 3 páginas de adaptación. Se activó el aumento de datos del script `exp42_pinkas/pinkas_augment.py` y la semilla fue 43. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se especifica el número de tokens de entrenamiento ni la composición completa del dataset; el conjunto de fine-tuning es muy reducido (83 líneas), lo que sugiere un ajuste de dominio más que un entrenamiento desde cero.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita histórica (HTR) mediante transcripción a nivel de carácter.
- Salida a nivel de línea con métricas CER y WER evaluables.
- Aumento de datos integrado en el pipeline de entrenamiento para robustez frente a variaciones de escritura.
- Entrada de imágenes con preprocesado de contraste estirado (evaluación greedy con este criterio).
- No soporta tool calling ni function calling.
- No hay capacidad de agentes, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades multilingües documentadas (no se indican idiomas).
- No tiene capacidades de visión general más allá del reconocimiento de texto manuscrito.

## Casos de uso

- Digitalización de registros históricos (Pinkas): el modelo transcribe líneas manuscritas de libros comunitarios históricos en un pipeline de OCR/HTR, siendo adecuado porque fue ajustado específicamente sobre ese dominio con aumento de datos.
- Proyectos de investigación en humanidades digitales: transcribir páginas de archivos históricos a texto plano para indexación y búsqueda, aprovechando que el modelo está entrenado con el dataset Pinkas académico.
- Evaluación de pipelines HTR: servir como punto de comparación en experimentos con variantes de semilla y datasets (el sufijo `seed43` sugiere parte de un estudio de reproducibilidad).
- Detección de líneas mal transcritas en control de calidad: el CER/WER por línea permite priorizar revisión humana en transcripciones automatizadas.
- Prototipado de lectores CTC para nuevos corpus históricos: como base de fine-tuning sobre un pequeño conjunto de líneas (83 en este caso) para adaptar un lector ViT a un nuevo archivo.
- Benchmark de referencia para modelos HTR en manuscritos con estilo decorativo o de registro: el WER de 0,5867 indica que es útil como línea base experimental, no como solución de producción sin revisión.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1908 |
| WER (dev) | 0.5867 |
| Lineas evaluadas | 108 |
| Paginas dev | 3 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 M de parámetros en safetensors, los pesos ocupan del orden de 350 MB en fp32 y ~177 MB en fp16; la memoria efectiva depende del tamaño de las imágenes de entrada y del preprocesado, y no está detallada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 son sobradamente capaces.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con latencia mayor.
- Opciones de despliegue: no se proporcionan scripts de despliegue; al ser safetensors con arquitectura ViT + CTC, es desplegable con PyTorch/Transformers si se reconstruye la clase del modelo a partir del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la información proporcionada. Como referencia de categoría, los lectores HTR basados en ViT+CTC (p. ej. las series del autor `cyttic/exp46-*`) son comparables entre sí por construcción, pero no se dispone de datos de otros checkpoints en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp46-vit-pinkas-ft-hl-k3p-seed43 | 88,5 M | no disponible | MIT | Hugging Face (cyttic) |
| Otros checkpoints de la serie exp46 | no disponible | no disponible | MIT (según repo) | Hugging Face (cyttic) |
| Modelos HTR académicos del Pinkas Dataset | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de fine-tuning es muy pequeño (83 líneas, 3 páginas), por lo que la generalización a otras páginas o estilos es incierta.
- El WER de 0,5867 indica un alto porcentaje de errores a nivel de palabra; no es apto para transcripción en producción sin revisión humana.
- Al no usar decoder de lenguaje, el modelo no corrige errores mediante contexto lingüístico y puede producir transcripciones incoherentes.
- No se documentan sesgos ni idiomas soportados; el dominio es manuscrito histórico, no texto contemporáneo.
- La licencia MIT sobre el modelo no exime de cumplir la licencia CC-BY-4.0 del Pinkas Dataset si se redistribuye o se usa con esos datos.
- No hay pipeline, demo ni documentación de API; el uso requiere reconstruir la arquitectura.
- Resultados medidos con decodificación greedy y contraste estirado; el rendimiento con otros preprocesados puede variar.
- No apto para aplicaciones fuera del reconocimiento de texto manuscrito histórico.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-hl-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp46-vit-pre-hhd-k3p
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/ (referencia citada en la model card, sin URL exacta disponible)
