# nativ-community/flint-v1.1-bf16

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado originalmente por Recursive y distribuido en formato MLX por la comunidad nativ-community para su ejecución local en Apple silicon. Con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, está diseñado específicamente para tareas de programación: investigar bases de código, corregir errores, implementar funcionalidades y escribir tests. La versión aquí descrita es un checkpoint en BF16 que ocupa 79,57 GB en disco.

El modelo destaca por combinar una ventana de contexto de 262.144 tokens (compartida entre entrada y salida) con capacidades de razonamiento y uso de herramientas multi-turno, lo que lo sitúa en la categoría de asistentes de código con contexto largo. Su licencia Apache 2.0 facilita la integración en flujos de trabajo comerciales.

Esta ficha se centra en la variante MLX BF16, pensada para inferencia en Macs con memoria unificada amplia. La información disponible procede de la model card del checkpoint y del modelo base original; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, según model card (detalle de capas no disponible) |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | BF16 en este checkpoint; otras variantes MLX en la colección del autor (no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), librería MLX / MLX-VLM |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo de mezcla de expertos: de sus 39,8B parámetros totales solo se activan aproximadamente 2,5B por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representación propia de un modelo mucho mayor. La model card no detalla el número de expertos, el número de capas ni la composición exacta del dataset de entrenamiento; tampoco se documenta el volumen de tokens, el proceso de RLHF/DPO ni innovaciones de atención específicas. Lo que sí se indica es que el modelo está orientado a generación de texto, razonamiento y uso de herramientas en múltiples turnos, con un modo de razonamiento configurable mediante un presupuesto de tokens (parámetro `--thinking-budget` en MLX-VLM).

El checkpoint aquí descrito es una conversión a BF16 para MLX realizada por nativ-community a partir de `RecursiveSI/flint-v1.1`, con atribución a Recursive. No se trata de un reentrenamiento: los pesos son los del modelo base, empaquetados para ejecución nativa en Apple silicon mediante MLX-VLM.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (presupuesto de tokens de razonamiento).
- Programación: escritura de funciones, corrección de errores, implementación de funcionalidades y generación de tests.
- Uso de herramientas multi-turno (tool calling / function calling) para inspeccionar y manipular bases de código.
- Razonamiento multi-paso orientado a agentes, con contexto de hasta 262.144 tokens.
- Conversación multi-turno con caché de conversación gestionada por el runtime.
- Capacidades multilingües: no disponible (los idiomas no se especifican en la model card).
- Capacidades de visión: la librería es MLX-VLM, pero la model card no confirma soporte de imagen; tratar como no disponible.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: el modelo se ejecuta con MLX-VLM sobre memoria unificada, permitiendo trabajar sin conexión y sin enviar código a servicios externos, algo crítico en entornos con propiedad intelectual sensible.
- Investigación de bases de código grandes: con 262.144 tokens de contexto puede ingerir varios ficheros y módulos a la vez y responder preguntas sobre su estructura, dependencias y flujos de datos.
- Corrección de errores asistida: dado un stack trace y los ficheros relevantes en contexto, el modelo razona sobre la causa y propone parches, apoyándose en el modo de pensamiento para problemas complejos.
- Implementación de funcionalidades guiadas por especificación: el uso de herramientas multi-turno le permite leer el repositorio, localizar los puntos de extensión y generar el código nuevo con tests asociados.
- Generación de tests unitarios: puede analizar una función o módulo y producir casos de prueba, aprovechando el contexto largo para cubrir ramas y dependencias.
- Agente de CI/CD: integrado vía tool calling, puede recibir fallos de pipeline, consultar logs y ficheros, y proponer o aplicar correcciones en un bucle multi-paso.
- Documentación técnica automatizada: resumir módulos, generar docstrings y mantener documentación sincronizada con el código, gracias a la ventana de contexto extendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint BF16 ocupa 79,57 GB en pesos; el runtime añade caché de conversación y buffers de trabajo, por lo que se recomienda un mínimo de ~96 GB de memoria unificada para contextos moderados y más para aprovechar los 262.144 tokens.
- Plataforma: exclusivamente Apple silicon (MLX / MLX-VLM); no está pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; equivale a Macs con memoria unificada de 96 GB o superior (por ejemplo, Mac Studio con M2/M3 Ultra). En equipos de 64 GB no cabe en BF16.
- GPU de consumo: no cabe en ninguna GPU de consumo con 24 GB o menos en BF16; requeriría cuantización, y las variantes cuantizadas MLX están en la colección del autor (no se detallan aquí).
- Despliegue: `mlx-vlm` (versión 0.8.2 en el ejemplo de la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Flint v1.1 (este, MLX BF16) | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | Apple silicon (MLX) |
| RecursiveSI/flint-v1.1 (original) | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | Según runtime original (no detallado) |
| Alternativas de código open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que no es posible una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no especificarse la composición del dataset, no puede evaluarse el sesgo por idioma o dominio.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de código puede producir APIs o funciones inexistentes, por lo que conviene validar la salida con tests.
- Contexto e idioma: aunque el contexto es amplio (262.144 tokens), el uso de ventanas muy grandes incrementa la memoria y la latencia; los idiomas soportados no se detallan, así que el rendimiento fuera del inglés es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero exige atribución a Recursive; conviene revisar el fichero LICENSE del repositorio.
- Plataforma: atado a Apple silicon y MLX-VLM; no hay soporte documentado para CUDA, vLLM o llama.cpp en este checkpoint.
- Memoria: 79,57 GB en BF16 más caché hacen inviable su ejecución en equipos con menos de ~96 GB de memoria unificada.
- Producción: al ser una conversión comunitaria, no hay garantías de soporte ni de paridad exacta con el modelo original; para cargas críticas, validar contra el checkpoint de Recursive.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-bf16
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma de ejecución): https://runnativ.ai/
