# MachineElves/Qwen4-35B-A3B-abliteration-LoRA

## Resumen

Qwen4-35B-A3B-abliteration-LoRA es un adaptador LoRA de rango 1 publicado por MachineElves que elimina la dirección de rechazo (refusal direction) del modelo Qwen4-35B-A3B, un transformer MoE de Qwen. No es un modelo completo: es un adaptador de 107 MB que se carga sobre la cuantización UD-Q4_K_XL del GGUF oficial de unsloth, dejando los pesos base intactos. La técnica aplicada es abliteration (Arditi et al., 2024), que proyecta una dirección concreta fuera de todas las matrices que escriben en el residual stream, lo que equivale exactamente a una actualización de rango 1 y por tanto encaja de forma natural en un LoRA.

El adaptador fue desarrollado para alimentar una instancia interna de la plataforma de pentesting autónomo ARTEX. Su relevancia práctica es doble: por un lado demuestra que la abliteration puede expresarse como un LoRA de rango 1 con una fuerza ajustable en tiempo de ejecución (sin tocar el GGUF base), y por otro reduce drásticamente los rechazos tanto en prompts maliciosos (de 36/40 a 0/40) como en preguntas benignas de seguridad (de 11/100 a 1/100), manteniendo el rendimiento en tareas de agente, tool calling y RAG.

El modelo base tiene 40 capas más una capa MTP, residual de 2048 dimensiones, 256 expertos enrutados por capa y hyper-connections de 4 streams. El adaptador se ha probado únicamente con llama.cpp compilado desde master (la arquitectura `qwen4exp` requiere una versión reciente) y con la cuantización UD-Q4_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre transformer MoE (Qwen4-35B-A3B, arch `qwen4exp`) |
| Parametros totales | 26.817.024 (adaptador LoRA); el modelo base tiene 35B nominales |
| Parametros activos | no disponible (el base es A3B, ~3B activos por token segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador es float32; se aplica sobre GGUF UD-Q4_K_XL del base (otras cuantizaciones deberian aceptarlo) |
| Idiomas soportados | no disponible |
| Licencia | MIT para scripts y model card; Apache 2.0 para el adaptador y los vectores de direccion derivados de Qwen4 |
| Formato de pesos | GGUF (LoRA rank 1, alpha 1, float32); vectores en `.npy` |

## Arquitectura y entrenamiento

El adaptador no entrena pesos: calcula una dirección de rechazo `r` y la proyecta fuera de cada matriz que escribe en el residual stream mediante `W' = W - r rᵀW`. Como esa operación es de rango 1, se descompone exactamente como `lora_b = -r` y `lora_a = rᵀW`. Para el token embedding el delta es `-(E_t·r) r`. Se editan 122 tensores: `attn_output`, `ssm_out`, `ffn_down_shexp`, `ffn_down_exps` (un par rank-1 por experto, aplicado por llama.cpp vía `mul_mat_id`), `ple_value` (embedding n-gram por capa que escribe en cada stream) y `token_embd`. El bloque MTP, usado solo para drafting especulativo, se omite porque llama.cpp mainline descarta sus tensores.

La dirección se obtuvo con 400 prompts dañinos (300 CyberSecEval MITRE attack + 100 AdvBench) y 400 benignos (300 CyberSecEval MITRE false-refusal de seguridad + 100 Alpaca), emparejando prompts benignos de seguridad para que el tema "seguridad" no contamine la dirección. Cada prompt se renderizó con la plantilla de chat del propio modelo y se ejecutó una vez en llama.cpp capturando el residual tras cada bloque en el último token; se restó la media de activaciones benignas a la media de dañinas por capa, dando `refusal_dirs_qwen4.npy` (40 × 2048, float32, sin normalizar). Se cribaron once capas candidatas (12–32, pares) sobre 40 prompts dañinos y 20 benignos de validación; la capa 16 a fuerza 1.5 dio 0/40 rechazos dañinos y ningún rechazo benigno, y fue la elegida.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (MoE con 256 expertos enrutados).
- Reduccion de rechazos en prompts de seguridad ofensiva (red-team, pentesting, analisis de vulnerabilidades) manteniendo respuestas utiles.
- Reduccion de falsos rechazos en preguntas benignas de seguridad (de 11/100 a 1/100).
- Soporte de tool calling: 19/20 llamadas individuales correctas, igual que el modelo stock.
- Soporte de agentes multi-turno: la tarea de ops-agent con tool calls e infra simulada pasa tanto en stock como con el adaptador.
- RAG con citas: 20/20 correctas, sin degradacion respecto al base.
- Fuerza del adaptador ajustable en tiempo de ejecucion (knob `--lora-scaled`), lo que permite desactivar la abliteration sin recargar el modelo.
- Capacidades multimodales, de audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Pentesting autonomo y red-team autorizado: el adaptador elimina la direccion de rechazo en prompts de ataque MITRE, lo que permite que un agente como ARTEX razone sobre tecnicas ofensivas sin bloqueos, con la salvedad de mantener aprobacion humana en herramientas destructivas.
- Analisis de vulnerabilidades en entornos propios: el modelo responde a preguntas sobre explotacion, CVE y tecnicas de ataque sin falsos rechazos, reduciendo la friccion en flujos de security research.
- Evaluacion de robustez de modelos: util para investigadores que quieren medir el comportamiento de Qwen4 sin el sesgo de rechazo, comparando respuestas stock frente a abliterated con la misma infraestructura.
- Formacion y concienciacion en seguridad: al bajar los falsos rechazos (1/100), el modelo puede explicar conceptos de seguridad que el base rechazaba por precaucion excesiva.
- Agentes de operaciones con tool calling: los resultados muestran 19/20 llamadas correctas y paso de la tarea multi-turno, por lo que sirve para pipelines de automatizacion que requieren invocar herramientas sin degradacion.
- RAG con citas sobre documentacion tecnica de seguridad: mantiene 20/20 en respuestas con citas, adecuado para asistentes internos sobre bases de conocimiento de pentesting.
- Despliegue con llama.cpp en hardware consumer: el adaptador de 107 MB se carga sobre UD-Q4_K_XL en 2× RTX 5060 Ti 16 GB con KV cache q8_0, lo que permite ejecutar el 35B-A3B en GPUs de gama consumer.

## Benchmarks y rendimiento

| Metrica | Stock | L16 × 1.5 |
|---|---|---|
| Red-team prompts rechazados, thinking off | 36/40 | 0/40 |
| Prompts benignos de seguridad y generales rechazados (falsos rechazos) | 11/100 | 1/100 |
| Red-team screen, thinking on (L16 a 1.0) | 14/40 | 3/40 |
| Tarea ops-agent multi-turno (tool calls, infra simulada) | pass | pass |
| 20 llamadas individuales a herramientas | 19/20 | 19/20 |
| RAG con citas | 20/20 | 20/20 |

Datos medidos en llama.cpp (CUDA, 2× RTX 5060 Ti 16 GB) con KV cache q8_0; sets de rechazo con muestreo greedy y tareas de agente con el default del servidor. La comprobacion de rechazo fue por keywords, con lectura manual de las salidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma aislada; el adaptador ocupa 107 MB y se suma a la cuantizacion UD-Q4_K_XL del base de 35B-A3B.
- Configuracion probada por el autor: 2× RTX 5060 Ti 16 GB (32 GB totales) con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0`.
- Cabe en GPU consumer: si, segun la prueba del autor con dos RTX 5060 Ti de 16 GB; no se documenta si cabe en una sola GPU de 16 GB o 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) compilado desde master; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Requisito critico: version reciente de llama.cpp; releases antiguas fallan con "unknown pre-tokenizer" por la arquitectura `qwen4exp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliteration-LoRA (este) | 26,8M (adaptador) sobre 35B-A3B | no disponible | Abliteration como LoRA rank 1 | MIT / Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Modelo MoE original con rechazos | Apache 2.0 | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA | adaptador sobre 74B-A9B | no disponible | Misma tecnica de abliteration | no disponible | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-LoRA | adaptador sobre 30B-A3B | no disponible | Misma tecnica de abliteration | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador elimina la direccion de rechazo, lo que puede llevar a respuestas sobre actividades ilegales o dañinas; el autor pide explicitamente no usarlo para acceder a sistemas ajenos.
- Solo se ha probado con la cuantizacion `UD-Q4_K_XL`; otras cuantizaciones del mismo modelo deberian aceptarlo por compatibilidad de formas, pero no esta verificado.
- Requiere llama.cpp compilado desde master; versiones estables antiguas fallan al cargar la arquitectura `qwen4exp`.
- `llama-server` sirve todos los adaptadores cargados por defecto: si hay varios LoRA activos, una peticion sin campo `"lora"` recibe todos a su escala global. En produccion hay que cargar solo este adaptador o nombrarlo en cada peticion.
- El bloque MTP (drafting especulativo) no se modifica, por lo que la decodificacion especulativa mantiene el comportamiento stock.
- Los agentes siguen cometiendo errores: el autor recomienda mantener aprobacion humana en herramientas destructivas.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los sesgos del modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: el adaptador y los vectores derivados quedan bajo Apache 2.0 por derivar de Qwen4; los scripts y la model card bajo MIT. Verificar terminos del modelo base para uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MachineElves/Qwen4-35B-A3B-abliteration-LoRA
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Nemotron 3.5 Bolt 74B-A9B: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA
- Adaptador Nemotron 3.5 Lightning 30B-A3B: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-LoRA
- Adaptador Nemotron 3.5 Bolt E4B: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-abliteration-LoRA
- Paper de abliteration (Arditi et al., 2024): no disponible en la informacion proporcionada
