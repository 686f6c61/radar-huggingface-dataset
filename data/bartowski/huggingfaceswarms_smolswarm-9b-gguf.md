# bartowski/HuggingFaceSwarms_SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B es un modelo de lenguaje de 9.000 millones de parámetros desarrollado por HuggingFaceSwarms, afinado a partir de Qwen3.5-9B para funcionar como un agente dentro de un sistema multiagente que colabora en un tablero de mensajes compartido. El entrenamiento se realizó sobre transcripciones de equipo autogeneradas para resolver problemas de matemáticas de competición, mediante ajuste supervisado (SFT) sobre el dataset FineSwarms-Math.

La versión aquí descrita es la cuantización GGUF publicada por bartowski, generada con llama.cpp (release b13436) e imatrix, lo que permite ejecutar el modelo en hardware de consumo y en entornos de despliegue locales. El modelo hereda la arquitectura de Qwen3.5-9B y soporta entrada de texto e imagen (esta última requiere el archivo mmproj correspondiente).

Su relevancia actual radica en el enfoque de "enjambre" de agentes: en lugar de un único modelo resolviendo la tarea, varios agentes SmolSwarm comparten un tablero de mensajes y colaboran en la resolución de problemas matemáticos complejos, una aproximación que reduce la carga de razonamiento por agente y facilita la escalabilidad horizontal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, entre otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp) |

## Arquitectura y entrenamiento

SmolSwarm-9B parte del checkpoint Qwen3.5-9B y se afina mediante SFT sobre HuggingFaceSwarms/FineSwarms-Math, un dataset de transcripciones de equipo autogeneradas para problemas de matemáticas de competición. El objetivo del entrenamiento es que el modelo aprenda a comportarse como un agente individual dentro de un equipo: recibe mensajes del tablero compartido, aporta su razonamiento y colabora con otros agentes para converger en una solución.

El modelo conserva las capacidades del checkpoint base de Qwen3.5-9B, incluyendo soporte multimodal de texto e imagen (requiere el archivo mmproj para la parte visual) y un modo de razonamiento explícito mediante etiquetas think en el prompt. La cuantización GGUF se realizó con imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión al calibrar con datos representativos. No se especifica decodificación especulativa ni otras optimizaciones de inferencia en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático, con especialización en problemas de competición.
- Modo de razonamiento explícito mediante etiquetas think en el formato de prompt.
- Soporte de tool calling / function calling con un formato XML específico (`<tool_call>`, `<function=...>`, `<parameter=...>`).
- Capacidad de funcionar como agente dentro de un sistema multiagente con tablero de mensajes compartido.
- Entrada multimodal texto e imagen (requiere archivo mmproj).
- Capacidades conversacionales multi-turno.
- Soporte de agentes y razonamiento multi-paso orientado a la resolución colaborativa de problemas.

## Casos de uso

- Resolución colaborativa de problemas matemáticos: varios agentes SmolSwarm comparten un tablero de mensajes para atacar problemas de competición, dividiendo el razonamiento y contrastando resultados. El modelo está entrenado específicamente para este escenario.
- Sistemas de tutoría matemática: el modelo puede explicar pasos intermedios de problemas complejos gracias a su modo de razonamiento con etiquetas think y su especialización en matemáticas.
- Pipelines de agentes con tool calling: integración en flujos donde el modelo debe invocar funciones externas (calculadoras, APIs de datos) siguiendo el formato XML documentado.
- Investigación sobre sistemas multiagente: el modelo sirve como agente base para experimentos de enjambre, tableros compartidos y protocolos de colaboración entre LLM.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,80 GB) y Q5_K_M (6,89 GB) permiten ejecutar el modelo en GPUs consumer y en CPU con llama.cpp.
- Evaluación de técnicas de cuantización: el repositorio ofrece un amplio rango de cuantizaciones (desde bf16 hasta Q4_K_S) para comparar calidad y rendimiento en distintos presupuestos de memoria.
- Aplicaciones multimodales ligeras: con el archivo mmproj, el modelo puede procesar imágenes junto con texto en tareas de descripción o razonamiento visual básico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con Q4_K_M (5,80 GB de pesos), 7 GB con Q5_K_M (6,89 GB), 8 GB con Q6_K (7,79 GB), 10 GB con Q8_0 (9,53 GB) y 18 GB con bf16 (17,92 GB), más overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 para las cuantizaciones más grandes o bf16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando Q4_K_M o Q5_K_M; en 12 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp (versión b13436 o superior), Ollama, LM Studio y cualquier runtime compatible con GGUF; endpoints_compatible según los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B | 9B | no disponible | Multiagente, matematicas | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Generalista | no disponible | Checkpoint base |
| Modelos matematicos de 7-9B | 7-9B | no disponible | Razonamiento matematico | variable | variable |

La comparativa directa con alternativas concretas no está disponible en la información proporcionada. El principal punto de diferenciación de SmolSwarm-9B frente a su checkpoint base es el entrenamiento específico para colaboración multiagente en problemas matemáticos.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Es un modelo especializado en matemáticas y colaboración multiagente; su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en problemas matemáticos donde puede producir pasos plausibles pero incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- El soporte multimodal requiere el archivo mmproj adicional; sin él, solo funciona con texto.
- El formato de tool calling es específico (XML con etiquetas `<tool_call>`, `<function=...>`, `<parameter=...>`) y no es compatible directamente con el formato OpenAI estándar sin adaptación.
- El repositorio ocupa 139,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- No se han publicado benchmarks que permitan verificar el rendimiento real del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/HuggingFaceSwarms_SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13436
- Cuantización Q4_K_M recomendada: https://huggingface.co/bartowski/HuggingFaceSwarms_SmolSwarm-9B-GGUF/blob/main/HuggingFaceSwarms_SmolSwarm-9B-Q4_K_M.gguf
