# Mark681/Ornith-1.5-122B

## Resumen

Ornith-1.5-122B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 125.086.497.008 parametros totales, distribuido por el autor Mark681 en Hugging Face con licencia MIT. Segun su model card, forma parte de la familia Ornith-1.5, construida por ornith-ai sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales, y orientada a la mejora autoend-to-end: el bucle de auto-mejora se amplia para optimizar conjuntamente la generacion de tareas, la construccion del andamiaje (scaffold) y los rollouts de solucion mediante aprendizaje por refuerzo.

El modelo se presenta como el miembro mas capaz y eficiente de la familia Ornith-1.5, disenado para despliegue en una sola GPU y, mediante la variante cuantizada Ornith-1.5-122B-Mobile, en dispositivos moviles. La model card incluye resultados de benchmarks propios en tareas de codigo y ciberseguridad (TerminalBench 2.1, CyberGym, NL2Repo y SWE-bench Pro no-hack) comparados con modelos como Qwen3.8-Flash-Next, Qwen3.8, Nemotron 3.5 Super VL, DeepSeek-V4-Flash-0731 y Beam.

Es relevante ahora porque propone un enfoque de auto-mejora continua que sustituye el conjunto fijo de tareas curadas por humanos y los harnesses disenados manualmente por generacion automatica de tareas y descubrimiento de estrategias, un patron emergente en el entrenamiento de modelos frontera. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla la longitud de contexto, los parametros activos ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag de Hugging Face: `qwen3_5_moe`) |
| Parametros totales | 125.086.497.008 (aprox. 125B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una variante cuantizada Ornith-1.5-122B-Mobile) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 250,2 GB |
| Pipeline | text-generation |
| Modalidades | image-text-to-text, text-generation |

## Arquitectura y entrenamiento

La model card indica que Ornith-1.5-122B es un modelo MoE de 122B construido sobre Qwen3.5 y Gemma4, con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. La innovacion principal declarada es la ampliacion del bucle de auto-mejora de Ornith-1.0: en lugar de depender de un conjunto fijo de tareas curadas por humanos y harnesses disenados a mano, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la politica mediante aprendizaje por refuerzo (RL). El diseno de recompensas de tarea, harness y rollout se detalla en el blog del autor.

No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa, el numero de expertos activos ni detalles sobre el proceso de alineacion (RLHF/DPO). Tampoco se especifica si el modelo emplea decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia. El tag `image-text-to-text` sugiere capacidades multimodales de entrada, aunque la model card no las describe.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas de codigo, segun los benchmarks declarados (TerminalBench 2.1, NL2Repo, SWE-bench Pro no-hack).
- Capacidades de ciberseguridad evaluadas en CyberGym.
- Entrada image-text-to-text segun los tags del repositorio (no detallada en la model card).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (los benchmarks de terminal y repositorio sugieren uso agente, pero no se documenta explicitamente).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible, salvo el tag image-text-to-text.

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: con un resultado de 81,200 en TerminalBench 2.1, el modelo es adecuado para tareas de linea de comandos multi-paso, como depuracion de entornos, gestion de paquetes y scripts de administracion, donde el bucle de auto-mejora orientado a rollouts favorece la resolucion iterativa.
- Generacion de repositorios a partir de lenguaje natural: su puntuacion de 51,200 en NL2Repo lo hace util para prototipado rapido de proyectos completos a partir de especificaciones en texto, integrable en flujos de arranque de codebases.
- Reparacion de bugs en producción: el resultado en SWE-bench Pro (no-hack) permite evaluar su uso en pipelines de CI/CD para proponer parches sobre repositorios reales, con revision humana obligatoria.
- Analisis de seguridad y ciberseguridad defensiva: con 80,000 en CyberGym, puede emplearse en auditorias automatizadas de configuraciones, triaje de vulnerabilidades y generacion de pruebas de concepto en entornos controlados.
- Asistente de codigo en IDE: el formato safetensors y transformers facilita su integracion como backend de autocompletado y explicacion de codigo, aunque el despliegue requiere hardware de gama alta por el tamano del repositorio (250,2 GB).
- Procesamiento multimodal de documentos: el tag image-text-to-text sugiere uso en extraccion de informacion de capturas, diagramas o documentos escaneados combinados con texto, siempre que se valide la capacidad real con pruebas propias.
- Despliegue en movil: la variante cuantizada Ornith-1.5-122B-Mobile mencionada en la model card apunta a escenarios de inferencia en dispositivo, aunque no se detallan requisitos ni rendimiento.

## Benchmarks y rendimiento

Resultados declarados en la model card (valores tal como aparecen; la tabla original esta truncada en la informacion disponible):

| Benchmark | Ornith-1.5-122B | Qwen3.8-Flash-Next (125B) | Qwen3.8 (27B dense) | Nemotron 3.5 Super VL (120B) | DeepSeek-V4-Flash-0731 (284B) | Beam (501B) |
|---|---|---|---|---|---|---|
| TerminalBench 2.1 | 81,200 | 83,400 | 71,900 | 66,700 | 82,700 | 80,100 |
| CyberGym | 80,000 | 78,000 | 55,000 | 34,000 | 76,700 | 59,000 |
| NL2Repo | 51,200 | 45,200 | 42,300 | 21,000 | 54,200 | 49,400 |
| SWE-bench Pro (no-hack) | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: no disponible de forma oficial; con 125.086.497.008 parametros en bf16/fp16 el peso bruto ronda los 250 GB, coherente con el tamano del repositorio (250,2 GB), por lo que no cabe en una GPU consumer.
- La model card afirma que el modelo esta disenado para despliegue en una sola GPU (single-GPU deployment), lo que implica el uso de cuantizacion o de parametros activos reducidos propios de MoE; no se especifica la configuracion exacta.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, serian necesarias GPUs de centro de datos como A100 80 GB, H100 80 GB o superiores, o bien cuantizacion agresiva.
- Cabe en consumer GPU: no en precision completa; se menciona una variante cuantizada Ornith-1.5-122B-Mobile para dispositivos moviles, sin requisitos detallados.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B | 125B (MoE) | no disponible | TerminalBench 2.1: 81,200; CyberGym: 80,000; NL2Repo: 51,200 | MIT | Hugging Face (Mark681/Ornith-1.5-122B), 0 descargas |
| Qwen3.8-Flash-Next | 125B | no disponible | TerminalBench 2.1: 83,400; CyberGym: 78,000; NL2Repo: 45,200 | no disponible | no disponible |
| Nemotron 3.5 Super VL | 120B | no disponible | TerminalBench 2.1: 66,700; CyberGym: 34,000; NL2Repo: 21,000 | no disponible | no disponible |
| DeepSeek-V4-Flash-0731 | 284B | no disponible | TerminalBench 2.1: 82,700; CyberGym: 76,700; NL2Repo: 54,200 | no disponible | no disponible |
| Beam | 501B | no disponible | TerminalBench 2.1: 80,100; CyberGym: 59,000; NL2Repo: 49,400 | no disponible | no disponible |

Los datos comparativos proceden exclusivamente de la tabla de la model card de Ornith-1.5-122B; no se dispone de fichas independientes de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo generativo de gran tamano, requiere validacion en tareas facticas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su uso multilingue o con ventanas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el `license_link` de la model card apunta a `https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE`, un repositorio distinto del que aloja esta copia (Mark681/Ornith-1.5-122B); conviene verificar la procedencia y el texto de la licencia antes de producción.
- Repositorio con 0 descargas y 0 likes y actualizado el mismo dia de su creacion (2026-12-29); puede tratarse de una copia no verificada del modelo original de ornith-ai, sin garantia de integridad de los pesos.
- La tabla de benchmarks esta truncada en la informacion disponible; faltan resultados como SWE-bench Pro no-hack y cualquier benchmark de conocimiento general.
- Requisitos de hardware muy elevados (250,2 GB en el repositorio), lo que limita el despliegue fuera de infraestructura de centro de datos salvo cuantizacion de la variante Mobile.
- No se documentan parametros activos, por lo que las estimaciones de coste por token no pueden calcularse con fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mark681/Ornith-1.5-122B
- Blog del autor sobre Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Licencia referenciada en la model card: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Repositorio referenciado en la licencia: https://huggingface.co/ornith-ai/Ornith-1.5-122B
