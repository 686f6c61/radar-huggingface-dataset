# Jackrong/Qwopus3.8-27B-Cyber-GGUF

## Resumen

Qwopus3.8-27B-Cyber es un modelo multimodal de 27.320.697.856 parámetros (27,3 mil millones) derivado de Qwen/Qwen3.8-27B, publicado por el usuario Jackrong en formato GGUF. Está orientado a investigación en ciberseguridad y revisión de código con enfoque en vulnerabilidades, con capacidades de visión heredadas del modelo base. Su nombre comercial ("Cyber") y su proceso de entrenamiento (fine-tuning supervisado y entrenamiento de agente en el dominio del código, seguido de ablación de pesos y un ajuste ligero) lo sitúan como una variante especializada y "abliterated" del modelo Qwen.

El modelo se distribuye principalmente como un fichero GGUF cuantizado en Q8_0 de 29,0 GB, junto con un proyector de visión (`mmproj-F32.gguf`, 1,84 GB) que permite entrada de imagen. Está pensado para ejecutarse con llama.cpp, LM Studio y otras herramientas compatibles con GGUF, y conserva la cabeza MTP/NextN del modelo base. La licencia declarada es Apache-2.0, heredada del modelo upstream.

Es relevante ahora porque combina en un solo artefacto de 27B parámetros capacidades multimodales, contexto heredado de Qwen3.8 y un ajuste específico para tareas de análisis de seguridad y código, empaquetado para despliegue local en GPU de consumo o workstation. No obstante, su naturaleza "abliterated" y su ajuste estrecho lo hacen inadecuado como modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.8-27B), con cabeza MTP/NextN conservada y torre de visión tipo `qwen3vl_merger` |
| Parámetros totales | 27.320.697.856 (27,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (fichero principal); proyector de visión en F32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con torre de visión que se mantiene intacta tras el proceso de ajuste, según indica el autor: la ablación de pesos solo afectó a los tensores del modelo de lenguaje. Se conserva la cabeza MTP/NextN del modelo base, lo que sugiere soporte de decodificación multi-token especulativa en el artefacto GGUF. El proyector de visión se exportó desde el checkpoint abliterado con `convert_hf_to_gguf.py --mmproj --outtype f32`.

El entrenamiento siguió un orden fijo en tres etapas: primero, fine-tuning supervisado y entrenamiento de agente ambos en el dominio del código; después, ablación de pesos; y por último, un pase supervisado ligero para estabilizar el comportamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor advierte que, tras la ablación y el ajuste ligero, la conversación general y el conocimiento cotidiano pueden ser más estrechos y las respuestas menos estables.

## Capacidades

- Generación de texto y razonamiento orientado a código y seguridad.
- Revisión de código con enfoque en vulnerabilidades y análisis de seguridad.
- Entrada de imagen (image-text-to-text): la torre de visión se conserva del modelo base y el proyector se distribuye aparte.
- Entrenamiento de agente: capacidad de llevar a cabo tareas multi-paso en el dominio del código, según el autor.
- Soporte multilingüe limitado a inglés y chino.
- Cabeza MTP/NextN conservada (posible decodificación especulativa en llama.cpp).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Revisión de código con foco en seguridad: el modelo puede analizar fragmentos de código y señalar patrones de vulnerabilidad, gracias a su ajuste específico en el dominio del código y la seguridad. Adecuado para triaje previo en pipelines de CI/CD.
- Formación y docencia en seguridad: el autor lo construyó para un curso universitario de "Info Security: Attack and Defense"; encaja en laboratorios controlados para demostrar análisis de código y tareas de agente.
- Análisis de capturas o diagramas de red: al aceptar entrada de imagen, puede describir o interpretar capturas de pantalla de herramientas de seguridad y diagramas, usando el proyector de visión.
- Asistente de análisis estático en local: al distribuirse en GGUF Q8_0, puede desplegarse en una workstation con GPU y usarse sin conexión para revisar repositorios sensibles.
- Automatización de tareas multi-paso en entornos de laboratorio: su entrenamiento de agente permite encadenar pasos bajo supervisión humana, siempre dentro de un entorno aislado.
- Generación de informes técnicos de hallazgos: puede redactar resúmenes de vulnerabilidades y recomendaciones a partir de su análisis, en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 pesa 29,0 GB, más 1,84 GB del proyector de visión; se necesita al menos ~31 GB de VRAM para carga completa en GPU con Q8_0.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de workstation con 32 GB o más (por ejemplo, RTX 5090 de 32 GB o GB10, mencionado en la prueba de humo del autor con offload completo en CUDA).
- GPU de consumo: no cabe en GPUs de 24 GB o menos con Q8_0; requeriría cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`), LM Studio (detección automática del proyector), y herramientas compatibles con GGUF; se etiqueta también text-generation-inference y transformers.
- Latencia y throughput: no disponible. El autor solo reporta una prueba de humo cualitativa (lectura de texto "VISION TEST 42" en GB10).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Cyber (este) | 27,3B | no disponible | Apache-2.0 | GGUF Q8_0 | Ajuste en código/seguridad, abliterated, visión |
| Qwen/Qwen3.8-27B (base) | 27,3B (heredado) | no disponible | Apache-2.0 (según upstream) | safetensors/transformers | Modelo generalista multimodal sin ablación |
| Alternativas de 27B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo "abliterated": la ablación de pesos puede degradar la estabilidad y la calidad de las respuestas en tareas generales.
- El autor advierte que la conversación general, el conocimiento cotidiano y las tareas ordinarias pueden ser más estrechos y menos estables; no es un modelo generalista.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en tareas de seguridad, verificar siempre los hallazgos.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Uso previsto exclusivamente en laboratorio y docencia; el autor prohíbe explícitamente el uso para acceso no autorizado u otras actividades ilegales.
- Licencia Apache-2.0 heredada del upstream, pero el autor remite a la página del repositorio en caso de discrepancia.
- Contexto máximo no documentado en la información disponible.
- Solo se distribuye Q8_0 (29 GB) y proyector F32; no hay cuantizaciones menores en este repositorio, lo que limita el despliegue en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Jackrong/Qwopus3.8-27B-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp (herramienta de inferencia GGUF): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
