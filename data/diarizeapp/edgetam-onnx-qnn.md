# diarizeapp/edgetam-onnx-qnn

## Resumen

`diarizeapp/edgetam-onnx-qnn` es un repositorio de Hugging Face publicado por el usuario `diarizeapp` que, por su nombre, parece contener una exportación a formato ONNX del modelo EdgeTAM, presumiblemente orientada a aceleración en hardware Qualcomm mediante el backend QNN (Qualcomm Neural Network / QNN SDK). EdgeTAM es la variante "edge" de SAM 2 (Segment Anything Model 2) desarrollada por Meta, un modelo de segmentación de vídeo e imagen con seguimiento de objetos. La conversión a ONNX con soporte QNN sugiere un objetivo de despliegue en dispositivos móviles o embebidos con SoCs Snapdragon.

Sin embargo, la información pública disponible en el repositorio es prácticamente nula: cero descargas, un único "like", tamaño de repositorio de 0.0 GB, sin pipeline declarado, sin licencia especificada, sin idiomas y sin model card. Esto impide confirmar la arquitectura exacta, los pesos incluidos, el proceso de exportación ni las condiciones de uso. Cualquier dato técnico que se detalle a continuación debe tratarse como derivado del nombre del repositorio y del conocimiento general del modelo EdgeTAM original, no como información verificada en este repositorio concreto.

La relevancia de este tipo de artefacto radica en que las exportaciones ONNX + QNN permiten ejecutar modelos de segmentación de gran tamaño en hardware de bajo consumo, algo crítico para aplicaciones de visión por computador en tiempo real en móviles, drones o cámaras inteligentes. No obstante, al carecer de documentación, el repositorio no es apto para uso en producción sin una validación exhaustiva por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente EdgeTAM, variante de SAM 2 para edge; no confirmado en el repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el tag QNN sugiere cuantización para Qualcomm, sin detallar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (según nombre y tag del repositorio); QNN para despliegue en Qualcomm |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura ni el entrenamiento en el repositorio. Por el nombre, se trataría de una exportación del modelo EdgeTAM, que en su versión original es un transformer de segmentación con memoria temporal para vídeo, derivado de SAM 2 y optimizado para dispositivos de borde. El repositorio no incluye model card, paper, ni detalles sobre el dataset de entrenamiento, el proceso de destilación o cuantización, ni las técnicas de optimización aplicadas durante la conversión a ONNX/QNN.

Tampoco se especifica si los pesos son los originales de Meta, una versión destilada, o una reimplementación. La ausencia de cualquier artefacto de documentación (README, configuración, scripts de exportación) impide verificar la fidelidad de la conversión ni el pipeline utilizado.

## Capacidades

- Segmentación de imágenes y vídeo (presumiblemente, por herencia de EdgeTAM/SAM 2).
- Seguimiento de objetos a lo largo de secuencias de vídeo mediante memoria temporal (no confirmado en este repo).
- Inferencia en hardware Qualcomm mediante QNN (según el nombre del repositorio).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento, al no ser un modelo de lenguaje.
- No se confirma soporte de prompts por puntos, cajas o máscaras, aunque es habitual en la familia SAM.

## Casos de uso

- Segmentación en tiempo real en dispositivos móviles con SoC Snapdragon: el formato QNN permitiría ejecutar el modelo en la NPU del dispositivo, reduciendo latencia y consumo frente a CPU/GPU.
- Edición de vídeo asistida en apps móviles: separación de sujetos y fondos fotograma a fotograma con seguimiento temporal.
- Visión artificial embebida en drones o cámaras inteligentes: detección y seguimiento de objetos sin conexión a la nube.
- Realidad aumentada: segmentación de personas u objetos para superponer capas virtuales con baja latencia.
- Automatización de análisis de vídeo en el borde (retail, seguridad, industria): extracción de máscaras sin enviar vídeo a servidores.
- Prototipado de pipelines de segmentación en Python con ONNX Runtime antes de portar a QNN en el dispositivo final.
- Investigación en eficiencia de modelos: comparación de la versión ONNX/QNN frente al modelo original en términos de precisión y latencia.

En todos los casos, el integrador debe validar primero la integridad de los pesos y la paridad numérica con el modelo original, dado que no hay documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del tamaño real de los pesos, que no se especifica).
- GPU recomendadas: no disponible; el tag QNN apunta a NPU Qualcomm (Snapdragon) más que a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Qualcomm QNN SDK / AI Engine Direct para NPU Snapdragon; no se documenta compatibilidad con vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| diarizeapp/edgetam-onnx-qnn | no disponible | no disponible | no disponible | Hugging Face, sin documentación |
| EdgeTAM (original, Meta) | no disponible en esta ficha | vídeo/imagen | no disponible en esta ficha | Repositorio oficial de Meta |
| SAM 2 (Meta) | no disponible en esta ficha | vídeo/imagen | no disponible en esta ficha | Público |
| MobileSAM | no disponible en esta ficha | imagen | no disponible en esta ficha | Público |

No se dispone de datos verificados para una comparación cuantitativa; la tabla anterior solo indica la existencia de alternativas de la misma familia.

## Limitaciones y advertencias

- Repositorio sin model card, sin licencia y sin documentación: no es apto para uso comercial ni producción sin verificación legal y técnica.
- Cero descargas y un solo "like": no hay evidencia de uso comunitario ni validación externa.
- Tamaño del repositorio de 0.0 GB: posible que los pesos no estén realmente incluidos o que el reporte de tamaño no refleje el contenido; debe comprobarse antes de cualquier integración.
- Riesgo de que la conversión ONNX/QNN introduzca discrepancias numéricas respecto al modelo original.
- No se especifican sesgos, pero al derivar de un modelo de segmentación entrenado con datos no documentados aquí, pueden heredarse sesgos del modelo base.
- La licencia del modelo original (EdgeTAM/SAM 2) puede imponer restricciones que este repositorio no aclara; es responsabilidad del usuario verificar la licencia upstream.
- No hay garantía de soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diarizeapp/edgetam-onnx-qnn
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
