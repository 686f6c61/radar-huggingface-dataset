# e-kitabu/SignoLex-ASL

## Resumen

SignoLex-ASL es un modelo de reconocimiento de lengua de signos americana (ASL) aislada, desarrollado por Hassan Mansour en el marco de eKitabu y Open Development & Education. Su tarea es recibir un clip de vídeo en el que una persona ejecuta una única seña y devolver las cinco etiquetas más probables junto con sus puntuaciones, sobre un vocabulario de 2.731 señas. No es un modelo de lenguaje generativo, sino un clasificador de secuencias construido sobre una arquitectura Conformer (SignoConformer) que procesa landmarks de manos, cuerpo y cara extraídos con MediaPipe Holistic.

El modelo destaca por su eficiencia: con 4.544.526 parámetros, alcanza un 81,61 % de precisión top-1 y un 96,45 % de precisión top-5 en el conjunto de test de ASL Citizen (32.941 clips de 11 signantes), situándose a 0,55 puntos porcentuales del mejor resultado publicado (SignEcho, con al menos 636,4 M de parámetros estimados). Es, por tanto, una alternativa de muy bajo coste computacional para investigación en reconocimiento de señas aisladas.

La relevancia actual radica en que demuestra que un modelo de menos de 5 M de parámetros puede competir con sistemas basados en LLM de cientos de millones de parámetros en esta tarea, lo que facilita el despliegue en entornos con recursos limitados. La licencia propuesta es CC BY-NC-SA 4.0, pero el autor advierte explícitamente de que no otorga licencia pública alguna mientras no se resuelva la permisibilidad de redistribución de los datos de ASL Citizen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (SignoConformer) sobre landmarks de MediaPipe Holistic |
| Parametros totales | 4.544.526 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencias de hasta 96 frames en entrenamiento y clips de hasta 2.048 frames en inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ase (lengua de signos americana) |
| Licencia | CC BY-NC-SA 4.0 propuesta, sin licencia pública concedida (ver advertencias) |
| Formato de pesos | safetensors (librería mediapipe / PyTorch) |

## Arquitectura y entrenamiento

SignoConformer es un modelo Conformer de 4.544.526 parámetros que opera sobre landmarks de manos, cuerpo y cara extraídos con MediaPipe Holistic. Procesa secuencias de hasta 96 frames durante el entrenamiento. El pipeline de inferencia acepta clips de hasta 2.048 frames o ficheros `.npz` con landmarks de MediaPipe Holistic ya extraídos, y devuelve las cinco etiquetas más probables con sus puntuaciones por clip.

El entrenamiento se realizó sobre 40.154 clips con 10.304 clips de validación. La mejor configuración fue la semilla 2, época 46, con una precisión media del 88,43 % entre los signantes de validación. El autor señala que un signante aportó dos clips. Como objetivos auxiliares de entrenamiento se emplearon etiquetas de forma de mano y localización procedentes de ASL-LEX (solo para entrenamiento). No se documenta el uso de RLHF ni DPO, algo coherente con un clasificador supervisado.

## Capacidades

- Clasificación de señas aisladas de ASL sobre un vocabulario de 2.731 señas.
- Devuelve top-5 de etiquetas con puntuaciones por clip.
- Procesamiento de landmarks de manos, cuerpo y cara mediante MediaPipe Holistic.
- Acepta vídeo (clips de hasta 2.048 frames) o ficheros `.npz` con landmarks preextraídos.
- Extracción paralela de landmarks con `--workers` y procesamiento por lotes con `--batch-size`.
- No soporta generación de texto, tool calling, agentes, visión general ni capacidades multilingües más allá de ASL.

## Casos de uso

- Investigación en reconocimiento de señas aisladas: el modelo sirve como línea base reproducible y ligera para comparar métodos en ASL Citizen, con métricas publicadas de top-1 y top-5 y código de inferencia incluido.
- Evaluación comparativa de arquitecturas: con 4,54 M de parámetros y un 81,61 % top-1, permite medir la relación coste-rendimiento frente a modelos basados en LLM como SignEcho o MoGloss en un mismo conjunto de test.
- Prototipado de aplicaciones de accesibilidad en entornos con recursos limitados: al caber en CPU o en GPUs de gama baja, puede integrarse en demos educativas o herramientas de aprendizaje de vocabulario ASL.
- Clasificación por lotes de corpus de vídeo: el script `inference.py` con `--workers` y `--batch-size` permite procesar directorios completos de clips y volcar resultados en JSONL para análisis posteriores.
- Anotación asistida de clips: el top-5 con puntuaciones puede usarse como preetiquetado para revisión humana en la construcción de nuevos conjuntos de datos de señas.
- Validación de pipelines de extracción de landmarks: al aceptar `.npz` con landmarks de MediaPipe Holistic, permite aislar el rendimiento del clasificador respecto al extractor de características.

## Benchmarks y rendimiento

Resultados en el conjunto de test de ASL Citizen (32.941 clips de 11 signantes, cada clip puntuado una vez):

| Metrica | Correctos | Precision |
|---|---:|---:|
| Top-1 | 26.882 de 32.941 | 81,61 % |
| Top-5 | 31.771 de 32.941 | 96,45 % |

Comparativa publicada por el autor en ASL Citizen:

| Modelo | Top-1 | Top-5 | Parametros |
|---|---:|---:|---:|
| SignEcho | 82,16 % | — | ≥636,4 M (est.) |
| SignoLex-ASL (este checkpoint) | 81,61 % | 96,45 % | 4,54 M |
| SignRep | 81,37 % | 96,11 % | ≈52,94 M |
| MoGloss | 78,0 % | 94,0 % | 205,61 M |
| Apple model with handedness | 74 % | 91 % | 6,6 M |
| Apple model without handedness | 69 % | 89 % | 6,6 M |
| I3D | 63,10 % | 86,09 % | 15,09 M |
| ST-GCN | 59,52 % | 82,68 % | 3,79 M |

Notas del autor: la precisión top-1 varía entre signantes del 72,83 % al 91,07 %. En tres ejecuciones, SignoConformer promedió 81,73 % top-1 (rango 81,61 %–81,91 %). El modelo de Apple (Lea et al.) usó una partición 70/15/15 estratificada por signante, por lo que sus cifras no son directamente comparables. MoGloss excluyó 13 clips cortos. SignRep informa de recall sin especificar la partición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,54 M de parámetros en safetensors, el peso del modelo es del orden de decenas de MB en FP32, aunque no se documenta el consumo real.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs consumer (RTX 4090, RTX 3060, etc.) y previsiblemente para CPU, pero el autor no publica requisitos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se aportan mediciones.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, con dependencias en `requirements.txt`, librería mediapipe y pesos safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible. El script permite paralelizar la extracción de landmarks con `--workers` y el procesamiento por lotes con `--batch-size`.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (ASL Citizen) | Top-5 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SignoLex-ASL | 4,54 M | 81,61 % | 96,45 % | CC BY-NC-SA 4.0 propuesta, sin licencia pública | Pesos en Hugging Face (e-kitabu/SignoLex-ASL) |
| SignEcho | ≥636,4 M (est.) | 82,16 % | — | no disponible | Paper arXiv:2612.20616 |
| SignRep | ≈52,94 M | 81,37 % | 96,11 % | no disponible | Backbone en GitHub (ryanwongsa/SignRep) |
| MoGloss | 205,61 M | 78,0 % | 94,0 % | no disponible | Paper arXiv:2611.25333 |
| I3D | 15,09 M | 63,10 % | 86,09 % | no disponible | Paper arXiv:2304.05934 |
| ST-GCN | 3,79 M | 59,52 % | 82,68 % | no disponible | Paper arXiv:2304.05934 |

SignoLex-ASL ocupa el segundo puesto en top-1 y el primero en top-5 de la comparativa publicada, con el segundo menor número de parámetros (solo ST-GCN tiene menos). Frente a SignEcho, la diferencia en top-1 es de 0,55 puntos porcentuales con al menos 140 veces menos parámetros estimados.

## Limitaciones y advertencias

- Las señas fuera del vocabulario pueden recibir una puntuación alta para una etiqueta incorrecta; el modelo no detecta señas desconocidas de forma fiable.
- La precisión top-1 varía notablemente entre signantes (72,83 %–91,07 %), lo que indica sensibilidad a la variabilidad individual.
- La licencia CC BY-NC-SA 4.0 es solo una propuesta y el autor declara explícitamente que no otorga licencia pública alguna.
- ASL Citizen (Microsoft) limita su uso a investigación no comercial que no genere ingresos y prohíbe la redistribución de datos; la permisión para compartir los pesos y etiquetas sigue sin resolverse.
- ASL-LEX, usado para objetivos auxiliares de entrenamiento, lista tanto CC BY 4.0 como CC BY-NC 4.0 en su web.
- No se documentan sesgos demográficos, raciales o de género del modelo.
- El modelo solo cubre ASL aislada; no reconoce lenguaje de signos continuo ni otras lenguas de signos.
- Los clips de más de 2.048 frames no son aceptados; para clips no utilizables el script devuelve un error (el benchmark usó frecuencias de entrenamiento para esos casos).
- No se documenta cuantización ni formato GGUF, por lo que el despliegue fuera del script de PyTorch/MediaPipe no está soportado oficialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e-kitabu/SignoLex-ASL
- DOI: https://doi.org/10.57967/hf/12501
- Perfil del autor en GitHub: https://github.com/suzuya1331
- eKitabu: https://www.ekitabu.com/
- Open Development & Education: https://www.opendeved.net/
- ASL Citizen (datasheet): https://www.microsoft.com/en-us/research/project/asl-citizen/datasheet/
- ASL Citizen (licencia del dataset): https://www.microsoft.com/en-us/research/project/asl-citizen/dataset-license/
- Paper ASL Citizen (Desai et al.): https://arxiv.org/abs/2304.05934
- Paper SignEcho: https://arxiv.org/pdf/2612.20616
- Paper MoGloss: https://arxiv.org/pdf/2611.25333
- Paper Apple (Lea et al.): https://arxiv.org/pdf/2604.07606
- Blog Apple sobre anotaciones de lengua de signos: https://machinelearning.apple.com/research/sign-language-annotations
- Paper SignRep (ICCV 2025): https://openaccess.thecvf.com/content/ICCV2025/papers/Wong_SignRep_Enhancing_Self-Supervised_Sign_Representations_ICCV_2025_paper.pdf
- Backbone SignRep en GitHub: https://github.com/ryanwongsa/SignRep/releases/tag/v0.0.1
- ASL-LEX (descarga): https://asl-lex.org/download.html
- Caselli et al. (ASL-LEX): https://doi.org/10.3758/s13428-016-0742-0
- Sevcikova Sehyr et al. (ASL-LEX): https://doi.org/10.1093/deafed/enaa038
