# mobilint/YOLOv8m-cls

## Resumen

YOLOv8m-cls es la variante de clasificación de imágenes de la familia YOLOv8 de Ultralytics, publicada en Hugging Face por Mobilint como artefacto cuantizado y compilado para su plataforma de aceleración (tag `aries-rb`). El modelo original es un clasificador de imágenes de tipo CNN (familia YOLOv8-cls) y este repositorio redistribuye una versión cuantizada en formato propietario MXQv7, junto con un export ONNX, orientada a despliegue en el hardware de Mobilint.

El repositorio tiene un tamaño de 0,2 GB y el artefacto MXQ disponible ocupa 18.617.281 bytes (SHA-256 `32ee7732...d5604f8`). La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un checkpoint de visión por computador optimizado para inferencia en un backend específico, con métricas verificadas de release check (top-1 de 0,76622 sobre ImageNet con 50.000 muestras).

Al ser un modelo de clasificación de imágenes derivado de Ultralytics/YOLOv8, no dispone de contexto textual, capacidades de generación de lenguaje ni soporte multilingüe. Su utilidad se limita a tareas de clasificación de imagen en pipelines de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia YOLOv8-cls (Ultralytics YOLOv8, variante de clasificación, escala m) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | Cuantización propietaria MXQv7 (artefacto `aries-rb`); export ONNX |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX |

## Arquitectura y entrenamiento

El modelo base es Ultralytics/YOLOv8 en su variante de clasificación (`YOLOv8m-cls`), una red neuronal convolucional entrenada por Ultralytics para clasificación de imágenes a 224×224 sobre ImageNet. La arquitectura sigue el diseño de la familia YOLOv8-cls, con backbone convolucional y cabeza de clasificación; no emplea mecanismos de atención tipo transformer ni arquitecturas híbridas SSM.

Este repositorio concreto no documenta el proceso de entrenamiento original (número de tokens o imágenes, composición del dataset, técnicas de aumento de datos ni ajuste fino). Lo que sí documenta es el proceso de cuantización y compilación realizado por Mobilint: el artefacto MXQv7 se generó con la toolchain `2ce0bc8a4676` en el release check 1.5.1 (run `20261205T091500Z-591741c7`), con esquema de inferencia `all` y modos de núcleo soportados `single`, `multi`, `global4` y `global8`. La retención de precisión tras la cuantización respecto al modelo de referencia es del 99,8176 % en top-1.

## Capacidades

- Clasificación de imágenes: predicción de clase única sobre imágenes de entrada, evaluada sobre ImageNet.
- Inferencia en el backend `aries-rb` de Mobilint, con cuatro modos de ejecución de núcleo (`single`, `multi`, `global4`, `global8`).
- Export a ONNX, lo que permite integración en runtimes compatibles con ONNX.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No dispone de modo de pensamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el backend `aries-rb`, por lo que puede desplegarse directamente en dispositivos con ese acelerador para tareas de etiquetado automático de imágenes.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para descartar o etiquetar categorías no permitidas, aprovechando que el modelo es una CNN ligera y no requiere un LLM.
- Organización automática de bibliotecas de imágenes: etiquetado de grandes volúmenes de fotografías en aplicaciones de gestión documental o de activos digitales, usando la salida top-1 del clasificador ImageNet.
- Preprocesado para pipelines de visión más complejos: uso del clasificador como etapa previa de enrutamiento (por ejemplo, decidir qué detector o modelo especializado aplicar después según la clase predicha).
- Validación de calidad en líneas de inspección visual: clasificación de productos o piezas en entornos industriales donde se requiere un modelo convolucional de baja latencia y no un modelo generativo.
- Benchmarking y verificación de cuantización: el repositorio incluye métricas de release check y hashes verificables, por lo que sirve como referencia para evaluar la pérdida de precisión de la cuantización MXQv7 frente al modelo original.
- Integración vía ONNX en aplicaciones de escritorio o servidor: el export ONNX permite ejecutar el clasificador en runtimes estándar (ONNX Runtime) cuando no se dispone del hardware `aries-rb`.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden al release check 1.5.1 sobre ImageNet (50.000 muestras, conjunto `imagenet/val/all-50000`):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,76622 |
| Retencion de top-1 tras cuantizacion | 99,8176 % |
| Protocolo | `imagenet/imagenet-top1@1` |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 18,6 MB, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está orientado al backend `aries-rb` de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; no se documenta ejecución sobre GPU estándar.
- Opciones de despliegue: backend `aries-rb` de Mobilint con los modos `single`, `multi`, `global4` y `global8`; export ONNX para runtimes compatibles con ONNX (por ejemplo, ONNX Runtime).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8m-cls (este) | no disponible | no aplica | Top-1 ImageNet 0,76622 | AGPL-3.0 | Hugging Face, formato MXQv7 y ONNX |
| Ultralytics/YOLOv8 (modelo base) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub de Ultralytics |
| Otras variantes YOLOv8-cls (n/s/l/x) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio de Ultralytics |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de clasificación de imágenes fuera de la familia YOLOv8 (por ejemplo, ResNet o EfficientNet); se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre ImageNet, hereda los sesgos de clases y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: AGPL-3.0. El uso comercial es posible, pero implica obligaciones de copyleft: si se distribuye el modelo o se ofrece como servicio en red, deben cumplirse los términos de la AGPL (publicación del código fuente derivado). Es un punto crítico para integraciones en productos propietarios.
- Dependencia de hardware propietario: el artefacto principal (MXQv7) está compilado para el backend `aries-rb` de Mobilint; fuera de ese hardware solo es utilizable la variante ONNX.
- Modelo base cuantizado: la precisión publicada (0,76622 top-1) corresponde al artefacto cuantizado, no al modelo original de Ultralytics; la retención del 99,8176 % indica una pérdida mínima, pero el dato de referencia del modelo sin cuantizar no se incluye.
- Documentación escasa: no se detallan parámetros, datos de entrenamiento ni requisitos de memoria, lo que dificulta la evaluación completa para producción.
- Repositorio con muy baja adopción (5 descargas, 0 likes) y fechas de creación/actualización en 2026, lo que sugiere un artefacto de publicación reciente y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8m-cls
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv8m_cls
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLOv8
