# mlboydaisuke/granite-4.2-8b-MLX-w8

## Resumen

`mlboydaisuke/granite-4.2-8b-MLX-w8` es una cuantizacion en 8 bits del modelo `ibm-granite/granite-4.2-8b` de IBM, convertida al formato MLX para su ejecucion sobre silicio de Apple mediante la libreria `mlx-lm`. No es un modelo nuevo, sino una version empaquetada del modelo base de 8.000 millones de parametros, pensada para comparar runtimes dentro del proyecto `edge-llm-bench`.

La relevancia de esta variante radica en su criterio de cuantizacion: el cuerpo del modelo, el embedding de tokens y la cabeza de salida se almacenan todos a 8 bits, con un group size de 32, lo que permite comparar su rendimiento con el archivo `granite-4.2-8b-Q8_0.gguf` de la familia GGUF oficial de IBM en igualdad de condiciones. Los tensores pequenos, como las normas (81 en total), se mantienen en bfloat16.

Es un artefacto experimental de un autor individual, con 73 descargas y sin likes en el momento de la consulta, publicado el 22 de diciembre de 2026. Su utilidad principal es servir de referencia en pruebas de runtime, no como distribucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ibm-granite/granite-4.2-8b`; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el nombre indica 8b, pero el recuento de parametros no esta verificado) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina con group size 32 en todas las capas lineales, embedding de tokens y cabeza de salida; tensores pequenos (normas) en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura ni el entrenamiento del modelo base; solo documenta el proceso de conversion. El modelo base es `ibm-granite/granite-4.2-8b`, de IBM, del que no se proporcionan detalles de arquitectura (transformer, MoE, hibrido), composicion del dataset, numero de tokens de entrenamiento ni tecnicas de alineacion como RLHF o DPO.

El proceso de cuantizacion si esta documentado: se descargo la revision `a7042144125ce5ae64f89610e8289647fc000b9a` del modelo base y se convirtio con `mlx_lm.convert` de `mlx-lm==0.32.2` usando cuantizacion afina con `q_bits=8` y `q_group_size=32`, aplicando un predicado que cuantiza todo modulo con el metodo `to_quantized`. El resultado son 9,9 GB de repositorio. Segun el autor, las anchuras de cuantizacion coinciden con las del archivo `granite-4.2-8b-Q8_0.gguf` de `ibm-granite/granite-4.2-8b-GGUF`, lo que habilita comparaciones entre runtimes.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento, codigo, matematicas y vision: no disponible (no se detallan en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidad especial: el autor reporta una comprobacion funcional en la que el modelo respondio correctamente a cuatro preguntas cortas ejecutado con `mlx-lm 0.32.2` sobre una CPU Linux x86_64.

## Casos de uso

- Comparacion de runtimes en Apple Silicon: el proposito declarado del repositorio es servir de entrada en `edge-llm-bench`, que solo compara runtimes cuando cada uno almacena cuerpo, embedding y cabeza a la misma anchura de cuantizacion. Esta variante cumple esa condicion frente al GGUF Q8_0.
- Pruebas de inferencia local en Mac: con `mlx-lm` se puede cargar el modelo y generar hasta 256 tokens con una linea de comandos, adecuado para validar flujos de desarrollo en portatiles y equipos de escritorio con chip M.
- Prototipado de aplicaciones de texto conversacional en local: el tag `conversational` y el pipeline `text-generation` lo orientan a chatbots simples sin salida a red, con la licencia Apache 2.0 permitiendo uso comercial.
- Evaluacion de la degradacion por cuantizacion: al fijar las anchuras en 8 bits, se puede medir la perdida de calidad frente al modelo base en tareas cortas, como la prueba de cuatro preguntas documentada.
- Integracion en pipelines de experimentacion de IBM Granite: sirve como checkpoint de referencia en formato MLX dentro de una flota de variantes del mismo modelo base.
- Despliegue en entornos Linux x86_64 sin GPU: el autor verifico el funcionamiento en una CPU Linux con `mlx-lm 0.32.2`, lo que permite usarlo como banco de pruebas de baja infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento cualitativo es la comprobacion funcional del autor: cuatro preguntas cortas respondidas correctamente con `mlx-lm 0.32.2` en CPU Linux x86_64.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 9,9 GB en disco y el autor advierte que el recuento de parametros del alcance no esta verificado.
- GPU recomendadas: el formato MLX esta orientado a silicio de Apple (chips de la serie M); no se documentan GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible (no se indican modelos concretos).
- Opciones de despliegue: `mlx-lm==0.32.2` en Apple Silicon; tambien funciona en CPU Linux x86_64 segun la verificacion del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-8b-MLX-w8` | no disponible (nombre indica 8b) | no disponible | 8 bits, grupo 32 | Apache 2.0 | safetensors MLX |
| `ibm-granite/granite-4.2-8b` (modelo base) | no disponible | no disponible | pesos originales | Apache 2.0 | no disponible |
| `granite-4.2-8b-Q8_0.gguf` | no disponible | no disponible | Q8_0 | Apache 2.0 | GGUF |

La comparativa se limita a la misma familia; no se dispone de datos de rendimiento ni de contexto para modelos de otra procedencia.

## Limitaciones y advertencias

- Artefacto no oficial: lo publica un autor individual (`mlboydaisuke`) a partir del modelo de IBM, sin verificar por el equipo de Granite.
- Recuento de parametros no verificado: la propia plataforma advierte que el alcance del recuento no es fiable, por lo que no deben inferirse tamanos de pesos ni de VRAM a partir de el.
- Sin datos de benchmarks ni de idiomas: no se puede asegurar el comportamiento multilingue ni el rendimiento en tareas especificas sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no hay informacion sobre mitigaciones en esta variante.
- Restricciones de licencia: la model card senala que el repositorio original no incluye archivo de licencia y que su README afirma que todos los modelos Granite se liberan bajo Apache 2.0. El archivo `LICENSE` de este repositorio es el texto estandar de Apache 2.0, pero la procedencia de la licencia depende de esa afirmacion del README original.
- Sensory: la cuantizacion a 8 bits introduce perdida frente al modelo base; no se documenta la magnitud.
- Formato no portable: al ser MLX, no es directamente utilizable en ecosistemas que esperan GGUF o safetensors de transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- GGUF oficial de la familia: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Proyecto de benchmarking: https://github.com/john-rocky/edge-llm-bench
- Licencia del repositorio: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w8/blob/main/LICENSE
