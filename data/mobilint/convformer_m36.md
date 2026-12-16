# mobilint/ConvFormer_M36

## Resumen

ConvFormer_M36 es una versión cuantizada del modelo ConvFormer M36 de la librería `timm` (PyTorch Image Models), publicada por Mobilint como artefacto empaquetado en formato ONNX/MXQ para su uso en su runtime propietario `mobilint` y en su acelerador NPU Aries-RB. El modelo original es un clasificador de imágenes basado en ConvFormer, una arquitectura híbrida que combina convoluciones y mecanismos de atención (tipo transformer), preentrenada en ImageNet-1k mediante la receta `sail_in1k` de `timm`.

El artefacto publicado pesa 65.996.313 bytes (aproximadamente 66 MB) y reporta una precisión top-1 de 0,843 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,78 % respecto al modelo base, según la comprobación de release 1.5.1. Su relevancia radica en que es un ejemplo de despliegue cuantizado de un backbone de clasificación de imágenes para hardware específico, con modos de ejecución (`single`, `multi`, `global4`, `global8`) orientados a optimizar el reparto de cómputo en el NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvFormer (híbrido convolución + atención), base `timm/convformer_m36.sail_in1k` |
| Parametros totales | no disponible (no se indica el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); el modelo base es `timm/convformer_m36.sail_in1k` |
| Idiomas soportados | no disponible (no aplica, tarea de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 / ONNX (runtime `mobilint`, carpeta `aries-rb/`) |

## Arquitectura y entrenamiento

ConvFormer M36 es un backbone de clasificación de imágenes de la familia ConvFormer, que combina bloques convolucionales con mecanismos de atención para capturar tanto patrones locales como dependencias de largo alcance en la imagen. El modelo base `timm/convformer_m36.sail_in1k` procede de la colección de `pytorch-image-models` y fue entrenado con la receta `sail_in1k` sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de imágenes).

La versión publicada por Mobilint es un artefacto cuantizado en formato MXQv7, generado por su toolchain (hash `2ce0bc8a4676`) y verificado con el release check 1.5.1 (run `20261205T091501Z-5862117a`). El artefacto soporta cuatro modos de ejecución en el NPU Aries-RB: `single`, `multi`, `global4` y `global8`, que permiten distintos esquemas de reparto de cómputo. El SHA-256 del artefacto es `ab3c913c4b48dc12039bdf46fe3bbdbd266bda88cee4f9e19e53b3d96b6504ea`.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases), con precisión top-1 de 0,843 sobre 50.000 muestras de validación.
- Inferencia optimizada para el NPU Aries-RB de Mobilint mediante el runtime `mobilint`.
- Soporte de cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) para adaptar el reparto de cómputo en el acelerador.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión generativo ni de capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está compilado para el NPU de Mobilint, por lo que se usaría como componente de un pipeline de inferencia en el borde o en servidor con ese acelerador, aprovechando los modos `global4`/`global8` para ajustar el rendimiento.
- Filtrado y moderación de contenido visual: al clasificar imágenes en 1.000 categorías con top-1 de 0,843, puede emplearse como primera etapa para etiquetar o descartar contenido antes de un modelo más costoso.
- Indexación y búsqueda de imágenes: las etiquetas predichas por el clasificador pueden alimentar un sistema de metadatos para búsqueda por categoría en catálogos o archivos fotográficos.
- Preprocesado en pipelines de visión por computador: como backbone de clasificación para tareas downstream (detección, segmentación) en las que se necesite una etiqueta rápida de la escena antes de aplicar un modelo más pesado.
- Validación de calidad en líneas de inspección: clasificación de productos o defectos en categorías predefinidas cuando el NPU Aries-RB está integrado en el equipo de inspección.
- Benchmarking y verificación de cuantización: el artefacto incluye métricas de retención (99,78 % de top-1 respecto al modelo base) y hashes de verificación, por lo que sirve como referencia para evaluar la pérdida de precisión del toolchain de cuantización de Mobilint.
- Investigación en eficiencia de despliegue: útil para estudiar el compromiso entre modos de ejecución (`single`, `multi`, `global4`, `global8`) y latencia/precisión en hardware específico.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,843 | ImageNet (val) | 50.000 |
| Retención top-1 vs. modelo base | 99,78 % | ImageNet (val) | 50.000 |

Datos del release check 1.5.1 (run `20261205T091501Z-5862117a`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa aproximadamente 66 MB (65.996.313 bytes), por lo que el modelo cuantizado es muy ligero, pero no se indica el consumo de memoria del runtime.
- GPU recomendadas: no aplica; el artefacto está orientado al NPU Aries-RB de Mobilint mediante el runtime `mobilint`. No se documenta soporte para GPU convencionales (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en consumer GPU: no disponible; el formato MXQv7 es específico del runtime de Mobilint y no se indica compatibilidad con CUDA.
- Opciones de despliegue: runtime `mobilint` (librería `mobilint`, carpeta `aries-rb/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvFormer_M36 (Mobilint, MXQv7) | no disponible | no aplica | 0,843 | Apache-2.0 | Hugging Face (`mobilint/ConvFormer_M36`) |
| `timm/convformer_m36.sail_in1k` (modelo base) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (según `timm`) | Hugging Face / `timm` |
| Otras alternativas de clasificación de imágenes | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas (por ejemplo, otros backbones de `timm` o clasificadores cuantizados de otros proveedores).

## Limitaciones y advertencias

- El artefacto está compilado para el runtime `mobilint` y el NPU Aries-RB; no es un checkpoint estándar de PyTorch ni un GGUF/ONNX genérico utilizable directamente en otros frameworks sin el toolchain de Mobilint.
- La precisión reportada (top-1 0,843) corresponde al conjunto de validación de ImageNet-1k; el rendimiento en dominios fuera de distribución (imágenes médicas, industriales, baja resolución) no está documentado.
- El modelo base está entrenado en ImageNet-1k, por lo que hereda los sesgos de ese dataset en cuanto a categorías, distribución geográfica y representación de objetos.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica en clasificación, pero sí posibles errores de etiquetado en clases ambiguas).
- La licencia Apache-2.0 permite uso comercial, pero el uso del artefacto está condicionado por la disponibilidad del runtime y hardware de Mobilint.
- No se proporcionan datos de latencia, throughput ni consumo energético, lo que dificulta estimar el coste de despliegue en producción.
- El número de descargas (11) y likes (0) es muy bajo, por lo que la validación comunitaria del artefacto es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ConvFormer_M36
- Repositorio de artefactos de Mobilint (carpeta del modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ConvFormer_M36
- PyTorch Image Models (`timm`): https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/convformer_m36.sail_in1k
