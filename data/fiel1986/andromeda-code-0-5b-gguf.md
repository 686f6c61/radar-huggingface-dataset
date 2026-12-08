# fiel1986/Andromeda-Code-0.5B-GGUF

## Resumen

Andromeda-Code-0.5B-GGUF es la versión cuantizada en formato GGUF del modelo Andromeda-Code-0.5B, un modelo de lenguaje de 494 millones de parámetros especializado en generación de código Python. Lo desarrolla el usuario fiel1986 y se obtiene mediante destilación de respuestas desde deepseek-ai/deepseek-coder-1.3b-instruct (profesor) hacia Qwen/Qwen2.5-0.5B-Instruct (estudiante). El resultado es un modelo compacto pensado para ejecutarse en local, incluso en hardware sin GPU.

La relevancia de esta ficha radica en su orientación a entornos con recursos limitados: el archivo Q4_K_M ocupa aproximadamente 374 MB y está pensado para correr offline en PC convencionales, portátiles o Raspberry Pi. La licencia Apache 2.0 facilita su integración en proyectos comerciales y de investigación sin restricciones de uso adicionales.

El modelo cubre los idiomas castellano e inglés, emplea una arquitectura transformer derivada de Qwen2.5 y se distribuye en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. No se trata de un modelo de propósito general, sino de una herramienta acotada a la generación y asistencia en código Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (6.35 BPW) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct como estudiante y se entrena mediante destilación de respuestas (response distillation) más ajuste supervisado (SFT) durante 3 épocas con una tasa de aprendizaje de 2e-5. El profesor es deepseek-coder-1.3b-instruct, un modelo especializado en código. El dataset de destilación combina HumanEval (164 ejemplos) y MBPP (1000 ejemplos), lo que orienta el entrenamiento hacia tareas de generación y completado de funciones Python.

La arquitectura subyacente es la de Qwen2.5, un transformer decoder-only con atención causal estándar. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o mecanismos híbridos. La cuantización Q4_K_M aplicada en esta versión reduce el peso a unos 374 MB manteniendo 6.35 bits por peso, un compromiso habitual entre tamaño y calidad para modelos pequeños.

## Capacidades

- Generación de texto y código, con especialización en Python.
- Completado y generación de funciones a partir de descripciones en lenguaje natural.
- Conversación multi-turno (etiqueta conversational en el repo).
- Soporte de los idiomas castellano e inglés.
- Ejecución offline en CPU mediante llama.cpp, Ollama o LM Studio.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia de código en local sin conexión: el modelo puede generar fragmentos de Python y completar funciones en un portátil o Raspberry Pi, sin depender de servicios en la nube, gracias a su tamaño reducido y formato GGUF.
- Autocompletado en editores ligeros: integrado mediante llama.cpp u Ollama, sirve para sugerir líneas o bloques de código en entornos con recursos limitados donde no cabe un modelo mayor.
- Enseñanza de programación: permite a estudiantes practicar con un asistente de código que corre en su propio equipo, con coste cero y sin enviar datos a terceros.
- Prototipado rápido de scripts: útil para generar esqueletos de funciones Python y pequeños utilitarios durante fases iniciales de desarrollo.
- Pruebas de pipelines de inferencia local: sirve como modelo de referencia para validar despliegues con llama.cpp, Ollama o LM Studio antes de escalar a modelos mayores.
- Filtrado y generación de ejemplos sintéticos: puede producir variantes de ejercicios de programación en castellano e inglés para conjuntos de datos de entrenamiento o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M; el archivo pesa aproximadamente 374 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Andromeda-Code-0.5B-GGUF | 494 M | no disponible | apache-2.0 | GGUF | Destilado de deepseek-coder-1.3b sobre Qwen2.5-0.5B |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible | apache-2.0 | safetensors, GGUF | Modelo base del estudiante, propósito general |
| deepseek-coder-1.3b-instruct | 1.3 B | no disponible | no disponible | safetensors | Profesor del proceso de destilación |

## Limitaciones y advertencias

- Modelo muy pequeño (494 M de parámetros): la calidad del código generado será inferior a la de modelos de mayor tamaño, especialmente en tareas complejas o de razonamiento prolongado.
- Riesgo elevado de alucinación en APIs, librerías y sintaxis poco frecuentes.
- Entrenado principalmente sobre HumanEval y MBPP, ambos centrados en Python; su rendimiento en otros lenguajes de programación probablemente sea limitado.
- No se documenta la longitud de contexto soportada; conviene asumir ventanas cortas y evitar prompts largos.
- Idiomas limitados a castellano e inglés; el soporte multilingüe más allá de estos dos no está garantizado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el profesor pueden tener condiciones propias que conviene revisar antes de un despliegue en producción.
- No dispone de tool calling ni capacidades de agente; no es adecuado para flujos automatizados que requieran invocar funciones externas.

## Enlaces

- Modelo GGUF: https://huggingface.co/fiel1986/Andromeda-Code-0.5B-GGUF
- Modelo base: https://huggingface.co/fiel1986/Andromeda-Code-0.5B
- Modelo profesor: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
- Modelo estudiante: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
