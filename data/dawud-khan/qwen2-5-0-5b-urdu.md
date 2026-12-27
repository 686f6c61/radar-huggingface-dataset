# dawud-khan/qwen2.5-0.5b-urdu

## Resumen

`dawud-khan/qwen2.5-0.5b-urdu` es un ajuste fino del modelo base Qwen2.5-0.5B, desarrollado por dawud-khan como proyecto de curso, orientado a mejorar el rendimiento en urdu manteniendo capacidades basicas en ingles. El proceso consta de dos fases: preentrenamiento continuo con 100 millones de tokens (70 % urdu y 30 % ingles de repeticion) y ajuste supervisado con 15 000 ejemplos de chat de un solo turno, dos tercios en urdu.

El modelo resuelve el problema de la baja calidad del urdu en modelos pequenos multilingues: reduce la perplejidad en urdu de 13,53 (base) a 4,18 y mejora la puntuacion de juez LLM de 2,00 a 3,73, a costa de un ligero empeoramiento en ingles (perplejidad de 22,59 a 25,24). Es relevante ahora porque demuestra que con 0,5 B parametros y datos curados se obtienen mejoras sustanciales en un idioma de bajos recursos, aunque con serias limitaciones factuales.

La arquitectura es un transformer decoder-only de 494 millones de parametros, con plantilla de chat ChatML de Qwen, licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no indicada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal y 494 millones de parametros. El autor realiza ajuste completo (full fine-tuning) en dos etapas. La primera es preentrenamiento continuo sobre 100 millones de tokens, con un 70 % de urdu (Wikipedia en urdu, CC-100 Urdu, Wikisource y noticias en urdu, limpiados y deduplicados) y un 30 % de ingles de repeticion procedente de FineWeb para mitigar el olvido catastrofico. La segunda etapa es ajuste supervisado sobre 15 000 ejemplos de chat de un solo turno, dos tercios en urdu (urdu-instruct, Urdu Alpaca, Aya, XL-Sum Urdu, Tatoeba) y el resto en ingles (No Robots, Alpaca).

No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El modelo emplea la plantilla de chat ChatML propia de Qwen. Todo el codigo, la preparacion de datos y el informe completo estan publicados en el repositorio del autor.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con plantilla ChatML.
- Traduccion bidireccional urdu-ingles (mejorada respecto al modelo base, con chrF de 21,1 en en-ur y 32,8 en ur-en en FLORES-200).
- Resumen de texto (con riesgo de anadir informacion no presente en la fuente).
- Respuesta a preguntas basicas, aunque con baja fiabilidad factual.
- Comprension lectora en ingles y urdu (inferior a Qwen2.5-0.5B-Instruct en Belebele: 40,9 frente a 50,1).
- Conversacion de un solo turno; no se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento (etiquetas think no mencionadas).

## Casos de uso

- Traduccion urdu-ingles y ingles-urdu en entornos de bajo coste: el modelo mejora el chrF de FLORES-200 respecto al base y cabe en hardware modesto, por lo que sirve para prototipos de traduccion asistida donde no se requiere calidad profesional.
- Prototipado de asistentes conversacionales en urdu: con plantilla ChatML y 494 M de parametros, permite iterar rapidamente sobre dialogos de un turno en aplicaciones de demostracion o docencia.
- Docencia e investigacion sobre ajuste de idiomas de bajos recursos: el repositorio del proyecto documenta el pipeline completo (preentrenamiento continuo con repeticion de ingles y SFT), lo que lo convierte en un caso de estudio reproducible.
- Generacion de respuestas fluidas en urdu para entornos sin GPU dedicada: al pesar 1,0 GB en safetensors, puede ejecutarse en CPU o en GPU consumer pequenas para pruebas de formato y fluidez.
- Evaluacion comparativa de tecnicas de mitigacion del olvido catastrofico: la combinacion de 70 % urdu y 30 % ingles de repeticion permite comparar perplejidad en ambos idiomas frente al modelo base.
- Resumen preliminar de articulos breves en urdu para revisar manualmente: aunque puede anadir hechos no presentes en la fuente, sirve como primer borrador que un humano debe verificar.

## Benchmarks y rendimiento

| Modelo | Perplejidad urdu | Perplejidad ingles | FLORES en-ur (chrF) | FLORES ur-en (chrF) | Juez LLM (1-10) |
|---|---|---|---|---|---|
| Qwen2.5-0.5B | 13,53 | 22,59 | no disponible | no disponible | 2,00 |
| Qwen2.5-0.5B-Instruct | 14,52 | 24,10 | 14,6 | 22,6 | 2,98 |
| qwen2.5-0.5b-urdu | 4,18 | 25,24 | 21,1 | 32,8 | 3,73 |

La perplejidad se mide sobre texto web y enciclopedico retenido en urdu e ingles; FLORES corresponde a chrF en FLORES-200 devtest; el juez es gpt-6-luna sobre 60 prompts en urdu e ingles (QA, resumen y traduccion). Ademas, en Belebele el modelo obtiene 40,9 frente a 50,1 de Qwen2.5-0.5B-Instruct.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en fp16/bf16 para los 494 M de parametros, mas el coste de la cache KV; el repo ocupa 1,0 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien cabe en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`) segun el ejemplo de la ficha; no se publican variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI son viables con los pesos safetensors, aunque no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad urdu | Juez LLM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 494 M | no disponible | 13,53 | 2,00 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible | 14,52 | 2,98 | Apache 2.0 | Hugging Face |
| qwen2.5-0.5b-urdu | 494 M | no disponible | 4,18 | 3,73 | Apache 2.0 | Hugging Face |

El modelo ajustado supera a ambos en perplejidad urdu, traduccion y puntuacion de juez, pero pierde en perplejidad ingles (25,24 frente a 22,59 del base) y en comprension lectora en ingles (40,9 frente a 50,1 de Instruct en Belebele).

## Limitaciones y advertencias

- Es un modelo de 0,5 B parametros y falla la mayoria de preguntas factuales, especialmente en urdu (aproximadamente 2/10 segun el juez en QA en urdu); las respuestas son fluidas pero confiadamente incorrectas.
- Los resumenes pueden anadir hechos que no aparecen en la fuente.
- La comprension lectora en ingles (Belebele, 40,9) es inferior a la de Qwen2.5-0.5B-Instruct (50,1).
- El autor recomienda explicitamente no usarlo donde la correccion importe.
- Solo se documentan conversaciones de un solo turno; no hay soporte verificado de tool calling, agentes ni razonamiento multi-paso.
- Cobertura linguistica limitada a urdu e ingles; no se documenta comportamiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas por el autor.
- Proyecto de curso con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawud-khan/qwen2.5-0.5b-urdu
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Codigo, datos y informe: https://github.com/dawudkhan/llm_project
