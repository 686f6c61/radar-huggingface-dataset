# nativ-community/flint-v1.1-mxfp4

## Resumen

Flint v1.1 · MXFP4 es una cuantización en formato MXFP4 del modelo Flint v1.1 de Recursive, publicada por la comunidad nativ-community para su ejecución local en Apple silicon mediante la librería MLX. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, orientado específicamente a tareas de programación: exploración de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.

El checkpoint reduce el almacenamiento de pesos a 21,15 GB gracias a la cuantización de punto flotante MXFP4 con tamaño de grupo 32, lo que lo hace viable en equipos Mac con memoria unificada de gama alta. La configuración de contexto alcanza los 262.144 tokens compartidos entre entrada y salida, una ventana especialmente amplia para el análisis de repositorios completos.

Su relevancia actual radica en que ofrece, bajo licencia Apache 2.0, un modelo de código de gran contexto y arquitectura eficiente (pocos parámetros activos por token) en un formato optimizado para el ecosistema MLX, permitiendo inferencia local sin depender de servicios en la nube. Incluye soporte de razonamiento con presupuesto de tokens de pensamiento y uso de herramientas multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; inferencia via MLX-VLM |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | MXFP4 (punto flotante de 4 bits, group size 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion a Recursive) |
| Formato de pesos | safetensors (MLX), cuantizacion MXFP4 |

## Arquitectura y entrenamiento

El modelo base Flint v1.1, desarrollado por Recursive, emplea una arquitectura Mixture of Experts en la que, de los aproximadamente 39,8B de parámetros totales, solo unos 2,5B se activan por token. Esta dispersión reduce el coste computacional por token manteniendo una capacidad total elevada, lo que resulta idóneo para inferencia local en hardware de consumo. La ventana de contexto de 262.144 tokens, compartida entre entrada y salida, permite procesar bases de código extensas en una sola pasada.

Esta ficha corresponde a una cuantización comunitaria: nativ-community ha convertido los pesos originales al formato MXFP4 (4 bits, grupo de 32) para MLX, reduciendo el almacenamiento a 21,15 GB. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original, por lo que esos datos se consideran no disponibles. La innovación destacable de este checkpoint es la cuantización MXFP4 optimizada para Apple silicon, junto con el soporte de razonamiento con presupuesto configurable de tokens de pensamiento.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento cuyo presupuesto de tokens se controla mediante el parámetro `--thinking-budget`.
- Generación y comprensión de código: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (multi-turn tool use) para tareas de agente.
- Razonamiento multi-paso orientado a tareas de ingeniería de software.
- Procesamiento de contexto muy largo (hasta 262.144 tokens), adecuado para repositorios completos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: la librería empleada es MLX-VLM, pero no se confirma en la información disponible que el modelo procese imágenes.

## Casos de uso

- Exploración de bases de código: con 262.144 tokens de contexto, el modelo puede ingerir varios ficheros o un repositorio de tamaño medio en una sola pasada para responder preguntas sobre su estructura y dependencias.
- Corrección de errores asistida: dado un stack trace y el código relevante, el modelo razona sobre la causa y propone un parche, usando el modo de pensamiento para tareas complejas.
- Implementación de funcionalidades: generación de código nuevo a partir de especificaciones, con soporte de tool calling para consultar documentación o ejecutar tests en un pipeline.
- Escritura de tests automatizada: generación de suites de pruebas unitarias a partir del código fuente, aprovechando el contexto largo para cubrir múltiples módulos.
- Agente de desarrollo local en Mac: integración en flujos de trabajo con MLX-VLM sobre Apple silicon, sin enviar código a servicios externos, lo que resulta adecuado por privacidad y coste.
- Asistente de revisión de código en CI/CD: uso del modelo para revisar diffs y señalar problemas potenciales antes de fusionar, con presupuesto de razonamiento acotado para mantener la latencia.
- Análisis de documentación técnica extensa: resumen y extracción de información de manuales o especificaciones largas gracias a la ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento de pesos: 21,15 GB en formato MXFP4; la memoria en tiempo de ejecución debe sumar la caché de conversación y los búferes de trabajo.
- Hardware objetivo: Apple silicon con memoria unificada. Se requiere un Mac con al menos 32 GB de memoria unificada como mínimo práctico; 64 GB o más recomendable para contextos largos.
- GPU NVIDIA (A100, H100, RTX 4090): este checkpoint está en formato MLX y no es directamente compatible; para esas GPU habría que usar los pesos originales en otro formato.
- Cabe en GPU de consumo: no aplicable a este formato; en Apple silicon, sí en equipos de gama alta con memoria unificada suficiente.
- Despliegue: MLX-VLM (versión 0.8.2 o superior), mediante `python -m mlx_vlm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 MXFP4 (este) | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX / MXFP4 |
| Flint v1.1 (original, Recursive) | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | no disponible |
| Otras variantes MLX de Flint v1.1 | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX (otras cuantizaciones) |

No se dispone de datos de rendimiento comparado con modelos de otras familias en la información proporcionada, por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: puede producirse una degradación de calidad respecto a los pesos originales en precisión completa, especialmente en tareas de razonamiento complejo.
- Riesgo de alucinación inherente a los modelos generativos, agravado en tareas de código donde puede inventar APIs o funciones inexistentes.
- Idiomas soportados no confirmados; el rendimiento en castellano no está verificado.
- Formato MLX específico para Apple silicon: no es portable directamente a CUDA ni a otros backends sin reconversión.
- La memoria en ejecución supera el tamaño de los pesos (caché de conversación y búferes), por lo que conviene dimensionar el hardware con margen.
- Recursive recomienda un presupuesto de salida de al menos 32.768 tokens incluyendo razonamiento; presupuestos menores pueden truncar tareas complejas.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Recursive.
- Checkpoint comunitario: no procede directamente del autor original, por lo que su validación y mantenimiento dependen de nativ-community.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-mxfp4
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Sitio de Nativ: https://runnativ.ai/
