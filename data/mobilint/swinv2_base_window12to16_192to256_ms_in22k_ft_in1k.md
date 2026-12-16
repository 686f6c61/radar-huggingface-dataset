# mobilint/swinv2_base_window12to16_192to256_ms_in22k_ft_in1k

## Resumen

`mobilint/swinv2_base_window12to16_192to256_ms_in22k_ft_in1k` es una conversión del modelo de clasificación de imágenes Swin Transformer V2 (variante base) publicado originalmente por timm, empaquetada por Mobilint en formato MXQv7 para su despliegue en aceleradores Aries-RB. El modelo parte de un backbone SwinV2-Base preentrenado en ImageNet-22k y afinado en ImageNet-1k, con ventana de atención que pasa de 12 a 16 y resolución de entrada escalada de 192 a 256 píxeles durante el ajuste.

La relevancia de esta ficha no está en el modelo en sí (es una arquitectura conocida de 2021), sino en el formato de publicación: Mobilint distribuye pesos compilados y verificados con un protocolo de release check reproducible, incluyendo hashes SHA-256, identidad del conjunto de evaluación y métricas de retención de precisión tras la compilación. Es un ejemplo de cadena de custodia de modelos para despliegue en hardware propietario.

El checkpoint declara licencia MIT en la model card, aunque el código de timm del que procede es Apache-2.0. No es un modelo generativo: no tiene tokenizador ni capacidades de texto, y su único cometido es la clasificación de imágenes en las 1.000 clases de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (transformer jerárquico con attention por ventanas desplazadas) |
| Parametros totales | no disponible en la informacion proporcionada (variante "base" de SwinV2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256 en el ajuste) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es MXQv7 (140.658.326 bytes) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT (checkpoint); código timm Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); tags indican ONNX |
| Tamano del repo | 0,1 GB |
| Modos soportados | single, multi, global4, global8 |
| SHA-256 | d9713c441323547f60b0652dc5c08bf99b029f45e7ce0dd2b368c1a7b08234f9 |

## Arquitectura y entrenamiento

Swin Transformer V2 es un transformer jerárquico para visión que construye mapas de características multiescala mediante bloques de atención por ventanas desplazadas (shifted window attention). La variante `window12to16_192to256` indica que el preentrenamiento en ImageNet-22k se realizó con ventana de 12 y resolución 192, y el ajuste fino en ImageNet-1k con ventana de 16 y resolución 256. El sufijo `ms` corresponde a la estrategia de preentrenamiento multi-escala de timm.

El entrenamiento reportado en la model card es ImageNet-22k para preentrenamiento e ImageNet-1k para ajuste fino. No se documentan en la información disponible detalles sobre número de tokens/imágenes vistas, composición exacta del dataset, uso de RLHF/DPO (no aplica a un clasificador) ni innovaciones adicionales más allá de las propias de SwinV2 (atención con sesgo logarítmico continuo, normalización coseno, etc.). La conversión a MXQv7 se realizó con el toolchain de Mobilint (hash `2ce0bc8a4676`) y se validó con un release check (versión 1.5.1, run `20261205T111608Z-bddab4e1`).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Extracción de características visuales mediante el backbone SwinV2-Base (uso típico en transfer learning, aunque no se documenta explícitamente en la model card).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, código, matemáticas, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el artefacto MXQv7 está compilado y verificado para ese hardware, con modos `single`/`multi`/`global4`/`global8` que permiten ajustar el paralelismo de ejecución según el número de dispositivos disponibles.
- Etiquetado automático de datasets de imágenes: con un top-1 de 0,86214 en ImageNet-1k, el modelo es adecuado para preetiquetar grandes volúmenes de imágenes antes de una revisión humana.
- Filtrado y moderación de contenido visual: clasificación en categorías predefinidas para triaje de imágenes en pipelines de contenido generado por usuarios.
- Control de calidad en líneas de producción industrial: clasificación de piezas o defectos cuando las clases de interés se mapean a las 1.000 categorías de ImageNet o tras un ajuste fino posterior.
- Extracción de embeddings para búsqueda visual: usar el backbone SwinV2-Base como extractor de características y construir índices vectoriales para recuperación por similitud.
- Validación de pipelines de despliegue: el release check con hashes de anotaciones y listas de muestras permite reproducir la evaluación y auditar que la compilación no degrada la precisión (retención del 99,93 % del top-1).
- Benchmark de referencia en hardware propietario: comparar el rendimiento de Aries-RB frente a GPU convencionales ejecutando el mismo checkpoint en MXQv7 y en timm/PyTorch.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,86214 | imagenet/imagenet-top1@1, 50.000 muestras |
| Retencion top-1 tras compilacion | 99,93045413450172 % | respecto al checkpoint de referencia |

Datos del release check 1.5.1 (run `20261205T111608Z-bddab4e1`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 140.658.326 bytes (≈ 134 MiB), lo que da una cota inferior del espacio de memoria necesario para los pesos.
- GPU recomendadas: el modelo está empaquetado para aceleradores Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es propietario y no se indica si existe una versión GGUF o safetensors ejecutable en hardware convencional.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/swinv2_base_window12to16_192to256_ms_in22k_ft_in1k | no disponible (SwinV2-Base) | 256x256 | 0,86214 | MIT (checkpoint) / Apache-2.0 (timm) | MXQv7 para Aries-RB |
| timm/swinv2_base_window12to16_192to256.ms_in22k_ft_in1k | no disponible (SwinV2-Base) | 256x256 | no disponible en esta ficha | MIT (checkpoint) / Apache-2.0 (timm) | PyTorch/safetensors en Hugging Face |
| Otros clasificadores de la familia SwinV2 o ViT-Base | no disponible | variable | no disponible | variable | variable |

La comparativa numérica con alternativas no está disponible en la información proporcionada; el único dato de rendimiento es el top-1 de 0,86214 medido en el release check de Mobilint.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- El dominio de clases está fijado a las 1.000 categorías de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere ajuste fino o extracción de características.
- Riesgo de sesgo heredado del dataset ImageNet-22k/ImageNet-1k: sesgos de representación por clase, geografía y contexto cultural no documentados en la model card.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no se documentan métricas de calibración ni de detección de OOD.
- Restricción de licencia: la model card declara MIT para el checkpoint, pero el código de timm es Apache-2.0 y la publicación "no otorga derechos adicionales"; conviene revisar ambos textos antes de uso comercial.
- El formato MXQv7 es propietario de Mobilint y está ligado a su toolchain y a los aceleradores Aries-RB; la portabilidad a otro hardware no está garantizada.
- No se documentan términos de uso del dataset de entrenamiento (`dataset_terms` sin hallazgo registrado en el onboarding), lo que puede ser un caveat legal en producción.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swinv2_base_window12to16_192to256_ms_in22k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/swinv2_base_window12to16_192to256.ms_in22k_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_base_window12to16_192to256_ms_in22k_ft_in1k
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
