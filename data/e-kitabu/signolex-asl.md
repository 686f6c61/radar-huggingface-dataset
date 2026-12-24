# e-kitabu/SignoLex-ASL

## Resumen

SignoLex-ASL es un modelo de reconocimiento de señas aisladas de la lengua de signos americana (ASL) desarrollado por Hassan Mansour, afiliado a eKitabu y a Open Development & Education. No es un modelo de lenguaje generativo: recibe un clip de una persona realizando una seña y devuelve las cinco etiquetas más probables con sus puntuaciones, cubriendo un vocabulario de 2.731 señas.

Su relevancia radica en la relación entre rendimiento y coste. Con 4.544.526 parámetros, un tamaño tres órdenes de magnitud inferior al de los sistemas basados en modelos fundacionales, alcanza un 81,61 % de top-1 y un 96,45 % de top-5 en el conjunto de test de ASL Citizen, quedando a 0,55 puntos porcentuales del mejor resultado publicado (SignEcho, con al menos 636,4 M de parámetros). Para aplicaciones de accesibilidad en tiempo real o en dispositivos con recursos limitados, esta eficiencia es el argumento principal.

El modelo se distribuye en formato safetensors y se ejecuta mediante un pipeline de la librería MediaPipe para extraer puntos clave de manos, cuerpo y rostro, procesando hasta 96 fotogramas por clip.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (clasificador sobre landmarks de mano, cuerpo y rostro) |
| Parametros totales | 4.544.526 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de hasta 96 fotogramas por clip (máximo 2.048 fotogramas en el script de inferencia) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en safetensors sin variantes cuantizadas |
| Idiomas soportados | `ase` (lengua de signos americana; no es un modelo de texto) |
| Licencia | Propuesta CC BY-NC-SA 4.0 para los pesos y el código de inferencia, sin licencia pública concedida; sujeta además a las restricciones de ASL Citizen (uso solo para investigación no comercial, sin redistribución) |
| Formato de pesos | safetensors; entrada alternativa en `.npz` con landmarks de MediaPipe Holistic |

## Arquitectura y entrenamiento

SignoLex-ASL es un clasificador Conformer que opera sobre secuencias de puntos clave extraídos con MediaPipe Holistic (manos, cuerpo y rostro), con una longitud máxima de 96 fotogramas y una capa de salida de 2.731 clases. El script de inferencia acepta tanto vídeos como archivos `.npz` ya preprocesados con los landmarks, lo que permite separar la extracción de características del cálculo del modelo y paralelizar la primera fase con el parámetro `--workers`.

El entrenamiento se realizó sobre 40.154 clips con validación en 10.304. El checkpoint publicado corresponde a la semilla 2, época 46, seleccionada por la mayor precisión media entre los firmantes de validación (88,43 %). Para los objetivos auxiliares de forma de mano y localización se emplearon anotaciones de ASL-LEX, utilizadas únicamente durante el entrenamiento, mientras que las señas y etiquetas proceden de ASL Citizen (Desai et al.). No se informa de número total de tokens ni de si se aplicó RLHF o DPO, dato coherente con que el modelo no es generativo.

## Capacidades

- Reconocimiento de señas aisladas: clasifica un clip de una única seña frente a un vocabulario de 2.731 etiquetas de ASL.
- Salida probabilística top-5: devuelve las cinco etiquetas más probables con sus puntuaciones, útil para desambiguación aguas abajo.
- Procesamiento de vídeo y de landmarks precalculados: admite vídeo directo o `.npz` con landmarks de MediaPipe Holistic.
- Inferencia por lotes con paralelismo en la extracción de landmarks (`--workers`, `--batch-size`), con salida en JSONL.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general ni audio: es un clasificador cerrado de 2.731 clases.
- No es multilingüe: solo cubre ASL (`ase`) y no traduce a texto ni a otra lengua de signos.

## Casos de uso

- Diccionario de ASL interactivo: dado un clip corto de una seña, la salida top-5 permite mostrar la etiqueta más probable y cuatro alternativas con su confianza, adecuado para apps de aprendizaje por la ventana de 96 fotogramas y los 4,54 M de parámetros.
- Reconocimiento en tiempo real en dispositivos modestos: la inferencia sobre landmarks (no sobre píxeles) reduce el coste computacional, permitiendo ejecución en portátil o en el borde para transcripción de señas aisladas.
- Anotación asistida de corpus de ASL: preetiquetado masivo de clips para revisión humana, con el beneficio de la salida top-5 para filtrar casos ambiguos antes de la revisión.
- Investigación en reconocimiento de señas: línea base ligera y reproducible (semilla 2, época 46) contra la que medir nuevos modelos en el reparto de ASL Citizen.
- Accesibilidad en kioscos o puntos de atención: vocabulario cerrado de señas frecuentes (saludos, números, peticiones) mapeado a acciones del sistema mediante un diccionario de aplicación.
- Evaluación de calidad de grabación: el script devuelve error en clips no utilizables (a diferencia del benchmark, que usó frecuencias de entrenamiento), lo que sirve como filtro de captura en un pipeline de datos.
- Sistemas de búsqueda por seña en archivos de vídeo: preextracción de landmarks a `.npz` y clasificación por lotes con `--workers 4 --batch-size 2` para indexar grandes volúmenes.

## Benchmarks y rendimiento

Resultados en el conjunto de test de ASL Citizen (32.941 clips de 11 firmantes, una puntuación por clip):

| Metrica | Aciertos | Precision |
|---|---|---|
| Top-1 | 26.882 de 32.941 | 81,61 % |
| Top-5 | 31.771 de 32.941 | 96,45 % |

Comparativa en ASL Citizen:

| Modelo | Top-1 | Top-5 | Parametros |
|---|---:|---:|---:|
| SignEcho | 82,16 % | — | ≥636,4 M (est.) |
| SignoLex-ASL (este checkpoint) | 81,61 % | 96,45 % | 4,54 M |
| SignRep | 81,37 % | 96,11 % | ≈52,94 M |
| MoGloss | 78,0 % | 94,0 % | 205,61 M |
| Apple con lateralidad | 74 % | 91 % | 6,6 M |
| Apple sin lateralidad | 69 % | 89 % | 6,6 M |
| I3D | 63,10 % | 86,09 % | 15,09 M |
| ST-GCN | 59,52 % | 82,68 % | 3,79 M |

Notas metodológicas del autor: el modelo de Apple (Lea et al.) usa un reparto 70/15/15 estratificado por firmante, por lo que sus cifras no son directamente comparables; SignRep informa de recall sin especificar el reparto; MoGloss excluyó 13 clips cortos; SignEcho comunica los puestos 1 a 3 tras verificación. La precisión top-1 osciló entre 72,83 % y 91,07 % según el firmante. En tres ejecuciones, SignoLex-ASL promedió 81,73 % de top-1 (rango 81,61 %–81,91 %). Para clips no utilizables, el benchmark usó frecuencias de entrenamiento, mientras que el script devuelve error.

## Requisitos de hardware

- VRAM estimada: cientos de megabytes para los 4,54 M de parámetros en precisión completa (más margen para activaciones y pesos auxiliares de MediaPipe); no se publican cifras de VRAM.
- GPU recomendadas: no se especifica ninguna; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobrada, igual que una CPU.
- Cabida en GPU consumer: sí, con total holgura; el cuello de botella real es la extracción de landmarks con MediaPipe, no la red Conformer.
- Opciones de despliegue: script `inference.py` incluido en el repositorio (Python 3.11, `requirements.txt`), con inferencia por lotes y paralelización de la extracción de landmarks. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles; el README solo menciona los parámetros de paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (ASL Citizen) | Top-5 | Licencia / disponibilidad |
|---|---:|---:|---:|---|
| SignoLex-ASL | 4,54 M | 81,61 % | 96,45 % | CC BY-NC-SA 4.0 propuesta, sin licencia pública; checkpoint en este repo, 0 descargas |
| SignRep | ≈52,94 M | 81,37 % | 96,11 % | Backbone publicado en GitHub (release v0.0.1) |
| MoGloss | 205,61 M | 78,0 % | 94,0 % | No disponible |
| SignEcho | ≥636,4 M (est.) | 82,16 % | — | No disponible |
| I3D | 15,09 M | 63,10 % | 86,09 % | No disponible |
| ST-GCN | 3,79 M | 59,52 % | 82,68 % | No disponible |
| Apple (Lea et al.) | 6,6 M | 74 % (con lateralidad) | 91 % | No directamente comparable por reparto distinto |

SignoLex-ASL obtiene 0,24 puntos más de top-1 que SignRep con una décima parte de parámetros, y 11,3 puntos más que ST-GCN, el único modelo con menos parámetros. Solo queda por detrás de SignEcho, con al menos 140 veces más parámetros según la estimación del autor.

## Limitaciones y advertencias

- Licencia no efectiva: el autor propone CC BY-NC-SA 4.0 pero declara que no concede licencia pública. El permiso para compartir pesos y etiquetas sigue sin resolver porque ASL Citizen limita el uso a investigación no comercial, sin generación de ingresos y prohibiendo la redistribución de datos. En la práctica no hay autorización clara para uso comercial y la situación jurídica de redistribución es incierta.
- Señas fuera del vocabulario: una seña no contemplada puede recibir una puntuación alta para una etiqueta incorrecta, sin umbral de rechazo. En producción es obligatorio añadir una capa de rechazo por confianza.
- Gran variabilidad por firmante: el top-1 varía entre 72,83 % y 91,07 % según el firmante; el porcentaje global esconde un rendimiento muy desigual.
- Alcance restringido: solo señas aisladas, solo ASL (`ase`), máximo 96 fotogramas por secuencia y 2.731 clases; no hay continuo de lenguaje de signos ni reconocimiento de frases.
- Dependencia de MediaPipe Holistic: la calidad del reconocimiento depende íntegramente de la extracción de landmarks; oclusiones o encuadres deficientes degradan la entrada.
- Reproducibilidad: cifras de benchmarks procedentes de distintas metodologías (repartos distintos, clips excluidos, métricas de recall sin especificar) que el propio autor advierte como no directamente comparables.
- Expectativa de uso: 0 descargas y 0 likes en el Hub; el endosado y la validación por terceros son inexistentes.
- Riesgos de sesgo: no se documenta análisis de sesgo por edad, etnia, lateralidad o género, pese a la variabilidad por firmante observada.

## Enlaces

- Hugging Face: https://huggingface.co/e-kitabu/SignoLex-ASL
- DOI: https://doi.org/10.57967/hf/12501
- Autor: https://github.com/suzuya1331
- eKitabu: https://www.ekitabu.com/
- Open Development & Education: https://www.opendeved.net/
- Ficha de ASL Citizen: https://www.microsoft.com/en-us/research/project/asl-citizen/datasheet/
- Licencia de ASL Citizen: https://www.microsoft.com/en-us/research/project/asl-citizen/dataset-license/
- Artículo ASL Citizen (Desai et al.): https://arxiv.org/abs/2304.05934
- SignEcho (arXiv:2612.20616): https://arxiv.org/pdf/2612.20616
- MoGloss (arXiv:2611.25333): https://arxiv.org/pdf/2611.25333
- Modelo de Apple (arXiv:2604.07606): https://arxiv.org/pdf/2604.07606
- Blog de Apple sobre anotaciones de lengua de signos: https://machinelearning.apple.com/research/sign-language-annotations
- SignRep (ICCV 2025): https://openaccess.thecvf.com/content/ICCV2025/papers/Wong_SignRep_Enhancing_Self-Supervised_Sign_Representations_ICCV_2025_paper.pdf
- Repositorio de SignRep: https://github.com/ryanwongsa/SignRep/releases/tag/v0.0.1
- Qwen3-0.6B-Base (base de SignEcho): https://huggingface.co/Qwen/Qwen3-0.6B-Base/blob/main/config.json
- ASL-LEX: https://asl-lex.org/download.html
- Caselli et al.: https://doi.org/10.3758/s13428-016-0742-0
- Sevcikova Sehyr et al.: https://doi.org/10.1093/deafed/enaa038
- Guía de descarga de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
