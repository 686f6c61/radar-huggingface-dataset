# nativ-community/flint-v1.1-nvfp4

## Resumen

Flint v1.1 NVFP4 es una cuantización en formato NVFP4 (punto flotante de 4 bits con tamaño de grupo 16) del modelo Flint v1.1 de RecursiveSI, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon mediante la librería MLX y el runtime MLX-VLM. El modelo original está orientado a tareas de programación: generación de texto, razonamiento y uso de herramientas multi-turno para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests.

Se trata de un modelo de arquitectura de mezcla de expertos (MoE) con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica la model card. La ventana de contexto configurada es de 262.144 tokens, compartida entre entrada y salida, lo que lo sitúa en la gama de contextos largos para trabajo sobre repositorios completos.

La relevancia de este checkpoint concreto es práctica: reduce el almacenamiento de pesos a 22,55 GB mediante cuantización NVFP4, lo que permite ejecutar un modelo de casi 40.000 millones de parámetros en equipos Apple Silicon con memoria unificada suficiente, sin necesidad de GPUs de centro de datos. La licencia Apache 2.0 facilita su uso comercial con atribución a Recursive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, ejecutada con MLX-VLM |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | NVFP4 (punto flotante de 4 bits, tamaño de grupo 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución a Recursive) |
| Formato de pesos | safetensors (cuantización NVFP4), librería mlx |

## Arquitectura y entrenamiento

El modelo base es Flint v1.1 de RecursiveSI, una arquitectura de mezcla de expertos con 39,8B parámetros totales y unos 2,5B activos por token. Esta relación de activación reducida (alrededor del 6 % de los parámetros totales) es la que hace viable la inferencia local: el coste computacional por token se aproxima al de un modelo denso de 2,5B, mientras que la capacidad de representación corresponde a un modelo mucho mayor. La model card no detalla la composición del dataset de entrenamiento, el número de tokens empleados ni si hubo fases de RLHF o DPO.

La innovación destacable de este checkpoint es la cuantización NVFP4 con tamaño de grupo 16, que almacena los pesos en 4 bits en formato de punto flotante (no entero), reduciendo el repositorio a 22,6 GB. El runtime MLX-VLM 0.8.2 es el encargado de la inferencia en Apple Silicon. La model card menciona un presupuesto de razonamiento configurable mediante el parámetro `thinking-budget`, con recomendación de un presupuesto de salida de al menos 32.768 tokens incluyendo el razonamiento. No se especifican técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (presupuesto de tokens de razonamiento ajustable).
- Generación y edición de código: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (tool calling) para interactuar con entornos de desarrollo.
- Conversación multi-turno con contexto largo de hasta 262.144 tokens.
- Capacidades de visión: la etiqueta `mlx-vlm` y el runtime MLX-VLM indican soporte de entrada visual, aunque la model card no detalla su alcance.
- Capacidades multilingües: no disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente de programación local en Mac: el modelo se ejecuta íntegramente en Apple Silicon con MLX-VLM, permitiendo autocompletado, explicación de código y refactorización sin enviar el código a servicios externos, gracias a los 22,55 GB de pesos y al contexto de 262.144 tokens.
- Auditoría de repositorios completos: con una ventana de 262.144 tokens, puede cargar varios ficheros de un proyecto en una sola pasada para detectar inconsistencias, dependencias rotas o patrones inseguros.
- Corrección de errores guiada por tests: el modo de razonamiento con presupuesto configurable permite al modelo analizar trazas de error y proponer parches, ajustando el presupuesto de pensamiento según la dificultad del fallo.
- Agente de desarrollo con tool calling: integrado en un bucle de agente, puede invocar herramientas de lectura de ficheros, ejecución de tests o búsqueda en el repositorio para resolver tareas de varios pasos.
- Generación de tests unitarios: dado un módulo, el modelo produce casos de prueba y los itera usando las herramientas disponibles, aprovechando su entrenamiento específico en escritura de tests.
- Prototipado en equipos de investigación sin GPU: al caber en memoria unificada de un Mac de gama alta, sirve para experimentar con un MoE de 39,8B sin infraestructura de centro de datos.
- Documentación técnica automatizada: puede generar docstrings y documentación de API a partir del código fuente, con contexto suficiente para abarcar módulos enteros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 22,55 GB solo para pesos; hay que sumar la caché de conversación y los búferes de trabajo, por lo que en la práctica se recomienda disponer de al menos 32 GB de memoria unificada, y más para contextos largos.
- Hardware objetivo: Apple Silicon con memoria unificada (series M). No es un checkpoint para GPUs NVIDIA, ya que la cuantización NVFP4 aquí se empaqueta para el runtime MLX.
- ¿Cabe en GPU de consumo? No en el sentido habitual: está pensado para Mac con memoria unificada; en GPUs discretas habría que recurrir a otras variantes del modelo base.
- Opciones de despliegue: MLX-VLM 0.8.2 (`pip install "mlx-vlm==0.8.2"`), invocable con `python -m mlx_vlm.generate`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI con este checkpoint.
- Latencia y throughput: no disponible. La model card solo indica que el presupuesto de salida recomendado es de al menos 32.768 tokens incluyendo razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flint-v1.1-nvfp4 (este) | 39,8B | ~2,5B | 262.144 | NVFP4 / MLX | Apache 2.0 | Hugging Face, 281 descargas |
| RecursiveSI/flint-v1.1 (base) | 39,8B | ~2,5B | 262.144 | safetensors sin cuantizar | Apache 2.0 | Hugging Face |
| Otras variantes MLX de Flint v1.1 | 39,8B | ~2,5B | 262.144 | MLX (distintas cuantizaciones) | Apache 2.0 | Colección nativ-community |

La comparación con modelos de otras familias (por ejemplo, MoE de tamaño similar de otros desarrolladores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no cuantificado; como modelo generativo de código, puede producir APIs o funciones inexistentes, por lo que conviene validar la salida con tests.
- Idiomas: no se especifican los idiomas soportados; el enfoque declarado es programación, no cobertura multilingüe general.
- Contexto: los 262.144 tokens se comparten entre entrada y salida, de modo que un prompt muy largo reduce el espacio disponible para la respuesta y el razonamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige atribución a Recursive y conservar el aviso de licencia.
- Dependencia de plataforma: requiere Apple Silicon y MLX-VLM 0.8.2; no es portable a otros runtimes sin reconvertir los pesos.
- Cuantización: NVFP4 de 4 bits puede degradar ligeramente la calidad frente al modelo base sin cuantizar; no se han publicado métricas de esa pérdida.
- Madurez: el checkpoint tiene 281 descargas y 0 likes, por lo que su validación por la comunidad es todavía escasa.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/nativ-community/flint-v1.1-nvfp4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Sitio de Nativ: https://runnativ.ai/
