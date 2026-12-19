# ERISLab/FGIR-KD

## Resumen

FGIR-KD es un conjunto de 2083 checkpoints de visión por computador publicados por ERISLab como material reproducible del artículo *How to Choose Your Teacher for Fine Grained Image Recognition* (arXiv:2605.15689), presentado en el taller FGVC13 de CVPR 2026. No es un modelo único, sino una colección de modelos "profesor" (teachers) y modelos "estudiante" (students) destilados mediante knowledge distillation para tareas de reconocimiento de imágenes de grano fino (fine-grained image recognition, FGIR), como clasificación de especies de aves, flores o variedades visualmente muy similares.

El objetivo del trabajo es empírico: determinar qué combinación de profesor y estudiante ofrece mejores resultados tras la destilación. Los estudiantes son arquitecturas pequeñas de la librería `timm` (ResNet-18, LCNet-035, LeViT-128s y ViT-T16) y los profesores incluyen modelos más grandes como ResNet-101, ResNetV2-101, ConvNeXt-Base, Swin-Base, VAN-B3, VGG-19-BN y ViT-B/16, preentrenados en ImageNet-1k, ImageNet-21k o ImageNet-22k.

La relevancia práctica es que permite reproducir y comparar cientos de configuraciones de destilación sobre múltiples datasets FGIR, con métricas de precisión registradas por checkpoint, lo que facilita elegir una receta de destilación sin reentrenar. El repositorio ocupa 97,9 GB y cada archivo es un diccionario `torch.save` con configuración, pesos, precisión y época, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN y transformers de visión (ResNet-18, LCNet-035, LeViT-128s, ViT-T16 como estudiantes; ResNet-101, ResNetV2-101, ConvNeXt-Base, Swin-Base, VAN-B3, VGG-19-BN, ViT-B/16 como profesores) |
| Parametros totales | No disponible de forma agregada; varía por checkpoint (los estudiantes van de ~0,5 M a ~5,5 M de parámetros según la arquitectura de `timm`, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes; tamaño de entrada configurable, por ejemplo 224 px en las configuraciones mostradas) |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (visión; etiquetas de clase dependen del dataset) |
| Licencia | No disponible |
| Formato de pesos | `torch.save` (diccionario con `config`, `model`, `accuracy`, `epoch`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La colección se organiza en dos carpetas: `teachers/` contiene los modelos profesores preentrenados en ImageNet (1k, 21k o 22k según el caso) y `students/` contiene los estudiantes destilados. Las arquitecturas estudiantes son ResNet-18, LCNet-035, LeViT-128s y ViT-T16; los profesores abarcan familias convolucionales (ResNet-101, ResNetV2-101, ResNetV2-101x3 BiT, ConvNeXt-Base, VAN-B3, VGG-19-BN) y basadas en atención (Swin-Base, ViT-B/16). El código de modelo es compartido con el proyecto TGDA (`arkel23/TGDA`), y la carga se realiza mediante la librería `fgir-zoo`.

El entrenamiento consiste en destilación de conocimiento (knowledge distillation) sobre datasets de reconocimiento de grano fino. Cada checkpoint corresponde a la última época de una semilla de entrenamiento concreta, y el repositorio incluye un `manifest.csv` con dataset, estudiante, profesor, serial, semilla, tamaño de imagen, número de clases, precisión, SHA-256 y tamaño de archivo. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta de los datasets ni si se emplearon técnicas de refuerzo como RLHF o DPO (no aplica a clasificación). La innovación destacable es la escala del estudio: 2083 configuraciones comparables bajo un protocolo común, con precisión media por carpeta que va desde 90,46 en `teachers/serial_15` hasta valores muy bajos en configuraciones fallidas (por ejemplo, 0,52 en `students/serial_311`).

## Capacidades

- Clasificación de imágenes de grano fino: distingue categorías visualmente muy similares (especies, variedades, subcategorías) en datasets FGIR.
- Destilación de conocimiento: los checkpoints estudiantes reproducen el comportamiento de profesores más grandes con arquitecturas ligeras.
- Evaluación comparativa de profesores: permite medir qué profesor transfiere mejor a cada estudiante y dataset.
- Inferencia con `timm`/PyTorch: carga mediante `fgir_zoo.tgda.create_model` y preprocesado estándar (redimensionado bicúbico, center crop y normalización ImageNet).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- Sin modo de razonamiento explícito ni etiquetas think; la salida es una distribución de clases.

## Casos de uso

- Identificación de especies en biodiversidad: usar un estudiante destilado (por ejemplo, ResNet-18 o LeViT-128s) para clasificar aves o plantas en imágenes de campo, eligiendo el checkpoint con mayor precisión media del manifiesto para el dataset objetivo.
- Control de calidad en agricultura: clasificar variedades de flores, frutos o semillas con modelos ligeros (LCNet-035) desplegables en dispositivos con recursos limitados.
- Investigación en destilación: reproducir experimentos del artículo comparando profesores (ConvNeXt-Base, Swin-Base, ViT-B/16) sobre los mismos estudiantes y datasets para validar hallazgos.
- Selección de receta sin reentrenar: consultar `manifest.csv` para localizar el checkpoint con mejor precisión para un dataset, estudiante y profesor concretos, evitando costes de entrenamiento.
- Clasificación en producción con requisitos de latencia: desplegar estudiantes pequeños (ResNet-18, LCNet-035) en pipelines de visión con GPU consumer o CPU.
- Benchmarking interno de modelos de visión: usar la colección como banco de pruebas para comparar arquitecturas de `timm` en tareas FGIR bajo condiciones controladas.
- Educación y divulgación: ilustrar el impacto de la elección del profesor en la destilación con checkpoints reales y métricas verificables.

## Benchmarks y rendimiento

La información proporcionada incluye precisiones medias por carpeta del repositorio, no benchmarks estándar (MMLU, HumanEval, etc., no aplican). Se resumen los datos disponibles:

| Carpeta | Modelos | Profesores | Datasets | Archivos | Precision media |
|---|---|---|---|---|---|
| `teachers/serial_15` | ResNet-101, ResNetV2-101, VGG-19-BN | - | 8 | 8 | 90,46 |
| `teachers/serial_16` | 8 arquitecturas | - | 6 | 48 | 82,21 |
| `teachers/serial_17` | 8 arquitecturas | - | 1 | 8 | 81,45 |
| `teachers/serial_18` | 8 arquitecturas | - | 1 | 7 | 78,83 |
| `teachers/serial_400` | 8 arquitecturas | - | 1 | 9 | 71,90 |
| `teachers/serial_501` | ResNetV2-101x3 BiT | - | 5 | 5 | 86,01 |
| `students/serial_201` | ResNet-18 | 8 | 10 | 72 | 74,73 |
| `students/serial_203` | ResNet-18 | 8 | 13 | 104 | 72,22 |
| `students/serial_556` | LeViT-128s | 8 | 3 | 10 | 92,36 |
| `students/serial_259` | ResNet-18 | 1 | 1 | 1 | 85,47 |
| `students/serial_311` | LCNet-035 | 1 | 1 | 1 | 0,52 |

No se han publicado resultados de benchmarks estándar adicionales en la información disponible; las cifras anteriores son precisiones medias por carpeta extraídas de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los estudiantes (ResNet-18, LCNet-035, LeViT-128s, ViT-T16) son modelos pequeños y caben holgadamente en GPU consumer (por ejemplo, RTX 3060/4090) con lotes moderados; los profesores (ResNet-101, ConvNeXt-Base, Swin-Base, ViT-B/16) requieren más memoria pero siguen siendo asequibles en GPU de 8-16 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA para estudiantes; A100/H100 no son necesarias para inferencia, solo para reentrenamiento o destilación a gran escala.
- Cabe en GPU consumer: sí, los estudiantes caben en GPU de gama media y baja; los profesores caben en GPU de 8 GB o más.
- Opciones de despliegue: PyTorch con `fgir-zoo` y `timm`; exportación a TorchScript/ONNX no documentada en la información disponible; no hay versiones GGUF ni soporte directo de llama.cpp/Ollama (no aplica a visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FGIR-KD (esta colección) | Clasificación FGIR por destilación | Estudiantes pequeños (ResNet-18, LCNet-035, LeViT-128s, ViT-T16) y profesores grandes | Imagen 224 px (configurable) | Precisión media por carpeta entre 0,52 y 92,36 según configuración | No disponible | Hugging Face (97,9 GB) |
| Modelos `timm` preentrenados en ImageNet | Clasificación general | Variable | Imagen 224 px | Precisión ImageNet estándar (no comparable directamente en FGIR) | Licencias variables por modelo | Hugging Face / `timm` |
| TGDA (`arkel23/TGDA`) | Framework de destilación | Comparte código de modelo | Imagen | Depende de configuración | No disponible | GitHub |

No se dispone de comparativas cuantitativas con alternativas específicas de FGIR en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con los autores antes de desplegar en producción.
- No es un modelo único: requiere seleccionar un checkpoint concreto del manifiesto; usar el equivocado puede dar precisiones muy bajas (por ejemplo, 0,52 o 7,04 en configuraciones fallidas).
- Riesgo de sobreajuste al dataset: las precisiones por checkpoint dependen del dataset FGIR concreto y no garantizan generalización a otras distribuciones.
- Sesgos: no documentados en la información disponible; los datasets FGIR pueden tener sesgos de recolección y clase.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede haber clasificaciones erróneas con alta confianza en clases visualmente similares.
- Limitaciones de idioma: no aplica; las etiquetas dependen del dataset.
- Caveats de producción: los checkpoints se guardan con `torch.save` (no safetensors), lo que implica riesgos de seguridad al cargar archivos pickle; se recomienda verificar SHA-256 con `manifest.csv` y cargar en entornos aislados.
- Tamaño del repositorio: 97,9 GB, lo que dificulta su descarga completa; conviene descargar solo los checkpoints necesarios.
- Sin cuantización publicada: no hay versiones GGUF/ONNX listas para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/FGIR-KD
- Colección del proyecto: https://huggingface.co/collections/ERISLab/fgir-kd-how-to-choose-your-teacher-fgvc13-cvpr-2026-6ab32cd35061af167deb14d6
- Artículo: https://arxiv.org/abs/2605.15689
- Código TGDA: https://github.com/arkel23/TGDA
- Librería fgir-zoo: https://github.com/arkel23/fgir-zoo
