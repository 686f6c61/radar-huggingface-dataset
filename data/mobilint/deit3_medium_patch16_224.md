# mobilint/DeiT3_Medium_Patch16_224

## Resumen

DeiT3_Medium_Patch16_224 es una versión cuantizada del modelo de clasificación de imágenes DeiT III (Data-efficient image Transformer v3) de tamaño medium, con parches de 16x16 y resolución de entrada de 224x224. Lo publica mobilint, que lo distribuye en formato MXQv7 (formato propietario de la compañía, derivado de ONNX) para su despliegue en sus aceleradores ARIES-RB. El modelo base es `timm/deit3_medium_patch16_224.fb_in1k`, entrenado por Meta AI y disponible en la librería `timm` de Hugging Face.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet, ofreciendo un equilibrio entre precisión y coste computacional propio de la familia DeiT III. Su relevancia radica en que es una versión optimizada para hardware específico (ARIES-RB de mobilint) con una retención de precisión del 99,89 % respecto al modelo original, lo que permite desplegar clasificación de imágenes con un consumo de memoria reducido (el archivo MXQ ocupa unos 44,65 MB).

No se trata de un modelo de lenguaje, sino de un modelo de visión por computador puro, por lo que no tiene capacidades de generación de texto, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT III), patch 16x16, resolución 224x224 |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); variante `c0923-asym-gptaq` |
| Idiomas soportados | No disponible (modelo de visión, sin idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (ONNX-based, propietario de mobilint); el modelo base está en safetensors vía timm |
| Tamano del repo | 0,7 GB |
| Tamano del archivo MXQ | 44.653.005 bytes (~44,65 MB) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

DeiT III (Data-efficient image Transformer v3) es una evolución de la familia DeiT de Meta AI, que aplica el mecanismo de atención de Vision Transformer (ViT) con mejoras en el entrenamiento (destilación, regularización y aumento de datos) para reducir la dependencia de grandes volúmenes de datos etiquetados. La variante `medium_patch16_224` usa parches de 16x16 píxeles sobre imágenes de 224x224 y una configuración de tamaño medium dentro de la familia DeiT III.

El modelo base `timm/deit3_medium_patch16_224.fb_in1k` fue entrenado por Meta AI (Facebook) sobre ImageNet-1k. La versión publicada por mobilint es una cuantización del modelo base mediante su toolchain propietario (versión 1.5.1, hash `2ce0bc8a4676`), con la variante de cuantización `c0923-asym-gptaq`. La model card indica una retención de precisión top-1 del 99,89 % respecto al modelo original, lo que sugiere una pérdida mínima por la cuantización. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF/DPO (no aplica en un modelo de clasificación).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet.
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8` (modos de compilación/ejecución del toolchain de mobilint).
- Diseñado para ejecutarse en el acelerador ARIES-RB de mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo está optimizado para el acelerador de mobilint, por lo que es adecuado para despliegues edge o embebidos donde se requiera clasificación de imágenes con bajo consumo de memoria (~44,65 MB).
- Etiquetado automático de datasets de imagen: puede usarse para preetiquetar imágenes en 1.000 clases de ImageNet antes de una revisión humana, acelerando la curación de datos.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en categorías predefinidas para pipelines de moderación o triaje.
- Sistemas de visión en robótica o IoT: al ser un modelo compacto y cuantizado, encaja en dispositivos con recursos limitados que necesiten clasificación de imágenes en tiempo real.
- Benchmarking de cuantización: sirve como referencia para evaluar la retención de precisión del toolchain de mobilint (99,89 % top-1) frente al modelo original en tareas de clasificación.
- Investigación en eficiencia de modelos de visión: útil para estudios comparativos sobre cuantización y despliegue en aceleradores específicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (50.000 muestras, val/all-50000) |
| Top-1 accuracy | 0,83008 (83,01 %) |
| Retención top-1 respecto al modelo original | 99,89 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run `20261205T102809Z-6ebcaa20`, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo MXQ ocupa ~44,65 MB, lo que sugiere un consumo de memoria muy reducido.
- GPU recomendadas: el modelo está orientado al acelerador ARIES-RB de mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 es propietario de mobilint y no es directamente ejecutable en GPU estándar sin el toolchain correspondiente.
- Opciones de despliegue: toolchain de mobilint (librería `mobilint`), con modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ImageNet top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiT3_Medium_Patch16_224 (mobilint, cuantizado MXQ) | No disponible | No aplica | 83,01 % | Apache 2.0 | Hugging Face (mobilint) |
| timm/deit3_medium_patch16_224.fb_in1k (modelo base) | No disponible | No aplica | No disponible en la información | Apache 2.0 | Hugging Face (timm) |
| Otras variantes DeiT III (small, base, large) | No disponible | No aplica | No disponible en la información | Apache 2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- El formato MXQv7 es propietario de mobilint; no es directamente portable a frameworks estándar sin el toolchain de la compañía.
- El modelo está restringido a clasificación de imágenes en 1.000 clases de ImageNet; no generaliza a otras tareas de visión sin fine-tuning.
- No se dispone de información sobre sesgos del modelo base ni sobre el impacto de la cuantización en clases concretas.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- La licencia Apache 2.0 permite uso comercial, pero el formato y el toolchain de mobilint pueden tener condiciones adicionales no detalladas en la model card.
- No se especifican limitaciones de idioma (no aplica) ni de contexto (no aplica).
- El modelo tiene muy pocas descargas (11) y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Medium_Patch16_224
- Repositorio de modelos de mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Medium_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/deit3_medium_patch16_224.fb_in1k
