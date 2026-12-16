# luluw/Nanbeige4.3-3B-en-64k-trim

## Resumen

Nanbeige4.3-3B-en-64k-trim es una variante podada del vocabulario de Nanbeige4.3-3B, un modelo de lenguaje compacto de 3.551.665.152 parametros (~3,55 B) desarrollado originalmente por Nanbeige y adaptado por el usuario luluw. La modificacion consiste en reducir el tokenizador byte-level BPE de 166.107 a 65.536 tokens, eliminando 618.135.552 parametros (~14,8 %) correspondientes a filas de la matriz de embeddings y de la LM head, sin reentrenamiento: las filas restantes se copian tal cual y el resto de pesos permanece intacto. El modelo base emplea una arquitectura Looped Transformer con unos 3B de parametros no-embedding y esta orientado a tareas agenticas (codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento).

La relevancia de esta version radica en que reduce el tamano del repo a 7,1 GB y el coste de inferencia asociado al vocabulario, manteniendo una cobertura de tokens del 99,9 % en ingles y del 100 % en los corpus de codigo, matematicas y chat evaluados por el autor. El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y soporte de transformers, y esta especializado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3.551.665.152 (~3,55 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k (segun el nombre del modelo; no se detalla en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del tokenizador y del podado:

| Propiedad | Modelo original | Esta version |
|---|---|---|
| Vocabulario del tokenizador | 166.107 tokens | 65.536 tokens |
| Parametros totales | 4.169.800.704 | 3.551.665.152 |
| Parametros eliminados | — | 618.135.552 (~618 M) |
| Reduccion de parametros | — | ~14,8 % |
| Pesos de embeddings | originales | podados (filas copiadas, sin reentrenamiento) |
| Pesos de LM head | originales | podados (filas copiadas, sin reentrenamiento) |
| Resto de pesos | sin cambios | sin cambios |
| Tipo de tokenizador | byte-level BPE | BPE byte-level podado (vocabulario + merges) |
| Tokens especiales / de chat | originales | todos preservados |
| Plantilla de chat | original | sin cambios |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer con aproximadamente 3B de parametros no-embedding. Para alcanzar el rendimiento de un modelo de 3B, el entrenamiento introduce una etapa de On-Policy Distillation (OPD) desde Nanbeige4.3-33B situada entre el SFT y el RL. La OPD combina dos componentes: una curacion de datos consciente de capacidades (segmentacion de trayectorias multi-turno en fronteras de turno del asistente, mezcla de formatos de contexto con y sin thinking, sobremuestreo de casos de recuperacion de errores y turnos estructurales criticos como planificacion, resumen y finalizacion, con filtrado por un juez que retiene historiales donde el profesor destaca y el alumno falla) y un objetivo de OPD ponderado por recompensa (ventajas reverse-KL a nivel de token desde el profesor congelado de 33B mas pesos de respuesta normalizados por lote obtenidos de juicios por pares contra la referencia cacheada del profesor).

Esta variante concreta (Nanbeige4.3-3B-en-64k-trim) no reentrena el modelo: aplica un podado del vocabulario del tokenizador y recorta las filas correspondientes de embeddings y LM head. El autor reporta una cobertura de tokens del 99,9 % en ingles y del 100 % en los corpus de codigo Python, codigo multi-lenguaje, instrucciones de codigo, razonamiento de codigo, stack de codigo, codigo local, matematicas MetaMath, matematicas OpenR1 y chat. Los datasets listados en la model card incluyen lbourdois/fineweb-2-trimming, codeparrot/codeparrot-clean, ise-uiuc/Magicoder-OSS-Instruct-75K, m-a-p/CodeFeedback-Filtered-Instruction, nvidia/OpenCodeReasoning, meta-math/MetaMathQA y open-r1/OpenR1-Math-220k.

## Capacidades

- Generacion de texto en ingles con modo thinking y modo non-thinking (enable_thinking=False) para interaccion de baja latencia.
- Razonamiento y resolucion de problemas de largo horizonte, con mejoras reportadas en benchmarks agenticos como DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2.
- Generacion y razonamiento de codigo en multiples lenguajes, con datos de entrenamiento especificos de codigo e instrucciones de codigo.
- Matematicas, con entrenamiento sobre MetaMathQA y OpenR1-Math-220k.
- Soporte de tool calling y uso de herramientas, orientado a flujos agenticos multi-paso.
- Capacidad agentica end-to-end con generalizacion entre distintos harness (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Conversacion multi-turno con plantilla de chat preservada del modelo original.
- Capacidades multilingues limitadas al ingles (etiqueta de idioma: en).

## Casos de uso

- Asistentes de codigo en local: el modelo puede integrarse en editores o CLI agenticas (estilo Claude Code o CodeBuddy Code) para generar, revisar y corregir codigo con tool calling, aprovechando su entrenamiento en Magicoder, CodeFeedback y OpenCodeReasoning y su ventana de 64k para manejar repositorios grandes.
- Automatizacion de tareas de oficina: generacion de documentos, resumenes y flujos estructurados en ingles, con el modo non-thinking para respuestas rapidas en entornos interactivos.
- Investigacion profunda asistida: pipelines de busqueda y sintesis multi-paso donde el modelo planifica, invoca herramientas y resume resultados, apoyandose en su rendimiento reportado en benchmarks de deep research.
- Agentes de terminal y DevOps: ejecucion de tareas de larga duracion en entornos de linea de comandos (Terminal-Bench), con recuperacion de errores de herramientas gracias al sobremuestreo de casos de fallo durante la OPD.
- Razonamiento matematico y resolucion de problemas: uso en tutoria o generacion de soluciones paso a paso en ingles, con datos de MetaMathQA y OpenR1-Math-220k.
- Despliegue en hardware consumer: al reducir el vocabulario a 65.536 tokens y el total a ~3,55 B, el modelo es adecuado para inferencia local en GPU de gama alta consumer, con menor huella de memoria en embeddings y LM head.
- Evaluacion de tecnicas de podado de vocabulario: util como caso de estudio reproducible para investigadores que comparan el impacto del recorte de vocabulario en modelos compactos.

## Benchmarks y rendimiento

La model card del modelo base reporta que Nanbeige4.3-3B supera a todas las lineas base de <=4B en 41 benchmarks y lidera en terminos globales frente a modelos de 9B y 15B, con mejoras en DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2, y primer puesto en todas las combinaciones benchmark-harness evaluadas. Sin embargo, no se proporcionan cifras numericas concretas en la informacion disponible, y esta variante podada no incluye resultados de benchmarks propios.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~3,55 B de parametros, en FP16/BF16 se situaria en torno a 7-8 GB de pesos mas overhead de contexto, y en cuantizacion de 4 bits en torno a 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en GPU consumer de gama alta (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en GPU con 8 GB o mas en cuantizacion, aunque el autor no lo confirma.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM, llama.cpp, Ollama o TGI si se generan pesos GGUF o se usa el formato safetensors; el autor solo declara transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-en-64k-trim (este) | ~3,55 B | 64k (segun nombre) | Apache 2.0 | Vocabulario podado a 65.536 tokens, solo ingles |
| Nanbeige4.3-3B (base) | 4,17 B | no disponible | Apache 2.0 | Vocabulario original de 166.107 tokens, modelo completo |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | Modelo profesor usado en la OPD |

No se dispone de datos de rendimiento numerico para comparar directamente con alternativas de la misma categoria; la model card del base afirma superioridad frente a lineas base de <=4B y modelos de 9B-15B, pero sin cifras en la informacion proporcionada.

## Limitaciones y advertencias

- El podado del vocabulario reduce la cobertura en idiomas distintos del ingles; el modelo esta etiquetado exclusivamente como ingles.
- La cobertura reportada del 99,9 % en ingles implica que aproximadamente un 0,1 % de tokens podria no estar representado, con posible degradacion en textos atipicos o dominios muy especificos.
- Al no reentrenarse tras el podado, los embeddings y la LM head recortados pueden introducir ligeras diferencias de comportamiento frente al modelo original.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y razonamiento de largo horizonte.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; debe conservarse la licencia y el aviso de modificacion.
- El modelo depende de codigo personalizado (custom_code) en transformers, lo que puede requerir versiones especificas de la libreria.
- No se han publicado benchmarks de esta variante podada, por lo que el impacto real del recorte en rendimiento no esta cuantificado.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/luluw/Nanbeige4.3-3B-en-64k-trim
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
