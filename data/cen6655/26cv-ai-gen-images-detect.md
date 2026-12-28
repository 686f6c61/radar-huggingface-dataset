# cen6655/26CV-ai-gen-images-detect

## Resumen

KD7 Full es un clasificador de imágenes diseñado para detectar imágenes generadas por inteligencia artificial. Lo desarrolla el usuario cen6655 (repositorio GitHub cenLily) en el marco de una competición de visión por computador, y se distribuye en Hugging Face bajo el identificador `cen6655/26CV-ai-gen-images-detect`. El modelo resuelve el problema de distinguir imágenes sintéticas de imágenes reales, un caso de uso cada vez más demandado en moderación de contenido, verificación de autenticidad y protección de marcas.

La propuesta técnica es una destilación de conocimiento: un estudiante DenseNet-121 de 7.005.281 parámetros aprende a replicar las predicciones de un ensamblado docente de 40 clasificadores (540,69 M de parámetros) repartidos en cinco familias de arquitecturas. El estudiante alcanza 0,80600 en el leaderboard público de la competición, superando al ensamblado docente (0,79600) con un 98,70 % menos de parámetros de inferencia.

Su relevancia práctica radica en la eficiencia: el paquete recomendado (`student/kd7_full.tar`) ocupa 27,34 MiB, incluye código de inferencia, configuración y dependencias fijadas, y no requiere el docente en producción. El contexto de la ficha está limitado a la información publicada en la model card y el repositorio; no se dispone de la arquitectura textual del docente ni de los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 con stem de 15 canales (RGB, residuos entre píxeles vecinos y filtros de paso alto) |
| Parametros totales | 7.005.281 parámetros (estudiante); el ensamblado docente B6 suma 540,69 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | No disponible (pesos BF16 en inferencia) |
| Idiomas soportados | en, zh (etiquetas del repositorio) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch empaquetados en archivos `.tar`; librería PyTorch 2.6.0 y torchvision 0.21.0 |

## Arquitectura y entrenamiento

El estudiante es una única red DenseNet-121 con un stem de 15 canales que combina la imagen RGB original, residuos entre píxeles vecinos (NPR) y filtros de paso alto (SRM), una técnica habitual en análisis forense de imágenes para exponer artefactos de generación. El docente B6 es un ensamblado de 40 clasificadores organizado en cinco familias con igual peso, ocho variantes y cinco folds por variante; cada imagen de entrenamiento recibe predicciones de los ocho clasificadores que no la incluyeron en su fold.

El entrenamiento del estudiante se basa en destilación de conocimiento sobre las puntuaciones del docente, con tres épocas y dos vistas emparejadas por imagen. Los experimentos publicados incluyen controles con etiquetas duras (0,79600 en el conjunto completo y 0,79500 en el fold 0), un entrenamiento desde cero con inicialización aleatoria (0,78800) y una destilación desde un docente podado de 25 clasificadores (371,96 M) que reproduce exactamente las predicciones de KD7 Full (0,80600) con un solo modelo de 7,01 M. Todos los entrenamientos a datos completos usan 8.000 identificadores de imagen etiquetados y carecen de validación independiente.

## Capacidades

- Clasificación binaria de imágenes: distingue imágenes generadas por IA de imágenes reales, devolviendo una puntuación por imagen.
- Detección basada en artefactos forenses: el stem de 15 canales explota residuos entre píxeles y filtros de paso alto, no solo apariencia visual.
- Inferencia con dos vistas BF16 por imagen, lo que mejora la puntuación frente a una sola vista.
- Puntuación individual mediante `score_image.py`, que devuelve la puntuación bruta sin umbral calibrado por imagen.
- Despliegue independiente del docente y del repositorio de entrenamiento: el paquete de 27,34 MiB es autosuficiente.
- No dispone de tool calling, razonamiento multi-paso, generación de texto, visión generalista ni modo de pensamiento.

## Casos de uso

- Moderación de contenido en plataformas: integrar el clasificador como filtro previo antes de la revisión humana, usando las puntuaciones brutas para ordenar la cola de revisión y reducir el volumen de imágenes a inspeccionar.
- Verificación de autenticidad en medios de comunicación: comprobar imágenes recibidas de agencias o fuentes externas antes de publicarlas, con un modelo de 7,01 M parámetros que cabe en cualquier GPU de consumo.
- Protección de marcas y publicidad: detectar creatividades generadas por IA en inventarios de anuncios o catálogos de producto, donde el coste por imagen es crítico y un modelo pequeño permite procesar lotes grandes.
- Detección de fraude documental visual: analizar fotos de comprobantes o identificadores adjuntos en flujos de alta de usuarios, combinando la puntuación del modelo con reglas de negocio.
- Investigación académica sobre forense de imágenes: reproducir los experimentos de destilación, poda de familias y controles con etiquetas duras usando los paquetes y scripts publicados en el repositorio.
- Sistemas de clasificación a gran escala en entornos con recursos limitados: desplegar el modelo en CPU o en GPU de gama media para pipelines que procesan millones de imágenes al día, sacrificando precisión máxima a cambio de latencia y memoria.
- Aprendizaje y docencia en visión por computador: el paquete `kd7_full.tar` incluye código, configuración y dependencias fijadas, y el repositorio documenta los controles de destilación paso a paso.

## Benchmarks y rendimiento

Solo se publican puntuaciones del leaderboard público de la competición del curso, sin métricas estándar como MMLU o HumanEval porque no aplican a un clasificador de imágenes.

| Modelo | Clasificadores | Parámetros | Puntuación pública | AI predichas / 1.000 |
|---|---:|---:|---:|---:|
| KD7 Full (estudiante destilado) | 1 | 7,01 M | 0,80600 | 350 |
| Destilación 25-modelos, fold 0 | 1 | 7,01 M | 0,79900 | 329 |
| Ensamblado B6 de referencia | 40 | 540,69 M | 0,79600 | 340 |
| KD7 Full con etiquetas duras | 1 | 7,01 M | 0,79600 | 328 |
| KD7 fold 0 destilado | 1 | 7,01 M | 0,79700 | 327 |
| Selección de cuatro modelos | 4 | 57,65 M | 0,79000 | 340 |
| Selección de tres modelos | 3 | 15,54 M | 0,78800 | 332 |
| Entrenamiento desde cero (época 44) | 1 | 7,01 M | 0,78800 | 308 |
| Control fold 0 con etiquetas duras | 1 | 7,01 M | 0,79500 | 321 |
| Baselines de poda de familias (docente) | 25 | 371,96 M | 0,79900 (mejor caso) | No disponible |

La ablación de eliminación de familias sobre el docente reporta: sin ResNet multi-escala 0,79900; sin SE-ResNeXt 0,79500; sin DenseNet 0,79400; sin Patch16 0,79100; sin Pure-RGB 0,78900. El throughput medido es de aproximadamente 3,52 segundos para 1.000 imágenes en caché sobre una A100 80GB PCIe, con dos vistas BF16 por imagen y excluyendo decodificación, carga de checkpoint y selección de umbral.

## Requisitos de hardware

- VRAM estimada: varios cientos de MB para el estudiante en BF16 (7,01 M de parámetros); el ensamblado docente de 540,69 M requiere del orden de 1-2 GB en BF16.
- GPU recomendadas: A100 80GB PCIe para el rendimiento medido; cualquier GPU con soporte BF16 (RTX 4090, RTX 3090, L4, T4) es suficiente para el estudiante.
- Cabe en GPU de consumo: sí, el estudiante de 7,01 M parámetros puede ejecutarse en GPUs de 8 GB o incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch 2.6.0 con torchvision 0.21.0 y CUDA habilitado, según las instrucciones del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: unos 3,52 ms por imagen en A100 80GB con imágenes ya decodificadas y dos vistas BF16; la decodificación y la carga del checkpoint se suman aparte.

## Comparativa con modelos similares

| Modelo | Parámetros | Puntuación pública | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| KD7 Full (estudiante) | 7,01 M | 0,80600 | No disponible | Paquete de 27,34 MiB en el repositorio |
| Ensamblado B6 (docente) | 540,69 M | 0,79600 | No disponible | Parte del repositorio de experimentos |
| Docente podado de 25 clasificadores | 371,96 M | 0,79900 | No disponible | Reutiliza checkpoints del B6 |
| Selección de tres modelos | 15,54 M | 0,78800 | No disponible | Paquete de poda del repositorio |

No se dispone de comparación con detectores de imágenes generadas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial o redistribución es necesario contactar con el autor para confirmar los términos.
- Las puntuaciones son del leaderboard público del curso y el leaderboard se consultó durante el desarrollo, por lo que pueden estar sobreajustadas a ese conjunto.
- Las ejecuciones con datos completos (8.000 imágenes etiquetadas) no tienen un holdout independiente, lo que impide estimar la generalización real.
- `score_image.py` devuelve la puntuación bruta sin un umbral validado por imagen; el umbral debe calibrarse con datos propios.
- El modelo trabaja únicamente con las etiquetas en y zh y no cubre otros idiomas ni tareas de texto.
- La detección se apoya en artefactos de generación (residuos entre píxeles, filtros de paso alto): generadores que introduzcan ruido o recompresión posterior pueden degradar la precisión.
- En el conjunto de prueba, el modelo predice 350 imágenes como generadas por IA frente a 340 del docente, un desplazamiento hacia la clase AI que puede aumentar los falsos positivos.
- Los idiomas y el pipeline se orientan a clasificación de imágenes; no existe soporte para vídeo, audio ni contenido textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cen6655/26CV-ai-gen-images-detect
- Repositorio de código y registros de experimentos: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1
- Controles de destilación: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1/experiments/distill7
- Estudio de subconjuntos: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1/experiments/slimming
- Entrenamiento desde cero con datos completos: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1/experiments/full_scratch
- Estudio de eliminación de familias: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1/experiments/pruning
- Destilación con docente de 25 modelos: https://github.com/cenLily/26CV-ai-picture-detect/tree/32e5e174aff5524ebbf565095ed8fe11a35c0ea1/experiments/distill7_25t
- Competición del curso: https://www.kaggle.com/competitions/ai-generated-image-detection
