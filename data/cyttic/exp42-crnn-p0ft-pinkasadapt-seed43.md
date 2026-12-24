# cyttic/exp42-crnn-p0ft-pinkasadapt-seed43

## Resumen

`exp42-crnn-p0ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) de arquitectura CRNN con decodificación CTC, publicado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del modelo base `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con la semilla 43 sobre 564 líneas reales del corpus Pinkas procedentes de 18 páginas adaptadas. El modelo está orientado a la lectura de texto manuscrito histórico, no a generación de texto libre.

El repositorio tiene un tamaño declarado de 0.0 GB y 5.329.926 parámetros de pesos según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en CPU o GPU de consumo. Su relevancia radica en la especialización en el conjunto Pinkas (documentos manuscritos históricos), un dominio con escasez de datos anotados y con métricas de referencia publicadas por el propio autor.

La información pública disponible es limitada: no se detallan arquitectura interna, contexto, cuantizaciones ni idiomas, y la licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN (red convolucional recurrente) con cabecera CTC para lectura de líneas de texto manuscrito. Se obtiene mediante ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 43. El conjunto de ajuste está formado por 564 líneas reales del corpus Pinkas, distribuidas en 18 páginas adaptadas.

No se publican en la información disponible detalles sobre el número de tokens de entrenamiento, composición completa del dataset, técnicas de regularización, número de épocas ni uso de RLHF/DPO (no aplicable a un modelo HTR). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea mediante CTC.
- Lectura de texto manuscrito histórico del dominio Pinkas.
- Evaluación greedy de las predicciones (según la model card).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni audio.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidad especial: adaptación específica al corpus Pinkas; no se mencionan otros modos.

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo transcribe líneas de páginas del corpus Pinkas, un dominio concreto con escritura manuscrita, aprovechando el ajuste fino sobre 564 líneas reales.
- Procesamiento por lotes de líneas segmentadas: al ser un lector de líneas, se integraría en un pipeline previo de segmentación de página seguido de inferencia CRNN + CTC para obtener transcripciones.
- Investigación en HTR histórico: sirve como punto de partida o referencia reproducible (semilla 43, `results.json` y `dev_predictions.tsv`) para comparar experimentos sobre el mismo dataset.
- Evaluación de métricas CER/WER: el modelo y sus predicciones de desarrollo permiten reproducir el cálculo de CER 0.1640 y WER 0.5339 sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy).
- Prototipado en entornos con recursos limitados: con ~5,3 millones de parámetros, es viable ejecutarlo en CPU o en GPU de consumo para pruebas de concepto.
- Anotación asistida: las transcripciones pueden servir como borrador para revisión humana en proyectos de catalogación archivística, dado el WER de 0.5339 que exige corrección.
- Filtrado o indexación de documentos: extracción aproximada de texto para búsqueda sobre fondos manuscritos, aceptando el nivel de error actual.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1640 |
| WER (dev) | 0.5339 |
| Lineas de desarrollo | 108 |
| Paginas de desarrollo | 3 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, la huella de pesos es del orden de decenas de MB en precisión estándar (estimación orientativa, no publicada).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU moderna sería suficiente (estimación orientativa).
- GPU de consumo: previsiblemente apto para GPU de consumo e incluso CPU, al tratarse de un modelo de ~5,3 M de parámetros (estimación orientativa).
- Opciones de despliegue: no documentadas; el formato safetensors permite cargarlo con frameworks de PyTorch, pero no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI (no disponible para este tipo de modelo HTR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos verificables. El único punto de referencia citado es el checkpoint base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-pinkasadapt-seed43 | 5.329.926 | no disponible | CER 0.1640 / WER 0.5339 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado como base) |
| Otros modelos HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER de 0.5339 en desarrollo indica un alto porcentaje de palabras erróneas; no es apto para transcripción sin revisión humana.
- Las métricas se obtuvieron en condiciones específicas (3 páginas, 108 líneas, contraste estirado, decodificación greedy) y pueden no generalizar a otras páginas o dominios.
- El ajuste fino se realizó con solo 564 líneas de 18 páginas: riesgo de sobreajuste al dominio Pinkas y baja generalización fuera de él.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto, hereda las características y posibles sesgos de ese material.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existen errores de sustitución, omisión e inserción propios de CTC.
- Idiomas no declarados en los metadatos; no se garantiza cobertura multilingüe.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir igual; cualquier producto comercial requeriría autorización del autor.
- Los datos Pinkas provienen de Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), con obligaciones de atribución.
- Repositorio sin descargas ni likes y con tamaño declarado de 0.0 GB: la disponibilidad efectiva de los ficheros debe verificarse antes de usarlo en producción.
- No se documentan pipeline, idiomas ni requisitos de hardware, lo que dificulta su integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset de referencia: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
