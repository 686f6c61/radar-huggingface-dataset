# mobilint/maxvit_nano_rw_256_sw_in1k

## Resumen

`mobilint/maxvit_nano_rw_256_sw_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes MaxViT-Nano (variante `rw_256_sw_in1k`) original de la librería `timm` de Hugging Face, publicado por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración Aries-RB. No es un modelo nuevo: reproduce los pesos del checkpoint de `timm` y los compila para su despliegue en hardware específico, manteniendo la licencia Apache-2.0 declarada en la model card original.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet-1k a resolución 256x256. Su relevancia radica en que Mobilint publica un informe de verificación reproducible (release check 1.5.1, run `20261205T111608Z-2aa77455`) con una precisión top-1 de 0,82774 sobre las 50.000 imágenes de validación de ImageNet, y una retención del 99,81 % respecto al modelo original, lo que permite auditar la fidelidad de la compilación frente al checkpoint de referencia.

Arquitectura MaxViT (atención multi-eje combinada con convoluciones en bloque), 256x256 de entrada, pesos en formato MXQv7 de 28.759.914 bytes (aproximadamente 28,8 MB). El repositorio de Hugging Face tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (MaxViT-Nano, variante rw_256_sw_in1k) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 256x256) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; modos single, multi, global4, global8) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (28.759.914 bytes, SHA-256 `deaa539f149203a836c8451a7d5860f67a5d0911167bee947bc311f18ad5451b`) |

## Arquitectura y entrenamiento

MaxViT (Multi-Axis Vision Transformer) combina bloques de atención multi-eje (atención local en ventana y atención dilatada/global) con convoluciones dentro de un diseño jerárquico por etapas. La variante `nano` reduce el número de canales y bloques para minimizar el coste computacional, y `rw_256_sw_in1k` indica entrenamiento con pesos reajustados (re-weighting) a resolución 256x256 con ventana deslizante sobre ImageNet-1k.

El entrenamiento original corresponde a la receta de `timm` sobre ImageNet-1k (1.000 clases). No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplica a clasificación de imágenes). La innovación técnica destacable de esta publicación es la compilación a MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) para el acelerador Aries-RB, junto con el informe de verificación que mide la retención de precisión frente al modelo original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Entrada de imagen a resolución 256x256 (variante `256`).
- Inferencia compilada para el hardware Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Moderación de contenido visual en pipelines de ingesta: el modelo clasifica imágenes 256x256 en 1.000 categorías con una precisión top-1 de 0,82774, suficiente para filtrar categorías sensibles antes de un análisis más fino con un modelo mayor.
- Etiquetado automático de catálogos de producto: clasificación rápida de fotografías en categorías ImageNet para pre-anotar inventarios y reducir el trabajo manual de revisión.
- Clasificación en el borde (edge) sobre acelerador Aries-RB: los 28,8 MB del checkpoint MXQv7 y los modos `single`/`multi` permiten desplegar un clasificador de imagen en dispositivos con recursos limitados.
- Pre-filtrado en sistemas de búsqueda visual: usar la etiqueta top-1 como metadato para particionar un índice de imágenes antes de aplicar un modelo de embeddings más costoso.
- Validación de calidad de imagen en líneas de producción: detección de categorías esperadas frente a inesperadas en inspección visual automatizada.
- Benchmark de fidelidad de compilación: comparar la precisión del MXQv7 (0,82774 top-1) con el checkpoint original de `timm` para auditar el proceso de compilación en nuevos releases del toolchain.
- Docencia e investigación en visión por computador: modelo ligero de referencia para experimentos de destilación, cuantización o comparación de arquitecturas híbridas atención-convolución.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,82774 | Release check 1.5.1, run `20261205T111608Z-2aa77455`, toolchain `2ce0bc8a4676` |
| Retención frente al original | Top-1 accuracy | 99,8095 % | Respecto al checkpoint de referencia |
| Protocolo | — | `imagenet/imagenet-top1@1` | Conjunto `imagenet/val/all-50000` |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, throughput, latencia o precisión en otros datasets).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint MXQv7 ocupa 28.759.914 bytes (aproximadamente 28,8 MB), por lo que el requisito de memoria es reducido.
- GPU recomendadas: el artefacto está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte en CUDA.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son runtimes de texto y este es un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/maxvit_nano_rw_256_sw_in1k | no disponible | 256x256 | 0,82774 (MXQv7) | apache-2.0 | MXQv7, plataforma Aries-RB |
| timm/maxvit_nano_rw_256.sw_in1k | no disponible | 256x256 | no disponible en esta ficha | apache-2.0 (model card) | Checkpoint original de timm |
| Otras variantes MaxViT de timm (tiny, small, base) | no disponible | 224/256/384 | no disponible en esta ficha | apache-2.0 | Checkpoints de timm |

La comparativa se limita al ecosistema MaxViT de `timm`, ya que no se proporcionan datos de modelos alternativos (ConvNeXt, EfficientNet, ViT) en la información disponible.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese conjunto ni genera descripciones.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre asigna una de las 1.000 clases, incluso ante imágenes fuera de dominio; se recomienda umbral de confianza.
- Sesgos heredados del dataset ImageNet-1k (desequilibrio de clases, sesgos de representación) no documentados en la información disponible.
- El formato MXQv7 y los modos de ejecución están atados al hardware Aries-RB de Mobilint; la portabilidad a otras plataformas no está documentada.
- La licencia Apache-2.0 se declara en la model card del checkpoint original de `timm`; la model card de Mobilint remite a esa declaración y no añade derechos adicionales. El uso comercial está permitido por Apache-2.0, pero conviene verificar los términos del dataset ImageNet-1k, para el que no se registró un hallazgo de términos en el onboarding.
- La precisión reportada (0,82774) corresponde a un único release check y toolchain (`2ce0bc8a4676`); no hay datos de varianza entre ejecuciones.
- No hay información sobre latencia, throughput ni consumo energético en Aries-RB.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_nano_rw_256_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_nano_rw_256.sw_in1k/tree/888ce815577dbe2dcaddd015948b14a66108aeb0
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_nano_rw_256_sw_in1k
