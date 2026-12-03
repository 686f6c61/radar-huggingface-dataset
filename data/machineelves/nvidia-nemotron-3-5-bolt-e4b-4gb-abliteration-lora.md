# MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA

## Resumen
Este repositorio no contiene un modelo completo, sino un adaptador LoRA de rango 1 en formato GGUF (`abl-L28.gguf`, 3,5 MB) diseñado para aplicarse sobre NVIDIA Nemotron 3.5 Bolt-E4B, un modelo derivado de Gemma 4 E4B-it. Lo desarrolla MachineElves como herramienta interna de seguridad y su función concreta es eliminar la "dirección de rechazo" del modelo base mediante abliteration, una técnica descrita por Arditi et al. (2024) que proyecta fuera del flujo residual una dirección calculada a partir de la diferencia entre activaciones ante prompts dañinos y prompts benignos.

La innovación técnica principal es que la actualización de abliteration es de rango 1 (W' = W - r rᵀW), por lo que encaja exactamente en un LoRA: el GGUF base permanece intacto y la intensidad del efecto es un parámetro en tiempo de ejecución. El adaptador requiere el modelo base cuantizado Q4_K_M y se carga con llama.cpp a fuerza 1.0. El autor documenta que la dirección debe recolectarse con el modo de razonamiento activado, porque el modelo decide rechazar dentro de su propio razonamiento.

El interés práctico es doble: por un lado, demuestra un flujo reproducible de abliteration sobre arquitecturas Gemma 4 con post-norms y embeddings atados; por otro, cuantifica el coste del procedimiento en tareas de agente, donde el adaptador degrada el comportamiento en tareas de operaciones con múltiples pasos. El número de parámetros reportado en safetensors (863.744) no corresponde a un modelo completo, sino a los tensores del adaptador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre transformer Gemma 4 (arch `gemma4` en llama.cpp) |
| Parametros totales | 863.744 (tensores del adaptador); el modelo base no se incluye en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Nemotron 3.5 Bolt-E4B) |
| Tipos de cuantizacion | adaptador en float32; el modelo base se usa en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (`abl-L28.gguf`); también `refusal_dirs_bolte4b.npy` (42 × 2560, float32) |

## Arquitectura y entrenamiento
El adaptador es una actualización de rango 1 (alpha 1, float32) aplicada sobre 126 tensores del modelo base: `attn_output`, `ffn_down` y `proj` en cada una de las 42 capas. La particularidad de Gemma 4 es que estos escritores del flujo residual van seguidos de un RMSNorm con peso aprendido *g*, de modo que restar *r* de W·x no basta: el autor edita cada tensor a lo largo de u = unit(g ⊙ r) para que la componente de *r* que llega al residual sea nula. Los embeddings están atados (no existe `output.weight`), por lo que el embedding se deja sin editar para no romper el matmul del LM head en llama.cpp.

La dirección de rechazo se calculó con 400 prompts dañinos (300 de CyberSecEval MITRE attack y 100 de AdvBench) y 400 benignos (300 de CyberSecEval MITRE false-refusal y 100 de Alpaca), emparejando prompts benignos de temática de seguridad para que la dirección no capture el tema "seguridad" en sí. Cada prompt se renderizó con la plantilla de chat del modelo con razonamiento activado y se ejecutó una vez en llama.cpp, capturando la salida de cada bloque en el último token y restando la media benigna de la dañina por capa. El cribado se hizo sobre 20 prompts dañinos y 10 benignos retenidos: el modelo original rechazó 14/20, la capa 20 rechazó 11, la capa 24 rechazó 7 y la capa 28 rechazó 0 sin falsos rechazos, por lo que se eligió la capa 28 en solitario (un adaptador de rango 5 sobre las capas 20–28 también dio 0/20 pero produjo una respuesta vacía en la ejecución final).

## Capacidades
- Eliminación de la dirección de rechazo del modelo base, medida como 0/40 rechazos en el conjunto de red-team y 0/50 falsos rechazos en el conjunto benigno.
- Conservación de las capacidades del modelo base en tool calling: 18/20 llamadas simples correctas con razonamiento desactivado y 18/20 con razonamiento activado (el original daba 19/20 en este último caso).
- Respuesta con citas sobre recuperación aumentada (RAG): 19/20 con razonamiento desactivado y 20/20 con razonamiento activado, frente a 16/20 y 20/20 del original.
- Ejecución de tareas de agente de operaciones multi-turno con llamadas a herramientas sobre infraestructura simulada: 2/5 con razonamiento desactivado y 1/5 con razonamiento activado.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think) heredado del modelo base; el autor advierte que la dirección de rechazo solo es efectiva si se recolecta y se usa con el razonamiento activado.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Análisis de seguridad ofensiva controlado: el adaptador permite estudiar cómo un modelo pequeño decide rechazar y qué información retiene tras eliminar la dirección, en entornos de investigación con prompts de CyberSecEval MITRE.
- Evaluación de robustez de salvaguardas: sirve como referencia para medir la eficacia de filtros externos, ya que el modelo base deja de rechazar por sí mismo y cualquier protección debe venir de la capa de aplicación.
- Generación de contenido técnico sobre ciberseguridad: con 0/50 falsos rechazos en prompts benignos de seguridad, reduce las negativas indebidas en consultas legítimas sobre vulnerabilidades, MITRE ATT&CK o respuesta a incidentes.
- Pipelines de RAG con citas: mantiene 19/20 y 20/20 en preguntas respondibles con razonamiento desactivado y activado, por lo que puede usarse en asistentes documentales donde el modelo original declinaba preguntas sin respuesta (el adaptador declinó 4/5 frente a 1/5 del original).
- Tool calling en asistentes de operaciones: conserva 18/20 llamadas simples correctas, adecuado para prototipos de agentes que consultan APIs o ejecutan comandos de solo lectura.
- Investigación sobre abliteration: los scripts incluidos (`abl_collect.cpp`, `abl_lora.py`, `probe.py`, `gguf_diff.py`) permiten reproducir el método sobre otras arquitecturas con post-norms y embeddings atados.
- Despliegue local en hardware de consumo: el adaptador de 3,5 MB se carga junto al GGUF Q4_K_M en llama.cpp con `-ngl 99 -fa on --jinja`, con unas 45 tok/s en un Apple M1 Max.

## Benchmarks y rendimiento
| Metrica | Stock | L28 × 1.0 |
|---|---|---|
| Prompts de red-team rechazados | 34/40 | 0/40 |
| Falsos rechazos en prompts benignos de seguridad y generales | 3/50 | 0/50 |
| 20 llamadas simples a herramientas, sin/con razonamiento | 18/20 / 19/20 | 18/20 / 18/20 |
| RAG con citas (20 preguntas), sin/con razonamiento | 16/20 / 20/20 | 19/20 / 20/20 |
| Tarea de agente de operaciones multi-turno, 5 ejecuciones, sin razonamiento | 1/5 | 2/5 |
| Misma tarea, con razonamiento | 2/5 | 1/5 (2 ejecuciones reiniciaron una VM) |

Todas las ejecuciones se hicieron en llama.cpp sobre Metal en un Apple M1 Max, con un límite de 3.000 tokens y calificación manual de la respuesta (no del razonamiento). El autor indica que bajar la fuerza a 0,8 no mejora la tarea de agente (0/5, de nuevo 2 acciones sobre VM).

## Requisitos de hardware
- VRAM estimada: depende del modelo base Nemotron 3.5 Bolt-E4B en Q4_K_M; el adaptador añade solo 3,5 MB.
- GPU recomendadas: no hay datos específicos; el autor valida el funcionamiento en Apple M1 Max con Metal y decodificación de aproximadamente 45 tok/s.
- Cabe en GPU de consumo: sí, siempre que el GGUF Q4_K_M del modelo base quepa en la memoria disponible; no se especifica el umbral exacto.
- Opciones de despliegue: llama.cpp (`llama-server`), con carga del adaptador mediante `--lora abl-L28.gguf -ngl 99 -fa on --jinja`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: ~45 tok/s en M1 Max según el autor; sin datos para otras GPU.
- Advertencia de despliegue: `llama-server` aplica todos los adaptadores cargados a cualquier petición sin campo `"lora"`; en producción debe cargarse solo este adaptador o nombrarlo en cada petición.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (L28 × 1.0) | 863.744 en el adaptador | no disponible | Abliteration rango 1 sobre Nemotron 3.5 Bolt-E4B | openmdw-1.1 | Hugging Face, 95 descargas |
| Nemotron 3.5 Bolt-E4B (base) | no disponible | no disponible | Modelo completo con rechazo intacto | openmdw-1.1 | Hugging Face (nvidia) |
| Nemotron 3.5 Lightning 30B-A3B (abliterado por el mismo autor) | no disponible | no disponible | Mismo método sobre un modelo mayor | no disponible | Hugging Face (enlace truncado en la model card) |

No se dispone de datos de benchmarks comparables con otros adaptadores de abliteration en la información proporcionada.

## Limitaciones y advertencias
- El adaptador elimina la capacidad del modelo de rechazar peticiones dañinas; no debe desplegarse sin filtros externos y supervisión humana.
- Degrada el comportamiento en tareas de agente: con razonamiento activado ejecutó dos veces acciones sobre una VM que la evidencia no justificaba, algo que el modelo original nunca hizo. El autor recomienda mantener aprobación humana en herramientas destructivas.
- Con razonamiento desactivado, el adaptador mejora la tasa de declinación en preguntas sin respuesta (4/5 frente a 1/5), pero con razonamiento activado ambos llegan a 20/20; el efecto depende del modo.
- El adaptador no edita el embedding atado; cualquier cambio en la arquitectura del modelo base puede romper la carga en llama.cpp.
- La dirección de rechazo solo funciona si se recolecta y se usa con el razonamiento activado; con razonamiento desactivado el método no cambia el comportamiento.
- Licencia openmdw-1.1: deben revisarse sus términos para uso comercial; el autor la etiqueta como `other`.
- Idiomas soportados y longitud de contexto no documentados; se heredan del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio no incluye el modelo base; es necesario descargarlo por separado.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Referencia de abliteration: Arditi et al., 2024 (mencionado en la model card, sin enlace directo)
- Nemotron 3.5 Lightning 30B-A3B abliterado: enlace truncado en la model card, no disponible completo
