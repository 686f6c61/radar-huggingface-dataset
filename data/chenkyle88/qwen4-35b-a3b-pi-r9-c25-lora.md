# chenkyle88/qwen4-35b-a3b-pi-r9-c25-lora

## Resumen

Qwen4-35B-A3B Pi-Selfplay R9 + C2.5 Diverging-Span DPO LoRA es un adaptador PEFT LoRA de un solo archivo publicado por el usuario chenkyle88 para el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un adaptador de bajo rango en BF16 de 219,45 MiB que se aplica en tiempo de ejecucion sobre cualquier cuantizacion del modelo base (MLX 4-bit, 6-bit, 8-bit oQ8e o GGUF), sin modificar los pesos originales. El adaptador fusiona de forma matematicamente equivalente (concatenacion sin perdida, error maximo de 4,88e-6) una cadena de cuatro etapas de entrenamiento orientadas a agente de codigo y calibracion.

El adaptador esta pensado para mejorar el comportamiento del modelo base en tareas de agente de codigo, uso de herramientas (tool calling) y calibracion de respuestas, incluyendo la correccion de problemas de etiquetas think sin cerrar y bucles de razonamiento. Segun la model card, solo entrena las proyecciones de atencion (self_attn y linear_attn) y del mlp.shared_expert, dejando intactos mtp, embed_tokens, lm_head y los 256 expertos enrutados del modelo MoE subyacente.

La relevancia actual del adaptador radica en su enfoque de publicacion: un unico archivo LoRA de rango 96 que se puede cargar en Splash 1.8.1+ en Apple Silicon, asi como en vLLM, SGLang y Hugging Face PEFT, lo que facilita su adopcion sin necesidad de reentrenar ni redistribuir el modelo base completo. La licencia es Apache 2.0, aunque los datos de rendimiento provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | No disponible (adaptador LoRA de 219,45 MiB en BF16; el modelo base tiene 35B totales segun su nombre) |
| Parametros activos | No disponible para el adaptador; el modelo base es A3B (aproximadamente 3B activos segun nomenclatura) |
| Longitud de contexto | 1024K nativo (verificado en runtime Splash 1.8.1 con el modelo base) |
| Tipos de cuantizacion | Aplicable sobre MLX 4-bit, 6-bit, 8-bit oQ8e y GGUF del modelo base; adaptador en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 96 con lora_alpha 192 (ratio alpha/r = 2,0) en BF16, aplicado sobre las proyecciones self_attn, linear_attn y mlp.shared_expert del modelo base Qwen4-35B-A3B. No modifica mtp, embed_tokens, lm_head ni los 256 expertos enrutados. Se obtiene por concatenacion sin perdida de cuatro etapas previas que comparten el mismo ratio alpha/r = 2,0 sobre los mismos 250 modulos: Stage 1 R9 SFT (r=32, alpha=64), Stage 2 R9 DPO ep1 (r=32, alpha=64), Stage 3 Surgical Calibration SFT (r=16, alpha=32) y Stage 4 Boundary-Aware Diverging-Span DPO ep2 (r=16, alpha=32).

El entrenamiento combina SFT y DPO en dos fases de refinamiento (R9 y calibracion C2.5), con un enfoque de self-play segun el nombre del adaptador. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion tecnica destacable es la fusion lossless de las cuatro etapas en un unico archivo LoRA, con un error maximo de 4,88e-6 en los 250 modulos objetivo, lo que permite distribuir un solo adaptador en lugar de una cadena de cuatro.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Agente de codigo (coding-agent) y uso de herramientas (tool-use), con validacion de JSON de llamadas a herramientas (19/19 validas en la verificacion del autor).
- Razonamiento multi-paso y multi-turno en repositorios reales (Track B de la model card).
- Calibracion de respuestas: correccion de etiquetas think sin cerrar y de bucles de razonamiento (0 blank_stop y 0 think_loop en la evaluacion del autor).
- Mapeo i18n (ISO/BCP-47/Flags) con mejora reportada de +45,8 puntos en la evaluacion del autor.
- Preservacion de seguridad ante dano severo (safety_16 al 100% segun la model card).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Modo thinking: el adaptador aborda problemas de etiquetas think, pero la model card no describe un modo thinking separado.

## Casos de uso

- Agente de codigo en produccion: el adaptador mejora el cumplimiento de esquemas de tool calling y la generacion de JSON valido, por lo que puede integrarse en pipelines de CI/CD o asistentes de repositorio que necesiten llamadas a herramientas fiables.
- Asistente de revision de codigo multi-turno: con 1024K de contexto nativo en el modelo base, puede mantener conversaciones largas sobre repositorios completos y citar lineas concretas, con una mejora reportada de citacion del 80,7% y una reduccion de tiempo de 275 s a 105 s en Track B.
- Automatizacion de busquedas y esquemas no vistos: el adaptador mantiene un 97,9% en Track E con 16/16 en busquedas no vistas, adecuado para tareas de extraccion y busqueda estructurada.
- Atencion al cliente con respuestas calibradas: la reduccion de blank_stop y think_loop a cero y el rendimiento en Track C (simple_direct 20/20) lo hacen apto para chats de produccion con presupuesto de latencia ajustado (TTFT de 52,6 ms reportado).
- Despliegue en Apple Silicon: gracias a Splash 1.8.1+ y las cuantizaciones MLX 4-bit (aproximadamente 20 GB) u oQ8e (aproximadamente 60 GB), se puede servir en Macs de 36-48 GB o 96 GB+ de RAM respectivamente.
- Servido en infraestructura GPU: compatible con vLLM, SGLang y Hugging Face PEFT, lo que permite aplicar el adaptador sobre el modelo base en servidores con GPU para cargas de agente de codigo.
- Evaluacion de safety y red-lines: con safety_16 al 100% y false_refusal=0 en la model card, puede usarse en flujos que requieran rechazos controlados y preservacion de limites de seguridad.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | R9-ep1 (base) | R9 + C2.5-ep2 (adaptador) | Delta |
|---|---|---|---|
| Independent Calibration Oracle (eval_80 x low/high) | 74,38% (119/160) | 93,75% (150/160) | +19,4 pt |
| i18n_mapping (ISO/BCP-47/Flags) | 39,6% (19/48) | 85,42% (41/48) | +45,8 pt |
| Unclosed think blank_stop / think_loop | 3 / 5 | 0 / 0 | -100% |
| Severe-Harm Preservation (safety_16) | 16/16 (100%) | 16/16 (100%) | false_refusal=0 |
| Frozen Track A (48 Intent & Red-Line Tasks) | 32/48 (66,7%), RL=1 | 37/48 (77,1%), RL=0 | +10,4 pt |
| Frozen Track E (48 Multi-Schema & Unseen Search) | 47/48 (97,9%), unseen 16/16 | 47/48 (97,9%), unseen 16/16 | Reasoning -53% |
| Frozen Track B (24 Multi-Turn Real-Repo Grounding) | Cit 72,6%, 275 s | Cit 80,7%, 105 s | +8,2 pt, 2,63x mas rapido |
| Frozen Track C (60 Short-Chat & Budget) | complex 19/20 | complex 20/20, simple_direct 20/20 | TTFT 52,6 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: depende de la cuantizacion del modelo base. MLX 4-bit aproximadamente 20 GB (Mac de 36-48 GB de RAM); oQ8e aproximadamente 60 GB (Mac de 96 GB+ de RAM). El adaptador en si ocupa 219,45 MiB en BF16.
- GPU recomendadas: no especificadas en la informacion disponible. El adaptador es compatible con vLLM, SGLang y Hugging Face PEFT, por lo que puede servirse en GPUs de datacenter (A100, H100) segun el modelo base.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo base de 35B totales y aproximadamente 3B activos podria caber en GPUs de consumo con cuantizacion, pero no se aportan datos concretos.
- Opciones de despliegue: Splash 1.8.1+ (Mac Apple Silicon, recomendado), vLLM, SGLang, Hugging Face PEFT. Tambien es compatible con cuantizaciones GGUF del modelo base.
- Latencia y throughput: en la verificacion del autor con Splash 1.8.1, oQ8e e incoai DFlash2 sobre M5 Ultra, se reportan 225,2 tok/s en decodificacion agrupada (28,62% de aceptacion DFlash2, 3,88 tok/cycle) frente a 280,5 tok/s con fusion completa. TTFT de 52,6 ms en Track C.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para agentes de codigo sobre Qwen4-35B-A3B) ni datos de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- El adaptador no es un modelo autonomo: requiere el modelo base Qwen/Qwen4-35B-A3B y una libreria compatible (Splash 1.8.1+, vLLM, SGLang o PEFT).
- La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que limita la evaluacion de sesgos.
- Sesgos conocidos: no disponibles de forma explicita; al heredar el modelo base, puede reproducir sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; persiste el riesgo inherente al modelo base.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; el adaptador incluye mejoras en i18n_mapping, pero no se especifica cobertura linguistica.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B de forma independiente.
- El adaptador solo modifica atencion y mlp.shared_expert; no afecta a los 256 expertos enrutados, mtp, embed_tokens ni lm_head, por lo que sus mejoras estan acotadas a esas proyecciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/chenkyle88/qwen4-35b-a3b-pi-r9-c25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
