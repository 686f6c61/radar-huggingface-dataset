# fastforks/hgnetv2-b4-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b4-ssld-stage2-ft-in1k-fp16 es una conversión a float16 del checkpoint de clasificación de imágenes `timm/hgnetv2_b4.ssld_stage2_ft_in1k`, publicada por el proyecto fastforks. No es un modelo nuevo ni ha sido reentrenado: se trata del mismo modelo HGNetV2-B4 (familia de redes convolucionales de PaddlePaddle/PaddleClas, variante B4), preentrenado con SSLD (Self-Supervised Learning Distillation) en ImageNet-22k y afinado en ImageNet-1k, al que se le han plegado las capas BatchNorm en las convoluciones y lineales precedentes y se ha convertido a precisión de 16 bits.

El objetivo de esta ficha es documentar un artefacto de pesos optimizado, no un modelo fundacional. La conversión reduce el tamaño del fichero de 79,4 MB a 39,6 MB (aproximadamente la mitad), manteniendo la salida bit a bit idéntica a la del original en float32 cargado en CUDA, según las verificaciones del autor. Es relevante para desarrolladores que despliegan clasificadores de imagen en producción y quieren ahorrar VRAM y ancho de banda sin recalcular ni reentrenar.

Arquitectura convolucional (CNN) de tipo HGNetV2, sin mecanismos de atención ni contexto textual. El contexto de "entrada" es una imagen de 224x224 píxeles (resolución estándar de los checkpoints timm de esta familia) con 1000 clases de salida. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN HGNetV2 (variante B4), con capas BatchNorm plegadas |
| Parametros totales | no disponible (el repo pesa 0,1 GB; el fichero safetensors, 39,6 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, resolución estándar 224x224) |
| Tipos de cuantizacion | float16 (82 de 163 tensores en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con tensores float32) |

## Arquitectura y entrenamiento

HGNetV2 es una familia de redes convolucionales diseñada por PaddlePaddle (PaddleClas) como backbone eficiente para clasificación y detección. La variante B4 usa bloques convolucionales con conexiones residuales y normalización por lotes. El checkpoint original `hgnetv2_b4.ssld_stage2_ft_in1k` se preentrenó con la receta SSLD (destilación autosupervisada) sobre ImageNet-22k y después se afinó sobre ImageNet-1k; timm lo reempaqueta como checkpoint de clasificación con 1000 clases.

La conversión de fastforks no modifica la arquitectura ni los pesos en sentido funcional: pliega 80 capas BatchNorm en la convolución o capa lineal anterior aplicando `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, elimina los tensores BatchNorm y convierte a float16 los tensores que lo admiten. Los tensores de estadísticas de normalización, embeddings de posición/token, tensores 0-d y 1-d y matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) permanecen en float32. Los nombres de claves, formas y tensores enteros no cambian. El autor verificó que los tensores que el runner mantiene son byte-idénticos a los del original casteado a float16, tanto en modo portable como en modo kernels, sobre una RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (softmax sobre logits).
- Extracción de características (feature extraction) mediante el backbone convolucional, útil para tareas downstream de visión.
- Inferencia en float16 en CUDA con ahorro de memoria y ancho de banda respecto al checkpoint float32.
- Compatible con `load_state_dict` estándar de PyTorch (los tensores fp16 se castean al dtype del modelo).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje: es un clasificador puro.
- No dispone de modo "thinking" ni de decodificación especulativa.

## Casos de uso

- Clasificación de imágenes a gran escala en pipelines de datos: el modelo etiqueta imágenes en 1000 categorías con un coste de memoria reducido a la mitad, lo que permite procesar lotes más grandes en la misma GPU.
- Preetiquetado y curación de datasets: usar el clasificador para filtrar o etiquetar imágenes antes de un entrenamiento supervisado, aprovechando el menor tamaño del fichero para despliegues en muchos nodos.
- Backbone para detección de objetos: HGNetV2-B4 se usa habitualmente como extractor de características en arquitecturas tipo detector; la versión fp16 reduce la huella de memoria del backbone.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías de alto nivel como paso previo a un modelo más pesado, con latencia baja al ser una CNN de tamaño medio.
- Servicio de clasificación en edge o GPU de consumo: al ocupar 39,6 MB en disco y requerir poca VRAM, cabe en GPUs modestas y en entornos con restricciones de memoria.
- Extracción de embeddings para búsqueda visual: usar las activaciones del backbone como representación de imagen para indexar y recuperar imágenes similares.
- Pruebas de regresión y benchmarking de infraestructura: el autor incluye un test golden con cotas de error, útil para validar despliegues de inferencia fp16 en CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la verificación de equivalencia numérica frente al original:

| Modo | Error medio / máximo (logits) | Salida vs original | Resultado |
|---|---|---|---|
| portable | 0,001533 / 0,008068 (cota 0,008 / 0,033) | idéntica | PASS |
| kernels | 0,00152 / 0,007821 (cota 0,008 / 0,033) | idéntica | PASS |

No hay datos de precisión top-1/top-5, latencia ni throughput en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 39,6 MB en fp16 y el modelo completo en memoria ronda unas pocas centenas de MB incluyendo activaciones de un lote pequeño.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y fp16; el autor verificó sobre una RTX 5060 Ti. También es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con holgura.
- Opciones de despliegue: PyTorch con `load_state_dict` (casteando fp16 al dtype del modelo), fastforks (carga nativa del fichero fp16 en CUDA), y en general cualquier runtime que cargue safetensors. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2-b4-ssld-stage2-ft-in1k-fp16 | no disponible (39,6 MB fp16) | imagen 224x224, 1000 clases | equivalencia numérica verificada con el original | Apache-2.0 | Hugging Face (fastforks) |
| timm/hgnetv2_b4.ssld_stage2_ft_in1k (original) | no disponible (79,4 MB fp32) | imagen 224x224, 1000 clases | referencia | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 (B0, B1, B2) | no disponible | imagen 224x224 | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de benchmarks para comparar el rendimiento predictivo con alternativas como ResNet-50 o EfficientNet; la comparativa se limita al tamaño del artefacto y a la equivalencia numérica.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1000 clases de ImageNet-1k; no genera texto ni razona, por lo que no debe evaluarse como modelo de lenguaje.
- Hereda los sesgos del dataset ImageNet-1k y de la receta SSLD: posibles sesgos de clase, geográficos y culturales en las predicciones.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay calibración documentada.
- La conversión a float16 mantiene algunos tensores en float32; sin fastforks, es necesario sustituir cada BatchNorm listada en `fastforks_folded_bn` por `torch.nn.Identity()` antes de `load_state_dict`, ya que una BatchNorm inicializada por defecto no es la identidad.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks.
- No hay información sobre resolución de entrada distinta de la estándar ni sobre fine-tuning posterior; verificar el preprocesado de timm antes de desplegar.
- El modelo base es de PaddlePaddle/PaddleClas; la licencia del repo incluye el texto upstream y un NOTICE que describe el cambio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b4-ssld-stage2-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k/tree/3c808d9d9d9873ed5e37b00509ba2a4882e816e8
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia upstream PaddleClas: https://github.com/PaddlePaddle/PaddleClas/blob/HEAD/LICENSE
- Evidencia de licencia en timm (variante B2): https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
