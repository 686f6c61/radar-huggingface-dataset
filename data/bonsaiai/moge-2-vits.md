# bonsaiai/moge-2-vits

## Resumen

MoGe-2 ViT-S es un modelo de estimación de profundidad métrica, reconstrucción de nubes de puntos, normales de superficie y máscara de validez desarrollado originalmente por Ruicheng (proyecto MoGe de Microsoft). La variante aquí descrita, `bonsaiai/moge-2-vits`, es una conversión cuantizada del checkpoint `Ruicheng/moge-2-vits-normal` (commit `26b477f41595707c5db6770294c0d1721e8ed4ed`) preparada por bonsaiai para ejecutarse directamente sobre NPUs de AMD (XDNA2), Apple (Neural Engine) y Qualcomm (Hexagon), sin necesidad de conversión previa por parte del usuario.

El modelo emplea una arquitectura basada en Vision Transformer de tamaño small (ViT-S) con aproximadamente 22,7 millones de parámetros, orientada a inferencia en el dispositivo. Su relevancia reside en que permite obtener profundidad métrica y geometría 3D a partir de una sola imagen en hardware de consumo con NPU integrada (Ryzen AI, Mac con Core AI, Snapdragon X), con huellas de memoria de entre 0,8 GB y 2 GB según la plataforma.

La licencia es MIT, lo que facilita su uso comercial y su integración en productos. El repositorio no contiene pesos en formato transformers, llama.cpp u ONNX estándar, sino exportaciones específicas por NPU gestionadas por la librería bonsaiai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer small (ViT-S) para estimación de profundidad y geometría 3D |
| Parametros totales | 22.658.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Exportaciones cuantizadas específicas por NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon, ggml-hexagon) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | MIT |
| Formato de pesos | Exportaciones propietarias de bonsaiai por plataforma: `amd-xdna2` (IRON), `coreai`/`coreai-<chip>`, `qnn-v73`, `qnn-v81`, `ggml-hexagon` (GGUF) |
| Tamano del repo | 7,3 GB |
| Modelo base | Ruicheng/moge-2-vits-normal |
| Pipeline | depth-estimation |

## Arquitectura y entrenamiento

MoGe-2 ViT-S es un modelo de visión basado en un Vision Transformer de tamaño small que predice, a partir de una única imagen RGB, un mapa de profundidad métrica, una nube de puntos 3D, normales de superficie y una máscara de validez. La arquitectura concreta (número de capas, dimensiones internas, mecanismo de atención) no está detallada en la información proporcionada; el repositorio remite a la model card del modelo base `Ruicheng/moge-2-vits-normal` para los detalles de arquitectura y entrenamiento.

Los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta distribución no es la del modelo en sí, sino el proceso de conversión y cuantización de bonsaiai para ejecutar el modelo directamente sobre NPUs heterogéneas (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon) sin conversión en el dispositivo del usuario. Las exportaciones Core AI incluyen múltiples resoluciones precompiladas (532x938, 560x882, 574x854, 602x812, 700x700, 812x602, 854x574, 882x560, 938x532), lo que sugiere soporte para distintas relaciones de aspecto.

## Capacidades

- Estimación de profundidad métrica a partir de una sola imagen RGB.
- Reconstrucción de nubes de puntos 3D.
- Predicción de normales de superficie.
- Generación de máscara de validez para filtrar regiones no fiables.
- Ejecución en NPUs de consumo: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27 y posteriores), Qualcomm Hexagon (Snapdragon X y X2) y Hexagon vía ggml.
- Soporte de múltiples resoluciones de entrada en las exportaciones Core AI.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües por ser un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D en dispositivos de consumo: el modelo puede generar nubes de puntos y profundidad métrica en un portátil con NPU integrada (Ryzen AI o Mac con Core AI) sin GPU dedicada, gracias a sus exportaciones nativas que consumen entre 0,8 GB y 2 GB de memoria.
- Realidad aumentada en movilidad: la predicción de profundidad métrica y normales permite colocar objetos virtuales sobre superficies reales en tiempo real en dispositivos Windows on Arm con Snapdragon X, usando la exportación `qnn-v73` o `qnn-v81`.
- Escaneo y digitalización de objetos: a partir de una fotografía se obtiene una nube de puntos utilizable como base para mallas 3D en flujos de impresión 3D o catalogación, aprovechando la máscara de validez para descartar regiones ruidosas.
- Robótica y navegación de bajo coste: la profundidad métrica de una sola imagen permite estimar distancias a obstáculos en robots o drones equipados con NPU, sin necesidad de sensores LiDAR.
- Procesamiento de imagen en el borde (edge computing): la exportación `ggml-hexagon` en formato GGUF facilita integrar el modelo en pipelines ggml existentes sobre Snapdragon, reduciendo la dependencia de la nube.
- Automatización de flujos de visión en macOS: las exportaciones `coreai` precompiladas por chip (M1 a M5 y variantes) permiten desplegar estimación de profundidad en aplicaciones de escritorio sin compilación en el primer arranque.
- Generación de datos sintéticos para entrenamiento: la combinación de profundidad, normales y máscara de validez sirve para anotar automáticamente imágenes en datasets de visión 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecución según plataforma: 1,9 GB en AMD Ryzen AI NPU (XDNA2), 0,8 GB en Apple Neural Engine, 2 GB en Qualcomm Hexagon (QNN y ggml-hexagon).
- Máquina mínima recomendada por bonsaiai: 8 GB de memoria en todas las plataformas.
- Descarga por plataforma: 2,52 GB en AMD XDNA2, 1,37 GB en Apple Core AI, 1,82 GB en Qualcomm Hexagon (QNN y ggml).
- AMD: Ryzen AI NPU XDNA2 (Strix Point y posteriores), Linux verificado; Windows a través de XRT no verificado.
- Apple: cualquier Mac con Core AI (macOS 27 y posteriores); chips soportados h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) en Windows on Arm; también vía ggml-hexagon para cualquier HTP.
- Opciones de despliegue: exclusivamente mediante la librería bonsaiai (`bonsaiai-image depth -m moge-2-vits`). No es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Ejecución en NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/moge-2-vits | 22,7 M | ViT-S depth-estimation | MIT | Sí (AMD XDNA2, Apple ANE, Qualcomm Hexagon) | Hugging Face, vía bonsaiai |
| Ruicheng/moge-2-vits-normal | no disponible | ViT-S depth-estimation | MIT | No (checkpoint original) | Hugging Face |
| Otros modelos de depth-estimation (p. ej. Depth Anything, MiDaS) | no disponible | ViT / CNN | variable | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversión, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formatos estándar (transformers, llama.cpp, ONNX); solo funciona con la librería bonsaiai, lo que limita su portabilidad.
- `config.json` no es una configuración de transformers, sino la lista de contenidos de bonsaiai; no debe interpretarse como tal.
- Las exportaciones están atadas a plataformas concretas: AMD XDNA2, Apple Neural Engine (macOS 27+) y Qualcomm Hexagon (Windows on Arm). No hay soporte para GPU NVIDIA ni CPU genérica en la información disponible.
- El soporte de Windows mediante XRT en AMD XDNA2 está marcado como no verificado.
- Al ser un modelo de visión, no tiene capacidades de texto, tool calling ni multilingües; no debe evaluarse como un LLM.
- Los sesgos conocidos y el riesgo de alucinación en profundidad (predicciones incorrectas en escenas fuera de distribución) no están documentados en la información proporcionada; se remite a la model card del modelo base.
- La licencia MIT permite uso comercial, pero las exportaciones derivan de los pesos del modelo base y quedan sujetas a la misma licencia.
- El tamaño del repo (7,3 GB) incluye exportaciones para todas las plataformas; cada máquina descarga solo la suya, pero el repositorio completo es pesado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vits
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Proyecto MoGe (Microsoft): https://github.com/microsoft/MoGe
- Licencia MoGe: https://github.com/microsoft/MoGe/blob/main/LICENSE
