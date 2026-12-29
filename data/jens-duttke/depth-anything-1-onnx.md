# Jens-Duttke/Depth-Anything-1-ONNX

## Resumen

Depth Anything V1 ONNX es una exportación a formato ONNX en precisión FP16 de los dos checkpoints más pequeños de Depth Anything V1 (small y base), una familia de modelos de estimación de profundidad monocular presentada por Yang et al. en CVPR 2024 y publicada originalmente por LiheYoung. La conversión la mantiene Jens-Duttke para el registro de profundidad de Oku3D y es consumible por cualquier runtime compatible con ONNX Runtime.

El modelo resuelve la estimación de mapa de disparidad (profundidad relativa) a partir de una sola imagen RGB, con resolución de entrada libre en múltiplos del tamaño de parche 14 y salida de disparidad relativa donde los valores altos corresponden a objetos cercanos. Su relevancia práctica reside en que sustituye conversiones previas a 4 bits por pesos FP16 con una desviación media absoluta inferior al 0,05 % respecto al checkpoint original de PyTorch, manteniendo latencias de milisegundos en GPU de consumo.

El repositorio incluye además variantes específicas para Core ML en macOS (con el grafo reescrito para que el Core ML execution provider lo ejecute completo) y para NPUs de Qualcomm Snapdragon vía el QNN execution provider, lo que amplía su uso a despliegues en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de estimación de profundidad densa; pesos exportados a ONNX opset 20 |
| Parametros totales | No disponible de forma explícita; dos variantes: small (archivo de 48 MB en FP16) y base (archivo de 187 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen con altura y anchura libres en múltiplos del tamaño de parche 14; lote fijo en 1 |
| Tipos de cuantizacion | FP16 (pesos) con frontera FP32; variante cuantizada para NPU Qualcomm con pesos a 8 bits y activaciones a 16 bits |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets 20); variantes Core ML compatibles y build para NPU QNN |

## Arquitectura y entrenamiento

Se trata de la exportación a ONNX de los checkpoints `depth-anything-small-hf` y `depth-anything-base-hf`, que corresponden a la arquitectura Depth Anything V1 basada en Vision Transformer con encoder DINOv2 y una cabecera de predicción de profundidad densa. La salida del grafo es un mapa de disparidad relativa con resolución `14*(height//14) x 14*(width//14)`, con la convención de Depth Anything (cercano = valor alto), sin necesidad de inversión para posteriores operaciones de warping estéreo. La entrada espera RGB normalizado con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`.

Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card solo remite al paper de Yang et al. de CVPR 2024. Las innovaciones de esta conversión son técnicas de despliegue: pesos en FP16 con entradas y salidas en FP32, optimización para opset 20, variantes para Core ML en las que FastGelu se expande a Add y Gelu y se reescalan entradas de normalización fuera del rango FP16, y un build para NPU Qualcomm con tamaño fijo 252x252 y operadores reescritos para los que la NPU admite en enteros de 16 bits.

## Capacidades

- Estimación de profundidad monocular (disparidad relativa) a partir de una imagen RGB.
- Resolución de entrada flexible en múltiplos de 14 (por ejemplo 252, 364 o 518 píxeles de lado).
- Salida compatible con warping estéreo sin inversión de valores.
- Ejecución en ONNX Runtime con execution providers de CPU, DirectML (GPU), Core ML (macOS: Neural Engine, GPU y CPU) y QNN (NPU Snapdragon).
- Variante Core ML que ejecuta el grafo completo en el Core ML EP en lugar de delegar partes a CPU.
- Variante para NPU Qualcomm Snapdragon cuantizada (pesos 8 bits, activaciones 16 bits) con entrada fija de 252x252.
- No dispone de capacidades de texto, tool calling, agentes, multilingüismo ni visión más allá de la tarea de profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría en pipelines de producción: el modelo proporciona mapas de disparidad por imagen que pueden alimentar etapas de triangulación o fusión de nubes de puntos; la salida en convención near = high evita transformaciones adicionales y el ONNX permite integrarlo en servicios ya existentes de ONNX Runtime.
- Efecto bokeh y desenfoque selectivo en aplicaciones de cámara: la ventana de latencia medida (2,0–15,6 ms en RTX 5070 Ti con DirectML) hace viable la generación de máscaras de profundidad por fotograma en tiempo real en GPU de consumo.
- Realidad aumentada móvil: el build para NPU Qualcomm (`npu/da-v1-small-npu-252.onnx`, 26 MB) permite ejecutar el modelo en el NPU de un Snapdragon, liberando CPU y GPU del dispositivo; la tasa de pares de puntos mal ordenados es del 5,1 %, similar al modelo original a 518 píxeles.
- Aplicaciones macOS nativas: la carpeta `coreml/` permite ejecutar el grafo completo en el Core ML execution provider del Mac (Neural Engine, GPU y CPU), adecuado para apps de análisis de imagen y efectos de profundidad sin depender de PyTorch.
- Percepción para robótica y vehículos autónomos en entornos con recursos limitados: la entrada de resolución libre en múltiplos de 14 permite ajustar el coste computacional (de 252 a 518 píxeles) según la tasa de fotogramas requerida y el hardware disponible.
- Prototipado e investigación rápida en Python: la API de ONNX Runtime con `SessionOptions` y override de dimensiones libres permite integrar el modelo en notebooks y pipelines de evaluación sin necesidad de instalar PyTorch ni los pesos originales.
- Procesamiento por lotes de imágenes aéreas o de satélite: la exportación a ONNX facilita el despliegue en servidores con inferencia acelerada y la integración con frameworks de orquestación de modelos existentes.

## Benchmarks y rendimiento

Desviación media absoluta respecto al checkpoint original de PyTorch a 518 píxeles sobre cuatro imágenes de ejemplo, expresada como porcentaje del rango de profundidad de la referencia:

| Variante | Esta exportación (FP16) | Conversión a 4 bits que sustituye |
|---|---|---|
| small | 0,05 % | 2,54 % |
| base | 0,04 % | 1,37 % |

Latencia (GeForce RTX 5070 Ti, ONNX Runtime 1.24.4 con DirectML, dimensiones libres fijadas por resolución, mejor de 20 ejecuciones en sesión nueva, 2026-09-21):

| Variante | 252 px | 364 px | 518 px |
|---|---|---|---|
| small | 2,0 ms | 3,3 ms | 7,0 ms |
| base | 2,9 ms | 5,5 ms | 15,6 ms |

La model card advierte de que fijar las dimensiones es crítico: con las dimensiones libres abiertas el grafo cae en kernels genéricos y pierde una parte importante de este rendimiento. Para la variante Core ML, la correlación con el modelo original ejecutado en CPU de ONNX Runtime es de 0,9999 o superior. Para la variante NPU a 252 píxeles, el 5,1 % de pares de puntos queda en orden de profundidad incorrecto frente a Depth Anything V2 Small a 518 píxeles sobre 14 fotos no usadas para la cuantización.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no aplican a un modelo de estimación de profundidad.

## Requisitos de hardware

- VRAM estimada: pequeña; los archivos pesan 48 MB (small) y 187 MB (base) en FP16, por lo que el peso de los parámetros es mínimo y el consumo dominante es el de activaciones, dependiente de la resolución de entrada.
- GPU recomendadas: cualquiera compatible con DirectML; la model card reporta mediciones en GeForce RTX 5070 Ti. Para producción con mayor throughput, GPUs de datacenter como A100 o H100 no están validadas en la información disponible.
- En GPU de consumo: sí, cabe sin problemas en tarjetas consumer con DirectML; el build Core ML cubre Neural Engine, GPU y CPU de Mac; el build QNN cubre NPU Snapdragon (probado en una tablet con Snapdragon 888, otros modelos sin probar).
- Opciones de despliegue: ONNX Runtime (CPU, DirectML, Core ML, QNN), y por extensión cualquier consumidor de grafos ONNX opset 20 compatible; no hay datos sobre vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,0–15,6 ms por imagen en RTX 5070 Ti según variante y resolución (ver tabla de rendimiento); en NPU Snapdragon la primera sesión compila el grafo en dispositivo, lo que tardó unos 35 segundos en el dispositivo probado.
- Nota de configuración: fijar las dimensiones libres de altura y anchura mediante `add_free_dimension_override_by_name` antes de crear la sesión es necesario para obtener el rendimiento reportado.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V1 ONNX (este) | small 48 MB, base 187 MB en FP16 | Resolución libre múltiplo de 14; lote 1 | 2,0–15,6 ms en RTX 5070 Ti; desviación ≤0,05 % frente a PyTorch a 518 px | Apache-2.0 | Hugging Face, ONNX Runtime; builds Core ML y QNN |
| LiheYoung/depth-anything-small-hf (original PyTorch) | Checkpoint original en PyTorch | Resolución libre múltiplo de 14 | Referencia; este export lo reproduce con ≤0,05 % de desviación | Apache-2.0 | Hugging Face |
| LiheYoung/depth-anything-base-hf (original PyTorch) | Checkpoint original en PyTorch | Resolución libre múltiplo de 14 | Referencia; este export lo reproduce con ≤0,04 % de desviación | Apache-2.0 | Hugging Face |
| Depth Anything V2 Small | No disponible en la información; usado como referencia a 518 px en la model card | Resolución variable | 5,1 % de pares mal ordenados en la variante NPU a 252 px, frente al original a 518 px | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- La salida es disparidad relativa, no profundidad métrica absoluta; para aplicaciones que requieran escala real será necesario calibrar o usar un modelo con predicción métrica.
- El lote está fijo en 1, lo que limita el procesamiento por lotes en una sola inferencia y puede penalizar el throughput en servidores de alto volumen.
- La entrada debe ser RGB normalizado con las medias y desviaciones de ImageNet indicadas; no se aplica ninguna transformación adicional en el grafo.
- El rendimiento depende críticamente de fijar las dimensiones libres; sin ello el grafo usa kernels genéricos y pierde parte de la latencia reportada.
- La variante para NPU Qualcomm se probó en un único dispositivo (Snapdragon 888); otros Snapdragon no están validados y la primera sesión requiere unos 35 segundos de compilación en dispositivo.
- La variante cuantizada para NPU tiene un 5,1 % de pares de puntos en orden de profundidad incorrecto a 252 píxeles frente al original a 518 píxeles; no es adecuada para tareas sensibles a errores de ordenación en profundidad.
- El modelo no tiene capacidades de texto, visión general o tool calling; cualquier aplicación fuera de la estimación de profundidad monocular no está soportada.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios específicos (aéreo, médico, interiores muy texturizados) en la información proporcionada.
- Licencia Apache-2.0 heredada de los checkpoints originales; permite uso comercial con las obligaciones habituales de atribución y distribución de la licencia.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria publicada del export.
- Nota sobre la model card: la etiqueta de idiomas no aparece completada; el modelo es puramente visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jens-Duttke/Depth-Anything-1-ONNX
- Checkpoint base small: https://huggingface.co/LiheYoung/depth-anything-small-hf
- Checkpoint base base: https://huggingface.co/LiheYoung/depth-anything-base-hf
- Repositorio original Depth Anything: https://github.com/LiheYoung/Depth-Anything
- Oku3D: https://oku3d.com
- Paper de referencia: Yang et al., Depth Anything, CVPR 2024 (sin enlace directo en la información proporcionada)
