# fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16

## Resumen

`fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16` es una conversión a float16 del checkpoint `timm/hgnetv2_b2.ssld_stage2_ft_in1k`, un modelo de clasificación de imágenes basado en la arquitectura HGNetV2 (B2) entrenado con el esquema SSLD (Self-Supervised Learning Distillation) y afinado sobre ImageNet-1k. Lo publica el proyecto fastforks, que se dedica a redistribuir pesos de modelos existentes en formatos optimizados para inferencia, sin reentrenamiento. No es un modelo de lenguaje: es un clasificador visual de tipo CNN.

El interés de esta ficha es acotado: se trata de un artefacto de conversión de precisión (de float32 a float16) sobre un backbone ya conocido de la familia timm, con verificación de equivalencia numérica frente al original. El repo ocupa 0,0 GB y el fichero de pesos pesa 34,7 MB, lo que lo sitúa en la gama de modelos visuales ligeros aptos para despliegue en hardware modesto. No hay información sobre parámetros totales ni sobre el dataset de entrenamiento original más allá de la referencia a ImageNet-1k.

La relevancia es doble: por un lado, sirve como ejemplo de flujo de cuantización controlada con retención selectiva de tensores en float32 (estadísticas de normalización, embeddings, tensores 0-d/1-d y las etapas `stages.` y `stem.`); por otro, permite a quien ya use el backbone HGNetV2 B2 de timm ahorrar memoria y ancho de banda sin cambiar las claves ni las formas de los tensores. La licencia Apache-2.0 se hereda del checkpoint original de timm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HGNetV2 B2 (CNN, backbone de clasificación de timm) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | float16 (conversión desde float32, con tensores selectos retenidos en float32) |
| Idiomas soportados | no disponible (clasificación de imágenes; las etiquetas de ImageNet-1k están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`hgnetv2-b2-ssld-stage2-ft-in1k-fp16.safetensors`, 34.654.376 bytes) |

## Arquitectura y entrenamiento

El modelo base es un HGNetV2 de variante B2, una red convolucional pensada como backbone eficiente para visión, popularizada por su uso en detectores como RT-DETR y disponible en timm como checkpoint de clasificación. El sufijo `ssld_stage2_ft_in1k` indica que el checkpoint pasó por un pipeline de destilación con aprendizaje autosupervisado (SSLD) y un afinado posterior sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un clasificador).

La conversión realizada por fastforks es determinista y no reentrena: cada valor float16 es el redondeo del float32 original. Solo 2 de los 387 tensores de punto flotante quedan en float16; el resto permanece en float32 por criterios explícitos: estadísticas de normalización, embeddings de posición/token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo `stages.` y `stem.`, que el runner de fastforks computa en float32 (se pliegan en una convolución y se reempaquetan para un kernel). Las claves, formas y tensores enteros no cambian.

## Capacidades

- Clasificación de imágenes sobre las 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone convolucional (uso típico en detectores y pipelines de visión).
- Inferencia en float16 sobre CUDA con el runner de fastforks, con equivalencia byte a byte de los tensores que el runner mantiene (parámetros, buffers, copias plegadas y reempaquetadas).
- Carga como safetensors estándar sin fastforks: `load_state_dict` castea los tensores float16 al dtype del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: el fichero de 34,7 MB frente a los 45,0 MB del original reduce el peso en disco y en VRAM, útil en servicios de clasificación con muchas réplicas.
- Backbone para detección de objetos: HGNetV2 B2 se usa habitualmente como extractor en arquitecturas tipo RT-DETR; esta conversión permite integrarlo en pipelines que ya operan en float16.
- Preprocesado y filtrado de datasets visuales: clasificar automáticamente imágenes de un corpus para etiquetado débil o limpieza antes de entrenar otros modelos.
- Moderación de contenido visual en entornos con GPU de gama media: el tamaño reducido permite desplegar el clasificador junto a otros modelos en la misma GPU.
- Prototipado rápido en investigación de visión: sirve como baseline reproducible con verificación numérica documentada frente al checkpoint de timm.
- Validación de flujos de cuantización: el repo documenta el script `convert_fp16.py` y la verificación con `tools/fp16_autokeep.py`, por lo que es un ejemplo práctico para quien diseñe su propio pipeline de conversión a float16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye la verificación de equivalencia numérica frente al original:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001947 / 0,009021 (cota 0,008 / 0,033) | logits: 0,001947 / 0,009021 (cota 0,008 / 0,033) | idéntica | PASS |
| kernels | logits: 0,00234 / 0,009903 (cota 0,008 / 0,033) | logits: 0,00234 / 0,009903 (cota 0,008 / 0,033) | idéntica | PASS |

La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, y la golden de `tests/test_golden.py` pasa con este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos son 34,7 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos unos cientos de MB libres para activaciones y buffers.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para el modo float16 del runner de fastforks; la verificación se hizo en una RTX 5060 Ti. Para cargas de producción, una A100 o H100 no aportan ventaja por tamaño, pero sí por throughput agregado si se sirven muchas peticiones.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte CUDA; también es viable en CPU, aunque el runner de fastforks documenta el modo float16 en CUDA.
- Opciones de despliegue: runner de fastforks (modos portable y kernels), o carga directa como safetensors con `load_state_dict` en PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16 | HGNetV2 B2, float16 | no disponible | no aplica | Apache-2.0 | Hugging Face | Conversión verificada, 34,7 MB |
| timm/hgnetv2_b2.ssld_stage2_ft_in1k | HGNetV2 B2, float32 | no disponible | no aplica | Apache-2.0 | Hugging Face | Original, 45,0 MB |
| Otros backbones de timm (p. ej. variantes ResNet o EfficientNet) | CNN | no disponible | no aplica | según checkpoint | Hugging Face | Alternativas de la misma categoría; comparación de rendimiento no disponible |

No se dispone de datos de rendimiento (accuracy top-1/top-5) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no genera texto ni admite instrucciones.
- No hay información sobre sesgos del checkpoint original; al ser un clasificador de ImageNet, hereda los sesgos de etiquetas y de la distribución de imágenes de ese dataset.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios alejados de ImageNet.
- La conversión a float16 retiene deliberadamente tensores en float32; asumir que todo el fichero es float16 llevaría a errores al inspeccionar dtypes.
- El runner de fastforks computa `stages.` y `stem.` en float32; usar otro runtime que cargue esos tensores en float16 puede alterar los pesos cargados.
- Licencia Apache-2.0 heredada de timm; el copyright permanece en los autores originales y la conversión es de los mantenedores de fastforks. El repo incluye `LICENSE` (texto Apache-2.0) y `NOTICE` describiendo el cambio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El modelo no está afiliado a los autores originales, según declara el propio publisher.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
- Revisión concreta del checkpoint base: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k/tree/7a3092bc87118c7974bb9000b1eb6d9c560f8f75
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` de fastforks, commit `858bf2383`
