# MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF

## Resumen
Wicked Cascade3 30B A3B GGUF es una colección de cuantizaciones GGUF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario MouseWurX (proyecto WickTrim) el 21 de diciembre de 2026. El modelo original es un Mixture of Experts (MoE) de NVIDIA con 31.577.940.288 parámetros totales, orientado a generación de texto, código y uso agéntico. La versión aquí documentada es una cuantización de precisión mixta (MXFP4, IQ4_NL, Q5_0) construida con imatrix y la metodología propia WickTrim, destinada a que el modelo quepa en GPUs de consumo de 16 GB o superiores con pérdida mínima frente al modelo completo.

La propuesta de valor es la reducción drástica del tamaño (de pesos completos originales, presumiblemente del orden de decenas de GB, a archivos GGUF de 14,3 GB a 22,6 GB) manteniendo alta fidelidad en la predicción del siguiente token. Debido a que es una cuantización no oficial, no cuenta con el respaldo de NVIDIA.

Su relevancia radica en que permite ejecutar localmente un MoE de 30B con buenas cifras de fidelidad en llama.cpp, útil para desarrolladores que quieren un modelo de código y agentes sin depender de servicios en la nube ni de hardware de数据中心.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), texto únicamente |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (14,3 GB, 15,2 GB, 16,0 GB, 17,0 GB, 18,0 GB), IQ4_NL (18,9 GB), Q5_0 (22,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (Other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B emplea una arquitectura Mixture of Experts de aproximadamente 30B parámetros totales, tal y como confirman los metadatos del Hub (31.577.940.288 parámetros en los pesos completos). La model card de la cuantización no aporta detalles adicionales sobre el número de expertos, tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF/DPO. Tampoco se documentan innovaciones técnicas específicas del entrenamiento original más allá de la categoría "agentic-coding" en los tags, lo que sugiere una especialización en tareas de código y agentes.

La contribución de esta versión (WickTrim) es la metodología de cuantización de precisión mixta con matrices de importancia (imatrix) y una selección optimizada de bits por capa/expertos. Según la propia model card, WickTrim trabaja para minimizar la divergencia respecto al modelo original: en su tabla de fidelidad, la cuantización MXFP4 de 14,3 GB alcanza un 84,7 % de coincidencia de siguiente token con el modelo completo en texto de Wikipedia y un 94,2 % en código, frente al 69,1 % (Wikipedia) y 87,2 % (código) de la cuantización estándar de llama.cpp en el mismo tamaño. En Q5_0 (22,6 GB) la coincidencia sube a 92,5 % en Wikipedia y 97,4 % en código, prácticamente igualando a la cuantización estándar.

## Capacidades
- Generación de texto en modo conversacional (pipeline tag `text-generation`, tag `conversational`).
- Especialización en código y tareas de agentes (tag `agentic-coding`).
- Cuantizaciones listas para ejecución local en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multi-turno en chats, presumiblemente (no se detalla la ventana de contexto).
- No se reportan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso
- Desarrollo asistido por código en local: ejecutar el modelo con llama.cpp en una GPU de 16 GB o más para autocompletar, explicar y refactorizar código, gracias a la alta fidelidad (94,2 % en la cuantización de 14,3 GB) en el dominio de código.
- Copiloto de programación offline: integrar el GGUF en un IDE local o en un servidor pequeño sin conexión a internet para entornos con restricciones de privacidad.
- Automatización de tareas agénticas en estaciones de trabajo: la categoría agentic-coding sugiere buen desempeño en bucles de razonamiento y ejecución de acciones, aunque se recomienda validar el comportamiento real con el modelo completo como referencia.
- Prototipado e investigación de cuantizaciones: usar los distintos tamaños (14,3 a 22,6 GB) para estudiar el compromiso entre memoria, latencia y fidelidad en un MoE de 30B.
- Despliegue en hardware de consumo: cargar la cuantización de 14,3 GB en GPUs de 16 GB (por ejemplo, RTX 4060 Ti/4070 Ti SUPER/4080) con `--cpu-moe` para descargar expertos a RAM si la tarjeta no tiene espacio para todo.
- Evaluación comparativa de fidelidad: reproducir la tabla de coincidencia de siguiente token del autor para validar la metodología WickTrim frente a cuantizaciones estándar de llama.cpp.
- Generación de texto conversacional en español u otros idiomas: aunque no hay lista de idiomas confirmada, el modelo base puede servir para chats, pero debe verificarse su calidad multilingüe.
- Servicio de inferencia en servidores con GPUs de 24 GB (RTX 4090): usar la cuantización IQ4_NL (18,9 GB) o Q5_0 (22,6 GB) para obtener mayor fidelidad en código y Wikipedia.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad (coincidencia del siguiente token respecto al modelo original) entre las distintas cuantizaciones WendTrim y la cuantización estándar de llama.cpp:

| Archivo | Tamaño | VRAM (expertos en GPU) | Wikipedia (WickTrim) | Wikipedia (llama.cpp std) | Código (WickTrim) | Código (llama.cpp std) |
|---|---|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 13,9 GB | 84,7 % | 69,1 % | 94,2 % | 87,2 % |
| 15.2GB-MXFP4 | 15,2 GB | 14,8 GB | 85,6 % | no hay archivo | 94,5 % | no hay archivo |
| 16.0GB-MXFP4 | 16,0 GB | 15,6 GB | 86,4 % | no hay archivo | 94,8 % | no hay archivo |
| 17.0GB-MXFP4 | 17,0 GB | 16,6 GB | 87,9 % | no hay archivo | 95,5 % | no hay archivo |
| 18.0GB-MXFP4 | 18,0 GB | 17,6 GB | 89,9 % | 88,3 % | 96,2 % | 95,7 % |
| 18.9GB-IQ4_NL | 18,9 GB | 18,5 GB | 91,9 % | 91,3 % | 97,1 % | 97,0 % |
| 22.6GB-Q5_0 | 22,6 GB | 22,2 GB | 92,5 % | 92,5 % | 97,4 % | 97,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada (expertos en GPU): 13,9 GB (14,3 GB MXFP4), 14,8 GB (15,2 GB), 15,6 GB (16,0 GB), 16,6 GB (17,0 GB), 17,6 GB (18,0 GB), 18,5 GB (18,9 GB IQ4_NL) y 22,2 GB (22,6 GB Q5_0). La model card indica además que con `--cpu-moe` los expertos pueden residir en RAM y solo es necesario un espacio reducido (2,0 GB según las notas del autor) en GPU para los tensores no expertos, más el margen del chat.
- GPU recomendadas: para 14,3 GB, una GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti SUPER 16 GB, RTX 4080 / 5080); para las variantes de 18-19 GB, una RTX 4090 (24 GB); para Q5_0 (22,6 GB), también RTX 4090 o GPUs de centro de datos como A100/H100 si se busca mayor margen y rendimiento.
- Cabe en GPU de consumo: sí, en todas las variantes con GPU de 16 GB o superiores, siempre que se use `--cpu-moe` para las cuantizaciones que excedan la VRAM disponible.
- Opciones de despliegue: llama.cpp (tags `llama.cpp`), y por compatibilidad con GGUF, ecosistemas derivados como Ollama o LlamaIndex. No se documenta soporte en vLLM/TGI para esta cuantización concreta.
- Latencia y throughput: no disponibles. El autor indica que ha estimado el uso de memoria a partir de los archivos y no ha cronometrado todas las configuraciones con expertos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked Cascade3 30B A3B (esta cuantización) | 31.577.940.288 totales (MoE) | no disponible | Fidelidad reportada: 84,7 %–97,4 % según cuantización | openmdw-1.1 | GGUF en Hugging Face |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (original) | 31.577.940.288 totales (MoE) | no disponible | Referencia de fidelidad (100 %) | openmdw-1.1 | Pesos completos en Hugging Face |
| Cuantización estándar llama.cpp (misma base) | 31.577.940.288 totales | no disponible | 69,1 %–97,3 % de coincidencia en Wikipedia/código | openmdw-1.1 | Depende del usuario |

No se dispone de información sobre otros modelos comparables de igual tamaño en la búsqueda web proporcionada.

## Limitaciones y advertencias
- Es una cuantización no oficial: NVIDIA no respalda esta versión y puede diferir del comportamiento del modelo original.
- La cuantización introduce divergencia en las respuestas: incluso en los tamaños mayores la coincidencia de siguiente token no es del 100 %; en el archivo de 14,3 GB, la fidelidad en Wikipedia es del 84,7 %, con riesgo de degradación en tareas sensibles a la precisión.
- Sin soporte multimodal: es un modelo solo de texto.
- No se documentan idiomas soportados ni longitud de contexto; conviene validar estos extremos antes de usarlo en producción.
- Riesgo de alucinación habitual en modelos de lenguaje; mayor en las cuantizaciones más agresivas por la pérdida de fidelidad.
- Licencia openmdw-1.1: es una licencia "other"; deben revisarse sus términos concretos (incluidos posibles requisitos de atribución y restricciones) antes de un uso comercial.
- La asistencia con expertos en CPU (`--cpu-moe`) puede reducir el rendimiento; no hay medidas de latencia o throughput publicadas.
- No hay evidencia de soporte de tool calling, agentes o modo "thinking" en la documentación de esta cuantización, aunque el tag `agentic-coding` sugiere ese uso.

## Enlaces
- Hugging Face: https://huggingface.co/MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Página del proyecto NVIDIA Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Repositorio WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Informe técnico (paper): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Perfil del autor: https://huggingface.co/MouseWurX
