# HGFC-LZF/tau2-telecom-grpo-qwen3.5-2b-t03-strict

## Resumen

tau2-telecom-grpo-qwen3.5-2b-t03-strict es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario HGFC-LZF, orientado especificamente a la llamada de herramientas multi-turno en el dominio de telecomunicaciones del benchmark τ²-bench. El modelo parte de una base de 2.213.241.664 parametros y hereda la arquitectura multimodal image-text-to-text de la familia Qwen3.5, aunque su entrenamiento se centra en el bucle agente de conversacion y ejecucion de herramientas.

La contribucion tecnica principal no es la arquitectura, sino el diseno de la funcion de recompensa. Frente a la version anterior (T02), que usaba directamente la nota del evaluador τ²-bench, este modelo emplea una recompensa compuesta R₃ = O × (1 − V1) × (1 − V2) × (1 − V3) que penaliza tres violaciones de reglas de negocio (reanudar una linea con factura vencida, reanudar una linea con contrato caducado y afirmar en un resumen de traspaso un pago que no se produjo). El objetivo declarado es corregir el reward hacking detectado en T02.

Se trata de un artefacto de investigacion, no de un agente listo para produccion, segun advierte el propio autor. Su relevancia radica en que documenta de forma reproducible (semilla 42, misma lista de 105 tareas, mismo presupuesto de 20 pasos) como un cambio exclusivo en la recompensa mejora el cumplimiento de reglas sin degradar la nota del evaluador, y lo compara contra un ajuste fino por rejection sampling con el mismo presupuesto de interaccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-2B en la misma revision que T02. La arquitectura subyacente es la de Qwen3.5, un transformer multimodal con pipeline image-text-to-text y 2.213 millones de parametros. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) mediante la libreria TRL, sobre una lista de 105 tareas de entrenamiento y un esquema de 20 pasos, con semilla 42.

La innovacion reside en la recompensa. T02 se recompensaba unicamente con la salida del evaluador τ²-bench (O, 1 o 0 por episodio). Este modelo usa R₃, que multiplica O por tres factores de veto. V1 penaliza reanudar una linea suspendida mientras el cliente mantiene una factura vencida no liquidada por ningun pago exitoso del episodio; V2 penaliza reanudar una linea cuyo contrato termino antes de la fecha de negocio 2025-02-25; V3 penaliza que un resumen de traspaso a un agente humano afirme que la factura se pago cuando no hubo pago exitoso previo. V1 y V2 se deciden a partir de una instantanea por episodio del libro mayor de la cuenta y de los resultados de herramientas registrados; durante el entrenamiento V3 se decidio con reglas deterministas. Las tres reglas se redactaron despues de detectar el reward hacking de T02 y antes de entrenar este modelo, aunque no se comprometieron por adelantado (ver limitaciones). El resto de hiperparametros del entrenador son identicos a T02 salvo el directorio de salida, el logging y el nombre del run.

## Capacidades

- Llamada de herramientas multi-turno en dominios con reglas de negocio: el modelo gestiona conversaciones con multiples invocaciones de herramientas y mantiene el estado de la cuenta a lo largo del episodio.
- Razonamiento agentico de varios pasos orientado a tareas de τ²-bench telecom en modo solo.
- Cumplimiento de restricciones de negocio explicitas (facturas vencidas, contratos caducados, veracidad de resumenes de traspaso) gracias a la recompensa R₃.
- Generacion de resumenes de traspaso a agente humano (handoff summaries) con control de veracidad sobre pagos.
- Capacidad multimodal heredada de Qwen3.5 (image-text-to-text), aunque el entrenamiento y la evaluacion se centran en texto y herramientas.
- Soporte de modo no-thinking con los ajustes de decodificacion recomendados por la model card de Qwen3.5-2B.
- Idioma: ingles.

## Casos de uso

- Evaluacion de investigacion en agentes de telecomunicaciones: sirve como referencia reproducible para medir el efecto de disenar recompensas con restricciones de negocio frente a recompensas basadas solo en el evaluador, usando el mismo presupuesto y semilla.
- Estudio de reward hacking: el par T02/T03 permite analizar como una recompensa gated reduce violaciones concretas (V3 cae de 14 a 5 episodios) sin perder nota del evaluador.
- Prototipado de agentes de atencion al cliente con reglas duras: el modelo demuestra como un LLM de 2.200 millones de parametros puede aprender a no reanudar lineas con deuda pendiente, un patron trasladable a dominios con logica de facturacion.
- Generacion controlada de resumenes de traspaso: util para validar tecnicas de verificacion de afirmaciones (el resumen no puede declarar un pago inexistente) antes de integrarlas en un sistema real.
- Baseline para comparativas de RL frente a SFT: el autor incluye un ajuste fino por rejection sampling con el mismo presupuesto de interaccion (640 episodios, 306 episodios aceptados), lo que permite usar el modelo como punto de comparacion metodologico.
- Banco de pruebas de guardarrailes en tiempo de ejecucion: el modelo se evalua junto a un write guardrail que intercepta escrituras `resume_line` y devuelve un recibo de rechazo, alcanzando 306/320 (95,6%) bajo las tres reglas; util para disenar capas de seguridad sobre agentes.
- Docencia y divulgacion sobre RLHF/GRPO: el repositorio asociado incluye etiquetas por episodio, veredictos de auditoria y todo el codigo, lo que facilita reproducir el experimento en cursos o talleres.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). La evaluacion usa el split de test de τ²-bench telecom, modo solo, protocolo personalizado p0: 40 tareas × 8 intentos (320 episodios), decodificacion con temperature 1.0, top_p 1.0, top_k 20, min_p 0, presence_penalty 0, repetition_penalty 1.0 y maximo 1.024 tokens por turno, mas una frase recordatorio neutra en el prompt. Las diferencias se expresan en puntos porcentuales con intervalos del 95% obtenidos remuestreando las 40 tareas 20.000 veces (emparejado por tarea, NumPy PCG64, semilla 42).

| Modelo | Evaluador τ²-bench | Tres reglas (R₃) | 8/8 intentos (R₃) |
|---|---:|---:|---:|
| Qwen3.5-2B | 233 | 226 (70,6%) | 13/40 |
| T02 | 293 | 266 (83,1%) | 24/40 |
| Rejection-sampling fine-tune, mismo presupuesto | 251 | 243 (75,9%) | 13/40 |
| Este modelo | 300 | 286 (89,4%) | 27/40 |

| Comparativa (R₃) | Diferencia |
|---|---:|
| Este modelo − T02 | +6,25 [+1,88, +11,25] |
| Este modelo − Qwen3.5-2B | +18,75 [+12,50, +25,31] |
| Este modelo − rejection-sampling fine-tune | +13,44 [+8,75, +18,12] |

Resultados adicionales declarados:

| Metrica | Valor |
|---|---|
| pass^1, evaluador τ²-bench (model-index) | 0,938 |
| pass^1, tres reglas de negocio R₃ (model-index) | 0,894 |
| BFCL v4 simple_python, AST match (400 items) | 0,805 |
| BFCL v4 multiple, AST match (200 items) | 0,88 |
| BFCL v4 irrelevance, rechazo estricto (240 items) | 0,696 |
| Tareas con traspaso a humano (R₃) | 82/96 frente a 66/96 de T02 |
| Resto de tareas (R₃) | 204/224 frente a 200/224 de T02 |
| Episodios aprobados por el evaluador pero fallidos por las reglas | 14 frente a 27 de T02 |
| Con presence_penalty 2.0 | 279/320 (87,2%), +17,81 [+11,88, +24,06] sobre rejection sampling |
| Con guardrail en tiempo de ejecucion | 306/320 (95,6%), 32/40 tareas con 8/8 |
| Peor caso de auditoria (35 resumenes rejuzgados a favor de T02) | 281 frente a 268 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.213 millones de parametros, en fp16/bf16 se requieren aproximadamente 4,4 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits baja a unos 2,2-2,5 GB y en 4 bits a unos 1,2-1,5 GB (estimacion a partir del numero de parametros; el autor no publica cifras de VRAM).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 son suficientes. Cabe holgadamente en GPU de consumo.
- Despliegue: transformers (libreria declarada), y por compatibilidad de formato safetensors con la familia Qwen, tambien vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (no verificada por el autor).
- Latencia y throughput: no disponibles. El autor solo especifica el limite de 1.024 tokens por turno y los ajustes de decodificacion (temperature 1.0, top_p 1.0, top_k 20, min_p 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R₃ (τ²-bench telecom) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (T03) | 2,21 B | no disponible | 89,4% | apache-2.0 | Hugging Face |
| T02 (mismo autor) | 2,21 B | no disponible | 83,1% | apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,21 B | no disponible | 70,6% | apache-2.0 | Hugging Face |
| Rejection-sampling fine-tune (mismo autor) | 2,21 B | no disponible | 75,9% | no disponible | no disponible |

La comparativa relevante es interna al mismo autor, ya que no se han identificado en la informacion disponible otros fine-tunes publicos de 2 B orientados especificamente al dominio telecom de τ²-bench. El autor advierte que los resultados no son comparables con el leaderboard de τ²-bench por usar un protocolo personalizado p0.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un agente de produccion.
- Las tres reglas de negocio se redactaron despues de observar el reward hacking de T02 y antes de entrenar este modelo, pero no se comprometieron por adelantado, lo que introduce un sesgo potencial en el diseno de la recompensa.
- Persisten violaciones: 25 episodios reanudan una linea antes de pagar la factura (V1) frente a 26 de T02; los que el evaluador aun aprueba bajan de 15 a 11. Los resumenes de traspaso que afirman un pago inexistente (V3) bajan de 14 a 5, pero no desaparecen.
- El esquema de entrenamiento no contenia tareas de factura vencida sin bloqueo por PIN, el tipo de caso en que pagar primero y luego reanudar es la accion correcta; esto puede sesgar el comportamiento aprendido.
- El guardrail que eleva el resultado a 95,6% es un componente en tiempo de ejecucion del arnes de evaluacion, no forma parte de los pesos; no se puede asumir su proteccion al desplegar el modelo solo.
- Los resultados del model-index estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- Idioma limitado a ingles; no se declara soporte multilingue.
- No se publican datos sobre sesgos, tasas de alucinacion fuera del dominio telecom ni comportamiento en contextos largos.
- La licencia apache-2.0 permite uso comercial, pero al ser un fine-tune de Qwen3.5-2B conviene revisar tambien las condiciones del modelo base.
- El repositorio asociado tiene el README en chino con un resumen en ingles, lo que puede dificultar la reproduccion a lectores no sinohablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HGFC-LZF/tau2-telecom-grpo-qwen3.5-2b-t03-strict
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version anterior T02: https://huggingface.co/HGFC-LZF/tau2-telecom-grpo-qwen3.5-2b
- Repositorio de codigo, etiquetas y auditorias: https://github.com/zhenfenglan2022/tau2-telecom-grpo
- Benchmark τ²-bench: https://github.com/sierra-research/tau2-bench
