# mobilint/ViT_B_32

## Resumen

ViT_B_32 es una versión cuantizada y compilada para el runtime de Mobilint (formato MXQv7) del conocido Vision Transformer ViT-B/32 de torchvision, entrenado sobre ImageNet-1K. El modelo original procede del repositorio pytorch/vision y ha sido convertido por Mobilint para ejecutarse sobre sus aceleradores NPU (familia Aries-RB), con soporte para varios modos de ejecución (single, multi, global4, global8).

Se distribuye como un artefacto de clasificación de imágenes de aproximadamente 0,8 GB en el repositorio, con un peso MXQ de 101.970.484 bytes y un SHA-256 verificable. La model card reporta una precisión top-1 de 0,75858 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,93 % respecto al modelo de referencia, lo que indica una degradación mínima tras la cuantización.

Su relevancia radica en que permite desplegar un backbone ViT-B/32 estándar en hardware de borde o aceleradores dedicados de Mobilint sin necesidad de recompilar ni reentrenar, manteniendo la precisión del modelo original. Está pensado para integradores que trabajan con el stack de Mobilint (librería `mobilint`, toolchain 2ce0bc8a4676, release check 1.5.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/32, base de torchvision) |
| Parametros totales | no disponible en la informacion proporcionada (ViT-B/32 estandar: ~86,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto ya cuantizado en formato MXQv7) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto compilado para runtime Mobilint); repo ~0,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer ViT-B/32 de torchvision, con 12 capas de transformer, dimensión de embedding 768, 12 cabezas de atención y parches de 32×32 píxeles. Se entrenó originalmente sobre ImageNet-1K (1.000 clases) siguiendo el protocolo estándar de torchvision (preentrenamiento supervisado con aumento de datos y regularización). El checkpoint de referencia es `ViT_B_32_IMAGENET1K_V1`.

La versión distribuida por Mobilint es un artefacto cuantizado y compilado (`base_model_relation: quantized`, `inference_scheme: all`) mediante su toolchain (hash 2ce0bc8a4676, release 1.5.1). El artefacto MXQv7 soporta cuatro modos de ejecución del core: `single`, `multi`, `global4` y `global8`, lo que permite ajustar el reparto de cómputo entre núcleos del acelerador Aries-RB. La retención de precisión top-1 es del 99,9289 %, lo que confirma que la cuantización apenas afecta al rendimiento respecto al modelo original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Extracción de características visuales (backbone ViT) potencialmente reutilizable para tareas downstream, aunque la model card solo documenta clasificación.
- Ejecución sobre aceleradores Mobilint Aries-RB en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- Inferencia compilada con `inference_scheme: all` (todos los operadores compilados para el runtime).
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo "thinking", visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 se carga directamente en el runtime de Aries-RB sin recompilación, lo que simplifica el despliegue en dispositivos de borde con NPU dedicada.
- Filtrado y moderación de contenido visual: usar la salida top-1 (y top-k) para etiquetar imágenes entrantes en pipelines de subida y descartar categorías no permitidas, aprovechando la precisión top-1 de 0,7586 sobre ImageNet.
- Etiquetado automático de catálogos de producto: clasificar imágenes de inventario en las 1.000 clases de ImageNet como paso previo a un modelo específico de dominio, reduciendo coste de anotación manual.
- Preprocesado en pipelines de visión por computador: emplear el ViT-B/32 como extractor de características o clasificador rápido antes de etapas más costosas (detección, segmentación), dado su coste moderado (~86 M de parámetros).
- Control de calidad en líneas de fabricación: clasificación de imágenes de cámara industrial en categorías conocidas para detectar piezas o estados anómalos, con inferencia local en el acelerador Aries-RB.
- Benchmarking y validación de la toolchain de Mobilint: el modelo sirve como referencia reproducible (SHA-256 y run_id documentados) para verificar que una versión del runtime mantiene la precisión esperada (retención del 99,93 %).
- Investigación en cuantización: comparar el comportamiento de ViT-B/32 cuantizado en MXQv7 frente al checkpoint original de torchvision en distintas condiciones y modos de core.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,75858 | Release check 1.5.1, run 20261205T091501Z-39463375 |
| ImageNet (val) | retencion top-1 | 99,9289 % | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto MXQv7 ocupa 101.970.484 bytes (~97 MiB); el repositorio completo ~0,8 GB. No se especifica memoria de trabajo en runtime.
- GPU/acelerador recomendado: NPU Mobilint Aries-RB (el artefacto está compilado para este acelerador; no se documenta ejecución en GPU convencional).
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es específico del runtime de Mobilint.
- Opciones de despliegue: librería `mobilint` con el runtime correspondiente al release 1.5.1 y toolchain 2ce0bc8a4676. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT_B_32 (Mobilint, MXQv7) | ~86,6 M (ViT-B/32) | Imagen 224×224 (parches 32×32) | top-1 0,7586 en ImageNet | BSD-3-Clause | Hugging Face (mobilint/ViT_B_32) |
| ViT_B_32_IMAGENET1K_V1 (torchvision original) | ~86,6 M | Imagen 224×224 | top-1 ~0,759 (referencia) | BSD-3-Clause | torchvision / pytorch/vision |
| ViT_B_16 (torchvision) | ~86,6 M | Imagen 224×224 (parches 16×16) | top-1 superior a B/32 (no disponible en la informacion) | BSD-3-Clause | torchvision |
| ResNet-50 (torchvision) | ~25,6 M | Imagen 224×224 | top-1 ~0,76 (referencia) | BSD-3-Clause | torchvision |

La comparativa se limita a alternativas de la misma familia y tarea; no se dispone de datos de modelos comparables en formato MXQv7 de otros fabricantes.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin fine-tuning.
- La cuantización introduce una pérdida mínima (retención del 99,93 %), pero puede afectar de forma desigual a clases concretas; no se publica desglose por clase.
- Sesgos heredados del dataset ImageNet-1K (desequilibrio de clases, sesgos culturales y de representación).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; se recomienda calibrar umbrales en producción.
- El artefacto está compilado para el runtime y acelerador de Mobilint (Aries-RB); no es portable a otras plataformas sin reconversión.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar obligaciones de redistribución del aviso de copyright.
- No se documentan idiomas ni capacidades multimodales; no debe usarse como modelo de propósito general.
- La información de benchmarks es limitada (solo top-1 en ImageNet); no hay datos de latencia, throughput ni robustez ante distribuciones desplazadas.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ViT_B_32
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ViT_B_32_IMAGENET1K_V1
- Modelo base (torchvision): https://github.com/pytorch/vision
