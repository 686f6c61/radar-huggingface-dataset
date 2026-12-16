# mobilint/YOLOv8n_cls

## Resumen

`mobilint/YOLOv8n_cls` es una versión cuantizada y compilada del clasificador de imágenes YOLOv8n de Ultralytics, publicada por Mobilint para su plataforma de aceleración ARIES-RB. No es un modelo de lenguaje, sino un modelo de visión por computador especializado en clasificación de imágenes (pipeline `image-classification`), derivado del backbone YOLOv8n y empaquetado en el formato propietario MXQv7 que consume el toolchain de Mobilint.

El repositorio contiene únicamente el artefacto compilado (`aries-rb/`) con los pesos cuantizados, sin código de entrenamiento ni pesos en safetensors o GGUF. El modelo declara un tamaño de 3.389.692 bytes (aproximadamente 3,4 MB) y un SHA-256 verificable, lo que indica una cuantización agresiva orientada a inferencia en hardware de bajo consumo.

Su relevancia es limitada fuera del ecosistema Mobilint: la licencia AGPL-3.0 heredada de Ultralytics y el formato propietario MXQ restringen su uso a despliegues que integren el runtime de Mobilint. La información pública disponible es escasa y procede casi exclusivamente del bloque JSON de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), tarea de clasificación de imágenes |
| Parametros totales | no disponible (el artefacto MXQ ocupa 3.389.692 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | cuantización integrada en el formato MXQv7; variante declarada `bias-corr-postact`; precisión exacta no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se publican safetensors ni GGUF |
| Tamano del repositorio | 0.0 GB (solo el artefacto MXQ) |
| Modos de núcleo soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `2792bd6a562aee202a0678e226c6d775257001f50cdaa20d092f37c8b4dd922f` |

## Arquitectura y entrenamiento

El modelo deriva de `Ultralytics/YOLOv8` en su variante `n` (nano), la más pequeña de la familia YOLOv8. La model card no describe la arquitectura interna ni el proceso de entrenamiento; únicamente indica que se trata de una relación `base_model_relation: quantized`, es decir, una cuantización del modelo base para el acelerador ARIES-RB de Mobilint.

No se proporcionan datos sobre el dataset de entrenamiento original (se asume el estándar de Ultralytics para clasificación, pero no se declara), ni sobre técnicas de regularización, destilación o ajuste. La única información técnica adicional es la variante de cuantización `bias-corr-postact` y el esquema de inferencia `inference_scheme: all`, que apuntan a un pipeline de corrección de sesgo aplicado tras la cuantización.

La evaluación se realizó con el release check 1.5.1 (run `20261205T091459Z-a3bce727`, toolchain `2ce0bc8a4676`) sobre ImageNet con 50.000 muestras, con protocolo `imagenet/imagenet-top1@1` y conjunto `imagenet/val/all-50000`. Se reporta una retención de precisión del 99,73 % respecto al modelo de referencia, lo que sugiere una pérdida mínima por cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1).
- Inferencia sobre el acelerador ARIES-RB de Mobilint en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`.
- Ejecución cuantizada de bajo consumo (artefacto de ~3,4 MB).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No hay soporte declarado de tool calling, agentes ni multi-step reasoning.
- No hay capacidades multilingües (no aplica).
- No se declara modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador ARIES-RB: el modelo está compilado específicamente para ese hardware y su tamaño de 3,4 MB permite desplegarlo en entornos con memoria muy limitada.
- Filtrado rápido de imágenes en pipelines de ingesta: dado su coste computacional reducido, puede usarse como primera etapa para descartar o etiquetar imágenes antes de modelos más pesados.
- Clasificación embebida en cámaras o sensores industriales: la cuantización y los modos `global4`/`global8` facilitan la ejecución en paralelo sobre varios núcleos del acelerador.
- Prototipado de sistemas de visión en el ecosistema Mobilint: sirve como referencia de integración del toolchain (release check 1.5.1) para validar flujos de compilación y despliegue.
- Benchmarking de cuantización: el modelo incluye métricas de retención de precisión (99,73 %) útiles para comparar estrategias de cuantización sobre el mismo backbone.
- Clasificación de imágenes en aplicaciones de bajo consumo energético: el formato MXQv7 y el tamaño reducido lo hacen adecuado para dispositivos alimentados por batería.
- Verificación de integridad en producción: el SHA-256 publicado permite validar el artefacto desplegado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,68752 (68,752 %) |
| ImageNet | retención de top-1 respecto al modelo de referencia | 99,7302 % |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. No se ofrecen comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto MXQ ocupa 3.389.692 bytes (~3,4 MB), por lo que la huella de memoria es mínima.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está compilado para el acelerador ARIES-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se declara soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime de Mobilint con el toolchain indicado (hash `2ce0bc8a4676`, release check 1.5.1). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8n_cls | no disponible (~3,4 MB en MXQ) | no aplica | top-1 ImageNet 68,752 % | AGPL-3.0 | HF, formato MXQv7 |
| Ultralytics YOLOv8n-cls (modelo base) | ~2,7 M (referencia de la familia YOLOv8n) | no aplica | top-1 ImageNet ~68-70 % (referencia pública de Ultralytics) | AGPL-3.0 | Ultralytics / HF |
| ResNet-18 | ~11,7 M | no aplica | top-1 ImageNet ~69,8 % | BSD-3-Clause | torchvision |
| MobileNetV3-Small | ~2,5 M | no aplica | top-1 ImageNet ~67,7 % | Apache-2.0 | torchvision |

Nota: los valores de los modelos comparables proceden de referencias públicas conocidas y no de la model card; se incluyen solo como orientación. La comparativa directa con el modelo de Mobilint está limitada porque su rendimiento se mide tras cuantización propietaria y no se publican métricas de latencia.

## Limitaciones y advertencias

- La licencia AGPL-3.0 (heredada de Ultralytics) impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicación del código fuente modificado. Es una restricción importante para uso comercial propietario.
- El formato MXQv7 es propietario de Mobilint; el modelo no es portable a otros runtimes sin el toolchain correspondiente.
- No se publican datos de entrenamiento, composición del dataset ni sesgos conocidos; se asume la herencia de sesgos de ImageNet y de YOLOv8.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de clasificación errónea en clases poco representadas o dominios fuera de ImageNet.
- La información pública es muy escasa: no hay métricas de latencia, throughput ni precisión por clase.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un uso muy limitado o reciente; no hay evidencia de validación por la comunidad.
- La fecha de creación (2026-12-16) y el run de release check (2026-12-05) indican un artefacto muy reciente; la estabilidad del toolchain no está contrastada.
- No se declara soporte multilingüe ni multimodal; no debe usarse fuera de tareas de clasificación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8n_cls
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv8n_cls
- Repositorio de Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLOv8
