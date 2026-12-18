# Gorky117/edgebi-m1-aiforall

## Resumen

EdgeBI M1 (`AI for ALL`) es un adaptador LoRA de inteligencia de negocio desarrollado por Gorky117 sobre el modelo base Qwen/Qwen3.5-0.8B. Se ha entrenado mediante QLoRA de 4 bits (NF4) para responder consultas de business intelligence en ingles, hindi en escritura devanagari y hinglish romanizado, con especial enfasis en mantener la disciplina de escritura (evitar mezclar devanagari en respuestas en hinglish) y en rechazar explicitamente las peticiones cuando faltan datos requeridos.

El adaptador ocupa 45,6 MB (`adapter_model.safetensors`) junto con el tokenizador, lo que lo hace apto para despliegue en el borde (edge) y para su posterior fusion y cuantizacion. El entrenamiento se realizo con destilacion sintetica desde Qwen/Qwen3-4B-Instruct-2507 sobre un corpus de 2.376 registros, reduciendo la perdida de validacion de 2,4533 a 0,8168 en una sola epoca.

Es relevante ahora porque demuestra que un modelo de 0,8B de parametros puede adquirir competencias de dominio concretas mediante adaptadores pequenos y economicos, aunque el propio autor advierte que la aritmetica multi-paso sin herramientas es inconsistente (5 de 8 en su prueba de estres) y que la version M1 es una vista previa para desarrolladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-0.8B) con adaptador LoRA |
| Parametros totales | No disponible (base de 0,8B; adaptador LoRA de 45,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; cuantizacion posterior (GGUF, etc.) no documentada |
| Idiomas soportados | Ingles, hindi (devanagari) y hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + tokenizador |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8B de parametros. El adaptador se entreno con QLoRA de 4 bits en formato NF4, con rango `r=16`, `lora_alpha=32`, tasa de aprendizaje `1.5e-4`, una epoca y 297 pasos de optimizacion. El corpus de entrenamiento consistio en 2.376 registros sinteticos generados mediante destilacion desde Qwen/Qwen3-4B-Instruct-2507.

La innovacion tecnica destacable no esta en la arquitectura sino en el procedimiento: destilacion sintetica desde un modelo mayor hacia un adaptador LoRA sobre un modelo pequeno, con enfasis en disciplina de escritura (4 de 4 salidas limpias en hinglish sin contaminacion de devanagari en comprobaciones puntuales) y en comportamiento de rechazo ante datos ausentes. La perdida de validacion sobre 120 registros reservados paso de 2,4533 (base) a 0,8168 (SFT), una reduccion de aproximadamente el 67 %. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional orientada a business intelligence (margenes, EBITDA, inventario, ventas, descuentos).
- Multilinguee con disciplina de escritura: ingles, hindi en devanagari y hinglish romanizado, evitando mezclar alfabetos.
- Rechazo explicito ante ambiguedad o datos ausentes: indica que informacion falta en lugar de inventarla.
- Razonamiento aritmetico basico de negocio, aunque inconsistente en cadenas multi-paso (5 de 8 en la prueba de estres del autor).
- Formato de chat mediante plantilla de conversacion (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consultas financieras en ingles e hindi: el modelo responde preguntas sobre margenes, EBITDA y comparativas interanuales en el mismo idioma del usuario, lo que resulta adecuado para equipos con personal angloparlante e hispanohablante de hindi.
- Atencion a usuarios en hinglish: al mantener disciplina de escritura (4 de 4 salidas limpias en las comprobaciones del autor), puede gestionar conversaciones informales de negocio en hinglish romanizado sin deriva a devanagari.
- Validacion de datos incompletos en flujos de BI: cuando el usuario no aporta el historico de inventario o ventas necesario, el modelo indica que falta en lugar de suponer cifras, util para evitar errores en informes.
- Prototipado en el borde: con 45,6 MB de adaptador puede desplegarse en entornos locales de baja capacidad para pruebas de concepto de asistentes de negocio sin depender de la nube.
- Formacion de pipelines con herramientas deterministas: el autor recomienda emparejar el modelo con SQL, Python o una calculadora para que el modelo interprete la intencion y formatee la respuesta mientras la herramienta calcula los numeros exactos.
- Generacion de borradores de respuestas de negocio en varios idiomas para revision humana: util en equipos que necesitan primeras versiones en ingles, hindi o hinglish antes de validacion.
- Evaluacion comparativa de adaptadores LoRA economicos: sirve como referencia para desarrolladores que quieran medir el efecto de QLoRA sobre modelos de 0,8B en tareas de dominio.

## Benchmarks y rendimiento

El autor publica los siguientes resultados en la model card:

| Prueba | Resultado |
|---|---|
| Perdida de validacion (base Qwen/Qwen3.5-0.8B) | 2,4533 |
| Perdida de validacion (EdgeBI M1 SFT) | 0,8168 |
| Delta de perdida de validacion | -1,6365 (aprox. -67 %) |
| Prueba de estres de matematicas de negocio (8 prompts, sin herramientas) | 5/8 superados |
| Prompts superados | EN_MARGIN, EN_MISSING, HG_DISCOUNT, HG_REFUSAL, HI_PROFIT |
| Prompts fallidos | EN_BREAK_EVEN, EN_RECON, HG_MARGIN |
| Disciplina de escritura en hinglish (comprobaciones puntuales) | 4/4 sin contaminacion de devanagari |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,8B de parametros y el adaptador 45,6 MB, por lo que en precision FP16 el peso del modelo ronda los 1,6 GB y en cuantizacion de 4 bits aproximadamente 0,4-0,5 GB, mas la sobrecarga del runtime.
- GPU recomendadas: no documentadas por el autor; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superiores) deberia ser suficiente en FP16, y tarjetas con 4 GB o menos en cuantizacion.
- Cabe en GPU consumer: si, dado el tamano del modelo base y del adaptador.
- Opciones de despliegue: el quickstart oficial usa Transformers + PEFT (`PeftModel.from_pretrained`) con `torch.float16` y `device_map="auto"`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI; el adaptador requeriria fusionarse con el modelo base antes de usar formatos como GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeBI M1 (Gorky117) | 0,8B base + LoRA de 45,6 MB | No disponible | BI multilinguee (en, hi, hinglish) con rechazo de datos ausentes | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | 4B | No disponible | Modelo generalista instruct | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Aritmetica multi-paso inconsistente: el propio autor senala que, al ser un modelo de 0,8B, la inferencia pura de calculos multi-paso falla (5 de 8 en la prueba de estres). Para produccion en finanzas, impuestos/GST o conciliacion recomienda emparejarlo con una herramienta determinista (SQL, Python, calculadora), prevista para M2.
- Vista previa para desarrolladores: la version M1 esta pensada para pruebas y evaluacion; no debe usarse sin asistencia para presentaciones financieras, legales o fiscales.
- Riesgo de alucinacion: aunque el modelo tiene comportamiento de rechazo ante datos ausentes, no hay garantia de que no invente cifras en todos los casos.
- Cobertura de idiomas limitada: solo ingles, hindi en devanagari y hinglish romanizado; no se documenta soporte para castellano ni otros idiomas.
- Contexto no documentado: se desconoce la longitud maxima de contexto efectiva, lo que limita el diseno de conversaciones largas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse antes de produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el tamano del repo figura como 0,0 GB, aunque la model card indica 45,6 MB para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Gorky117/edgebi-m1-aiforall
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor (destilacion sintetica): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
