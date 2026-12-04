# HanzoHuang/sharp-studio-rk3588

## Resumen

SHARP Studio models for RK3588 es un paquete de pesos precompilados que permite ejecutar el modelo ML-SHARP de Apple en la NPU del SoC Rockchip RK3588. ML-SHARP es un modelo de investigación de Apple Machine Learning Research que, a partir de una única fotografía, predice una escena 3D representada como gaussian splatting. Este repositorio no contiene el modelo original en su formato nativo, sino una partición del mismo adaptada para inferencia en hardware embebido de gama baja.

El autor, HanzoHuang, publica una portación independiente (no oficial) que divide los codificadores de imagen (patch encoder y global encoder) en ocho etapas compiladas en FP16 para el compilador RKNN, mientras que el decodificador y la composición gaussiana permanecen en PyTorch para ejecutarse en CPU. El repositorio ocupa 1,5 GB e incluye los ficheros `.rknn`, un manifiesto con el orden de etapas y nombres de tensores, los pesos `runtime.pt` y un aviso de atribución.

La relevancia del proyecto es práctica: demuestra que un modelo de reconstrucción 3D a partir de una imagen puede desplegarse en placas SBC con NPU de 6 TOPS (RK3588), algo poco habitual en el ecosistema de gaussian splatting. No obstante, se trata de un artefacto de investigación con licencia restrictiva y sin métricas publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ML-SHARP: codificadores de imagen (patch y global) más decodificador y composición de gaussian splatting; particionado en 8 etapas para NPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen a 3D, no lingüístico) |
| Tipos de cuantizacion | FP16 en las etapas RKNN; pesos PyTorch en `runtime.pt` sin cuantización especificada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apple Machine Learning Research Model License Agreement (uso solo de investigación) |
| Formato de pesos | `.rknn` (RKNN Toolkit) y `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo subyacente, ML-SHARP, es un sistema de predicción de escenas 3D en forma de gaussian splatting a partir de una sola imagen. La arquitectura combina codificadores de imagen tipo transformer (patch encoder y global encoder) con un decodificador que genera los parámetros de las gaussianas y una etapa de composición. Esta portación no reentrena el modelo: parte de los pesos de Apple y los transforma para su ejecución en la NPU del RK3588.

La adaptación técnica consiste en partir los codificadores en seis bloques por etapa (ocho etapas en total) y compilarlos en FP16 con RKNN Toolkit para la NPU. El decodificador y la composición gaussiana se mantienen en PyTorch y se ejecutan en CPU. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo ajuste fino o preferencias (RLHF/DPO) en la información proporcionada.

## Capacidades

- Reconstrucción 3D a partir de una única imagen: predice una escena como conjunto de gaussianas 3D.
- Inferencia en NPU: ejecución de las etapas de codificación en la NPU del RK3588 con precisión FP16.
- Ejecución híbrida NPU/CPU: codificadores en NPU, decodificador y composición en CPU.
- Integración con SHARP Studio: los pesos se cargan mediante el manifiesto `manifest.json` que define orden de etapas y nombres de tensores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión general más allá de la entrada de imagen para reconstrucción 3D.
- No se documentan modos especiales como thinking mode, audio o vídeo.

## Casos de uso

- Reconstrucción 3D en dispositivos embebidos: desplegar la generación de gaussian splats en una placa RK3588 para capturar escenas desde una foto sin depender de GPU de escritorio, aprovechando la NPU de 6 TOPS.
- Prototipado de pipelines de imagen a 3D en robótica móvil: generar representaciones 3D de entorno a partir de cámaras a bordo en plataformas con RK3588, con la NPU liberando la CPU para otras tareas de control.
- Investigación en gaussian splatting sobre hardware de bajo consumo: comparar la calidad de reconstrucción del modelo Apple ejecutado en NPU frente a la versión original en GPU, usando el manifiesto y las etapas documentadas.
- Demostraciones educativas de despliegue de modelos 3D: ilustrar el flujo completo de conversión (PyTorch a RKNN), partición de codificadores y ejecución híbrida en un SBC.
- Digitalización rápida de objetos para visualización: capturar una foto de un objeto y obtener una representación gaussiana para visores web o motores de render en tiempo real, siempre en contexto de investigación.
- Evaluación de viabilidad de NPU para tareas 3D: medir latencia y consumo de las ocho etapas FP16 en RK3588 antes de comprometerse con un diseño de producto.
- Integración en herramientas de autoría 3D: usar SHARP Studio como paso previo a la edición de escenas gaussianas en flujos de trabajo de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Rockchip RK3588 (6 TOPS) obligatoria para las etapas `.rknn`; el decodificador y la composición requieren CPU.
- VRAM: no aplica en el sentido de GPU; la memoria necesaria es la RAM del sistema RK3588 (típicamente 4-16 GB según placa) más la memoria de la NPU. No se especifica el consumo exacto en la información disponible.
- GPU recomendadas: no aplica para esta portación; la versión original de ML-SHARP requiere GPU, pero no se detalla el modelo concreto.
- Cabe en GPU de consumo: no aplica; el objetivo es ejecución en SBC con RK3588.
- Opciones de despliegue: SHARP Studio para RK3588 (repositorio del autor), con RKNN Toolkit para las etapas NPU y PyTorch para `runtime.pt`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| SHARP Studio models for RK3588 (este) | Imagen a 3D (gaussian splatting) | NPU RK3588 + CPU | Apple ML Research Model License (solo investigación) | Hugging Face, repo del autor |
| ML-SHARP original (Apple) | Imagen a 3D (gaussian splatting) | GPU | Apple ML Research Model License | GitHub de Apple |
| Otros modelos imagen a 3D | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta portación y el modelo original ni con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Apple Machine Learning Research Model License Agreement, orientada exclusivamente a investigación; el uso comercial requiere revisar los términos completos en `LICENSE_MODEL`.
- Portación no oficial: el autor la describe como una portación independiente de investigación, sin respaldo de Apple.
- Sin métricas publicadas: no hay benchmarks de calidad de reconstrucción ni de latencia en la información disponible.
- Dependencia de hardware específico: las etapas `.rknn` solo funcionan en RK3588; no son portables a otras NPU o GPU sin reconversión.
- Ejecución híbrida: el decodificador en CPU puede convertirse en cuello de botella; no se documenta su coste.
- Riesgo de alucinación geométrica: como todo modelo generativo imagen a 3D, puede producir geometría plausible pero incorrecta en zonas ocluidas o con poca textura.
- Sin soporte lingüístico ni de agentes: no es adecuado para tareas de texto, código o razonamiento.
- Idiomas no disponibles: irrelevante para la tarea, pero conviene no confundirlo con un modelo multimodal general.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/sharp-studio-rk3588
- Repositorio SHARP Studio for RK3588: https://github.com/Hanzo-Huang/sharp-studio-rk3588
- Guía rápida en RK3588: https://github.com/Hanzo-Huang/sharp-studio-rk3588#quick-start-on-rk3588
- Licencia del modelo: https://github.com/Hanzo-Huang/sharp-studio-rk3588/blob/v0.1.0/LICENSE_MODEL
- ML-SHARP original de Apple: https://github.com/apple-aiml-research/ml-sharp
