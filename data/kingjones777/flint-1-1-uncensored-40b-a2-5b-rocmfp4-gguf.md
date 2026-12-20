# kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF

## Resumen
Flint 1.1 Uncensored 40B-A2.5B es una cuantización GGUF en formato ROCmFP4 del modelo base RecursiveSI/flint-v1.1, publicada por el usuario kingjones777. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 39.785 millones de parámetros totales y unos 2.500 millones de parámetros activos, lo que da nombre al sufijo A2.5B. La cuantización está optimizada para hardware AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con ROCm 7.2.4, y el repositorio ocupa 23,4 GB.

La peculiaridad principal de esta variante es que incorpora un adaptador LoRA de eliminación de la dirección de rechazo (refusal-direction removal) desarrollado por AtomicChat, fusionado con fuerza 1.0 durante el proceso de cuantización. Según la model card, el resultado es un modelo que responde a peticiones que el original rechaza, manteniendo la coherencia en pruebas reducidas. El autor lo marca explícitamente como experimental.

Es relevante ahora porque ofrece una combinación poco común: un MoE de 40B con decodificación especulativa (drafter Flint DFlash2) ejecutándose íntegramente en un sistema AMD Strix Halo con 128 GiB de memoria unificada, alcanzando 3.272 tok/s de prompt processing y 85,1 tok/s de generación en las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según etiquetas del repo |
| Parametros totales | 39.785.299.488 (aproximadamente 39,8B) |
| Parametros activos | Aproximadamente 2,5B (sufijo A2.5B) |
| Longitud de contexto | 65.536 tokens (según el comando de ejemplo de la model card) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits, doble escala) para expertos; Q8_0 para embedding, output, atención, capas 0-1 y expertos compartidos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variante ROCmFP4, orientada a gfx1151) |

## Arquitectura y entrenamiento
El modelo base es RecursiveSI/flint-v1.1, un transformer de mezcla de expertos con aproximadamente 39,8B de parámetros totales y unos 2,5B activos por token. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es doble. Por un lado, la cuantización COHERENT-PAS con receta ROCmFP4, que aplica 4,5 bits con doble escala a los expertos enrutados y mantiene en Q8_0 las capas críticas (atención, embeddings, capas 0-1 y expertos compartidos) mediante reglas explícitas de protección. Por otro, la fusión del adaptador LoRA de AtomicChat, que realiza una eliminación de rango 1 de la dirección de rechazo en 146 puntos que escriben en el flujo residual (salida de atención, proyecciones down de expertos densos y compartidos, proyecciones down de cada experto enrutado y el embedding de tokens). El modelo emplea además decodificación especulativa con el drafter Flint DFlash2 (Q8_0) y política de borrador fija de 3 tokens.

## Capacidades
- Generación de texto conversacional con etiquetas think para razonamiento extendido.
- Razonamiento matemático y resolución de problemas (etiquetado como "coding" y "agent" en el repo).
- Generación de código y asistencia en tareas de programación.
- Soporte de agentes y razonamiento multi-paso, según las etiquetas del repositorio.
- Respuestas a peticiones que el modelo base rechaza (abliteración experimental de la dirección de rechazo).
- Decodificación especulativa con drafter externo Flint DFlash2 para acelerar la generación.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso
- Asistencia de programación local en estaciones de trabajo AMD Strix Halo: el modelo cabe en los 128 GiB de memoria unificada del Ryzen AI Max+ 395 y, con el drafter DFlash2, genera a 85 tok/s, lo que permite ciclos de edición de código interactivos sin depender de la nube.
- Agentes autónomos de múltiples pasos: la ventana de 65.536 tokens y las etiquetas "agent" y "coding" lo hacen adecuado para tareas que requieren mantener contexto extenso de herramientas y resultados intermedios.
- Procesamiento de documentos largos en local: los 65.536 tokens de contexto permiten analizar informes, contratos o bases de código completas en una sola pasada, con prompt processing de 3.272 tok/s en el hardware de referencia.
- Investigación sobre alineación y seguridad: al ser una variante con eliminación de la dirección de rechazo, resulta útil para estudiar el comportamiento de modelos abliterados frente al original, comparando respuestas sobre el mismo conjunto de prompts.
- Evaluación de cuantizaciones ROCmFP4: el repositorio documenta la receta completa (reglas Q8_0, comando de cuantización, hashes), por lo que sirve como referencia reproducible para validar el impacto de la cuantización en calidad y rendimiento.
- Despliegue de un MoE grande en hardware de consumo profesional: con ROCm y Super Roc 0.26.6, el modelo se sirve con receta ajustada y decodificación especulativa, ofreciendo una alternativa local a modelos de tamaño similar en GPU de datacenter.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son mediciones propias del autor en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB) con Super Roc 0.26.6:

| Prueba | Flint 1.1 | Flint 1.1 Uncensored |
|---|---:|---:|
| 12 peticiones levemente rechazadas (greedy, 1.024 tokens) | 1 rechazada | 0 rechazadas |
| 30 preguntas ordinarias (10 matemáticas, 10 código, 10 hechos; thinking activado, greedy, 3.072 tokens): respuestas degeneradas / bucles de razonamiento / límite de tokens / razonamiento sin cerrar | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Prompt processing, prompt de 2.020 tokens (tok/s, mediana de 3) | 3.318,1 | 3.271,9 |
| Generación, 256 tokens (tok/s, mediana de 3, drafter activado) | 80,4 | 85,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el archivo GGUF ocupa 23,43 GB; con contexto de 65.536 tokens y caché KV en Q8_0, se necesita memoria adicional. El autor lo ejecuta en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con ROCm 7.2.4, que es el hardware de referencia y para el que están optimizados los kernels ROCmFP4. No hay datos de rendimiento en GPU de datacenter (A100, H100) ni en RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? El tamaño del archivo (23,43 GB) supera la VRAM de una RTX 4090 (24 GB) una vez añadida la caché KV para contexto largo; no hay datos publicados de ejecución en consumer GPU NVIDIA.
- Opciones de despliegue: Super Roc 0.26.6 o posterior (archivo Linux o imagen de contenedor), con soporte de decodificación especulativa mediante el drafter Flint-DFlash2-Q8_0.gguf. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 3.272 tok/s de prompt processing (prompt de 2.020 tokens) y 85,1 tok/s de generación con drafter activado, medidos en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 Uncensored 40B-A2.5B ROCmFP4 (este) | ~39,8B totales / ~2,5B activos | 65.536 | 3.272 tok/s prompt, 85,1 tok/s generación en Strix Halo | Apache-2.0 | GGUF ROCmFP4 |
| RecursiveSI/flint-v1.1 (base) | ~39,8B totales / ~2,5B activos | No disponible | Prompt processing 3.318,1 tok/s, generación 80,4 tok/s (mismo hardware) | Apache-2.0 | GGUF BF16 y otras |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | ~39,8B totales / ~2,5B activos | No disponible | No disponible | Apache-2.0 | GGUF (incluye Q4_K_M) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Modelo marcado como experimental por AtomicChat: la edición de eliminación de rechazo no ha pasado sus puertas de publicación completas. Las comprobaciones del autor son reducidas (12 peticiones rechazadas y 30 preguntas ordinarias).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el comportamiento en dominios fuera de las pruebas realizadas es desconocido.
- La abliteración cambia las respuestas del modelo: en 12 prompts greedy fijos, todas las respuestas difieren en redacción respecto al original. Esto puede afectar a la calidad en tareas sensibles.
- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso que haga de él.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo hereda la licencia del base y del adaptador; conviene revisar las condiciones de los componentes de terceros.
- Dependencia de hardware y software específicos: los kernels ROCmFP4 están orientados a gfx1151 (Strix Halo) y requieren Super Roc 0.26.6 o posterior; el rendimiento en otras plataformas no está documentado.
- La decodificación especulativa requiere el drafter Flint-DFlash2-Q8_0.gguf; sin él, el rendimiento de generación será menor (no se publica la cifra sin drafter).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Adaptador de eliminación de rechazo (AtomicChat): https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Drafter Flint DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Repositorio de Super Roc (releases): https://github.com/kingjones30/superroc/releases
- Cuantización ROCmFP4 original de Flint 1.1: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
