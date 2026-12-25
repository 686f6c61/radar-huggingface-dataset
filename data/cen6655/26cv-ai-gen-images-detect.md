# cen6655/26CV-ai-gen-images-detect

## Resumen

KD7 Full es un clasificador de imágenes binario para detectar imágenes generadas por IA, desarrollado por el usuario cen6655 (repo `cenLily/26CV-ai-picture-detect`) en el contexto de una competición de curso alojada en Kaggle. El modelo resuelve el problema de distinguir entre imágenes reales y sintéticas mediante una única red DenseNet-121 de 7,005,281 parámetros que consume 15 canales de entrada: RGB, residuos de píxeles vecinos (NPR) y filtros de paso alto (SRM).

Su relevancia radica en la destilación de conocimiento aplicada a una tarea de visión por computador: un estudiante de 7,01M de parámetros reduce en un 98,70 % los parámetros de inferencia respecto a un ensamblado docente de 40 clasificadores (540,69M en total) y, aun así, obtiene una puntuación superior en el leaderboard público de la competición (0,80600 frente a 0,79600). El modelo se distribuye como paquete de pesos PyTorch, con scripts de inferencia y dependencias fijadas, orientado a reproducir el envío de la competición.

La ficha se limita a la información disponible en la model card y los metadatos de Hugging Face. No hay documentación sobre licencia, composición del dataset de entrenamiento ni resultados de benchmarks estándar (MMLU, HumanEval, etc.), que no aplican a un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (clasificador de imagen, entrada de 15 canales) |
| Parametros totales | 7.005.281 (7,01 M) para el estudiante KD7 Full |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entrada de 512 × 512 píxeles) |
| Tipos de cuantizacion | No disponible (inferencia en BF16 y FP32 documentada) |
| Idiomas soportados | No aplica; los tags `en` y `zh` se refieren al idioma de la documentación, no a capacidades lingüísticas |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`kd7_full_student.pt`, `checkpoint` con `model`, `args`) y archivos `tar` con los paquetes completos |

Otros datos del repositorio: tamaño del repo en Hugging Face de 2,6 GB (mayoritariamente paquetes de profesor, podas y ablaciones); el archivo recomendado `student/kd7_full.tar` ocupa 27,34 MiB. Librería `pytorch`, pipeline `image-classification`, referenciado con Python 3.11, PyTorch 2.6.0 y torchvision 0.21.0.

## Arquitectura y entrenamiento

El estudiante es una única DenseNet-121 que recibe un tensor NCHW de 15 canales calculado internamente por la propia red a partir de la imagen RGB normalizada en [0, 1] a 512 × 512: tres canales RGB, tres canales de residuos de píxeles vecinos (neighboring-pixel residuals) y nueve canales de filtros de paso alto (SRM). La red devuelve un único logit por imagen; la decisión se obtiene mediante un umbral, y la model card advierte explícitamente de que hay que evitar normalizar dos veces la entrada.

El profesor (B6) no se usa en inferencia: es un ensamblado de 40 clasificadores (540,69M parámetros) que agrupa ocho variantes de modelo repartidas en cinco folds; cada imagen de entrenamiento recibe las predicciones de los ocho clasificadores que mantuvieron fuera su fold. El procesado final promedia múltiples vistas (la model card se corta en la sección de límites de evaluación, por lo que no se detalla el número exacto de vistas ni el umbral). Los controles documentados permiten aislar el efecto de la destilación: el estudiante con etiquetas duras (hard labels) obtiene 0,79600 en datos completos y 0,79500 en el fold 0, mientras que el estudiante destilado en el fold 0 alcanza 0,79700 y el destilado con todos los datos llega a 0,80600. No se detalla en la documentación disponible el número de tokens equivalentes (n/a), la composición del dataset ni si hubo técnicas de regularización adicionales.

## Capacidades

- Clasificación binaria de imágenes: devuelve un logit donde valores más altos indican mayor evidencia de que la imagen es generada por IA.
- Detección de artefactos forenses de imagen sintética mediante residuos de píxeles vecinos y filtros de paso alto (SRM), además de la señal RGB.
- Inferencia en una y dos vistas por imagen (el script `score_image.py` usa dos vistas en FP32 sobre CPU por defecto).
- Ejecución independiente del profesor, del repositorio de entrenamiento y del resto de paquetes.
- Exposición de interfaz programática: carga del checkpoint con `torch.load(..., weights_only=True)` y construcción del modelo con `build_model(ckpt["args"]["model"])`.
- Verificación de integridad mediante `SHA256SUMS.txt` y comprobación de reproducibilidad con `predict.py --check` (informa de `1000/1000 reference labels matched`).
- No es un modelo multimodal generativo: no genera texto, código ni respuestas; no hay tool calling ni capacidades de agente.
- Multilingüismo: no aplica; la documentación está en inglés y chino.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes subidas por usuarios con un clasificador de 7,01M de parámetros que puede ejecutarse en CPU para triage inicial y en GPU para lotes grandes.
- Detección de desinformación visual en medios: priorizar manualmente las imágenes con logit alto para revisión editorial, usando el logit como puntuación de prioridad en lugar de como veredicto binario.
- Verificación de autenticidad en marketplaces y anuncios: comprobar fotos de producto o de inmuebles antes de publicarlas, aprovechando que el modelo procesa 1.000 imágenes en aproximadamente 3,52 s en una A100 80GB PCIe (sin decodificación de imagen).
- Revisión de datasets académicos: auditar corpus de imágenes antes de entrenar otros modelos, etiquetando las imágenes con mayor probabilidad de ser sintéticas para su inspección.
- Flujos de peritaje forense preliminar: usar el logit como indicador de evidencia ("higher scores indicate stronger evidence for the generated class") que acompaña a un análisis humano posterior, nunca como decisión final.
- Investigación sobre destilación de conocimiento: reproducir los experimentos de poda y ablación (slim58, slim15, controles de etiquetas duras) para estudiar la transferencia de profesor a estudiante en clasificación de imágenes.
- Integración en pipelines de control de calidad de generación de imágenes sintéticas: detectar imágenes reales filtradas por error en un flujo de generación por IA comprobando el logit de cada imagen.
- Evaluación comparativa de detectores de IA: punto de partida barato (27,34 MiB de paquete) para comparar con otros detectores en el mismo conjunto de prueba.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del leaderboard público de la competición del curso. No se incluyen benchmarks estándar de visión por computador.

| Variante | Clasificadores | Parámetros | Puntuación pública | Predicciones de IA por 1.000 imágenes |
|---|---:|---:|---:|---:|
| KD7 Full (estudiante destilado, datos completos) | 1 | 7,01 M | 0,80600 | 350 |
| B6 (ensamblado de referencia, profesor) | 40 | 540,69 M | 0,79600 | 340 |
| slimming slim58 (selección de 4 modelos) | 4 | 57,65 M | 0,79000 | 340 |
| slimming slim15 (selección de 3 modelos) | 3 | 15,54 M | 0,78800 | 332 |
| KD7 fold 0 (destilación fold 0) | 1 | 7,01 M | 0,79700 | 327 |
| KD7 Full control (etiquetas duras) | 1 | 7,01 M | 0,79600 | 328 |
| KD7 control (etiquetas duras, fold 0) | 1 | 7,01 M | 0,79500 | 321 |

Datos de rendimiento de inferencia: aproximadamente 3,52 s para 1.000 imágenes en caché con dos vistas BF16 por imagen sobre una A100 80GB PCIe, excluyendo decodificación, carga de checkpoint y selección de umbral. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware

- Inferencia en GPU: el paquete está probado en una A100 80GB PCIe con BF16 y batch size 64; el footprint real de un DenseNet-121 de 7M de parámetros es pequeño, pero la model card no publica VRAM medida.
- Batch reducido para GPUs menores: la documentación recomienda `--batch-size 8` para tarjetas más pequeñas.
- Ejecución en CPU: soportada con `--device cpu`; `score_image.py` usa CPU en FP32 por defecto.
- GPUs de referencia documentadas: A100 80GB PCIe (entorno de ejecución de los runs de referencia con Linux y CUDA 12.4). No se confirman otros modelos concretos.
- Despliegue: paquetes `tar` autocontenidos con PyTorch 2.6.0 y torchvision 0.21.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a clasificadores de imagen.
- Latencia y throughput: alrededor de 0,00352 s por imagen en el modo cronometrado (dos vistas BF16, A100 80GB); se advierte de que cambios de hardware, precisión o batch pueden alterar las predicciones.
- Comprobaciones de integridad: `sha256sum -c SHA256SUMS.txt`; el script de predicción admite `--workers 0` si no hay multiprocesado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Puntuación disponible | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| KD7 Full | Estudiante DenseNet-121 destilado | 7,01 M | 0,80600 (leaderboard del curso) | no disponible | Hugging Face, paquete de 27,34 MiB |
| B6 teacher | Ensamblado de 40 clasificadores | 540,69 M | 0,79600 | no disponible | Hugging Face, paquete `teacher/b6_40model.tar` |
| slim58 / slim15 | Ensamblados podados de 4 y 3 modelos | 57,65 M / 15,54 M | 0,79000 / 0,78800 | no disponible | Hugging Face |
| Gaussian Bayesian / CFN (detectores alternativos) | Clasificadores forenses (Gaussian Bayesian, CNNDetection, CNNDetection/Co-) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La comparación con detectores de imágenes generadas de carácter general no puede realizarse porque la model card no aporta métricas cruzadas con modelos externos. Las únicas alternativas comparables documentadas son las variantes del propio proyecto (profesor y ensamblados podados).

## Limitaciones y advertencias

- La puntuación de `score_image.py` es un logit de dos vistas en FP32, no una probabilidad ni una decisión verificada de autenticidad; no ha sido validada con umbral por imagen.
- Los runs de datos completos no tienen conjunto de validación etiquetado independiente y las etiquetas de prueba no están disponibles; las puntuaciones provienen de los envíos registrados del equipo.
- El leaderboard se consultó durante el desarrollo: existe riesgo de sobreajuste a la métrica pública de la competición.
- Cambios de hardware, precisión o batch size pueden alterar las predicciones, según la propia model card.
- La comprobación `--check` solo confirma la coincidencia de IDs y etiquetas de referencia (`1000/1000`), no la calidad de la predicción.
- La model card se corta en la sección "Evaluation limits", por lo que los detalles sobre el número de vistas y el umbral no están disponibles.
- Licencia no disponible: debe confirmarse con el autor antes de cualquier uso comercial.
- El entrenamiento procede de una competición de curso con un dataset y unas etiquetas propietarias; la generalización a otros dominios de imagen (fotos de cámara, contenido médico, satélite) no está documentada.
- Riesgo de sesgo por dominio y por generador: no se documentan qué modelos generativos formaron el conjunto de entrenamiento ni cómo se comporta el detector frente a generadores no vistos.
- No es un modelo de texto ni multimodal generativo: no ofrece razonamiento, generación ni tool calling.
- Los tags `en` y `zh` describen la documentación, no la capacidad del clasificador (que no procesa lenguaje).
- Formato de entrada estricto: NCHW, RGB, 512 × 512, floats en [0, 1] y sin aplicar normalización externa, bajo riesgo de doble normalización.

## Enlaces

- Hub: https://huggingface.co/cen6655/26CV-ai-gen-images-detect
- Código y logs del proyecto (commit fijado): https://github.com/cenLily/26CV-ai-picture-detect/tree/00c7bb94b471ef7ecc745c14f0eb7ad6c61d07c8
- Controles de destilación: https://github.com/cenLily/26CV-ai-picture-detect/tree/00c7bb94b471ef7ecc745c14f0eb7ad6c61d07c8/experiments/distill7
- Estudio de subconjuntos (slimming): https://github.com/cenLily/26CV-ai-picture-detect/tree/00c7bb94b471ef7ecc745c14f0eb7ad6c61d07c8/experiments/slimming
- Competición de referencia: https://www.kaggle.com/competitions/ai-generated-image-detection
