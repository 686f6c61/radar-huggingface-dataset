# ambitionmagician/drbrentallenjensen-computer-architecture

## Resumen

`ambitionmagician/drbrentallenjensen-computer-architecture` es un modelo especializado en arquitectura de computadores, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de SmolLM3-3B-Base de Hugging Face TB, al que se incorpora un adaptador especializado fusionado y se cuantiza a GGUF Q4_K_M (unos 1,9 GB), según indica su model card.

El objetivo es ofrecer respuestas concretas sobre jerarquías de caché y coherencia, segmentación de pipelines y peligros (hazards), ejecución superescalar fuera de orden, predicción de saltos, memoria virtual y TLBs, ancho de banda y latencia de memoria, SIMD, nociones básicas de GPU e interconexiones. La propuesta es deliberadamente local y offline: se ejecuta en CPU con llama.cpp u Ollama, sin nube ni cuenta, por lo que encaja en estudio, repaso de asignaturas y preparación de entrevistas.

Su relevancia es limitada pero clara: es un ejemplo de fine-tuning pequeño y verificable (6.000 pares de entrenamiento, examen sellado con mejora de F1) que demuestra cómo un modelo de 3B puede especializarse en un dominio técnico concreto a coste mínimo de despliegue. No es un modelo de propósito general ni competitivo en benchmarks abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Llama (heredada de SmolLM3-3B-Base), adaptador especializado fusionado, cuantización GGUF |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF; segun el aviso de entrenamiento, no se listan otras cuantizaciones en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer denso de 3.075.098.624 parámetros, y añade un adaptador de especialización en arquitectura de computadores que se fusiona en el modelo base antes de cuantizar a GGUF Q4_K_M. La librería declarada es `gguf` y la etiqueta de relación con el modelo base es `quantized`.

El aviso de entrenamiento registra 6.000 pares de preguntas y respuestas de entrenamiento y 320 de validación, 750/750 pasos y una pérdida final de entrenamiento de 0,316. El autor indica que el entrenamiento completó un examen sellado de 160 preguntas de arquitectura de computadores, con una mejora de F1 sobre conjuntos de tokens de 0,2394 (base) a 0,3395 (ajustado), un delta de +0,1001, frente a un umbral establecido de +0,05. El propio autor advierte que la mejora demuestra aprendizaje en esa distribución sintética, no dominio real de la materia, y que no hubo fuga literal (0/0) y la similitud Jaccard máxima de 4-gramas de prompt fue 0,12. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre temas de arquitectura de computadores: jerarquías de caché y coherencia, segmentación y hazards, ejecución superescalar y fuera de orden, predicción de saltos, memoria virtual y TLBs, ancho de banda y latencia de memoria, SIMD e introducción a GPU.
- Explicación didáctica, comparación entre alternativas de diseño y resolución de ejemplos guiados (según la model card).
- Generación de preguntas tipo examen o repaso (función de "study partner" descrita por el autor).
- Ejecución offline en CPU con llama.cpp u Ollama mediante formato de prompt `### Instruction:` / `### Response:`.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline `text-generation`.
- No se documentan capacidades de tool calling, function calling, agentes, multimodalidad, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Repaso académico de asignaturas de arquitectura de computadores: el modelo puede explicar un concepto (por ejemplo, coherencia de caché MESI) y comparar opciones; su formato didáctico y su tamaño permiten ejecutarlo sin nube en un portátil.
- Preparación de entrevistas técnicas y oposiciones: generar preguntas de examen sobre pipelining, predicción de saltos o jerarquía de memoria, y comprobar la calidad de las propias respuestas antes de la prueba.
- Estudio sin conexión en contextos sin red: al ejecutarse en CPU con llama.cpp u Ollama, sirve en avión, aula sin Wi-Fi o campo, con una sola descarga de 1,9 GB.
- Primer borrador de preguntas técnicas para una reunión con un ingeniero de sistemas: obtener formulaciones concretas sobre memoria virtual, TLBs o interconexiones antes de una consulta con un especialista.
- Material complementario de docencia en asignaturas de sistemas: generar ejemplos resueltos y comparativas conceptuales (por ejemplo, superescalar fuera de orden frente a pipe in-order) como punto de partida para apuntes.
- Evaluación de pedagogía de modelos pequeños especializados: investigadores pueden replicar el protocolo de examen sellado del autor (160 preguntas, F1 sobre tokens) para medir el efecto de la especialización en dominios concretos.
- Asistente de búsqueda y aclaración de terminología: obtener una definición inicial de SIMD, TLB o interconexión antes de acudir a especificaciones primarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el examen sellado del propio autor:

| Evaluación | Base | Ajustado | Delta |
|---|---|---|---|
| Examen sellado de arquitectura de computadores (160 preguntas), F1 sobre conjuntos de tokens | 0,2394 | 0,3395 | +0,1001 (umbral +0,05) |

El autor indica que la mejora corresponde a la distribución sintética de entrenamiento y no a dominio real de la materia.

## Requisitos de hardware

- Tamaño de pesos: Q4_K_M de unos 1,9 GB en el repositorio; parámetros completos de 3,08B, lo que sitúa la carga en memoria típicamente en 2-3 GB incluyendo buffers de contexto en ggml/llama.cpp.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y en portátiles con GPU integrada o incluso solo CPU, según el propio diseño del modelo (etiqueta `cpu` y ejecución offline descrita).
- GPUs de数据中心 como A100, H100 o L40S son innecesarias para este tamaño; podrían ejecutarlo, pero no es su objetivo.
- Despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-computer-architecture`) y cualquier runner compatible con GGUF; también vLLM o TGI si se dispone de un GGUF convertible, aunque el formato publicado es GGUF.
- Latencia y throughput: no disponibles. El autor usa `-n 256 --temp 0.7` como parámetros orientativos, sin medir velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-computer-architecture | 3,08B | no disponible | Apache-2.0 | Arquitectura de computadores (en) | GGUF, Ollama, HF |
| HuggingFaceTB/SmolLM3-3B-Base | 3,08B | no disponible | Apache-2.0 | Propósito general, base sin instrucciones | HF |
| SmolLM3-3B (versión entrenada con instrucciones) | 3,08B | no disponible | Apache-2.0 | Propósito general | HF |
| Qwen2.5-3B-Instruct | 3,1B (aprox., no confirmado aquí) | no disponible | Apache-2.0 | Propósito general multilingüe | HF |

La comparativa directa con otras alternativas especializadas en arquitectura de computadores no está disponible en la información proporcionada. Frente a modelos de 3B generalistas, la ventaja declarada es el ajuste a un dominio concreto y el empaquetado GGUF listo para CPU/Ollama; la desventaja es que el dominio de evaluación es sintético y el idioma es solo inglés.

## Limitaciones y advertencias

- El propio autor indica que es un "small demo model" que puede ser fluido e incorrecto; recomienda verificar cualquier afirmación crítica con fuentes primarias.
- La mejora medida (F1 +0,1001) corresponde a un examen sintético de 160 preguntas; no demuestra dominio real de la materia.
- Solo inglés; no se documentan capacidades multilingües.
- Sesgos: no se documentan análisis de sesgos; al estar entrenado sobre Q&A sintéticos, puede reflejar simplificaciones de ese corpus.
- Riesgo de alucinación relevante en detalles de especificaciones de hardware, versiones de ISA o cifras de rendimiento; no debe usarse para decisiones de diseño, compra o evaluación de equipos sin datasheets y benchmarks sobre la carga objetivo.
- No se documenta longitud de contexto, cuantizaciones distintas a Q4_K_M, ni soporte de tool calling o agentes.
- Licencia Apache-2.0: permite uso comercial con las condiciones habituales (mantenimiento de avisos); no se indican restricciones adicionales.
- El repositorio tiene pocas descargas (23) y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-computer-architecture
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-computer-architecture
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
