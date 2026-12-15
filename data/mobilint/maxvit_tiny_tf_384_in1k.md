# mobilint/maxvit_tiny_tf_384_in1k

## Resumen

`mobilint/maxvit_tiny_tf_384_in1k` es una conversión al formato MXQv7 del checkpoint `timm/maxvit_tiny_tf_384.in1k`, un clasificador de imágenes basado en la arquitectura MaxViT (Multi-Axis Vision Transformer) preentrenado en ImageNet-1k a resolución 384x384 píxeles. Lo publica la empresa Mobilint, que mantiene un repositorio de modelos compilados y verificados para su acelerador Aries-RB, con el objetivo de ofrecer checkpoints listos para desplegar en su hardware.

El modelo resuelve el problema de clasificación de imágenes en 1.000 categorías (ImageNet-1k) con un backbone compacto de la familia "tiny" de MaxViT. Su relevancia radica en que no es un entrenamiento nuevo, sino un artefacto de despliegue: Mobilint publica el fichero MXQ (82.281.885 bytes, SHA-256 `3578116a...ecc82f`) junto con los resultados de su comprobación de release, que reporta un top-1 de 0,85116 sobre las 50.000 imágenes de validación de ImageNet.

La ficha se centra en el artefacto publicado (MXQv7, modos `single`, `multi`, `global4` y `global8`), no en un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su uso previsto es la inferencia de visión por computador en el hardware de Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer), variante `tiny`, entrada 384x384 |
| Parámetros totales | no disponible (no se declara en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantización | no disponible (el artefacto publicado es MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint upstream de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

MaxViT es una red híbrida de atención y convolución que alterna bloques de atención multi-eje (atención espacial local dentro de ventanas y atención global sobre una rejilla reducida) con bloques convolucionales, lo que le permite capturar dependencias locales y globales con un coste computacional controlado. La variante `tiny` corresponde a la configuración pequeña de la familia MaxViT de timm, con resolución de entrada de 384 píxeles.

El entrenamiento corresponde al checkpoint original de `timm` sobre ImageNet-1k (1.000 clases). La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino adicionales; únicamente indica que los datos de entrenamiento son ImageNet-1k. El artefacto de Mobilint es una compilación/empaquetado en MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una comprobación de release (release 1.5.1, run `20261205T111608Z-38a119c4`, toolchain `2ce0bc8a4676`). No se documenta ninguna innovación técnica propia más allá del formato de despliegue.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone de visión, reutilizable para tareas downstream si se accede al checkpoint original de timm).
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.
- No incluye modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está compilado y verificado para el acelerador de Mobilint, por lo que se puede desplegar directamente sin reconvertir el checkpoint.
- Etiquetado automático de catálogos de producto: con un top-1 de 0,85116 en ImageNet-1k, el modelo sirve para preclasificar imágenes de inventario en categorías genéricas antes de una revisión humana.
- Filtrado y moderación de contenido visual a gran escala: la arquitectura MaxViT ofrece buena relación precisión/coste para cribar imágenes por categoría en pipelines de ingesta.
- Backbone para transfer learning: si se parte del checkpoint original `timm/maxvit_tiny_tf_384.in1k`, las características extraídas pueden alimentar clasificadores o detectores específicos de dominio.
- Benchmarking de hardware: los modos `single`, `multi`, `global4` y `global8` permiten medir latencia y throughput del acelerador Aries-RB con un modelo de referencia conocido.
- Validación de pipelines de compilación: el fichero incluye SHA-256, tamaño y resultados de release check, lo que facilita comprobar la integridad del artefacto en entornos de CI/CD.
- Prototipado de visión en investigación: como modelo pequeño y con licencia Apache-2.0, es adecuado para experimentos rápidos de clasificación antes de escalar a variantes mayores de MaxViT.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,85116 | Release check 1.5.1, run `20261205T111608Z-38a119c4`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val) | Retention percent (top-1) | 100,0212 % | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- El artefacto MXQv7 está destinado al acelerador Aries-RB de Mobilint; no se documenta su ejecución en GPU convencionales.
- VRAM estimada: no disponible. El tamaño del fichero es de 82.281.885 bytes (~82 MB), lo que da una cota inferior del espacio de pesos, pero no se especifica el consumo de memoria de activaciones.
- GPU recomendadas: no disponible para el formato MXQ; para el checkpoint original de timm, una GPU consumer moderna (por ejemplo, RTX 4090) es suficiente por el tamaño reducido de la variante `tiny`, aunque no se aportan cifras oficiales.
- Opciones de despliegue: runtime de Mobilint para MXQv7; para el checkpoint upstream, `timm` sobre PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxvit_tiny_tf_384_in1k (este) | no disponible (variante tiny) | Imagen 384x384 | Top-1 0,85116 en ImageNet-1k | Apache-2.0 | MXQv7 en HF (mobilint); checkpoint en timm |
| maxvit_tiny_tf_224.in1k | no disponible (variante tiny) | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | timm / HF |
| maxvit_small_tf_384.in1k | no disponible (variante small) | Imagen 384x384 | no disponible en esta ficha | Apache-2.0 | timm / HF |
| ConvNeXt-Tiny | no disponible en esta ficha | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | timm / HF |

Los datos de los modelos comparables no se han extraído de la información proporcionada; se listan como referencia de categoría y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El artefacto publicado está compilado en MXQv7 para el acelerador Aries-RB; no es directamente portable a PyTorch, ONNX Runtime o llama.cpp sin el toolchain de Mobilint.
- La model card no detalla la cuantización aplicada ni el impacto de precisión por modo de ejecución (`single`, `multi`, `global4`, `global8`).
- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera descripciones.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrio de clases, sesgos culturales y de representación).
- Riesgo de alucinación de etiquetas: ante imágenes fuera de distribución, el softmax puede asignar una clase de ImageNet con alta confianza.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el checkpoint upstream de timm.
- No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- No hay información sobre latencia, throughput ni consumo energético en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/maxvit_tiny_tf_384_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/maxvit_tiny_tf_384.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_tiny_tf_384_in1k
