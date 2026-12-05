# micic-mihajlo/Qwen4-35B-A3B-pi-lora

## Resumen

Qwen4-35B-A3B-pi-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario micic-mihajlo. No se trata de un modelo completo, sino de un ajuste fino ligero (38,34 millones de parametros entrenables, un 0,069 % del total) orientado a especializar el modelo base como agente de programacion dentro del arnes Pi Coding-Agent (version 1.8.0), que expone las herramientas `read`, `write`, `edit` y `bash`. El adaptador se publica bajo licencia Apache 2.0 y esta pensado para integrarse con PEFT sobre el modelo base en BF16 o mediante un export cuantizado a 4 bits en MLX para Apple Silicon.

El modelo base Qwen4-35B-A3B es una arquitectura MoE hibrida con 40 capas (30 Gated DeltaNet y 10 QSA), 256 expertos enrutados mas un experto compartido y una tabla PLE de n-gramas de 20,48 mil millones de parametros en la capa 2. El adaptador congela explicitamente la torre de vision, las compuertas del enrutador, los 256 expertos enrutados, la cabeza MTP y la tabla PLE, y solo modula las proyecciones de atencion QSA, la atencion lineal Gated DeltaNet y el experto compartido siempre activo del MoE.

La relevancia de esta ficha radica en que documenta un caso de entrenamiento DPO estrictamente on-policy con verificación de ejecucion (EntroPO-DPO) aplicado a un agente de codigo, con resultados medidos sobre un suite de 110 tareas. El autor reporta mejoras en precision de edicion y validez de esquema de herramientas, aunque tambien regresiones en algunas metricas, lo que lo convierte en un ejemplo interesante para evaluar tecnicas de alineamiento en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B, MoE hibrido con Gated DeltaNet y QSA |
| Parametros totales | 38,34 M entrenables en el adaptador (0,069 % del base); base no disponible en la informacion |
| Parametros activos | no disponible (el base es MoE con 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador PEFT); export 4-bit MLX disponible como modelo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); existe contraparte MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32, alpha 64 y dropout 0,0, aplicado sobre las 40 capas de texto del modelo base. Concretamente, modula las proyecciones de atencion QSA (`self_attn.{q,k,v,o}_proj`), las proyecciones de la atencion lineal Gated DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj}`) y las proyecciones del experto compartido siempre activo del MoE (`mlp.shared_expert.{gate,up,down}_proj`). Quedan congelados la torre de vision, las compuertas del enrutador, los 256 expertos enrutados, la cabeza MTP y la tabla PLE de n-gramas de 38,15 GiB, que se materializa en CPU durante el entrenamiento en BF16.

El objetivo de entrenamiento es un DPO con variante RPO/EntroPO (beta 6,0, rpo_alpha 0,40, learning rate 1,5e-5 con decaimiento coseno, batch global 8, 2,0 epocas, referencia fijada al modelo base) con retropropagacion exacta en dos pasadas por regla de la cadena, ejecutado sobre 4 GPU NVIDIA H200. El enmascaramiento de perdida es solo para el asistente, usando el `Qwen4ChatEncoder` nativo con `IGNORE_INDEX=-100` sobre system, user y respuestas de herramienta. El autor indica que el DPO on-policy con pares de preferencia extraidos de rollouts verificados por ejecucion supero al SFT off-policy con cadenas de razonamiento de un profesor externo, que inflaba la longitud de salida entre un 35 % y un 50 % y provocaba terminaciones por longitud.

## Capacidades

- Generacion de texto y razonamiento en modo thinking del modelo base Qwen4 (preserve_thinking activado en las evaluaciones).
- Ejecucion de tareas de agente de codigo sobre el arnes Pi v1.8.0 con las herramientas `read`, `write`, `edit` y `bash`.
- Edicion de ficheros por lotes con esquema canonico `edits: [{oldText, newText}]`, con precision de edicion reportada del 99,03 % en PiBench-40 (high) y 98,21 % en el conjunto de 110 tareas.
- Llamada a herramientas con validez de esquema del 100 % en las 110 tareas evaluadas (cero llamadas alucinadas segun el autor).
- Recuperacion de errores en tareas de multiples ficheros (mejora de 12,0 pp en `error_recovery_to_pass` en PiHard-30).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni tool calling fuera del arnes Pi.

## Casos de uso

- Agente de programacion en local sobre Apple Silicon: el export MLX 4-bit (~30 GiB) permite ejecutar el adaptador en un Mac con 48 GB de memoria unificada, ideal para desarrollo offline con el arnes Pi.
- Automatizacion de refactorizaciones multi-fichero: el adaptador mejora la precision de edicion por lotes y la recuperacion de errores, lo que lo hace adecuado para pipelines que aplican cambios en varios ficheros con validacion posterior.
- Integracion en CI/CD como agente de parcheo: el 100 % de validez de esquema en llamadas a herramientas reduce fallos por argumentos mal formados en pipelines automatizados.
- Asistente de terminal con bash controlado: el adaptador reduce en un 11,5 % las lecturas de ficheros via `bash` (cat, head, tail, sed -n) en tareas de alta exigencia, lo que disminuye el ruido en trazas de agente.
- Investigacion en alineamiento de agentes: sirve como caso reproducible de DPO on-policy con verificacion de ejecucion frente a SFT off-policy, util para comparar tecnicas de preferencia en dominios de codigo.
- Evaluacion de adaptadores PEFT sobre MoE hibridos: al congelar enrutadores y expertos, permite estudiar el efecto de modular solo atencion y experto compartido en un modelo con Gated DeltaNet y QSA.

## Benchmarks y rendimiento

| Benchmark | Modelo | Pass rate | Validez de herramienta | Precision de edicion | Sobrescritura perezosa | Turnos medios | Tokens de salida medios |
|---|---|---:|---:|---:|---:|---:|---:|
| PiHard-30 (high) | Base Qwen4-35B-A3B | 22/30 (73,3 %) | 100,0 % | 93,22 % | 13,2 % | 11,5 | 12.645 |
| PiHard-30 (high) | Qwen4-35B-A3B-pi (dpo_v3) | 23/30 (76,7 %, +3,3 pp) | 100,0 % | 96,55 % (+3,33 pp) | 15,9 % | 10,0 (-1,5) | 13.414 |
| PiBench-40 (high) | Base Qwen4-35B-A3B | 36/40 (90,0 %) | 98,87 % | 96,40 % | 27,9 % | 9,5 | 8.505 |
| PiBench-40 (high) | SFT off-policy (ablation) | 34/40 (85,0 %) | 99,83 % | 97,89 % | 35,4 % | 10,5 | 11.457 (+35 %) |
| PiBench-40 (high) | Qwen4-35B-A3B-pi (dpo_v3) | 35/40 (87,5 %) | 100,0 % (0 alucinadas) | 99,03 % (102/103) | 33,6 % | 9,0 (-0,5) | 7.887 (-7,3 %) |
| PiBench-40 (low) | Base Qwen4-35B-A3B | 34/40 (85,0 %) | 100,0 % | 98,00 % | 33,3 % | 8,0 | 6.794 |
| PiBench-40 (low) | Qwen4-35B-A3B-pi (dpo_v3) | 33/40 (82,5 %) | 100,0 % | 98,32 % (117/119) | 30,8 % (-2,5 pp) | 9,0 | 6.258 (-7,9 %) |

Ademas, el autor reporta mejoras de +22,2 pp en tareas `feature` multi-fichero de PiHard-30 (13/18 a 17/18, 94,4 %) y de +12,0 pp en `error_recovery_to_pass` (73,7 % a 85,7 %), y una reduccion del 11,5 % en lecturas de ficheros via `bash` en las 70 tareas de alta exigencia (279 a 247).

## Requisitos de hardware

- Inferencia del adaptador en BF16 requiere cargar el modelo base completo Qwen4-35B-A3B, cuyo peso en BF16 no se detalla en la informacion; el adaptador en si ocupa 0,2 GB.
- El autor indica que el export MLX 4-bit ocupa aproximadamente 30 GiB y cabe en un Mac con 48 GB de memoria unificada (M4 Pro).
- GPU recomendadas para entrenamiento: 4x NVIDIA H200 segun la model card; para inferencia no se especifican GPU concretas.
- Despliegue: PEFT con Transformers (`Qwen4MoeForCausalLM` y `PeftModel`) o MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate PiBench-40 (high) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible | no disponible | 36/40 (90,0 %) | no disponible | Hugging Face |
| Qwen4-35B-A3B-pi-lora (este) | 38,34 M entrenables | no disponible | 35/40 (87,5 %) | apache-2.0 | Hugging Face |
| SFT off-policy (ablation del autor) | no disponible | no disponible | 34/40 (85,0 %) | no disponible | no publicada |

No se dispone de datos de otros adaptadores de agente de codigo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en el arnes Pi v1.8.0 y su esquema de herramientas; fuera de ese contrato puede degradar su comportamiento.
- En PiBench-40 (high y low) el pass rate del adaptador es inferior al del modelo base (87,5 % frente a 90,0 % y 82,5 % frente a 85,0 %), por lo que la mejora no es uniforme.
- La sobrescritura perezosa empeora en PiBench-40 (high) (33,6 % frente a 27,9 % del base) y en PiHard-30 (15,9 % frente a 13,2 %).
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion en llamadas a herramientas no eliminado en todos los escenarios, aunque el autor reporta 0 llamadas alucinadas en las 110 tareas evaluadas.
- El entrenamiento congela la tabla PLE y los expertos enrutados, lo que limita la adaptacion de conocimiento factual y puede sesgar el ajuste hacia el estilo de razonamiento del base.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen4-35B-A3B, no disponible en la informacion.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Export MLX 4-bit: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-mlx-4bit
- Repositorio del arnes Pi: https://github.com/earendil-works/pi
