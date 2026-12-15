# mobilint/convnext_nano_ols_d1h_in1k

## Resumen

`convnext_nano_ols_d1h_in1k` es un modelo de clasificación de imágenes basado en la arquitectura ConvNeXt en su variante "nano", publicado por Mobilint como artefacto compilado en formato MXQ (MXQv7) para su plataforma de aceleradores Aries-RB. El modelo procede del checkpoint original de `timm` (`convnext_nano_ols.d1h_in1k`), entrenado sobre ImageNet-1k y distribuido bajo licencia Apache-2.0. Mobilint lo republica como un paquete listo para despliegue en su toolchain, no como pesos entrenables.

El interés práctico de esta ficha es que documenta un caso de reempaquetado de un modelo de visión estándar para hardware de inferencia específico: el artefacto ocupa unos 17,6 MB, se distribuye en un único fichero MXQ con SHA-256 verificable y soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). La precisión reportada por el release check de Mobilint es de 0,81412 de top-1 sobre los 50.000 ejemplos de validación de ImageNet, con una retención del 99,76 % respecto al modelo de referencia.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imágenes de propósito general, pensado para integrarse en pipelines de visión por computador con requisitos de latencia y huella de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante nano, `convnext_nano_ols_d1h_in1k`) |
| Parametros totales | no disponible (el artefacto MXQ pesa 17.627.790 bytes, pero no se declara el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en formato MXQv7 y no se declara el esquema de cuantizacion interno |
| Idiomas soportados | no aplica (clasificacion de imagenes; no se declaran idiomas) |
| Licencia | Apache-2.0 (codigo de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el upstream en timm usa pesos PyTorch/safetensors, no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es un ConvNeXt nano, una red convolucional moderna que adopta decisiones de diseño propias de los transformers de visión (convoluciones depthwise de kernel grande, normalización LayerNorm, activación GELU y estructura de bloques tipo inverted bottleneck). La variante "nano" reduce canales y profundidad para operar en el régimen de pocos millones de parámetros, adecuada para inferencia en el borde. El sufijo `d1h_in1k` indica el protocolo de entrenamiento de timm con resolución de 224 px sobre ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k según la model card del checkpoint original. No se documentan en la información disponible detalles sobre número de épocas, aumento de datos, regularización, destilación ni fases de ajuste fino. Tampoco se describe ningún proceso de RLHF o DPO, que no aplica a un clasificador de imágenes.

La innovación relevante de esta publicación no está en la arquitectura, sino en el empaquetado: Mobilint compila el checkpoint a MXQv7 para su plataforma Aries-RB y expone cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), presumiblemente orientados a distintos niveles de paralelismo o reparto de carga entre núcleos. El artefacto se valida mediante un "release check" reproducible con identificador de ejecución y hash de toolchain, lo que facilita la trazabilidad.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,81412 sobre el conjunto de validación completo).
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Verificación de integridad mediante SHA-256 del artefacto.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think; es un clasificador puro.

## Casos de uso

- Clasificación de imágenes en el borde: el artefacto de 17,6 MB y la compilación para Aries-RB permiten desplegar un clasificador ImageNet-1k en dispositivos con memoria y cómputo limitados, sin necesidad de un runtime de PyTorch completo.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasarlas a modelos más costosos (detección, segmentación o modelos multimodal), reduciendo el coste computacional aguas abajo.
- Moderación de contenido basada en categorías: clasificar imágenes entrantes en las 1.000 clases de ImageNet para activar reglas de revisión sobre categorías sensibles, con la ventaja de un modelo pequeño y de latencia baja.
- Etiquetado automático de conjuntos de datos: preanotar imágenes con clases ImageNet para acelerar la curación de datasets internos, dejando la revisión humana para los casos de baja confianza.
- Control de calidad en líneas de producción: inspección visual de piezas o productos clasificándolos en categorías predefinidas, aprovechando los modos `multi`, `global4` y `global8` para ajustar el rendimiento según el hardware disponible.
- Benchmarking de la plataforma Aries-RB: el release check reproducible (run `20261205T111608Z-64b3d5e0`, toolchain `2ce0bc8a4676`) sirve como referencia para validar el toolchain de Mobilint y comparar modos de ejecución.
- Prototipado de aplicaciones de visión en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,81412 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-64b3d5e0` |
| Retencion top-1 | 99,7623 % | ImageNet val | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Identidad de datos verificada por SHA-256 |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 17,6 MB en disco, pero no se declara el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para la plataforma Aries-RB de Mobilint (acelerador específico), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Al distribuirse en MXQv7 y no en safetensors ni GGUF, no es ejecutable directamente en RTX 4090, A100, H100 u otras GPU sin el toolchain de Mobilint o una reconversión al checkpoint original de timm.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original de timm, sería posible usar PyTorch o exportar a ONNX, pero esos pesos no se incluyen en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/convnext_nano_ols_d1h_in1k` | no disponible (artefacto 17,6 MB) | Imagen 224 px (protocolo `d1h_in1k`) | Top-1 0,81412 en ImageNet val | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/convnext_nano_ols.d1h_in1k` | no disponible en la informacion | Imagen 224 px | No disponible en la informacion | Apache-2.0 | Pesos timm (PyTorch) |
| Otras variantes ConvNeXt nano de timm | no disponible | Imagen 224 px | No disponible | Apache-2.0 | Pesos timm |

La comparativa se limita al modelo upstream de timm, del que este artefacto deriva. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado en MXQv7 para Aries-RB; no es un checkpoint portable a PyTorch, ONNX ni GGUF sin herramientas adicionales.
- No se declara el número de parámetros ni el esquema de cuantización interno, lo que dificulta estimar el impacto de la compilación en la precisión más allá del top-1 reportado.
- La evaluación se limita a ImageNet-1k; no hay datos sobre robustez ante dominios desplazados, imágenes corruptas o distribuciones distintas a las de entrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k: clases desbalanceadas y sesgos de representación propios del conjunto original.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o poco representadas.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el código de timm ni sobre los términos del dataset de entrenamiento, que no se registraron en el onboarding.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB pese a que el artefacto declarado pesa 17,6 MB; conviene verificar la integridad al descargar mediante el SHA-256 indicado.
- Fecha de creación y actualización declaradas en 2026-12-15, posteriores a la fecha de la mayoría de referencias conocidas; verificar la vigencia del artefacto y del toolchain asociado antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_nano_ols_d1h_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/convnext_nano_ols.d1h_in1k/blob/013df4ea50db40d3a6f244077faa2e5d3b60c38a/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_nano_ols_d1h_in1k
- SHA-256 del artefacto: `477fb8c8abcb82b08c6cfc77a6f24169a9aa75d744eaa2d29d3721d30c1dcfac` (17.627.790 bytes)
