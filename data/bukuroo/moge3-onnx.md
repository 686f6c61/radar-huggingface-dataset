# bukuroo/MoGe3-ONNX

## Resumen

MoGe3-ONNX es una exportación a formato ONNX del modelo MoGe-3 ViT-L, un estimador de geometría monocular desarrollado originalmente por Microsoft Research (repositorio `microsoft/MoGe`). El modelo original, `Ruicheng/moge-3-vitl`, resuelve el problema de la estimación de profundidad métrica y geometría 3D a partir de una única imagen RGB: produce mapas de puntos factorizados, normales de superficie, máscaras de validez y una escala métrica, todo ello a partir de una sola vista. Esta exportación concreta, publicada por el usuario `bukuroo`, convierte los pesos en dos grafos ONNX FP32 ejecutables con `onnxruntime`, lo que facilita su despliegue en entornos de producción que no disponen de PyTorch.

El interés de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo nuevo: mantiene la arquitectura del ViT-L de MoGe-3 pero la empaqueta para inferencia portable. El repositorio ocupa 1,5 GB e incluye el grafo base (con su fichero de datos adyacente) y un grafo de refinamiento disperso opcional. La licencia es MIT, heredada del modelo original, y el pipeline declarado es `depth-estimation`.

Es relevante ahora porque la estimación de geometría monocular métrica es una pieza clave en pipelines de reconstrucción 3D, robótica, realidad aumentada y generación de contenido, y la disponibilidad de una versión ONNX elimina la dependencia de CUDA/PyTorch para su integración en aplicaciones nativas o en el navegador mediante `onnxruntime-web`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) con cabecera de geometría monocular y refinamiento volumétrico disperso auto-guiado |
| Parametros totales | no disponible (el modelo base es ViT-L; el recuento exacto no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con dimensiones espaciales dinámicas múltiplos de 14) |
| Tipos de cuantizacion | FP32 (los dos grafos exportados son FP32); no se documentan otras precisiones en esta exportación |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (MoGe); el código DINOv2 subyacente es Apache 2.0 |
| Formato de pesos | ONNX (`moge3_vitl_base.onnx` + `moge3_vitl_base.onnx_data`, `moge3_vitl_refiner.onnx`) |

## Arquitectura y entrenamiento

El modelo base MoGe-3 ViT-L emplea un backbone Vision Transformer de escala Large (ViT-L) para extraer características de la imagen de entrada, sobre el que se monta una cabecera que predice un mapa de puntos factorizado, logits de máscara, normales de superficie y una escala métrica. La innovación principal del trabajo original es el refinamiento volumétrico disperso auto-guiado: en lugar de predecir la geometría en una sola pasada, el modelo itera aplicando actualizaciones de refinamiento sobre una representación volumétrica dispersa, guiada por la propia predicción de profundidad de la iteración anterior. En esta exportación, ese refinamiento se separa en un segundo grafo (`moge3_vitl_refiner.onnx`) que el llamante debe invocar únicamente cuando `iteration > 0`, aportando las tablas de vecindad de vóxeles reconstruidas a partir del log-depth previo.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada; se remite al paper original "MoGe-3: Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement". El exportador `export_moge3.py` incluido en el repositorio permite reproducir la conversión a ONNX. El grafo base acepta dimensiones espaciales dinámicas (múltiplos de 14), batch size 1, entrada RGB float32 en el rango [0, 1] y la relación de aspecto original como escalar float32.

## Capacidades

- Estimación de profundidad métrica a partir de una única imagen RGB.
- Predicción de mapa de puntos factorizado (geometría 3D por píxel).
- Generación de normales de superficie.
- Producción de máscaras de validez (logits de máscara) para descartar regiones no fiables.
- Estimación de escala métrica absoluta, lo que permite obtener distancias en unidades físicas.
- Refinamiento iterativo opcional mediante un segundo grafo ONNX con actualizaciones dispersas sobre vóxeles.
- Entrada con resolución espacial dinámica (múltiplos de 14) y batch size 1.
- No soporta tool calling, agentes, razonamiento multi-paso textual ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D a partir de fotografía única: el modelo entrega mapa de puntos, normales y escala métrica, lo que permite generar mallas o nubes de puntos de un objeto o escena a partir de una sola foto, adecuado para escaneo móvil y catalogación.
- Realidad aumentada: la profundidad métrica y las normales permiten anclar objetos virtuales con oclusión correcta y escala realista sobre el vídeo de la cámara, sin necesidad de sensores de profundidad dedicados.
- Robótica y navegación: la estimación de profundidad monocular con escala métrica sirve como señal de percepción en robots con cámara monocular, donde el grafo ONNX se integra en el runtime nativo del robot sin PyTorch.
- Generación de contenido y posproducción: extracción de geometría para relighting, composición y efectos visuales, usando el mapa de normales y la profundidad para separar planos y aplicar iluminación coherente.
- Despliegue en el navegador o en dispositivos edge: al ser ONNX FP32, puede ejecutarse con `onnxruntime-web` o `onnxruntime` en CPU, lo que habilita demos de profundidad en cliente sin backend GPU.
- Automatización de pipelines de datos visuales: procesamiento por lotes de imágenes para enriquecer datasets con profundidad, normales y máscaras de validez antes de entrenar otros modelos (por ejemplo, para síntesis de vistas o segmentación guiada por geometría).
- Integración en herramientas de modelado 3D: el mapa de puntos factorizado y la escala métrica permiten importar la geometría directamente en software de modelado para retopología o como referencia de bloqueo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de FP32 y un backbone ViT-L, se estima un consumo del orden de varios GB; el dato exacto no está disponible en la información proporcionada. El repositorio pesa 1,5 GB, lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del backbone, se espera que requiera GPU con al menos 8-16 GB para ejecución cómoda en FP32, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 12 GB o más en FP32; no confirmado en la información disponible.
- Opciones de despliegue: `onnxruntime` (CPU/GPU), `onnxruntime-web` para navegador; el repositorio incluye el script `export_moge3.py` para regenerar los grafos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe3-ONNX (esta ficha) | ViT-L (recuento no disponible) | Imagen RGB, resolución dinámica múltiplo de 14, batch 1 | Profundidad métrica, mapa de puntos, normales, máscara, escala | MIT | ONNX en Hugging Face |
| Ruicheng/moge-3-vitl (original) | ViT-L | Igual | Igual | MIT | Pesos PyTorch en Hugging Face |
| Otros estimadores monoculares (p. ej. Depth Anything, MiDaS) | no disponible | Imagen | Profundidad relativa o métrica según variante | variable | no disponible en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; no se aportan métricas de error de profundidad ni comparativas publicadas.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo entrenado desde cero: cualquier limitación del modelo base `Ruicheng/moge-3-vitl` se hereda íntegramente.
- El grafo base está fijado a batch size 1; no admite procesamiento por lotes en una sola pasada.
- La resolución de entrada debe ser múltiplo de 14; resoluciones arbitrarias requieren redimensionado previo.
- El refinamiento iterativo requiere invocar el segundo grafo con tablas de vecindad de vóxeles reconstruidas por el llamante; un uso incorrecto de estas tablas degrada la geometría.
- Riesgo de alucinación geométrica en regiones ocluidas, texturas repetitivas, superficies transparentes o reflectantes, y escenas con iluminación extrema; la máscara de validez debe usarse para filtrar.
- No procesa lenguaje ni audio; no dispone de capacidades multilingües ni de agentes.
- La licencia MIT permite uso comercial, pero el código DINOv2 subyacente es Apache 2.0 y debe respetarse su atribución; conviene revisar los ficheros de licencia incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la exportación; se recomienda verificar la equivalencia numérica frente al modelo original antes de usarlo en producción.
- No se documentan cuantizaciones INT8/FP16 en esta exportación, lo que limita el ahorro de memoria en despliegues con recursos ajustados.

## Enlaces

- Hugging Face: https://huggingface.co/bukuroo/MoGe3-ONNX
- Modelo base: https://huggingface.co/Ruicheng/moge-3-vitl
- Repositorio Microsoft MoGe: https://github.com/microsoft/MoGe/tree/74fbce054ebed49800de42d0ad0e83495065719a
- Proyecto ezonnx (preprocesado y posprocesado): https://github.com/ikeboo/ezonnx
