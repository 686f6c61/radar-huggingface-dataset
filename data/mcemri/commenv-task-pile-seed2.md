# mcemri/commenv-task-pile-seed2

## Resumen

`mcemri/commenv-task-pile-seed2` es un checkpoint de investigación derivado de Qwen3-4B, publicado por el usuario mcemri, que entrena al modelo como miembro de un equipo de tres agentes que deben responder preguntas de razonamiento multi-salto (HotpotQA y MuSiQue) sobre un conjunto de 108 párrafos de Wikipedia. Cada agente recibe 36 párrafos y se comunica con los otros dos mediante un tablero compartido durante un máximo de seis turnos, con publicaciones de hasta 96 tokens. El modelo se afina con aprendizaje por refuerzo (GRPO) durante 30 pasos partiendo del modelo base sin entrenar, con una recompensa que solo premia la respuesta final correcta del propio agente.

El interés del checkpoint no es su rendimiento absoluto, sino que documenta un experimento controlado sobre comunicación entre agentes: el autor compara el equipo entrenado con el mismo modelo actuando como agente único que lee el montón de párrafos por partes, y con un agente único al que se le entrega el montón completo. Los resultados publicados muestran que este segundo semilla no supera de forma clara al equipo sin entrenar (+1,8 puntos con intervalo del 95 % de -0,7 a 4,3) y queda 9,6 puntos por debajo del agente único que hace seis llamadas.

Se trata de un artefacto de investigación, no de un producto. El repositorio ocupa 33 GB e incluye los pesos en formato Transformers (8,8 GB) y el checkpoint del entrenador (22,5 GB). La licencia es Apache-2.0, heredada del modelo base Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) afinado con GRPO |
| Parametros totales | 4 000 millones (aproximado, modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 192 tokens por llamada de agente (límite indicado en la model card durante el entrenamiento); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); checkpoint del entrenador en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4 000 millones de parámetros, y se afina con GRPO (Group Relative Policy Optimization) durante 30 pasos. El escenario de entrenamiento es un entorno multiagente: tres copias del modelo reciben cada una 36 de los 108 párrafos de Wikipedia que componen el montón, se comunican por un tablero compartido hasta seis turnos (cada publicación limitada a 96 tokens) y cada agente debe emitir su propia respuesta final. La recompensa se asigna únicamente a la respuesta final de cada agente, no a la calidad de la comunicación intermedia.

Los datos de entrenamiento son las 2 000 preguntas del conjunto `mcemri/commenv-task-docs`, a las que se añade el montón de 108 párrafos. El montón completo supera los 8 192 tokens que un agente puede leer en una sola llamada, lo que fuerza al modelo a seleccionar información y a coordinarse con los otros agentes. La evaluación se realiza sobre 800 preguntas reservadas (400 de HotpotQA y 400 de MuSiQue) con 108 párrafos. No se documentan innovaciones arquitectónicas adicionales: el interés técnico está en el protocolo de comunicación y en el diseño del bucle de RL, no en cambios sobre el transformer.

## Capacidades

- Generación de texto y razonamiento multi-salto sobre documentos: el modelo está entrenado para localizar y combinar evidencia distribuida entre varios párrafos.
- Comunicación multiagente: emite mensajes de hasta 96 tokens en un tablero compartido y consume los de los otros dos agentes.
- Respuesta con evidencia: cada agente produce su propia respuesta final tras hasta seis turnos de coordinación.
- Lectura por partes: el modelo puede procesar un montón de documentos en varias llamadas de hasta 8 192 tokens, manteniendo notas propias entre llamadas (evaluado como agente único en seis llamadas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo general: no disponible; el entrenamiento se limita al protocolo de equipo descrito.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en sistemas multiagente: sirve como checkpoint de referencia para reproducir y analizar el efecto de la comunicación entre agentes en tareas de QA multi-salto, comparándolo con las variantes de un solo agente publicadas por el mismo autor.
- Estudio de protocolos de comunicación limitada: el límite de 96 tokens por mensaje y seis turnos permite analizar cómo se selecciona y comprime información bajo restricciones estrictas de ancho de banda.
- Evaluación de GRPO en entornos cooperativos: permite medir la varianza entre semillas (este checkpoint frente al primer semilla) en un mismo pipeline de RL.
- Razonamiento sobre corpus largos en modo agente único: el modelo puede usarse como lector por partes de montones de documentos que exceden la ventana de contexto, con notas intermedias, escenario en el que rinde mejor que como miembro del equipo (41,0 % frente a 31,4 %).
- Reproducibilidad de experimentos: el checkpoint del entrenador incluido en el repositorio permite continuar el entrenamiento y verificar los resultados publicados.
- Docencia y divulgación: útil para ilustrar con datos reales las diferencias entre coordinación implícita (equipo) y explícita (agente único con varias llamadas) en tareas de recuperación y respuesta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue) con 108 párrafos, medidos como porcentaje de respuestas correctas:

| Configuración | Sin entrenar | Este modelo (semilla 2) | Primer semilla |
|---|---|---|---|
| Agente dentro del equipo de tres | 29,6 % | 31,4 % | 36,7 % |
| Mismo modelo como agente único leyendo por partes (6 llamadas) | 41,4 % | 41,0 % | 38,8 % |
| Agente único con la parte del montón que cabe en una llamada | 30,1 % | 28,5 % | 29,5 % |
| Agente único con los 108 párrafos completos | 43,0 % | 44,6 % | 46,8 % |

Diferencias reportadas por el autor: frente al equipo sin entrenar, +1,8 puntos (intervalo del 95 %: -0,7 a 4,3), por lo que este semilla no supera claramente la línea base. Frente al agente único que lee por partes en seis llamadas, -9,6 puntos (-12,3 a -6,8). El equipo entrenado con nueve párrafos acierta el 36,5 % con 108 párrafos (media de tres semillas), 2,4 puntos por encima de los dos semillas entrenados con el montón completo (0,8 a 4,1). Los intervalos se obtuvieron remuestreando las 800 preguntas 10 000 veces.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,8 GB; en FP16 se necesitan aproximadamente 8-9 GB solo para pesos, más memoria para el contexto (hasta 8 192 tokens por llamada).
- Cuantización: no se publican versiones GGUF ni cuantizadas; para desplegar en consumer GPU habría que cuantizar el modelo uno mismo (por ejemplo, a 4 bits, lo que reduciría los pesos a unos 2-3 GB).
- GPU recomendadas: A100 o H100 para inferencia en FP16 sin cuantizar; una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo en FP16 con margen para contexto.
- Consumer GPU: sí, en GPUs con al menos 12-16 GB de VRAM si se cuantiza; en FP16 se recomienda 24 GB.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y subcarpeta `export/global_step_30/policy`); vLLM, llama.cpp, Ollama o TGI no están documentados en la información proporcionada, aunque al ser un transformer estándar deberían ser compatibles tras la conversión adecuada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (semilla 2) | 4 000 M | 8 192 tokens por llamada | 31,4 % como agente en equipo; 41,0 % como agente único por partes | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-pile` (semilla 1) | 4 000 M | 8 192 tokens por llamada | 36,7 % como agente en equipo; 38,8 % como agente único por partes | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-pile-alone` | 4 000 M | 8 192 tokens por llamada | Entrenado para responder en una sola llamada; resultados no detallados en la información disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base sin entrenar) | 4 000 M | no disponible | 29,6 % como agente en equipo; 41,4 % como agente único por partes | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como tal; no está pensado para uso en producción.
- Este semilla no supera de forma estadísticamente clara al equipo sin entrenar (+1,8 puntos con intervalo que incluye el cero).
- El equipo entrenado rinde peor que el mismo modelo como agente único que lee por partes (-9,6 puntos), lo que cuestiona la utilidad del protocolo de equipo en esta configuración.
- Alta varianza entre semillas: el primer semilla alcanza 36,7 % como agente en equipo frente al 31,4 % de este, una diferencia de más de cinco puntos.
- El entrenamiento es muy corto (30 pasos de GRPO), lo que limita la magnitud de los cambios aprendidos.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3-4B, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la tarea exige respuestas extractivas sobre documentos, pero no se reportan métricas de fidelidad a la evidencia.
- Limitaciones de idioma: no se documentan; el entrenamiento usa HotpotQA y MuSiQue, mayoritariamente en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no está validado para ello y su rendimiento en tareas generales no se ha medido.
- El repositorio incluye un checkpoint del entrenador de 22,5 GB que no es necesario para inferencia; conviene descargar solo la subcarpeta `export/global_step_30/policy`.
- El archivo `trainer_state.pt` no está incluido, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-pile-seed2
- Primer semilla: https://huggingface.co/mcemri/commenv-task-pile
- Variante de agente único: https://huggingface.co/mcemri/commenv-task-pile-alone
- Conjunto de datos de entrenamiento: https://huggingface.co/mcemri/commenv-task-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
