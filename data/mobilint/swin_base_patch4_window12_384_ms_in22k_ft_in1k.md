# mobilint/swin_base_patch4_window12_384_ms_in22k_ft_in1k

## Resumen

`mobilint/swin_base_patch4_window12_384_ms_in22k_ft_in1k` es una conversión a formato MXQ del conocido modelo de clasificación de imágenes Swin-Base de timm (variante con parche 4x4, ventana de atención de 12 y resolución de entrada 384x384), preentrenado en ImageNet-22k y ajustado en ImageNet-1k. Lo publica Mobilint como parte de su catálogo `mblt-model-arxiv`, orientado a ejecutar modelos de visión en sus aceleradores NPU Aries-RB mediante su toolchain propietaria (release check 1.5.1).

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases con una precisión top-1 declarada de 0,8651 sobre el conjunto de validación completo de ImageNet (50.000 muestras). Su relevancia radica en que ofrece una versión ya compilada y verificada (SHA-256 documentado, modos de ejecución `single`, `multi`, `global4`, `global8`) para despliegue en hardware de Mobilint, algo poco habitual en el ecosistema open source.

Arquitectura Swin Transformer jerárquica con atención por ventanas desplazadas; el checkpoint original proviene de `timm/swin_base_patch4_window12_384.ms_in22k_ft_in1k`. El repositorio ocupa 0,2 GB y el artefacto MXQ pesa 185.967.921 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (jerárquica con shifted windows), variante base, patch 4, window 12, entrada 384x384 |
| Parametros totales | no disponible en la información proporcionada (variante "base" de Swin, típicamente ~88 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | MIT (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); checkpoint original timm en safetensors/pytorch |

## Arquitectura y entrenamiento

Swin Transformer es un backbone de visión jerárquico que construye una pirámide de mapas de características mediante bloques de atención por ventanas locales desplazadas (shifted window attention), lo que reduce el coste computacional frente a la atención global de ViT. Esta variante concreta usa parches de 4x4, ventanas de atención de 12x12 y resolución de entrada de 384x384, lo que incrementa la resolución efectiva respecto a la variante estándar de 224.

El entrenamiento documentado en la model card original consiste en preentrenamiento en ImageNet-22k seguido de ajuste fino en ImageNet-1k. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de regularización específicas como RandAugment, Mixup o CutMix (habituales en los recetas de timm, pero no confirmadas aquí). La conversión a MXQv7 y la verificación de release (toolchain `2ce0bc8a4676`, run `20261205T111608Z-0d459b83`) las realiza Mobilint con su propia cadena de herramientas.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 0,8651 en validación completa).
- Extracción de características visuales como backbone (uso típico de Swin en detección, segmentación y tareas downstream, aunque no se documenta en esta ficha).
- Ejecución en aceleradores NPU Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 ya compilado permite desplegar el modelo sin conversión adicional, con precisión verificada de 0,8651 top-1.
- Etiquetado de conjuntos de datos de imagen a gran escala: con 86,5 % de top-1 en ImageNet, es adecuado para preetiquetar y filtrar imágenes antes de revisión humana.
- Moderación de contenido visual por categorías: clasificación en las 1.000 clases de ImageNet como primera capa de filtrado en pipelines de contenido.
- Backbone para fine-tuning en tareas de visión específicas: el checkpoint timm original (safetensors) permite reentrenar la cabeza de clasificación para dominios concretos (médico, industrial, retail).
- Sistemas de inspección visual industrial: clasificación de defectos o categorías de producto en línea de producción usando los modos `multi` o `global4/global8` según el lote.
- Búsqueda y organización de bibliotecas de imágenes: indexación por clase para motores de búsqueda visual o sistemas de gestión documental.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| ImageNet (validación, 50.000 muestras) | Top-1 accuracy | 0,8651 | Release check 1.5.1, run `20261205T111608Z-0d459b83` |
| Retención respecto al checkpoint original | Top-1 | 100,08 % | `retention_percent` declarado en el JSON de release |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-22k, detección o segmentación) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 pesa ~186 MB, lo que sugiere un modelo compacto apto para dispositivos con memoria limitada, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado específicamente para aceleradores NPU Aries-RB de Mobilint; no se documenta soporte para GPU convencionales en esta publicación.
- ¿Cabe en consumer GPU?: no confirmado. El checkpoint original de timm (Swin-Base) es ejecutable en GPUs de consumo (por ejemplo, RTX 3060 o superiores) mediante PyTorch, pero la versión MXQv7 aquí publicada está orientada a Aries-RB.
- Opciones de despliegue: toolchain de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, PyTorch/timm. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/swin_base_patch4_window12_384_ms_in22k_ft_in1k | no disponible (variante base) | Imagen 384x384 | ImageNet top-1 0,8651 | MIT (checkpoint) | Hugging Face, formato MXQv7 |
| timm/swin_base_patch4_window12_384.ms_in22k_ft_in1k | no disponible en esta ficha | Imagen 384x384 | no disponible aquí (origen del anterior) | MIT (checkpoint), Apache-2.0 (código) | Hugging Face, PyTorch/safetensors |
| Otras variantes Swin de timm (small, large) | no disponible en esta ficha | Imagen 224/384 | no disponible | MIT/Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos comparativos con alternativas como ViT, ConvNeXt o DeiT; se indica "no disponible" para esos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado en ImageNet-22k/1k, hereda los sesgos de esas taxonomías y de la distribución de sus imágenes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser errónea en clases poco representadas o imágenes fuera de distribución (tasa de error ~13,5 % en ImageNet top-1).
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin capacidades lingüísticas. La entrada está fijada a 384x384 en esta variante.
- Restricciones de licencia: el checkpoint declara MIT, pero el código timm es Apache-2.0 y la model card advierte que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". Los términos del dataset de entrenamiento (ImageNet-22k/1k) no se registraron en el onboarding, lo que puede afectar a usos comerciales.
- Caveats para producción: el artefacto está compilado para hardware Aries-RB de Mobilint y no es portable a GPU/CPU sin reconversión; los modos soportados (`single`, `multi`, `global4`, `global8`) condicionan el despliegue. La precisión declarada (0,8651) corresponde a un release check concreto (1.5.1) y puede variar con otras versiones del toolchain.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swin_base_patch4_window12_384_ms_in22k_ft_in1k
- Checkpoint original timm: https://huggingface.co/timm/swin_base_patch4_window12_384.ms_in22k_ft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swin_base_patch4_window12_384_ms_in22k_ft_in1k
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
