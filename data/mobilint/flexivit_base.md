# mobilint/FlexiViT_Base

## Resumen

FlexiViT_Base es una versión cuantizada y compilada del modelo de clasificación de imágenes timm/flexivit_base.1200ep_in1k, distribuida por Mobilint en su formato propietario MXQ (MXQv7) para su toolchain de despliegue. El modelo original es un Vision Transformer con parches de tamaño flexible (FlexiViT), entrenado durante 1200 épocas en ImageNet-1k, y esta variante está optimizada para ejecutarse en los modos de inferencia `single`, `multi`, `global4` y `global8` del runtime de Mobilint.

El paquete incluye el artefacto compilado `aries-rb/` (93 831 306 bytes, SHA-256 `d86ef0df...`) junto con metadatos de una comprobación de release (versión 1.5.1, run `20261205T091501Z-ed10ccf5`) que reporta una precisión top-1 de 0,84618 sobre las 50 000 muestras de validación de ImageNet, con una retención del 99,94 % respecto al modelo de referencia. Es relevante para desarrolladores que necesiten desplegar clasificación de imágenes en hardware o runtimes compatibles con el stack de Mobilint, con una licencia permisiva Apache 2.0.

El repositorio ocupa 1,4 GB en total y tiene un uso muy bajo en Hugging Face (8 descargas, 0 likes), lo que indica que es un artefacto de nicho orientado a integración con el ecosistema de Mobilint más que a uso general con librerías estándar como PyTorch o timm directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con parches de tamaño flexible (FlexiViT), variante Base |
| Parametros totales | no disponible (el modelo base timm/flexivit_base.1200ep_in1k es de escala Base, cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision; etiquetas de clase en ingles de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7) para runtime Mobilint; modelo base en safetensors/ONNX segun timm |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de tipo FlexiViT, una arquitectura que permite variar el tamaño de los parches de entrada en tiempo de inferencia sin reentrenar, lo que facilita adaptar el coste computacional a los requisitos de latencia. El checkpoint original `timm/flexivit_base.1200ep_in1k` fue entrenado durante 1200 épocas sobre ImageNet-1k (1000 clases), lo que explica su elevada precisión top-1 en esa tarea.

La variante distribuida por Mobilint es una versión cuantizada y compilada a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales como RLHF o DPO (no aplicables a un clasificador de imágenes). La innovación destacable es la propia compilación a MXQ con soporte de múltiples modos de ejecución (`single`, `multi`, `global4`, `global8`), orientada a aceleradores y runtimes de Mobilint.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 reportado de 0,84618 sobre 50 000 muestras de validación).
- Inferencia en cuatro modos de ejecución del runtime Mobilint: `single`, `multi`, `global4` y `global8`.
- Formato MXQv7 optimizado para el toolchain de Mobilint (release 1.5.1), con retención del 99,94 % de la precisión top-1 respecto al modelo de referencia.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para clasificación.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware compatible con Mobilint: el artefacto MXQv7 se carga directamente en el runtime `aries-rb`, evitando la necesidad de exportar y compilar el modelo en cada despliegue.
- Moderación de contenido visual: clasificación automática de imágenes en categorías de ImageNet para filtrar o etiquetar contenido en plataformas, aprovechando la precisión top-1 del 84,6 %.
- Etiquetado automático de catálogos de producto: asignación de categorías a imágenes de inventario en comercio electrónico, usando las 1000 clases de ImageNet como taxonomía base o como punto de partida para fine-tuning.
- Sistemas de visión embebidos con restricciones de latencia: los modos `global4` y `global8` permiten ajustar el coste computacional según el presupuesto de latencia del dispositivo.
- Pipeline de preprocesado para modelos mayores: uso como clasificador rápido para enrutar imágenes hacia modelos especializados (detección, segmentación, OCR) según la clase detectada.
- Evaluación y benchmarking de aceleradores: el paquete incluye metadatos de release check reproducibles (SHA-256, run ID, toolchain hash) que facilitan validar el rendimiento de un despliegue frente a la referencia de 0,84618 top-1.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,84618 | Release check 1.5.1, run `20261205T091501Z-ed10ccf5` |
| Retencion frente al modelo base | Top-1 accuracy | 99,94 % | Calculado por el toolchain de Mobilint |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 93 831 306 bytes (unos 90 MB), muy por debajo del checkpoint base de timm, lo que sugiere un despliegue ligero, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponibles; el modelo está orientado al runtime y aceleradores de Mobilint (`aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; al requerir el runtime propietario de Mobilint, no se garantiza ejecución en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime Mobilint con formato MXQv7 (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/FlexiViT_Base (esta ficha) | escala Base (cifra exacta no disponible) | no aplica | 0,84618 (val 50k) | Apache 2.0 | MXQv7 |
| timm/flexivit_base.1200ep_in1k | escala Base | no aplica | no disponible en la informacion (referencia del que deriva) | Apache 2.0 | safetensors (timm) |
| ViT-B/16 (referencia clasica) | ~86 M | no aplica | no disponible en la informacion | variable | safetensors |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de comparación directo es el checkpoint base de timm del que deriva esta versión cuantizada.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1000 clases de ImageNet-1k; no generaliza a tareas generativas ni a vocabularios abiertos sin fine-tuning.
- Requiere el runtime propietario de Mobilint (`mobilint` / `aries-rb`) y el formato MXQv7; no es directamente cargable con PyTorch, timm, ONNX Runtime estándar ni otras librerías convencionales.
- No se documenta el esquema de cuantización ni la pérdida de precisión por clase; la retención global del 99,94 % no garantiza el mismo comportamiento en todas las categorías.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrio de clases, sesgos de representación) y de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a las condiciones de uso del runtime de Mobilint, que no se detallan en la información disponible.
- El uso en Hugging Face es mínimo (8 descargas), por lo que no hay evidencia comunitaria de despliegues en producción ni soporte de terceros.
- No se proporcionan datos de latencia, throughput ni consumo energético, imprescindibles para dimensionar un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/FlexiViT_Base
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/FlexiVit_Base
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models (checkpoint `timm/flexivit_base.1200ep_in1k`)
