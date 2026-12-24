# cyttic/exp42-crnn-real-aug-f0k12p

## Resumen

`exp42-crnn-real-aug-f0k12p` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` dentro de un proyecto piloto denominado exp42 sobre el dataset histórico Pinkas. El modelo está especializado en transcribir líneas de texto manuscrito de registros históricos (Pinkas), no en generación de lenguaje natural: se trata de un modelo de visión por computador para lectura de texto en imagen.

La ejecución concreta corresponde a `crnn_f0k12p_real_aug_s42`, entrenada desde cero con semilla 42 sobre 428 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas, con augmentación activada en tiempo de entrenamiento. El autor reporta un CER de 0,1287 y un WER de 0,4309 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

El modelo es relevante como ejemplo de fine-tuning ligero y reproducible sobre datos históricos de bajo recurso, publicado con pesos en safetensors, predicciones de desarrollo y log de entrenamiento. Su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | no disponible (el dataset Pinkas contiene texto manuscrito historico) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imagen: un extractor de características convolucional seguido de una capa recurrente y una cabeza de clasificación por fotograma, entrenada con pérdida CTC (Connectionist Temporal Classification) para alinear secuencias sin segmentación previa a nivel de carácter. El tamaño total de pesos es de 5.329.926 parámetros, lo que la sitúa en la categoría de modelos ligeros aptos para inferencia en CPU.

El entrenamiento parte de cero (finetune from scratch) con semilla 42, sobre 428 líneas reales del dataset Pinkas que abarcan 12 páginas adaptadas. Se aplicó augmentación de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. El particionado corresponde a una rotación de folds con fold 0 como conjunto de validación, dejando fuera las páginas `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR a nivel de línea).
- Transcripción de registros históricos del dominio Pinkas.
- Decodificación CTC greedy para conversión directa de logits a secuencia de caracteres.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general: su única tarea es la lectura de texto en imagen.
- Sin soporte de tool calling, function calling ni agentes.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de registros Pinkas para construir corpus consultables, aprovechando el entrenamiento específico sobre 428 líneas reales del dominio.
- Proyectos de humanidades digitales: generación de transcripciones preliminares que revisores humanos corrigen, con un CER de referencia de 0,1287 en el conjunto de desarrollo.
- Indexación y búsqueda en fondos documentales: extracción de texto por línea para alimentar índices de búsqueda sobre manuscritos digitalizados.
- Investigación en OCR de bajo recurso: punto de partida reproducible (semilla, augmentación, partición de páginas documentados) para comparar estrategias de fine-tuning con pocas muestras.
- Validación de pipelines de augmentación: el modelo permite evaluar el impacto de `pinkas_augment.py` sobre el CER y el WER en un conjunto de desarrollo acotado.
- Docencia y prototipado en visión por computador: modelo de 5,3 millones de parámetros en safetensors, ligero y desplegable en entornos sin GPU para demostrar un pipeline CRNN-CTC completo.
- Evaluación comparativa de decodificación: el autor publica `dev_predictions.tsv`, lo que permite analizar errores de decodificación greedy sobre las 108 líneas de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1287 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,4309 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 millones de parámetros en safetensors, los pesos ocupan decenas de megabytes y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el tamaño del modelo no exige GPU dedicada. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer y en entornos sin GPU (CPU).
- Opciones de despliegue: no se documentan en la información disponible; al estar en safetensors, requiere cargar los pesos con el código de inferencia del autor o un framework compatible con CRNN.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k12p | 5.329.926 | no disponible | CER 0,1287 / WER 0,4309 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas CRNN-CTC genericas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con datos verificables; no se ofrece comparativa numérica frente a terceros.

## Limitaciones y advertencias

- Entrenado con solo 428 líneas reales de 12 páginas: la generalización a otras páginas, fondos o estilos de escritura no está demostrada.
- El WER de 0,4309 en desarrollo es alto; el CER de 0,1287 implica errores frecuentes a nivel de palabra que requieren revisión humana.
- El resultado de desarrollo se obtuvo con contraste estirado y decodificación greedy; no se documentan otras condiciones de inferencia.
- No hay información sobre sesgos, composición lingüística del texto ni cobertura de alfabetos.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; no apto para productos de pago sin autorización.
- El dataset de origen (Pinkas, Zenodo 2019, CC-BY-4.0) impone sus propias condiciones de atribución.
- No se documentan cuantizaciones alternativas, número de descargas ni pipeline de inferencia estándar, lo que dificulta la integración directa en herramientas como vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p
- Dataset Pinkas (Zenodo, 2019, CC-BY-4.0), citado por el autor: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
