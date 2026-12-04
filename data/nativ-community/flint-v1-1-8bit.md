# nativ-community/flint-v1.1-8bit

## Resumen

Flint v1.1 8-bit es una cuantización en formato MLX del modelo Flint v1.1 desarrollado por Recursive, publicada por la comunidad nativ-community para su ejecución local en hardware Apple silicon. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, orientado a generación de texto, razonamiento y uso de herramientas multi-turno en tareas de programación.

La relevancia de esta versión concreta radica en que reduce el peso almacenado a 42,27 GB mediante cuantización afín de 8 bits con tamaño de grupo 64, lo que permite ejecutar un modelo de casi 40.000 millones de parámetros en equipos Mac con memoria unificada de gama alta, algo inviable con los pesos en precisión completa. Mantiene la ventana de contexto de 262.144 tokens compartida entre entrada y salida.

El modelo está pensado para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento explícito mediante un presupuesto de tokens de pensamiento configurable. La licencia es Apache 2.0 con atribución a Recursive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según parámetros activos declarados |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | 8 bits afín, tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución a Recursive) |
| Formato de pesos | safetensors en formato MLX (librería mlx, runtime mlx-vlm) |

## Arquitectura y entrenamiento

La información disponible confirma que Flint v1.1 es un modelo de mezcla de expertos con 39,8B parámetros totales y unos 2,5B activos por token, lo que sitúa la ratio de activación en torno al 6,3 % del total. Esta configuración permite un coste de cómputo por token comparable a un modelo denso de pocos miles de millones de parámetros, mientras que la capacidad efectiva de representación se acerca a la de un modelo mucho mayor. No se dispone de detalles sobre el número de expertos, la estrategia de enrutamiento ni la proporción de capas MoE frente a densas.

Tampoco se han publicado en la información proporcionada los datos de entrenamiento: número de tokens, composición del corpus, fases de ajuste (SFT, RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card original de Recursive se referencia como fuente para la guía de uso de herramientas y los ajustes recomendados, pero su contenido no se incluye aquí. La cuantización de esta variante es afín de 8 bits con grupo de 64, aplicada sobre los pesos del modelo base RecursiveSI/flint-v1.1.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito, controlable mediante un presupuesto de tokens de pensamiento (`--thinking-budget`).
- Uso de herramientas multi-turno (tool calling) orientado a flujos de trabajo sobre código.
- Investigación de bases de código: localización de ficheros, símbolos y dependencias relevantes para una tarea.
- Corrección de errores y depuración a partir de descripciones o trazas.
- Implementación de funcionalidades y escritura de tests.
- Conversación multi-turno con contexto muy largo (262.144 tokens), adecuada para repositorios o sesiones extensas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: la etiqueta `mlx-vlm` sugiere soporte del runtime de visión-lenguaje, pero la model card no detalla funciones multimodales; no disponible.

## Casos de uso

- Asistente de programación local en Mac: el modelo se ejecuta con mlx-vlm sobre Apple silicon y permite autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Depuración de repositorios: gracias a los 262.144 tokens de contexto, puede cargar varios ficheros y trazas de error en una sola sesión y razonar sobre la causa raíz antes de proponer un parche.
- Generación de tests: se le puede pedir que, a partir de una función y su documentación, produzca casos de prueba unitarios y de borde, usando el modo de pensamiento para planificar la cobertura.
- Integración en pipelines de CI/CD: su soporte de tool calling permite conectarlo a herramientas de ejecución de tests, linters o gestores de incidencias para automatizar tareas de triaje y corrección.
- Migración y modernización de código: con contexto largo puede procesar módulos completos y proponer cambios coherentes entre ficheros, reduciendo el riesgo de roturas por cambios aislados.
- Formación y revisión de código: actuar como revisor que señala problemas de estilo, seguridad o rendimiento en un diff, con razonamiento visible para justificar cada observación.
- Prototipado de agentes: al ser un MoE con solo ~2,5B activos, es viable mantener varias sesiones concurrentes en un mismo equipo para experimentar con agentes de múltiples pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso de los pesos en disco: 42,27 GB para el checkpoint de 8 bits.
- Memoria en tiempo de ejecución: superior a los 42,27 GB, ya que hay que sumar la caché de conversación y los búferes de trabajo; con contexto largo la caché crece de forma apreciable.
- Hardware objetivo: Apple silicon con memoria unificada. Un Mac con 64 GB o más es el escenario realista para contexto moderado; con 48 GB el margen es muy ajustado y con 32 GB no es viable.
- GPU NVIDIA: esta variante está empaquetada para MLX y no se ejecuta en CUDA; para A100, H100 o RTX 4090 habría que usar los pesos originales en otro formato.
- Despliegue: `mlx-vlm==0.8.2` mediante `python -m mlx_vlm.generate`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Parámetros de generación recomendados por el autor: temperatura 1.0, top-p 0.95, top-k 20, y un presupuesto de salida de al menos 32.768 tokens incluyendo razonamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Flint v1.1 8-bit (esta ficha) | 39,8B | ~2,5B | 262.144 | MLX safetensors 8-bit | Apache 2.0 |
| Flint v1.1 (RecursiveSI) | 39,8B | ~2,5B | 262.144 | no disponible | Apache 2.0 |
| Otras variantes MLX de Flint v1.1 | 39,8B | ~2,5B | 262.144 | MLX (otras precisiones) | Apache 2.0 |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la información proporcionada para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo orientado a código, es previsible un sesgo hacia patrones de programación de los lenguajes mayoritarios en su corpus de entrenamiento.
- Riesgo de alucinación: no cuantificado; en tareas de código puede generar APIs, funciones o dependencias inexistentes, por lo que toda salida debe validarse ejecutando tests.
- Contexto: aunque la ventana es de 262.144 tokens, la calidad efectiva en contextos muy largos no está documentada, y la caché de conversación consume memoria adicional sobre los 42,27 GB de pesos.
- Idiomas: no se especifica qué lenguas soporta; el uso en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a Recursive y conservar el aviso de licencia.
- Plataforma: al estar empaquetado para MLX, queda restringido a Apple silicon; no es portable a CUDA sin reconvertir los pesos.
- Madurez: el repositorio tiene 26 descargas y 0 likes, y fue creado y actualizado el mismo día; se trata de una publicación comunitaria reciente sin validación externa conocida.
- El modo de pensamiento consume tokens de salida; con presupuestos bajos (por ejemplo 512) puede truncar el razonamiento y degradar la respuesta en tareas complejas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor de la cuantización): https://runnativ.ai/
