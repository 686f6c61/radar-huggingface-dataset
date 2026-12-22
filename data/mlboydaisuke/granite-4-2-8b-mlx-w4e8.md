# mlboydaisuke/granite-4.2-8b-MLX-w4e8

## Resumen

`mlboydaisuke/granite-4.2-8b-MLX-w4e8` es una cuantizacion en formato MLX del modelo `ibm-granite/granite-4.2-8b` de IBM, preparada por el usuario mlboydaisuke para su uso en Apple silicon a traves de la libreria `mlx-lm`. El modelo base es un transformer denso de 8.000 millones de parametros orientado a generacion de texto conversacional, y esta version reduce su huella a 5,7 GB mediante cuantizacion afina de 4 bits en el cuerpo y la cabeza de salida, con 8 bits en el embedding de tokens.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto de cuantizacion con fines de benchmark. El autor lo publica para alimentar `edge-llm-bench`, un proyecto que compara runtimes de inferencia solo cuando cada runtime almacena cuerpo, embedding y cabeza de salida con los mismos anchos de cuantizacion. Esto permite comparar MLX frente a LiteRT-LM y llama.cpp en igualdad de condiciones sobre el mismo modelo.

La licencia declarada es Apache 2.0, heredada del modelo base de IBM, lo que permite uso comercial y academico sin restricciones adicionales. La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks) es muy limitada en esta ficha, ya que la model card del autor se centra exclusivamente en el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de granite-4.2-8b; detalles internos no disponibles) |
| Parametros totales | 8B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afina de 4 bits (group_size 32) en cuerpo y cabeza de salida; 8 bits (group_size 32) en embedding de tokens; bfloat16 en tensores pequenos (81, como normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-4.2-8b`, un transformer denso de 8.000 millones de parametros. La model card de esta version no documenta la arquitectura interna, el numero de capas, las dimensiones de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se documentan datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este artefacto concreto es el esquema de cuantizacion mixta aplicado con `mlx-lm 0.32.2` mediante cuantizacion afina (affine quantization). El predicado de cuantizacion asigna 4 bits con `group_size=32` a todas las capas lineales del cuerpo y a la cabeza de salida, 8 bits con `group_size=32` al embedding de tokens, y deja en bfloat16 los tensores pequenos como las normas (81 tensores). Este esquema replica exactamente los anchos de cuantizacion de `granite-4.2-8b_int4.litertlm` (litert-community) y de `granite-4.2-8b-Q4_0-emb-Q8_0.gguf` (mlboydaisuke/edge-llm-bench-files), lo que permite comparaciones de rendimiento entre runtimes sin sesgo por diferencias de cuantizacion. El modelo se genero a partir de la revision `a7042144125ce5ae64f89610e8289647fc000b9a` del repositorio de IBM.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas: el autor verifico que respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica con `mlx-lm 0.32.2` sobre CPU Linux x86_64.
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Benchmark de runtimes en Apple silicon: el proposito declarado del artefacto es servir como entrada en `edge-llm-bench` para comparar MLX frente a LiteRT-LM y llama.cpp sobre el mismo modelo con anchos de cuantizacion identicos. Se ejecuta con `mlx_lm.generate` y permite medir latencia y throughput de forma comparable.
- Inferencia local en Mac con memoria unificada: con 5,7 GB de repo, el modelo cabe en Macs de 16 GB de RAM unificada o superiores, lo que permite ejecutar un modelo de 8B en local sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: el pipeline `text-generation` con tag `conversational` permite integrarlo en scripts de chat multi-turno mediante `mlx-lm` para pruebas de concepto sin coste de API.
- Evaluacion de calidad tras cuantizacion: al ser una cuantizacion w4e8, sirve para medir la degradacion de calidad respecto al modelo original de IBM en tareas de generacion de texto.
- Validacion funcional en entornos Linux x86_64: el autor documento que el modelo responde correctamente en CPU Linux con `mlx-lm 0.32.2`, lo que permite usarlo en pipelines de CI para comprobaciones basicas de funcionamiento.
- Investigacion sobre cuantizacion mixta: el esquema 4 bits en cuerpo, 8 bits en embedding y bfloat16 en normas es un caso de estudio replicable para investigar el impacto de distintos anchos por tipo de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional basica: cuatro preguntas cortas respondidas correctamente con `mlx-lm 0.32.2` en CPU Linux x86_64. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 5,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada o RAM mas overhead de ejecucion (aproximadamente 6-7 GB en la practica).
- GPU recomendadas: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte optimizado para GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 16 GB o mas. En GPU NVIDIA consumer no aplica directamente porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 documentada), con el comando `mlx_lm.generate --model mlboydaisuke/granite-4.2-8b-MLX-w4e8 --prompt "Hello" --max-tokens 256`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| mlboydaisuke/granite-4.2-8b-MLX-w4e8 | 8B | No disponible | 4 bits cuerpo / 8 bits embedding | Apache 2.0 | MLX |
| litert-community/granite-4.2-8b (int4.litertlm) | 8B | No disponible | 4 bits cuerpo / 8 bits embedding | Apache 2.0 | LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (Q4_0-emb-Q8_0.gguf) | 8B | No disponible | 4 bits cuerpo / 8 bits embedding | Apache 2.0 | llama.cpp |
| ibm-granite/granite-4.2-8b (original) | 8B | No disponible | bfloat16 (sin cuantizar) | Apache 2.0 | Multiples |

Los tres primeros son cuantizaciones del mismo modelo base con anchos de cuantizacion identicos, disenadas para comparar runtimes. El original de IBM es la referencia sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser una cuantizacion de 4 bits, es esperable cierta degradacion respecto al modelo original, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: no disponibles; el campo de idiomas no esta poblado y la longitud de contexto no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial y academico sin restricciones. La model card senala que el repositorio fuente no tenia archivo de licencia, pero su README afirma que todos los modelos Granite se publican bajo Apache 2.0; el archivo LICENSE incluido es el texto estandar de Apache 2.0.
- Caveat de produccion: es un artefacto de benchmark con 36 descargas y 0 likes, creado y actualizado el 21 de diciembre de 2026. No hay garantia de mantenimiento ni de calidad verificada mas alla de la comprobacion funcional basica del autor.
- Dependencia de version: el autor documenta `mlx-lm==0.32.2`; versiones distintas pueden no cargar el modelo correctamente.
- Plataforma: el formato MLX esta orientado a Apple silicon; el uso en otras plataformas no esta garantizado, aunque el autor reporto una prueba funcional en CPU Linux x86_64.
- El recuento de parametros de 8B proviene del nombre del modelo base y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w4e8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Cuantizacion LiteRT comparable: https://huggingface.co/litert-community/granite-4.2-8b
- Ficheros GGUF comparables: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia Apache 2.0: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w4e8/blob/main/LICENSE
