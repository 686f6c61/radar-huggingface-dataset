# nativ-community/flint-v1.1-5bit

## Resumen

Flint v1.1 5-bit es una cuantización en formato MLX del modelo Flint v1.1 desarrollado por Recursive, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon. El modelo original está orientado a tareas de programación: generación de texto, razonamiento y uso de herramientas multi-turno para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que permite una inferencia relativamente ligera pese al tamaño total del checkpoint. La ventana de contexto configurada es de 262.144 tokens, compartida entre entrada y salida.

Este checkpoint concreto aplica cuantización afín de 5 bits con tamaño de grupo 64, reduciendo el almacenamiento de pesos a 27,36 GB. Está pensado para desarrolladores que quieran ejecutar un modelo de código de gran contexto en un Mac sin depender de infraestructura en la nube, usando la librería MLX-VLM. La licencia Apache 2.0 facilita su uso comercial con atribución a Recursive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; inferencia vía MLX-VLM |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | 5 bits afín, tamaño de grupo 64 (este checkpoint); otras variantes MLX en la colección del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución a Recursive) |
| Formato de pesos | safetensors en formato MLX (cuantización MLX) |
| Tamano del repo | 27,4 GB (pesos: 27,36 GB) |
| Libreria | mlx (mlx-vlm 0.8.2) |
| Modelo base | RecursiveSI/flint-v1.1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo Mixture of Experts con 39,8B parámetros totales y unos 2,5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO; estos datos deberían consultarse en la model card del modelo original de Recursive.

La innovación principal de este checkpoint es la cuantización afín de 5 bits con grupo de 64, implementada en el ecosistema MLX para Apple Silicon. El modelo incorpora un modo de razonamiento controlable mediante un presupuesto de tokens de pensamiento (parámetro `--thinking-budget` en MLX-VLM), lo que permite limitar la longitud del razonamiento interno según la dificultad de la tarea. Recursive recomienda un presupuesto de salida de al menos 32.768 tokens, incluyendo el razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable mediante presupuesto de tokens.
- Generación y edición de código: implementación de funcionalidades, corrección de errores y escritura de tests.
- Uso de herramientas multi-turno (tool use): el modelo puede invocar herramientas de forma iterativa para investigar bases de código.
- Investigación de repositorios de código gracias a la ventana de contexto de 262.144 tokens.
- Conversación multi-turno (tag conversational).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: la etiqueta mlx-vlm sugiere soporte del runtime de visión-lenguaje, pero la model card no detalla capacidades de visión específicas para este checkpoint.

## Casos de uso

- Asistente de programación local en Mac: ejecutar el modelo con MLX-VLM en un Apple Silicon para autocompletar funciones, refactorizar y explicar código sin enviar datos a la nube, aprovechando la cuantización de 5 bits que reduce los pesos a 27,36 GB.
- Investigación de bases de código extensas: cargar grandes porciones de un repositorio en la ventana de 262.144 tokens para localizar la causa de un error o entender dependencias entre módulos.
- Corrección de errores automatizada: usar el modo de razonamiento con un presupuesto de pensamiento amplio para diagnosticar fallos complejos y proponer parches con tests asociados.
- Agentes de desarrollo multi-paso: integrar el tool calling multi-turno en flujos que consulten el sistema de ficheros, ejecuten tests o interactúen con APIs de control de versiones.
- Generación de tests unitarios: dado un módulo, el modelo puede producir casos de prueba; el contexto largo permite incluir las interfaces y dependencias relevantes en el prompt.
- Pipelines de CI/CD en local: desplegar el modelo en estaciones de trabajo Apple para revisiones de código previas al commit, con latencia aceptable gracias a los ~2,5B parámetros activos por token.
- Prototipado de funcionalidades: describir una feature y obtener una implementación inicial que el desarrollador revisa y ajusta, usando el modo de razonamiento para tareas de diseño más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: los pesos ocupan 27,36 GB; el consumo real añade la caché de conversación y buffers de trabajo, por lo que se recomienda disponer de al menos 36-48 GB de memoria unificada para contextos largos.
- Hardware objetivo: Apple Silicon (MLX). Un Mac con 36 GB o más de memoria unificada (por ejemplo, M2 Max, M3 Max, M2/M3 Ultra) es el escenario realista; con 32 GB el margen para contexto largo es muy ajustado.
- GPU NVIDIA: este checkpoint está en formato MLX y no es directamente compatible con CUDA; para A100/H100/RTX sería necesario usar el modelo original o una cuantización GGUF/AWQ equivalente.
- Despliegue: MLX-VLM 0.8.2 (`python -m mlx_vlm.generate`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 5-bit (este) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX safetensors |
| RecursiveSI/flint-v1.1 (original) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | safetensors (no MLX) |
| Otras variantes MLX de Flint v1.1 | 39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX safetensors (otras precisiones) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Flint v1.1 con modelos de la misma categoría; esa comparación queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse en la model card del modelo original.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de código puede producir APIs o funciones inexistentes, por lo que requiere validación con tests.
- El modo de razonamiento consume tokens de la ventana de 262.144; con presupuestos de pensamiento altos y contextos largos, el margen efectivo para la respuesta se reduce.
- Idiomas soportados no documentados en este checkpoint; el rendimiento en castellano no está verificado.
- Este checkpoint es específico de MLX y Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- La cuantización de 5 bits puede introducir degradación frente al modelo original en tareas de razonamiento fino; conviene validar en el dominio de uso.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Recursive y conservar el aviso de licencia.
- El modelo se publicó en diciembre de 2026 según los metadatos; verificar la vigencia de la versión de MLX-VLM (0.8.2) recomendada.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nativ-community/flint-v1.1-5bit
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor de la cuantización): https://runnativ.ai/
