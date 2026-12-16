# mobilint/ConvFormer_S36

## Resumen

ConvFormer_S36 es una versión cuantizada y empaquetada para el runtime de Mobilint (formato MXQv7) del modelo de clasificación de imágenes ConvFormer-S36 de la librería `timm`, originalmente entrenado sobre ImageNet-1k (`timm/convformer_s36.sail_in1k`). Mobilint publica este artefacto como parte de su catálogo de modelos compatibles con su toolchain de compilación e inferencia (NPU Aries-RB), con el objetivo de ofrecer un clasificador de imágenes listo para desplegar en su hardware.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una red convolucional pura (ConvFormer, familia derivada de MetaFormer) destinada exclusivamente a clasificación de imágenes. La versión publicada ocupa 47,59 MB en disco (peso MXQ) y reporta una precisión top-1 de 0,83714 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,57 % respecto al modelo de referencia.

Su relevancia radica en que demuestra el flujo de cuantización y compilación de Mobilint sobre un backbone de visión conocido, permitiendo evaluar el impacto de la cuantización en precisión y sirviendo como referencia reproducible (hash de toolchain, SHA-256 y configuración de evaluación documentados) para pipelines de visión en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvFormer (familia MetaFormer, red convolucional pura) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | MXQv7 (cuantizacion propietaria de Mobilint); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para runtime Mobilint); modelo base en PyTorch/timm |
| Tamano del artefacto | 47.593.164 bytes (~47,6 MB) |
| Pipeline | image-classification |
| Modelo base | timm/convformer_s36.sail_in1k |

## Arquitectura y entrenamiento

ConvFormer-S36 pertenece a la familia ConvFormer propuesta en el trabajo MetaFormer, que generaliza la arquitectura de los transformers de vision sustituyendo los bloques de self-attention por operaciones convolucionales dentro de un esquema de bloques tipo token-mixer. Se trata de una red puramente convolucional (sin atención) con 36 bloques, entrenada originalmente por Ross Wightman en `timm` sobre ImageNet-1k (variante `sail_in1k`, que emplea el pipeline de aumento de datos SAIL). No hay información en la model card sobre número de tokens, composición del dataset ni uso de RLHF/DPO, ya que no aplica a un clasificador de imágenes.

La contribución específica de esta publicación es la cuantización y compilación del modelo mediante el toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T091501Z-57e2b56b`). El artefacto resultante en formato MXQv7 soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que corresponden a distintas configuraciones de paralelismo o agregación en el runtime de la NPU Aries-RB. La retención de precisión top-1 tras la cuantización es del 99,57 %, lo que indica una degradación mínima respecto al modelo original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 reportado: 0,83714).
- Inferencia optimizada para el runtime de Mobilint sobre hardware Aries-RB (NPU).
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre NPU Aries-RB: el modelo se despliega directamente con el runtime de Mobilint usando el artefacto MXQv7, sin necesidad de recompilar, y ofrece 83,7 % de top-1 en ImageNet con un peso de solo 47,6 MB.
- Etiquetado automático de catálogos de producto: clasificación de fotografías de producto en categorías predefinidas (muebles, ropa, electrónica) usando las clases de ImageNet como punto de partida o fine-tuning posterior.
- Moderación de contenido visual en pipelines de subida: filtrado rápido de imágenes por categoría antes de pasar a modelos más costosos, aprovechando la baja huella de memoria del artefacto.
- Validación de pipelines de cuantización: uso como caso de referencia reproducible (con SHA-256 y hash de toolchain documentados) para verificar que una nueva versión del compilador de Mobilint mantiene la precisión top-1 por encima del umbral de retención.
- Clasificación en dispositivos de borde con recursos limitados: el tamaño de 47,6 MB permite incluirlo en firmware o imágenes de sistema embebido donde no caben backbones de visión más grandes.
- Benchmarking comparativo de hardware: empleo como carga de trabajo estándar para medir latencia y throughput de la NPU Aries-RB en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Preprocesado en sistemas de visión industrial: clasificación rápida de piezas o defectos en cadenas de inspección donde se requiere inferencia local de baja latencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,83714 | Release check 1.5.1, run `20261205T091501Z-57e2b56b`, toolchain `2ce0bc8a4676` |
| Retencion tras cuantizacion | Top-1 accuracy retention | 99,57 % | Respecto al modelo base `timm/convformer_s36.sail_in1k` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto MXQv7 ocupa 47,6 MB; el modelo base `timm/convformer_s36.sail_in1k` en precisión completa requiere varios cientos de MB, pero no se dispone de la cifra exacta en la información proporcionada.
- GPU/NPU recomendadas: hardware Aries-RB de Mobilint (el artefacto está compilado específicamente para este runtime). No se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin conversión al modelo base en PyTorch/ONNX.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) sobre Aries-RB; para el modelo base, `timm` en PyTorch o exportación a ONNX. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvFormer_S36 (Mobilint, MXQv7) | no disponible | no aplica | 0,83714 | Apache-2.0 | Hugging Face (`mobilint/ConvFormer_S36`) |
| timm/convformer_s36.sail_in1k (base) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face / timm |
| Otros backbones de vision en el catalogo Mobilint | no disponible | no aplica | no disponible | no disponible | Repositorio `mblt-model-arxiv` |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas concretas (por ejemplo, ConvNeXt, Swin o ViT de tamaño similar). La única comparación directa posible es con el modelo base del que deriva, del cual se reporta una retención del 99,57 % en top-1.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- El artefacto MXQv7 está compilado para el runtime de Mobilint y el hardware Aries-RB; no es portable a otros backends sin reconvertir al modelo base.
- La precisión reportada (0,83714 top-1) corresponde a ImageNet-1k; el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) no está documentado y puede degradarse.
- Sesgos conocidos: los heredados del dataset ImageNet-1k (sesgos de representación por clase, etiquetas ruidosas); no se documenta ningún análisis específico de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en clases visualmente similares; no se documentan curvas de calibración.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales específicas de Mobilint en la información proporcionada.
- El modelo fue creado en 2026-02-27 y actualizado en 2026-12-16; las métricas corresponden al release check 1.5.1 y podrían variar con versiones posteriores del toolchain.
- No se documenta el preprocesado exacto (resolución de entrada, normalización) en la model card; debe consultarse el repositorio `mblt-model-arxiv` o la configuración de `timm` para el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ConvFormer_S36
- Modelo base en Hugging Face: https://huggingface.co/timm/convformer_s36.sail_in1k
- Repositorio de pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ConvFormer_S36
