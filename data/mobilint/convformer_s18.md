# mobilint/ConvFormer_S18

## Resumen

ConvFormer_S18 es un modelo de clasificación de imágenes derivado de `timm/convformer_s18.sail_in1k`, publicado por Mobilint como artefacto cuantizado en formato MXQv7 para su plataforma de aceleración Aries-RB. No es un modelo entrenado desde cero por Mobilint, sino una conversión y compilación del modelo ConvFormer S18 de la librería `timm` (Facebook Research / Hugging Face), orientada a despliegue en hardware específico.

ConvFormer S18 es una red de arquitectura híbrida que combina bloques convolucionales con mecanismos de atención lineal (atención separable) dentro de un diseño tipo MetaFormer, con aproximadamente 26,8 millones de parámetros y una resolución de entrada típica de 224x224 píxeles. El modelo original fue preentrenado en ImageNet-1k con el esquema de entrenamiento SAIL (Sequential AutoAugment / augmentation progresivo) de `timm`.

La relevancia de esta publicación es de tipo operativo: proporciona un binario cuantizado con precisión Top-1 de 0,82598 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,54 % respecto al modelo de referencia, y soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). Está pensado para desarrolladores que integran clasificación de imágenes en dispositivos con aceleradores Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvFormer S18 (hibrida convolucional + atencion separable, familia MetaFormer) |
| Parametros totales | Aproximadamente 26,8 M (modelo base `timm/convformer_s18.sail_in1k`; no indicado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 224x224 en el modelo base) |
| Tipos de cuantizacion | MXQv7 (formato propietario Mobilint, 30.762.307 bytes) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado en `aries-rb/`); modelo base en safetensors dentro de `timm` |

## Arquitectura y entrenamiento

ConvFormer S18 pertenece a la familia ConvFormer, una variante de MetaFormer en la que el bloque token-mixer combina una convolución profunda (depthwise) seguida de una operación de atención separable de bajo coste computacional. El nombre "S18" indica escala pequeña y 18 bloques, en analogía con ResNet-18. El modelo base `timm/convformer_s18.sail_in1k` fue entrenado en ImageNet-1k con el procedimiento SAIL de `timm`, que aplica un calendario progresivo de aumento de datos. No se dispone en la información proporcionada del número exacto de tokens/imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO (no aplicables en clasificación de imágenes).

La aportación de Mobilint no es arquitectónica sino de despliegue: el modelo ha sido cuantizado y compilado al formato MXQv7 para el runtime Aries-RB, con verificación de release 1.5.1 (run `20261205T091500Z-9d51ef0a`, toolchain `2ce0bc8a4676`). El binario resultante ocupa 30.762.307 bytes (aproximadamente 29,3 MiB) y soporta los modos de ejecución `single`, `multi`, `global4` y `global8`, que corresponden a distintas estrategias de reparto de cómputo en el acelerador. La retención de precisión Top-1 respecto al modelo de referencia es del 99,54 %.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet.
- Inferencia cuantizada en el acelerador Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Precisión Top-1 verificada de 0,82598 sobre el conjunto de validación completo de ImageNet (50.000 muestras).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el binario MXQv7 de ~29 MiB cabe en memoria de dispositivos embebidos con acelerador Aries-RB, permitiendo etiquetar imágenes localmente sin conexión a la nube.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más costosos (detección, segmentación o VLM), reduciendo el cómputo total.
- Moderación de contenido basada en categorías: clasificar imágenes entrantes en las 1.000 clases de ImageNet para aplicar reglas de negocio sobre categorías sensibles.
- Indexación y búsqueda visual: generar etiquetas de clase para cada imagen de un catálogo y construir índices por categoría que alimenten un motor de búsqueda.
- Control de calidad en líneas de producción: verificar que el objeto capturado por la cámara corresponde a la clase esperada en una estación de inspección.
- Clasificación de imágenes satelitales o de dron: etiquetar escenas en tiempo real en plataformas con aceleradores de bajo consumo, aprovechando los modos `global4`/`global8` para repartir la carga.
- Benchmarking de la plataforma Aries-RB: servir como referencia reproducible (SHA-256 y run_id publicados) para validar el rendimiento del toolchain de Mobilint frente a otras versiones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,82598 | Release check 1.5.1, run `20261205T091500Z-9d51ef0a` |
| ImageNet (val) | Retencion Top-1 vs. referencia | 99,54 % | Campo `retention_percent` del JSON de release |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-ReaL, robustness o eficiencia energética) ni comparativas directas con otros modelos en la model card.

## Requisitos de hardware

- El artefacto MXQv7 ocupa 30.762.307 bytes (~29,3 MiB); la VRAM necesaria para inferencia será del orden de decenas de megabytes más las activaciones, no disponible como cifra exacta.
- Hardware objetivo: acelerador Aries-RB de Mobilint (el tag `aries-rb` y la librería `mobilint` indican que el binario está compilado para ese runtime).
- No está confirmado que el binario MXQv7 sea ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU genérica; para ello habría que usar el modelo base `timm/convformer_s18.sail_in1k` en PyTorch/ONNX.
- Opciones de despliegue: runtime `mobilint` con Aries-RB para el artefacto MXQv7; para el modelo base, `timm`, PyTorch, ONNX Runtime o TensorRT (no verificado en la información proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvFormer_S18 (Mobilint, MXQv7) | ~26,8 M (base) | Imagen 224x224 | 0,82598 (cuantizado) | Apache-2.0 | Hugging Face, runtime Aries-RB |
| ConvFormer_S18 (`timm/convformer_s18.sail_in1k`) | ~26,8 M | Imagen 224x224 | No disponible en la informacion | Apache-2.0 | Hugging Face / `timm` |
| ResNet-50 | ~25,6 M | Imagen 224x224 | ~0,80 (referencia habitual, no verificado aqui) | BSD/Apache segun implementacion | Amplia |
| DeiT-Small | ~22 M | Imagen 224x224 | ~0,79-0,80 (referencia habitual, no verificado aqui) | Apache-2.0 | Amplia |

Los valores de ResNet-50 y DeiT-Small son orientativos y no provienen de la información proporcionada; deben verificarse antes de usarse en decisiones tecnicas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no admite texto, audio, vídeo ni instrucciones en lenguaje natural.
- El binario MXQv7 está compilado para el runtime `mobilint` y el acelerador Aries-RB; su portabilidad a otras plataformas no está garantizada.
- La cuantizacion introduce una pérdida de precisión del ~0,46 % en Top-1 respecto al modelo de referencia (retención del 99,54 %).
- No se documentan sesgos específicos ni evaluación de robustez (corrupción, dominios desplazados, clases desbalanceadas).
- Riesgo de alucinación de etiquetas: como cualquier clasificador cerrado, forzará una de las 1.000 clases de ImageNet incluso ante imágenes fuera de dominio.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene revisar los términos del runtime y del acelerador Aries-RB de Mobilint, que no se detallan en la model card.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No hay información sobre latencia, throughput ni consumo energético, datos críticos para decidir su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ConvFormer_S18
- Modelo base en `timm`: https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ConvFormer_S18
