# HanzoHuang/YOLOX-Nano-RKNN2

## Resumen

YOLOX-Nano-RKNN2 es un conjunto de artefactos de despliegue que empaqueta el detector de objetos YOLOX Nano (Megvii-BaseDetection) convertido al formato RKNN2 para su ejecución en aceleradores NPU de Rockchip, concretamente en las plataformas RK3576 y RK3588. No se trata de un modelo entrenado desde cero por el autor del repositorio (HanzoHuang), sino de una conversión reproducible del checkpoint original `yolox_nano.pth` a ONNX y posterior compilación con RKNN Toolkit2, publicada con variantes FP16 e INT8.

El interés práctico reside en que elimina el trabajo de conversión y validación previo al despliegue en hardware edge de Rockchip: el repositorio incluye los binarios `.rknn`, ficheros `metadata.yaml` con la descripción de entradas y salidas, un manifiesto con hashes y recibos de conversión que identifican el grafo ONNX de origen y la versión del compilador. Se ofrecen builds para Toolkit 2.5.0 (la rama principal recomendada) y para Toolkit 2.3.2 (probadas en placa por el autor).

YOLOX Nano es un detector ancla-libre (anchor-free) de la familia YOLOX, pensado para inferencia de baja latencia en dispositivos con recursos limitados. La relevancia actual del repositorio es acotada pero específica: cubre un nicho de visión por computador embebida donde la cadena de herramientas (exportación ONNX, cuantización INT8, compilación RKNN) suele ser la principal fuente de fricción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX Nano (detector anchor-free, backbone CSPNet ligero, cabeza desacoplada) |
| Parametros totales | no disponible en la informacion proporcionada (YOLOX Nano es la variante mas pequena de la familia YOLOX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (INT8 cuantizado durante la conversion) |
| Idiomas soportados | no aplica (deteccion de objetos, sin capacidades linguisticas) |
| Licencia | `other` / `upstream-terms-by-artifact`; terminos heredados del checkpoint YOLOX original (ver LICENSE y LICENSES.md) |
| Formato de pesos | RKNN (`.rknn`) para NPU Rockchip; incluye checkpoint original `.pth` y grafo ONNX en `source/` |
| Hardware objetivo | Rockchip RK3576 y RK3588 |
| Versiones de toolkit | RKNN Toolkit2 2.5.0 (principal) y 2.3.2 (probada en placa) |
| Tarea | Object detection (`pipeline_tag: object-detection`) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOX Nano, un detector de una etapa con diseño anchor-free que predice directamente cajas y clases sin anclas predefinidas, lo que simplifica el post-procesado y reduce el numero de hiperparametros. La cabeza está desacoplada (ramas separadas para clasificación y regresión) y el backbone es una variante ligera de CSPNet orientada a dispositivos de baja potencia. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, el número de tokens o imágenes, ni sobre el uso de técnicas de alineación; esos datos corresponden al proyecto YOLOX original, no a este repositorio.

El repositorio no entrena ni ajusta el modelo: documenta una cadena de conversión determinista. El checkpoint `yolox_nano.pth` se exporta a ONNX mediante el exportador de Rockchip (`airockchip/YOLOX`, commit `fc69c1e...`) y se compila con el conversor del Model Zoo de Rockchip (`rknn_model_zoo`, commit `837db8e...`) usando RKNN Toolkit2 2.5.0. La variante INT8 se cuantiza durante ese proceso de conversión. Cada build incluye un recibo que identifica el grafo fuente y el compilador empleado, y el `manifest.json` registra los hashes de los artefactos, lo que permite verificar la reproducibilidad de la conversión.

## Capacidades

- Detección de objetos en imágenes: salida de cajas delimitadoras con clase y puntuación de confianza, en el formato definido por el `metadata.yaml` de cada build.
- Inferencia en NPU Rockchip: ejecución acelerada en RK3576 y RK3588 mediante el runtime RKNN2.
- Dos precisiones: FP16 para máxima fidelidad numérica e INT8 para mayor throughput y menor huella de memoria.
- Compatibilidad con dos versiones de toolkit (2.5.0 y 2.3.2), lo que facilita integrarse en cadenas de herramientas ya desplegadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión multimodal, audio ni modo thinking: es exclusivamente un detector de objetos.
- Sin capacidades multilingües: no procesa ni genera lenguaje.

## Casos de uso

- Vigilancia perimetral en dispositivos edge: despliegue del `.rknn` INT8 en una placa RK3588 para detectar personas o vehículos en streams de cámara en tiempo real, aprovechando la NPU para liberar la CPU.
- Contaje y clasificación en líneas de producción: integración en un sistema embebido RK3576 para inspección visual de piezas, donde el bajo consumo y la latencia determinista del NPU son requisitos.
- Robots móviles y drones: detección de obstáculos o marcadores a bordo, usando la variante FP16 cuando la precisión de localización es crítica y la INT8 cuando prima el rendimiento energético.
- Sistemas de aforo y analítica de retail: conteo de personas en cámaras IP con procesamiento local, evitando enviar vídeo a la nube y reduciendo costes de ancho de banda.
- Prototipado rápido en hardware Rockchip: el repositorio evita tener que repetir la exportación ONNX y la compilación RKNN, de modo que un equipo puede validar la viabilidad de un producto en horas en lugar de días.
- Puerta de entrada a un pipeline mayor: uso del detector como primera etapa (propuesta de regiones) antes de un clasificador o tracker también compilado para RKNN, dentro de una arquitectura de visión en cascada.
- Reproducibilidad y auditoría: el manifiesto con hashes y los recibos de conversión permiten verificar que el binario desplegado corresponde exactamente al checkpoint YOLOX Nano original, útil en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput para RK3576 o RK3588, y no se deben inferir a partir de las cifras públicas de YOLOX Nano en otras plataformas.

## Requisitos de hardware

- Hardware de ejecución: NPU integrada en Rockchip RK3576 y RK3588 exclusivamente; el formato `.rknn` no es portable a GPU NVIDIA, CPU x86 ni otros aceleradores sin reconversión.
- Memoria: no disponible en la información proporcionada. YOLOX Nano es un modelo de muy baja huella, pero el repositorio no publica cifras de memoria en tiempo de ejecución.
- GPU de consumo: no aplica; el modelo no está pensado para RTX 4090, A100 ni H100.
- Despliegue: runtime RKNN2 en la placa objetivo, cargando `model.rknn` junto con su `metadata.yaml`. Para ejecutar el modelo en otras plataformas habría que partir del ONNX o del `.pth` incluidos en `source/` y reconvertir.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-Nano-RKNN2 (este repositorio) | no disponible | no aplica | RKNN para RK3576 / RK3588 | `other` (términos upstream) | Hugging Face, 0 descargas, 0 likes |
| YOLOX Nano original (Megvii) | no disponible | no aplica | PyTorch `.pth` | Apache 2.0 (proyecto YOLOX) | GitHub Megvii-BaseDetection |
| Exportaciones Ultralytics RKNN | no disponible | no aplica | RKNN para Rockchip | AGPL-3.0 / licencia comercial Ultralytics | Colección de HanzoHuang en Hugging Face |
| Detección en CPU/GPU con ONNX Runtime | no disponible | no aplica | ONNX | según modelo de origen | Amplia, multiplataforma |

La comparación relevante no es de precisión (no hay datos publicados), sino de encaje en la cadena de despliegue: este repositorio ahorra la conversión a RKNN, mientras que el checkpoint original exige hacerla y las alternativas de Ultralytics imponen su propio régimen de licencia.

## Limitaciones y advertencias

- Modelo de nicho: solo funciona en NPU Rockchip RK3576 y RK3588; no es utilizable en GPU, CPU o TPU sin reconversión.
- Sin métricas publicadas: no hay mAP, latencia ni curvas de precisión-recall en la model card, por lo que la calidad real en un caso concreto debe medirse en placa.
- Cuantización INT8: la variante INT8 puede degradar la precisión respecto a FP16, especialmente en objetos pequeños o clases poco representadas; conviene validar con un conjunto propio antes de producción.
- Licencia no estándar: la licencia es `other` con términos heredados del artefacto upstream; es obligatorio revisar `LICENSE` y `LICENSES.md` antes de cualquier uso comercial, y no se puede asumir Apache 2.0 por el hecho de que YOLOX lo sea.
- Acoplamiento a versiones de toolkit: los builds 2.5.0 y 2.3.2 están atados a esas versiones de RKNN Toolkit2; mezclar artefactos y runtimes puede producir fallos de carga o resultados incorrectos.
- Sin soporte de lenguaje: no sirve para tareas de texto, razonamiento, agentes ni multimodalidad; cualquier expectativa en ese sentido es un error de categoría.
- Mantenimiento incierto: el repositorio tiene 0 descargas y 0 likes, y el autor no publica garantías de soporte ni actualizaciones.
- Riesgo de sesgo heredado: al ser un detector entrenado sobre un dataset no documentado en esta ficha, puede presentar sesgos de clase, iluminación o geografía propios del corpus original de YOLOX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2
- Manifiesto con hashes: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2/blob/main/manifest.json
- Avisos de licencia y fuente: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2/blob/main/LICENSES.md
- Licencia del artefacto upstream: https://huggingface.co/HanzoHuang/YOLOX-RKNN2/blob/main/LICENSES.md
- Builds Toolkit 2.5.0: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2/tree/main/models/v2.5.0
- Builds Toolkit 2.3.2: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2/tree/main/models/v2.3.2
- Checkpoint original en el repositorio: https://huggingface.co/HanzoHuang/YOLOX-Nano-RKNN2/tree/main/source
- Checkpoint YOLOX Nano (Megvii): https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_nano.pth
- Proyecto YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- Exportador YOLOX de Rockchip: https://github.com/airockchip/YOLOX/tree/fc69c1e2ccb30fce7e18250bddc13a68090dca09
- Conversor YOLOX del RKNN Model Zoo: https://github.com/airockchip/rknn_model_zoo/tree/837db8e992815ff8647eadb709f07067f4bc3a71/examples/yolox
- Colección de exportaciones Ultralytics RKNN del autor: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
