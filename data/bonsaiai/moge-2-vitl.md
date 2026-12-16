# bonsaiai/moge-2-vitl

## Resumen

MoGe-2 ViT-L es un modelo de estimación de profundidad y reconstrucción geométrica 3D desarrollado originalmente por Microsoft Research Asia (repositorio Ruicheng/moge-2-vitl-normal). Este repositorio concreto, publicado por bonsaiai, contiene conversiones cuantizadas del modelo base optimizadas para ejecutarse en NPUs de distintos fabricantes: AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), y Qualcomm Hexagon (QNN y ggml). El modelo original estima profundidad métrica sin necesidad de conocer la distancia focal, además de generar nubes de puntos, normales de superficie y máscaras de validez.

La relevancia de esta conversión radica en que permite ejecutar un modelo de visión de 310 millones de parámetros directamente en aceleradores NPU integrados en portátiles y equipos de sobremesa con 16 GB de RAM, sin necesidad de GPU dedicada. El repositorio no contiene pesos en formato transformers, llama.cpp ni ONNX, sino exportaciones específicas para cada NPU, gestionadas mediante la herramienta bonsaiai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large), modelo base MoGe-2 |
| Parámetros totales | 310.670.337 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (exportaciones específicas por NPU: IRON para AMD, Core AI para Apple, QNN para Qualcomm, ggml-hexagon) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | Exportaciones propietarias bonsaiai: `amd-xdna2` (IRON), `coreai`, `qnn-v73`, `qnn-v81`, `ggml-hexagon` (GGUF) |

## Arquitectura y entrenamiento

El modelo base MoGe-2 ViT-L es un transformer de visión (ViT-Large) diseñado para estimación de profundidad monoculo y reconstrucción geométrica. Su innovación principal consiste en resolver la profundidad métrica sin requerir la distancia focal de la cámara, algo que la mayoría de modelos de profundidad necesitan como entrada. Produce simultáneamente mapas de profundidad, nubes de puntos 3D, normales de superficie y máscaras de validez.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Este repositorio no incluye información sobre el proceso de entrenamiento, ya que se trata exclusivamente de una conversión cuantizada del modelo original para su ejecución en NPUs.

## Capacidades

- Estimación de profundidad métrica monoculo sin necesidad de distancia focal.
- Generación de nubes de puntos 3D a partir de una única imagen.
- Estimación de normales de superficie.
- Generación de máscaras de validez para identificar regiones fiables.
- Ejecución en NPUs de AMD (XDNA2), Apple (Neural Engine) y Qualcomm (Hexagon).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües, al ser un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D en portátiles con NPU: el modelo permite generar nubes de puntos a partir de fotografías en equipos con Ryzen AI o Apple Silicon sin GPU dedicada, aprovechando la NPU integrada con un consumo de 1,4-2,6 GB de memoria.
- Realidad aumentada en dispositivos móviles: la estimación de profundidad métrica sin distancia focal facilita la superposición de objetos virtuales en entornos reales desde una sola imagen, útil en aplicaciones de AR para Windows on Arm con Snapdragon X.
- Escaneo de objetos para impresión 3D: la generación de nubes de puntos y normales permite capturar la geometría de objetos con una sola fotografía, ejecutándose localmente en el NPU del equipo.
- Robótica de bajo coste: la estimación de profundidad en tiempo real sobre NPU integrada permite dotar de percepción espacial a robots o drones con hardware embebido (Snapdragon, Ryzen AI) sin GPU.
- Procesamiento de imágenes en el borde (edge computing): el modelo puede integrarse en pipelines de visión por computador en dispositivos con NPU para tareas de navegación, medición de distancias o detección de obstáculos.
- Automatización de flujos de trabajo con imágenes: integrado mediante la CLI `bonsaiai-image depth`, permite procesar lotes de imágenes para generar mapas de profundidad en equipos de sobremesa con NPU, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,6 GB para AMD XDNA2 y Qualcomm Hexagon; 1,4 GB para Apple Neural Engine.
- Memoria mínima de la máquina: 16 GB en todos los casos.
- AMD Ryzen AI NPU (XDNA2: Strix Point y posteriores): Linux verificado; Windows mediante XRT no verificado. Descarga de 8,21 GB.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): descarga de 6,73 GB. Carpetas específicas por chip: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
- Qualcomm Hexagon NPU (qnn-v73: Snapdragon X; qnn-v81: Snapdragon X2) en Windows on Arm: descarga de 8,98 GB.
- Qualcomm Hexagon NPU mediante ggml (cualquier HTP, archivo GGUF): descarga de 8,98 GB.
- No requiere GPU dedicada; está diseñado exclusivamente para NPUs.
- Despliegue mediante la herramienta bonsaiai (repositorio github.com/shibukawa/bonsaiai). No es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoGe-2 ViT-L (bonsaiai, NPU) | 310,7 M | no disponible (visión) | MIT | Hugging Face, solo NPU vía bonsaiai |
| MoGe-2 ViT-L original (Ruicheng) | 310,7 M | no disponible (visión) | MIT | Hugging Face, pesos originales |
| Depth Anything V2 | no disponible | no disponible (visión) | no disponible | Hugging Face |
| ZoeDepth | no disponible | no disponible (visión) | no disponible | Hugging Face |

La comparativa con otros modelos de estimación de profundidad no está disponible en la información proporcionada; los datos de los modelos alternativos no se han verificado en esta ficha.

## Limitaciones y advertencias

- Los archivos solo funcionan con la herramienta bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX. El `config.json` es la lista de contenidos de bonsaiai, no una configuración de transformers.
- El modelo está diseñado exclusivamente para NPUs; no se ha verificado su ejecución en GPU o CPU.
- La compatibilidad con Windows para AMD XDNA2 mediante XRT no está verificada (solo Linux está comprobado).
- Requiere macOS 27 o posterior para Apple Neural Engine.
- Al ser un modelo de visión, no tiene capacidades de texto, razonamiento lingüístico ni multilingües.
- Riesgo de alucinación geométrica: como todo modelo de profundidad, puede producir estimaciones incorrectas en escenas ambiguas, superficies reflectantes o texturas repetitivas.
- La licencia MIT permite uso comercial, pero se deriva de los pesos originales de Microsoft (MoGe) y queda sujeta a la misma licencia.
- El tamaño del repositorio es de 32,1 GB, aunque cada máquina descarga solo la carpeta correspondiente a su NPU (entre 6,73 y 8,98 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vitl
- Modelo base original: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Repositorio MoGe (Microsoft): https://github.com/microsoft/MoGe
- Licencia MoGe: https://github.com/microsoft/MoGe/blob/main/LICENSE
