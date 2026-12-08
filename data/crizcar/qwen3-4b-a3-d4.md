# crizcar/qwen3-4b-a3-d4

## Resumen

A3 Temporal es un adapter LoRA publicado por el usuario crizcar sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo completo, sino un ajuste fino de un único agente dentro de un sistema multiagente de cuatro componentes (CalendarBot) que convierte mensajes en lenguaje natural en eventos de calendario estructurados de nueve campos. Concretamente, el adapter especializa al agente A3 para decidir, en cada paso de un bucle tipo ReAct, qué herramientas deterministas invocar (`resolver_fecha`, `normalizar_hora`, `calcular_duracion`, `extraer_recordatorio`, `extraer_zona_horaria`, `extraer_recurrencia`, `expandir_participantes`) o si debe terminar, emitiendo un JSON con los campos `pensamiento`, `accion` y `tools`.

El problema que aborda es acotado y medible: en la iteración anterior del sistema (Deliverable 3), 8 de las 13 fallas residuales sobre 160 entradas provenían de omisiones de A3, que no llamaba a `resolver_fecha` (5 casos) ni a `expandir_participantes` (3 casos) pese a que la regla ya estaba en el prompt. El ajuste busca hacer fiable esa decisión sin modificar el prompt, de modo que la comparación entre el sistema con A3 base y con A3 ajustado use exactamente el mismo fichero de prompt (`a3_agente_v1.txt`).

El resultado reportado es una mejora del sistema completo del 92 % al 97 % de acierto en los ocho campos evaluados sobre 160 entradas, igualando el brazo de control con prompt reforzado. Es relevante ahora porque documenta un patrón habitual en ingeniería de agentes: sustituir parches de prompt por ajuste fino supervisado sobre decisiones de política de herramientas, con etiquetado determinista y trazabilidad completa del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (el repo del adapter ocupa 0.1 GB; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adapter se entrena en bf16; el base puede cuantizarse, pero no se documenta) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adapter se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El ajuste es LoRA en bf16 con r=16, alpha=32, dropout=0.05 y modulos q, k, v, o, gate, up y down. La optimizacion usa lr 0.0002, scheduler cosine, batch efectivo 16, 2.0 epocas y 1582 pasos, con perdida calculada solo sobre la respuesta del asistente (`completion_only_loss`). El entrenamiento se ejecuto en una NVIDIA H100 80GB HBM3 (pico de 36.07 GB) durante 2996.9 s, a unos 7039 tokens/s, con torch 2.11.0+cu130, transformers 5.17.0, peft 0.21.0 y trl 0.21.0. La perdida final de entrenamiento fue 0.0000 y la accion exacta en validacion 200/200.

Los datos proceden de 3350 frases sinteticas del Deliverable 2 (`train.jsonl` y `hard_dev.jsonl`), de las que 3175 son ensenables y generan 13269 pares estado-accion: paso1 3175, terminar 3175, parcial 3135, falta_clave 2800, objecion 312, terminar_obj 312, nota 180 y terminar_nota 180. El etiquetado es determinista, sin modelo generador: la accion asignada es la politica de llamar a las herramientas que la frase pide segun las reglas 1-2 del prompt, y se descarta la frase si alguna herramienta no reproduce su ground truth. La separacion con el conjunto de evaluacion es estricta: 0 solapes exactos, similitud maxima de 0.467 con 3-gramas de palabras (umbral 0.5) y 0.57 con 3-gramas de caracteres (umbral 0.8). El hash sha256 del dataset es `5fec3fcd144678a279a5d5981802b4073f8107769a61c1dfd66e83abddda6c87`.

## Capacidades

- Decision de politica de herramientas en un bucle ReAct: dado el estado del agente, emite un JSON con pensamiento, accion (`llamar` o `terminar`) y lista de herramientas.
- Invocacion de siete herramientas deterministas de dominio temporal y de calendario: resolucion de fechas, normalizacion de horas, calculo de duracion, extraccion de recordatorios, de zona horaria, de recurrencia y expansion de participantes.
- Manejo de estados parciales y de falta de claves: el dataset incluye ejemplos de `parcial`, `falta_clave`, `objecion`, `nota` y sus respectivas acciones de terminacion.
- Soporte bilingue es/en, limitado al dominio de agendado de eventos.
- No incluye vision, audio, modo thinking explicito ni generacion de texto abierta como objetivo; su salida esta constrenida al esquema JSON del agente.
- No se documenta soporte generico de function calling fuera del conjunto cerrado de herramientas del sistema CalendarBot.

## Casos de uso

- Sistema de agendado conversacional: el adapter se inserta como agente A3 dentro del pipeline CalendarBot para transformar mensajes como "reunion el jueves que viene a las 15:30 con Ana y Luis" en llamadas encadenadas a `resolver_fecha`, `normalizar_hora` y `expandir_participantes`, y finalmente en un evento de nueve campos.
- Asistente de calendario integrado en correo o mensajeria: al recibir un texto libre, el agente decide que normalizaciones temporales aplicar antes de construir el evento, reduciendo errores de fechas relativas ("el proximo martes", "en dos semanas").
- Automatizacion de recordatorios: el agente invoca `extraer_recordatorio` cuando la frase incluye una antelacion ("avisame 10 minutos antes"), lo que permite generar notificaciones sin postprocesado adicional.
- Gestion de reuniones recurrentes: mediante `extraer_recurrencia`, el agente identifica patrones como "todas las semanas" y los propaga al evento estructurado.
- Coordinacion de agendas con multiples asistentes: `expandir_participantes` resuelve listas de nombres o grupos en el paso correcto del bucle, lo que evita que el evento se cree con participantes incompletos.
- Evaluacion y depuracion de agentes: al estar entrenado con etiquetado determinista y con hash de dataset publicado, sirve como referencia reproducible para comparar politicas de herramientas basadas en prompt frente a politicas ajustadas por LoRA.
- Investigacion sobre sustitucion de prompt engineering por fine-tuning: el par E4P/E4FT (control con prompt reforzado frente a adapter) permite medir si el ajuste iguala a la solucion manual sin tocar el prompt.

## Benchmarks y rendimiento

Resultados reportados sobre los mismos 160 inputs y con el mismo criterio de ocho campos correctos. A = diagnostico (n=93), B = por clase de falla (n=41), C = redactadas sin conocer el sistema (n=26), D = set ciego nuevo (n=48).

| Brazo | A | B | C | Total | D |
|---|---|---|---|---|---|
| E0: prompt directo, modelo base | 1/93 (1 %) | 4/41 (10 %) | 0/26 (0 %) | 5/160 (3 %) | 1/48 (2 %) |
| E1: solucion D2 | 82/93 (88 %) | 20/41 (49 %) | 17/26 (65 %) | 119/160 (74 %) | 13/48 (27 %) |
| E4: agentes D3 (A3 base) | 88/93 (95 %) | 38/41 (93 %) | 21/26 (81 %) | 147/160 (92 %) | 12/48 (25 %) |
| E4P: control, A3 base con prompt reforzado | 93/93 (100 %) | 40/41 (98 %) | 22/26 (85 %) | 155/160 (97 %) | 14/48 (29 %) |
| E4FT: agentes con A3 ajustado | 93/93 (100 %) | 40/41 (98 %) | 22/26 (85 %) | 155/160 (97 %) | 14/48 (29 %) |

En validacion interna del adapter, la accion exacta fue 200/200. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia: el adapter pesa 0.1 GB y se carga junto al modelo base Qwen3-4B-Instruct-2507. En bf16 el base requiere aproximadamente 8 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2.5-3 GB (estimaciones a partir del tamano del base, no publicadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16. Una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten ejecutar el base en bf16 con margen amplio; una RTX 4060 Ti de 16 GB o una RTX 3060 de 12 GB son suficientes en bf16 o 8 bits. Para servir en produccion con concurrencia, A100 o H100 son las opciones documentadas en el entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza el base.
- Despliegue: la model card solo documenta el uso con transformers y peft (`PeftModel.from_pretrained`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adapter LoRA sobre un base estandar podria fusionarse con los pesos para su uso en esos motores.
- Latencia y throughput: no disponibles para inferencia. El unico dato de rendimiento es de entrenamiento (7039 tokens/s en H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crizcar/qwen3-4b-a3-d4 | 4B (base) + adapter LoRA r=16 | no disponible | Politica de herramientas para agente de calendario | apache-2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion proporcionada | Modelo generalista de instrucciones | apache-2.0 | Hugging Face |
| Sistema CalendarBot D3 con A3 base y prompt reforzado | 4B (base) | no disponible | Politica de herramientas basada en prompt | apache-2.0 | Repositorio GitHub del proyecto |

La comparativa relevante no es frente a otros modelos generalistas, sino frente al mismo base sin ajustar y frente al control con prompt reforzado: el adapter iguala al control (155/160 en ambos casos) y supera al A3 base sin prompt reforzado (147/160). No se dispone de comparacion con otros adapters especializados en tool calling de dominio calendario.

## Limitaciones y advertencias

- Solo ajusta la politica de herramientas de A3; las herramientas siguen siendo deterministas y el adapter no corrige lo que ellas no cubren, como zonas horarias distintas de Madrid o Argentina o expresiones del tipo "sab 24 oct".
- Entrenado exclusivamente con frases sinteticas y evaluado con frases redactadas por el equipo con n pequeno, lo que limita la generalizacion a lenguaje real de usuarios.
- Un solo entrenamiento y una sola semilla: no hay estimacion de varianza entre ejecuciones.
- El conjunto ciego D muestra un rendimiento bajo en todos los brazos (14/48, 29 %), lo que sugiere que el sistema completo aun tiene margen de mejora fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion en la seleccion de herramientas: el agente podria invocar herramientas no requeridas por la frase, aunque el etiquetado determinista y el `completion_only_loss` reducen este riesgo en el dominio entrenado.
- Uso comercial permitido por la licencia apache-2.0, tanto del adapter como del base, sin restricciones adicionales documentadas.
- El adapter no es util fuera del sistema CalendarBot: el prompt del agente y el formato del mensaje estan en el repositorio y son necesarios para reproducir el comportamiento.
- No se documentan sesgos especificos; al estar entrenado con frases sinteticas de dominio acotado, los sesgos linguisticos y culturales del base Qwen3-4B-Instruct-2507 se heredan sin mitigacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/crizcar/qwen3-4b-a3-d4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del proyecto: https://github.com/maty20arriagada/SML-GEN-AI-for-Calendar-services
- Carpeta del Deliverable 4: https://github.com/maty20arriagada/SML-GEN-AI-for-Calendar-services/tree/main/Deliverable4
- Prompt del agente A3: https://github.com/maty20arriagada/SML-GEN-AI-for-Calendar-services/blob/main/Deliverable3/deliverable3/prompts/a3_agente_v1.txt
