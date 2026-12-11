# HanzoHuang/rknn-model-zoo-yolox

## Resumen

YOLOX-RKNN2 es un paquete de conversión del detector de objetos YOLOX Nano de Megvii al formato RKNN2, el runtime de inferencia propietario de Rockchip para sus aceleradores NPU integrados. El repositorio, publicado por HanzoHuang, no contiene un modelo entrenado desde cero ni pesos originales en safetensors, sino artefactos `.rknn` compilados para las plataformas Rockchip RK3576 y RK3588, junto con los ficheros de metadatos y recibos de conversión asociados.

El objetivo es facilitar el despliegue de detección de objetos en dispositivos de borde con SoC Rockchip, evitando al desarrollador tener que reproducir el pipeline completo de exportación ONNX y compilación con RKNN Toolkit2. Se ofrecen variantes en FP16 e INT8, esta última cuantizada durante la conversión, lo que permite elegir entre mayor fidelidad numérica o menor huella de memoria y mayor throughput en la NPU.

El modelo subyacente es YOLOX Nano, un detector anchor-free de la familia YOLOX con una arquitectura CNN ligera orientada a dispositivos con recursos limitados. La relevancia actual del repositorio radica en que cubre el toolkit 2.5.0 y las NPU de las generaciones RK3576 y RK3588, plataformas habituales en placas SBC, cámaras inteligentes y equipos industriales de visión embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX Nano (CNN detectora anchor-free, decoupled head) |
| Parametros totales | no disponible (YOLOX Nano ronda ~0.9 M en la implementación original, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (INT8 cuantizado durante la conversión) |
| Idiomas soportados | no aplica (modelo de detección de objetos) |
| Licencia | other, con nombre upstream-terms-by-artifact y enlace a LICENSES.md del repo YOLOX-RKNN2 |
| Formato de pesos | `.rknn` (RKNN Toolkit2); incluye checkpoint original `yolox_nano.pth` en `source/` |
| Plataformas destino | Rockchip RK3576 y RK3588 |
| Versiones de toolkit | RKNN Toolkit2 2.5.0 y 2.3.2 |
| Tamano del repo | 0.6 GB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo base es YOLOX Nano, un detector de objetos de una etapa con diseño anchor-free, cabeza desacoplada (decoupled head) para clasificación y regresión, y una red troncal CNN ligera pensada para inferencia en dispositivos de baja potencia. YOLOX introduce técnicas como la asignación dinámica de etiquetas (SimOTA) y el uso de decodificación sin anchors, lo que simplifica el postprocesado frente a generaciones anteriores de YOLO.

En este repositorio no se ha reentrenado el modelo: se parte del checkpoint oficial `yolox_nano.pth` publicado por Megvii, se exporta a ONNX mediante el exportador de Rockchip (`airockchip/YOLOX`) y se compila con el conversor de YOLOX del `rknn_model_zoo` usando RKNN Toolkit2 2.5.0. La variante INT8 se cuantiza durante esa compilación. Los recibos de conversión identifican el grafo ONNX de origen y el compilador empleado, y el `manifest.json` registra los hashes de los artefactos. No se dispone de información sobre el dataset de entrenamiento original en la documentación proporcionada, más allá de que corresponde al entrenamiento estándar de YOLOX Nano sobre COCO según el proyecto upstream.

## Capacidades

- Detección de objetos en imágenes con salida de cajas delimitadoras y clases, en el esquema anchor-free de YOLOX.
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588 mediante el runtime RKNN2.
- Variantes FP16 e INT8 para ajustar precisión y rendimiento en el dispositivo.
- Compatibilidad con dos versiones de toolkit (2.5.0 y 2.3.2) para adaptarse al firmware de la placa.
- Inclusión del checkpoint original y de los recibos de conversión, lo que permite auditar y reproducir el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Visión embebida en SBC con RK3588: desplegar el `.rknn` en una placa con NPU de 6 TOPS para detección en tiempo real de personas u objetos en streams de cámara, aprovechando la variante INT8 para maximizar frames por segundo.
- Cámaras inteligentes IP con SoC RK3576: ejecutar la detección en el propio dispositivo y enviar solo metadatos (cajas y clases) al servidor, reduciendo ancho de banda y preservando privacidad.
- Inspección industrial en línea: integrar el detector en una línea de producción para localizar piezas o defectos visibles, con la variante FP16 cuando la precisión numérica sea prioritaria.
- Sistemas de aforo y analítica de retail: contar personas o vehículos en grabaciones, usando el modelo como etapa de detección dentro de un pipeline de seguimiento.
- Robótica móvil y drones: detección de obstáculos o marcadores a bordo, donde el consumo energético de la NPU Rockchip es determinante frente a una GPU.
- Prototipado rápido con `rknn_model_zoo`: servir como referencia para validar el toolchain RKNN Toolkit2 antes de portar detectores propios, gracias a los recibos de conversión y al manifiesto de hashes.
- Reproducibilidad y auditoría: usar el checkpoint `yolox_nano.pth` y los recibos incluidos para verificar la cadena de conversión en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput para las variantes FP16 o INT8 en RK3576 o RK3588.

## Requisitos de hardware

- Hardware de destino: SoC Rockchip RK3576 y RK3588 con NPU integrada; no está pensado para GPU de escritorio ni para CPU convencional.
- VRAM: no aplica; el modelo consume memoria del sistema compartida con la NPU. El tamaño del repo es de 0.6 GB, pero el artefacto `.rknn` individual es mucho menor (YOLOX Nano es un modelo de pocos MB).
- GPU recomendadas: no aplica; el runtime RKNN2 no se ejecuta sobre CUDA.
- Cabe en consumer GPU: no, porque el formato `.rknn` es específico de la NPU Rockchip. Para GPU habría que usar el checkpoint `.pth` o un ONNX exportado y un runtime distinto.
- Opciones de despliegue: RKNN Toolkit2 runtime (`librknnrt`) en la placa; el flujo de conversión se realiza en un host x86 con RKNN Toolkit2 2.5.0 o 2.3.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| YOLOX-RKNN2 (este repo) | YOLOX Nano (~0.9 M, no confirmado) | no aplica | `.rknn` | other (upstream-terms-by-artifact) | NPU Rockchip RK3576/RK3588 |
| YOLOX Nano original (Megvii) | ~0.9 M (no confirmado) | no aplica | `.pth`, ONNX | Apache 2.0 (upstream) | GPU/CPU genérica |
| Ultralytics YOLOv8n (export RKNN) | no disponible | no aplica | `.rknn`, `.pt` | AGPL-3.0 / Enterprise | NPU Rockchip, GPU, CPU |
| YOLOv5n (export RKNN) | no disponible | no aplica | `.rknn`, `.pt` | GPL-3.0 (upstream) | NPU Rockchip, GPU, CPU |

La comparación con YOLOv8n y YOLOv5n es cualitativa: no se dispone de métricas de precisión ni latencia en la información proporcionada para establecer una comparación numérica fiable.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto, no tiene capacidades de razonamiento, tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- Específico de hardware: los artefactos `.rknn` solo funcionan en NPU Rockchip de las plataformas indicadas; no son portables a otras aceleradoras.
- Licencia: la licencia es "other" con términos heredados del artefacto upstream; es imprescindible revisar `LICENSES.md` y la licencia de YOLOX (Megvii) antes de un uso comercial. La licencia Apache 2.0 del proyecto original no se hereda automáticamente a los artefactos derivados sin verificación.
- Precisión INT8: la cuantización durante la conversión puede degradar la precisión de detección frente a FP16, especialmente en clases poco representadas o imágenes con condiciones atípicas; conviene validar con un conjunto propio.
- Sesgos: no documentados en la información proporcionada; al derivar de YOLOX Nano entrenado sobre COCO, hereda los sesgos de ese dataset (clases limitadas, desequilibrio geográfico y demográfico).
- Alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de falsos positivos y detecciones espurias en escenas fuera de distribución.
- Idiomas: no aplica; no hay soporte lingüístico.
- Sin benchmarks publicados: no hay evidencia numérica de rendimiento en las placas objetivo, por lo que la elección entre FP16 e INT8 debe basarse en pruebas propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria que respalde los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/rknn-model-zoo-yolox
- Repositorio relacionado YOLOX-RKNN2: https://huggingface.co/HanzoHuang/YOLOX-RKNN2
- Licencias del artefacto: https://huggingface.co/HanzoHuang/YOLOX-RKNN2/blob/main/LICENSES.md
- Colección de exports Ultralytics RKNN: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
- Checkpoint original YOLOX Nano: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_nano.pth
- Exportador YOLOX de Rockchip: https://github.com/airockchip/YOLOX/tree/fc69c1e2ccb30fce7e18250bddc13a68090dca09
- Conversor YOLOX en rknn_model_zoo: https://github.com/airockchip/rknn_model_zoo/tree/837db8e992815ff8647eadb709f07067f4bc3a71/examples/yolox
- Proyecto YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
