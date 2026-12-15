# mobilint/poolformer_s24_sail_in1k

## Resumen

`mobilint/poolformer_s24_sail_in1k` es una reempaquetación del modelo de clasificación de imágenes PoolFormer-S24 entrenado sobre ImageNet-1K y publicado originalmente por el equipo de `timm` (Hugging Face). Mobilint distribuye el checkpoint en su formato propietario MXQv7, orientado a la ejecución en su acelerador Aries-RB, junto con los metadatos de verificación de la release 1.5.1 de su toolchain.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet. Su interés técnico radica en que PoolFormer sustituye la atención por una operación de *pooling* espacial como token mixer, lo que reduce el coste computacional frente a Vision Transformers clásicos manteniendo una precisión competitiva (0,79954 de top-1 en el conjunto de validación de 50.000 muestras).

Es relevante para desarrolladores que despliegan visión por computador en hardware de borde: el artefacto incluye modos de ejecución (`single`, `multi`, `global4`, `global8`) y una retención de precisión del 99,56 % respecto al modelo de referencia tras la compilación. No obstante, la información publicada es mínima y no incluye ficha de modelo detallada ni datos de entrenamiento más allá de ImageNet-1K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoolFormer (transformer sin atención; token mixer basado en average pooling) |
| Parametros totales | no disponible (variante S24 de la familia PoolFormer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código timm y checkpoint declarado apache-2.0) |
| Formato de pesos | MXQv7 (artefacto de 35.850.409 bytes); origen timm en PyTorch |

## Arquitectura y entrenamiento

PoolFormer es una arquitectura de visión derivada de MetaFormer: en lugar de self-attention, cada bloque aplica un *token mixer* consistente en un average pooling 3x3 con conexiones residuales, seguido de un MLP por canales. La variante S24 corresponde a un escalado intermedio de la familia (12 bloques, dimensiones de 64 a 320 canales según la configuración estándar de PoolFormer), aunque el repositorio no publica el desglose de parámetros.

El checkpoint procede de `timm/poolformer_s24.sail_in1k`, entrenado sobre ImageNet-1K con el procedimiento SAIL (procedimiento de entrenamiento de `timm` con aumentos de datos y regularización estándar). No se documentan en la información disponible el número de tokens/imágenes vistas, la composición exacta del dataset más allá de ImageNet-1K, ni si hubo fases de ajuste fino adicionales. La innovación destacable es la propia sustitución de la atención por pooling, que reduce el coste de memoria y cómputo cuadrático y facilita el despliegue en aceleradores dedicados como Aries-RB.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 de 0,79954 en validación de 50.000 muestras).
- Extracción de características visuales mediante los bloques PoolFormer (potencialmente reutilizable como backbone, aunque no se documenta).
- Ejecución compilada en el formato MXQv7 de Mobilint con cuatro modos de core: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción con hardware Aries-RB: el artefacto MXQv7 está compilado específicamente para este acelerador, con una retención del 99,56 % de top-1 respecto al modelo de referencia, lo que permite integrarlo en pipelines de inspección visual sin reentrenamiento.
- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet como filtro previo a revisión humana, aprovechando la baja latencia esperada de un modelo de ~36 MB.
- Etiquetado automático de catálogos: asignar categorías a fotografías de producto en comercio electrónico usando las 1.000 clases de ImageNet como taxonomía base.
- Sistemas de borde con recursos limitados: el tamaño del artefacto (35,85 MB) y la ausencia de atención cuadrática lo hacen apto para dispositivos con poca memoria, como cámaras inteligentes o sensores industriales.
- Investigación en arquitecturas sin atención: sirve como referencia reproducible de PoolFormer-S24 para comparar técnicas de compresión o compilación (los modos `global4`/`global8` permiten medir el compromiso precisión/rendimiento).
- Detección de anomalías por clasificación: usar la confianza de la predicción sobre ImageNet como señal para marcar imágenes fuera de distribución en flujos de control de calidad.
- Benchmarking de toolchains: el repositorio incluye hashes y metadatos de la release check 1.5.1, útil para validar pipelines de compilación de modelos de visión en MXQv7.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,79954 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-1dec3984`, toolchain `2ce0bc8a4676` |
| Retencion top-1 | 99,56415620641563 % | ImageNet val | Respecto al modelo de referencia tras compilación |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 ocupa 35,85 MB, por lo que la huella en memoria es reducida (del orden de decenas de MB para pesos, más activaciones).
- GPU recomendadas: el formato MXQv7 está orientado al acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales en la información disponible.
- Cabe en GPU consumer: no disponible (el artefacto no es un checkpoint PyTorch/ONNX estándar, sino MXQv7; para GPU consumer habría que usar el checkpoint original de `timm/poolformer_s24.sail_in1k`).
- Opciones de despliegue: runtime de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm, PyTorch o exportación a ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/poolformer_s24_sail_in1k | no disponible (PoolFormer-S24) | no aplica | 0,79954 (verificado en este repo) | Apache-2.0 | MXQv7 para Aries-RB |
| timm/poolformer_s24.sail_in1k | no disponible (PoolFormer-S24) | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch (timm) |
| ViT-S/16 (referencia de la misma época) | ~22 M | no aplica | ~0,79-0,81 según receta | Apache-2.0 / MIT según repo | PyTorch, ONNX |
| ResNet-50 | ~25,6 M | no aplica | ~0,76-0,80 según receta | Apache-2.0 (torchvision) | PyTorch, ONNX, TensorRT |

Nota: los valores de ViT-S/16 y ResNet-50 son orientativos de la literatura pública y no provienen de la información proporcionada; se incluyen solo como referencia de categoría. No se dispone de comparativas oficiales publicadas en el repositorio.

## Limitaciones y advertencias

- Solo clasificación de imágenes en las 1.000 clases de ImageNet; no admite prompts, texto ni otras modalidades.
- El artefacto distribuido está en formato MXQv7 propietario y ligado al acelerador Aries-RB; no es directamente portable a GPU o CPU sin usar el checkpoint original de timm.
- No se documentan sesgos del dataset ImageNet-1K más allá de los conocidos de forma general (desequilibrio de clases, sesgos culturales y de representación), ni evaluación de robustez o calibración.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 se declara tanto para el código timm como para el checkpoint; el repositorio advierte de que la publicación no concede derechos adicionales y que no se registraron términos del dataset de entrenamiento en el onboarding.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni soporte activo documentado.
- No se publican métricas de latencia, throughput ni consumo energético, imprescindibles para dimensionar despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/poolformer_s24_sail_in1k
- Checkpoint original en timm: https://huggingface.co/timm/poolformer_s24.sail_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformer_s24_sail_in1k
- README del checkpoint original: https://huggingface.co/timm/poolformer_s24.sail_in1k/blob/65bacad25266fc8db767310b1cae7a5e88164953/README.md
