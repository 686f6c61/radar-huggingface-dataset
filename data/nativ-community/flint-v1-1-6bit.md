# nativ-community/flint-v1.1-6bit

## Resumen

Flint v1.1 6-bit es una cuantización en formato MLX del modelo Flint v1.1 desarrollado por Recursive, preparada por la comunidad nativ-community para su ejecución local en Apple Silicon. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 39.800 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que lo sitúa en una franja de eficiencia computacional interesante para despliegues locales. Esta versión concreta aplica cuantización afín de 6 bits con tamaño de grupo 64, reduciendo el almacenamiento de pesos a 32,33 GB.

El modelo está orientado a tareas de programación: generación de texto, razonamiento y uso de herramientas multi-turno para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests. Su ventana de contexto configurada alcanza los 262.144 tokens, compartidos entre entrada y salida, lo que permite manejar repositorios completos o conversaciones de agente prolongadas.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un MoE de casi 40.000 millones de parámetros en hardware de Apple mediante MLX-VLM, con licencia Apache 2.0 y un presupuesto de razonamiento configurable. Es una opción a considerar para equipos que trabajan en local con Macs de gama alta y necesitan asistencia de código con contexto largo sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | 6 bits afín, tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Flint v1.1 de Recursive emplea una arquitectura transformer con mezcla de expertos, con 39,8B parámetros totales y unos 2,5B activos por token. Esta configuración busca mantener una capacidad de representación elevada con un coste computacional por token relativamente bajo, lo que facilita la inferencia en hardware de consumo y en Apple Silicon. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación destacable de esta variante es la cuantización afín de 6 bits con group size 64 implementada en MLX, que reduce el peso en disco a 32,33 GB manteniendo una precisión superior a cuantizaciones de 4 bits. El modelo soporta un modo de razonamiento con presupuesto configurable mediante el parámetro `--thinking-budget`, que limita los tokens dedicados al razonamiento interno antes de emitir la respuesta final. Recursive recomienda un presupuesto de salida de al menos 32.768 tokens, incluyendo razonamiento, para tareas complejas.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable.
- Uso de herramientas multi-turno (tool calling) para interactuar con entornos de desarrollo.
- Asistencia en programación: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Manejo de contexto largo de hasta 262.144 tokens, adecuado para repositorios extensos y conversaciones de agente prolongadas.
- Capacidades multilingües: no disponibles en la documentación proporcionada.
- Ejecución local en Apple Silicon mediante MLX-VLM.
- Capacidades de visión: la etiqueta `mlx-vlm` sugiere soporte de modelos visión-lenguaje en el runtime, pero la model card no confirma capacidades de visión específicas para este checkpoint.

## Casos de uso

- Asistencia de programación en local: el modelo puede analizar un repositorio completo gracias a su contexto de 262.144 tokens y proponer correcciones o implementaciones sin enviar código a servicios externos.
- Corrección de errores en producción: dado un stack trace y los ficheros relevantes, el modelo razona sobre la causa raíz y genera un parche, usando tool calling para leer ficheros adicionales del proyecto.
- Generación de tests unitarios: el modelo puede inspeccionar el código fuente y las interfaces públicas para producir suites de test con cobertura razonable, ajustando el presupuesto de razonamiento según la complejidad.
- Refactorización guiada: con contexto largo, puede mantener en memoria varios módulos interrelacionados y proponer refactorizaciones coherentes que respeten las dependencias entre ficheros.
- Agentes de desarrollo multi-paso: integrado en un pipeline de CI/CD o en un asistente de terminal, el modelo encadena llamadas a herramientas (búsqueda, lectura, ejecución de tests) para resolver tareas de extremo a extremo.
- Documentación técnica automatizada: a partir del código y de los comentarios existentes, el modelo genera documentación de API y guías de uso, aprovechando su ventana de contexto para cubrir módulos completos.
- Análisis de bases de código heredadas: en Macs de gama alta con memoria unificada suficiente, permite explorar y resumir proyectos legacy sin depender de la nube, útil en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 32,33 GB; el runtime añade caché de conversación y buffers de trabajo, por lo que se recomienda al menos 48 GB de memoria unificada para contextos moderados y 64 GB o más para aprovechar la ventana completa de 262.144 tokens.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max y superiores). El formato MLX está diseñado específicamente para Apple Silicon; no es directamente compatible con GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs de gama alta con memoria unificada suficiente; no aplica a GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: MLX-VLM (versión 0.8.2 o superior) es el runtime indicado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 6-bit (esta ficha) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX safetensors 6-bit |
| Flint v1.1 (original) | 39,8B | ~2,5B | no disponible en la información | Apache 2.0 | safetensors |
| Otras variantes MLX de Flint v1.1 | 39,8B | ~2,5B | 262.144 | Apache 2.0 | MLX (otras precisiones) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada; al ser un modelo orientado a código, puede heredar sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de código puede producir APIs inexistentes o fragmentos que compilan pero no resuelven el problema, por lo que se recomienda validación con tests.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens es compartida entre entrada y salida, de modo que prompts muy largos reducen el espacio disponible para la respuesta; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución a Recursive; conviene revisar los términos del modelo base por si añaden condiciones adicionales.
- Caveat para producción: el formato MLX limita el despliegue a Apple Silicon; no es portable a servidores con GPUs NVIDIA sin reconversión. El modelo requiere versiones específicas de MLX-VLM (0.8.2) y un presupuesto de salida amplio (al menos 32.768 tokens) para tareas complejas, lo que incrementa el consumo de memoria y la latencia.
- La cuantización a 6 bits puede introducir una degradación ligera de precisión frente a los pesos originales, especialmente en tareas de razonamiento matemático o generación de código muy sensible.

## Enlaces

- [Modelo en Hugging Face (esta variante)](https://huggingface.co/nativ-community/flint-v1.1-6bit)
- [Modelo base original](https://huggingface.co/RecursiveSI/flint-v1.1)
- [Colección de variantes MLX de Flint v1.1](https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d)
- [Repositorio MLX-VLM](https://github.com/Neywa-Labs/mlx-vlm)
- [Nativ (plataforma)](https://runnativ.ai/)
