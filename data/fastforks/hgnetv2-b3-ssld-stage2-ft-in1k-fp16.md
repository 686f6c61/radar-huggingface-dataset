# fastforks/hgnetv2-b3-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b3-ssld-stage2-ft-in1k-fp16 es una conversión a precisión float16 del checkpoint de clasificación de imágenes `timm/hgnetv2_b3.ssld_stage2_ft_in1k`, publicado por el usuario fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo conjunto de pesos del autor original (timm) recodificado a media precisión para reducir el espacio en disco y acelerar la inferencia en CUDA, manteniendo intactos nombres de claves, formas y tensores enteros.

El modelo subyacente es una HGNetV2 de variante B3, una red neuronal convolucional diseñada originalmente como backbone en arquitecturas de detección (familia RT-DETR de Baidu) y reutilizada aquí como clasificador de ImageNet-1k tras un proceso de preentrenamiento SSLD (self-supervised learning distillation) en dos etapas y un ajuste fino supervisado. El checkpoint final clasifica imágenes en las 1000 clases de ImageNet.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización de un modelo de visión ya existente, con 0 descargas y 0 likes en el momento de la consulta, y sin model card propia más allá de la documentación de la conversión. Su interés práctico reside en que permite desplegar el clasificador HGNetV2-B3 con la mitad de peso en disco (52,9 MB frente a 65,4 MB del original) y con una verificación de equivalencia numérica documentada frente al checkpoint float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (CNN), variante B3, con cabecera de clasificación |
| Parametros totales | no disponible (el repo pesa 52,9 MB en float16; el original 65,4 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | float16 (conversión determinista desde float32; 2 de 449 tensores flotantes permanecen en float32) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de clase en inglés propias de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`hgnetv2-b3-ssld-stage2-ft-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional HGNetV2 en configuración B3. HGNetV2 es una familia de backbones concebida para tareas de visión por computador, con bloques convolucionales organizados en etapas (`stem.`, `stages.`) y mecanismos de agregación de características. En este checkpoint se emplea como clasificador de imagen completa sobre ImageNet-1k, con una capa de clasificación de 1000 salidas.

El entrenamiento del modelo original combina un preentrenamiento SSLD (self-supervised learning distillation) en dos etapas seguido de un ajuste fino supervisado en ImageNet-1k (sufijo `ft_in1k`). No se dispone de detalles sobre número de tokens, composición del dataset ni uso de RLHF/DPO, ya que no aplica a un clasificador de visión y la información proporcionada no los incluye.

La innovación técnica de este artefacto concreto es el proceso de conversión a float16 implementado por fastforks: cada valor float16 es el redondeo del float32 original, pero se conservan en float32 las estadísticas de normalización, los embeddings de posición/token, los tensores de dimensión 0 y 1, cualquier matriz cuyo redondeo a float16 introduciría un error relativo superior a 1e-3 o desbordaría el rango (|x| > 65504), y los tensores bajo `stages.` y `stem.`, que el runner de fastforks calcula en float32. La verificación documentada en la model card confirma que la salida es idéntica a la del original en modo portable y kernels (error medio de logits 0,00225 y 0,002486 respectivamente, dentro de las cotas de 0,008 / 0,033).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales (backbone reutilizable para detección u otras tareas de visión, dado el origen HGNetV2).
- Inferencia en float16 sobre CUDA con equivalencia numérica verificada frente al checkpoint float32.
- No soporta tool calling, function calling ni agentes (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de razonamiento textual, de código ni matemáticas.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en las 1000 categorías de ImageNet-1k con un peso de solo 52,9 MB, adecuado para pipelines de moderación o etiquetado automático donde el espacio y la latencia importan.
- Backbone para detección de objetos: al ser una HGNetV2-B3, sus características pueden reutilizarse como extractor en arquitecturas tipo RT-DETR, aprovechando el preentrenamiento SSLD.
- Preprocesamiento en sistemas de búsqueda visual: generar etiquetas de clase para indexar y filtrar imágenes antes de un motor de búsqueda semántica.
- Clasificación en dispositivos con GPU de gama media: el formato float16 reduce el peso a la mitad y permite desplegarlo en GPU consumer con poca VRAM.
- Filtrado automático de datasets de imagen: clasificar grandes volúmenes de imágenes para descartar categorías no deseadas o equilibrar clases antes de entrenar otros modelos.
- Prototipado rápido en investigación de visión: servir como baseline de clasificación con licencia Apache-2.0 y sin restricciones de uso comercial.
- Verificación de pipelines de cuantización: usar este checkpoint como referencia para validar que una conversión a float16 no altera la salida respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente documenta la verificación de equivalencia numérica de la conversión (error medio/máximo de logits frente a la referencia), no métricas de precisión (top-1, top-5) ni comparativas con otros modelos.

| Modo | Error medio / máximo de logits (este archivo) | Error medio / máximo de logits (original) | Salida este archivo vs original | Resultado |
|---|---|---|---|---|
| portable | 0,00225 / 0,009151 (cota 0,008 / 0,033) | 0,00225 / 0,009151 (cota 0,008 / 0,033) | idéntica | PASS |
| kernels | 0,002486 / 0,009284 (cota 0,008 / 0,033) | 0,002486 / 0,009284 (cota 0,008 / 0,033) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 52,9 MB en float16 y el modelo completo en memoria ronda unas pocas centenas de MB incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: el formato de pesos es safetensors estándar, cargable con `load_state_dict` (que castea los tensores float16 al dtype del modelo); el runner específico es fastforks, y el modelo base es compatible con timm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/hgnetv2-b3-ssld-stage2-ft-in1k-fp16 | HGNetV2-B3 (CNN, float16) | no disponible (52,9 MB) | no aplica | Apache-2.0 | Hugging Face (0 descargas) |
| timm/hgnetv2_b3.ssld_stage2_ft_in1k | HGNetV2-B3 (CNN, float32) | no disponible (65,4 MB) | no aplica | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes HGNetV2 de timm (p. ej. b2) | HGNetV2 (CNN) | no disponible | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento (top-1/top-5) para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo entrenado: no aporta mejoras de precisión respecto al original; solo reduce el tamaño y cambia el dtype.
- La conversión es de un tercero (fastforks) no afiliado a los autores originales; la responsabilidad de validación recae en el usuario.
- Solo clasifica en las 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento de la cabecera.
- No procesa texto ni ofrece capacidades de lenguaje, agentes o tool calling.
- Riesgo de sesgos heredados del dataset ImageNet-1k y del preentrenamiento SSLD del modelo original, no documentados en esta ficha.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de distribución.
- Licencia Apache-2.0 permite uso comercial; los derechos de autor permanecen en los autores originales y la conversión es de los mantenedores de fastforks.
- El modelo tiene 0 descargas y 0 likes, sin comunidad ni soporte documentado más allá de la model card de conversión.
- La fecha de creación indicada (2026-12-07) es futura respecto a la mayoría de referencias; conviene verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b3-ssld-stage2-ft-in1k-fp16
- Modelo base: https://huggingface.co/timm/hgnetv2_b3.ssld_stage2_ft_in1k/tree/1aac877b3ea55ab0f06d57cad9889d1e601bd472
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` (commit `858bf2383`) del repositorio de fastforks
- Evidencia de licencia del re-host de timm: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
