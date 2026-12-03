# nativ-community/flint-v1.1-mxfp8

## Resumen

Flint v1.1 MXFP8 es una cuantización en formato MXFP8 (punto flotante de 8 bits con tamaño de grupo 32) del modelo Flint v1.1 de RecursiveSI, publicada por la comunidad nativ-community para su ejecución local en silicio de Apple mediante la librería MLX. El modelo original está orientado a generación de texto, razonamiento y uso de herramientas multi-turno, con un enfoque declarado en tareas de ingeniería de software: investigar bases de código, corregir errores, implementar funcionalidades y escribir pruebas.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica la model card. Esta relación de activación (en torno al 6 %) lo sitúa en la categoría de modelos dispersos de gran capacidad pero coste de inferencia contenido, similar en filosofía a otros MoE de la familia de 30-40B totales.

La relevancia de este checkpoint concreto es práctica: ofrece los pesos en un único formato cuantizado de 41,03 GB, con una ventana de contexto configurada de 262.144 tokens compartida entre entrada y salida, y una licencia Apache 2.0 que permite uso comercial. Es, por tanto, una vía para desplegar un modelo de casi 40B con contexto largo en un Mac de gama alta sin necesidad de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, según model card; detalles de capas no disponibles |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | MXFP8 (punto flotante de 8 bits, tamaño de grupo 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribución a Recursive) |
| Formato de pesos | Safetensors en formato MLX (MXFP8); almacenamiento de 41,03 GB |
| Libreria de inferencia | mlx (mlx-vlm 0.8.2) |
| Modelo base | RecursiveSI/flint-v1.1 |

## Arquitectura y entrenamiento

La información disponible confirma que Flint v1.1 es un modelo Mixture of Experts con 39,8B parámetros totales y unos 2,5B activos por token, lo que implica un enrutamiento disperso hacia un subconjunto de expertos en cada paso de generación. No se detallan en la información proporcionada el número de capas, la dimensión oculta, el número de expertos ni la estrategia de enrutamiento.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card sí menciona un modo de razonamiento con un presupuesto de tokens configurable (parámetro `--thinking-budget` en mlx-vlm), lo que indica que el modelo fue entrenado para emitir cadenas de razonamiento antes de la respuesta final. El checkpoint aquí descrito es una cuantización post-entrenamiento del modelo original, no un reentrenamiento: los pesos se han convertido a MXFP8 con grupo de 32, preservando la arquitectura del base.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento explícito con presupuesto de tokens configurable (modo de pensamiento acotado mediante `--thinking-budget`).
- Uso de herramientas multi-turno (tool calling) para tareas de ingeniería de software.
- Investigación y navegación de bases de código.
- Corrección de errores (bug fixing) e implementación de funcionalidades.
- Generación de pruebas (tests).
- Generación de código en Python y otros lenguajes, según el ejemplo de la model card.
- Capacidades multimodales potenciales: el tag `mlx-vlm` y la dependencia de MLX-VLM sugieren soporte de entrada visual en la librería, aunque la model card no detalla capacidades de visión del modelo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de codificación local en Mac: el modelo puede ejecutarse íntegramente en un Apple Silicon de gama alta con 41 GB de pesos más caché de conversación, lo que permite un asistente de programación sin enviar código a servicios externos.
- Investigación de bases de código: con 262.144 tokens de contexto, puede cargar varios ficheros y trazar dependencias entre módulos para responder preguntas sobre la arquitectura de un proyecto.
- Corrección de errores en producción: el modo de razonamiento con presupuesto configurable permite acotar el coste de tokens en tareas rutinarias y ampliarlo en diagnósticos complejos.
- Implementación de funcionalidades guiada por herramientas: el soporte de tool calling multi-turno permite integrarlo en agentes que leen ficheros, ejecutan pruebas y aplican parches de forma iterativa.
- Generación de pruebas unitarias: puede recibir el código de un módulo y producir tests, con la ventana larga suficiente para incluir el contexto del proyecto.
- Revisión de código en pipelines de CI/CD: integrado en un runner con MLX, puede analizar diffs y señalar regresiones antes del merge, manteniendo el código dentro de la infraestructura propia.
- Prototipado y docencia: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con modelos MoE de gran tamaño sin clústeres de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: los pesos ocupan 41,03 GB; a ello hay que sumar la caché de conversación y los búferes de trabajo. Para contexto largo (hasta 262.144 tokens) la memoria adicional puede ser considerable.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; la model card no especifica modelos concretos, pero 41 GB de pesos exigen configuraciones de 64 GB o superiores para dejar margen a la caché.
- GPU dedicadas: el checkpoint está en formato MLX y no es directamente compatible con CUDA; para GPUs NVIDIA habría que usar el modelo base o convertir los pesos.
- Despliegue: MLX-VLM 0.8.2 (`python -m mlx_vlm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 MXFP8 (este) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX MXFP8 |
| RecursiveSI/flint-v1.1 (base) | 39,8B | ~2,5B | No disponible | Apache 2.0 | No disponible |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas para este checkpoint.
- Idiomas soportados: no especificados; el enfoque declarado es la codificación, lo que sugiere un rendimiento inferior en lenguas distintas del inglés.
- Contexto: aunque la ventana es de 262.144 tokens, la calidad en contextos muy largos no está validada en la información disponible, y la memoria necesaria crece con la longitud de la conversación.
- Licencia: Apache 2.0 permite uso comercial, pero exige atribución a Recursive y conservar el aviso de licencia.
- Formato: al ser un checkpoint MLX, queda restringido a Apple Silicon; no es portable a CUDA sin conversión.
- Cuantización: MXFP8 con grupo de 32 puede introducir una degradación de calidad frente a los pesos originales en precisión completa; no se han publicado métricas de esa pérdida.
- Producción: el número de descargas (34) y la ausencia de benchmarks hacen recomendable validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-mxfp8
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Demostración en Nativ: https://runnativ.ai/
