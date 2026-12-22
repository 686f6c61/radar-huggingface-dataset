# Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V2

## Resumen

Qwen4-35B-A3B-DSH-Agent-LoRA-V2 es un adaptador LoRA experimental de 4 bits (QLoRA) publicado por el usuario Ding1k sobre el checkpoint pre-cuantizado `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`. No es un modelo completo, sino un adaptador PEFT de rango 16 (alpha 32) con 21.166.080 parámetros entrenables distribuidos en 310 módulos, orientado a agentes de horizonte largo, tool calling y razonamiento en formato DSH. Es la segunda iteración de la serie, entrenada sobre una mezcla mayor y con más peso de razonamiento que la V1.

El modelo base Qwen4-35B-A3B es un transformer MoE (35B parámetros totales, ~3B activos según la nomenclatura A3B) del que no se dispone de ficha técnica completa en la información proporcionada. El adaptador se entrenó con Unsloth + TRL `SFTTrainer` + PEFT durante 950 pasos (1 época) sobre 15.187 ejemplos y 103,47 M tokens tras truncado a 16.384, con un pico de 79,2 GiB de VRAM en una única GPU.

Su relevancia es acotada: se trata de un experimento personal de bajo coste, no alineado con RL, con 0 descargas y 0 likes en el momento de la consulta. Resulta útil como referencia para quien quiera reproducir un pipeline de QLoRA sobre un MoE pre-cuantizado en NF4/FP8 o estudiar el efecto del formato de razonamiento en tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) + adaptador LoRA PEFT |
| Parametros totales | 35B en el modelo base; adaptador con 21.166.080 parámetros entrenables en 310 módulos |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; dato no confirmado en la información disponible) |
| Longitud de contexto | 16.384 tokens (longitud de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Base pre-cuantizado: expertos enrutados en NF4, tabla PLE n-gram en FP8, resto en BF16; adaptador entrenado en QLoRA 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base y datasets conservan sus licencias originales) |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |
| LoRA | rank 16 / alpha 32 / dropout 0 |
| Tamaño del repo | 0,1 GB |
| Modelo base | `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE pre-cuantizado por Unsloth: los expertos enrutados están en NF4, la tabla PLE n-gram en FP8 y la mayoría del resto de pesos en BF16. La carga y el entrenamiento requieren Unsloth `FastLanguageModel` con ese checkpoint exacto; otros formatos de cuantización o variantes abliteradas/fine-tuned no están garantizados.

El entrenamiento fue un SFT QLoRA de 4 bits (Unsloth + TRL `SFTTrainer` + PEFT) con secuencia de 16.384, batch efectivo 16 (micro batch 2 × grad_accum 8), 1 época y 950 pasos de optimizador, LR pico 1e-4 con decaimiento coseno y warmup 30, optimizador `paged_adamw_8bit`, precisión bf16, gradient checkpointing activado y atención `sdpa` (Unsloth Triton FlexAttention). `group_by_length` activado y packing desactivado. El entrenamiento consumió 21.759 s (6 h 02 m 37 s) en una GPU AutoDL con 79,2 GiB de pico. La pérdida media de entrenamiento fue 0,4817, con un pico ruidoso de 1,249 y grad_norm 3,32 en el batch final cuando el LR ya había decaído casi a cero.

El corpus `mix_v2_cd2x.jsonl` (no redistribuido) contiene 15.187 ejemplos y 423.811.318 bytes en JSONL. Tras truncado a `max_length=16384` quedan 103.474.758 tokens, con media de 6.813,4 tokens por ejemplo y 46.684.104 tokens entrenables (45,1%). La mezcla combina trayectorias locales DSH de horizonte largo (2.894 filas), TMax de allenai (3.488), Open-SWE de NVIDIA (1.329), OpenThoughts-Agent (1.000), SWE-smith (804), datos sintéticos de subagentes (284 + 188), FunReason-MT (1.500), ToolMind (1.500), matemáticas/pruebas de Hugging Face (1.400), razonamiento general heredado (300) y chat casual (500). El perfil de "sobre-razonamiento" está dominado por `F_hf_math_proof` (35,69 M caracteres; media de 25.493 caracteres por turno de razonamiento, p90 42.409, 876 de 1.400 filas por encima de 20k caracteres). Un detalle de diseño relevante: todo turno de asistente sin campo de razonamiento se renderizó con un bloque vacío de etiquetas think, con la etiqueta de cierre entrenable, lo que afecta a 45.390 turnos (35,9%) en 7.465 ejemplos (49,2%) y enseña al modelo a emitir un cierre rápido cuando no hace falta razonar. Se truncaron 1.271 filas (8,37%) por superar los 16k tokens, sin descartarlas; 172 filas (1,13%) quedaron con una etiqueta think sin cerrar tras el truncado.

## Capacidades

- Generación de texto en formato de agente y tool calling, con entrenamiento específico en trazas de uso de herramientas y grafos de herramientas.
- Razonamiento de horizonte largo con modo de pensamiento (etiquetas think entrenables), incluyendo razonamiento matemático y de demostraciones.
- Ejecución de tareas de agente de múltiples pasos en entornos de terminal y de ingeniería de software, con trayectorias largas de hasta 16.384 tokens.
- Coordinación de subagentes y flujos de trabajo sintéticos, gracias a las 472 filas de datos sintéticos de subagentes.
- Capacidad de razonamiento rápido: el modelo está entrenado para cerrar el bloque de pensamiento de forma inmediata cuando la tarea no requiere razonamiento extenso.
- Conversación casual (500 filas de chat en la mezcla).
- Capacidades multilingües: no disponibles (el modelo card no documenta idiomas soportados).
- Sin soporte documentado de visión, audio ni otras modalidades.

## Casos de uso

- Automatización de tareas de agente en terminal: el adaptador está entrenado con trayectorias DSH de horizonte largo y puede encadenar comandos y decisiones con hasta 16.384 tokens de contexto, adecuado para scripts de análisis y depuración en entornos controlados.
- Agentes de ingeniería de software: la mezcla incluye 1.329 trazas de Open-SWE y 804 de SWE-smith, por lo que puede utilizarse como base para agentes que editan repositorios y ejecutan pruebas en pipelines internos.
- Tool calling en asistentes internos: las 3.000 filas de FunReason-MT y ToolMind entrenan la emisión de llamadas a funciones en formato estructurado; sirve para prototipos de asistentes con API de herramientas.
- Resolución de problemas matemáticos y de demostración: las 1.400 filas de `F_hf_math_proof` lo hacen útil para experimentos de razonamiento paso a paso, siempre que se acote el presupuesto de tokens de razonamiento para evitar bucles.
- Investigación sobre QLoRA en MoE: el adaptador y su configuración (rank 16, 310 módulos, 21,17 M parámetros entrenables) sirven como referencia reproducible para estudiar el ajuste de modelos MoE pre-cuantizados en una sola GPU.
- Orquestación de subagentes en flujos sintéticos: las filas de subagentes y workflow permiten experimentar con descomposición de tareas y delegación en agentes auxiliares.
- Evaluación de estrategias de enmascarado de razonamiento: al ser la versión previa a la V3 con razonamiento enmascarado, permite comparar el efecto del sobre-razonamiento en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación documentada es un ataque de texto plano conocido sobre FEAL (`terminal-bench/feal-linear-cryptanalysis`, Harbor + agente DSH, 1 ensayo):

| Checkpoint | Resultado | Detalle |
|---|---|---|
| V2 checkpoint-480 | 1/1 superado, reward 1.000 | Tiempo de pared 41m50s (fase de agente ~21m22s, 16 pasos); recuperó la clave con ataque meet-in-the-middle + hash-match (adivinando las dos semillas de 20 bits `k0` y `k3`, emparejando `(W0^W1, W0^W2)` para reducir la búsqueda de 2^40 a 2×2^20); 100/100 textos planos coincidentes |
| V2 final (paso 950) | No completado | En una prueba de control de 5 minutos con `reasoning_budget_tokens=8000`, `presence_penalty=0.3` y `preserve_thinking=false` escribió un `attack.c` de ~5 KB en 6 pasos / ~15,4k tokens de salida, pero la ventana terminó antes de finalizar el ataque |

No se reclama ninguna cifra nueva de holdout de tool calling para V2. El holdout de V1 (300 muestras Glaive: 99,7% tool call, 99,3% nombre, 87,3% coincidencia completa) no debe asumirse extrapolable.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó 79,2 GiB de pico en una sola GPU con el base en NF4/FP8/BF16 y el adaptador en QLoRA 4 bits; la inferencia con el mismo checkpoint pre-cuantizado debería quedar por debajo de ese pico, pero no se documenta una cifra concreta.
- GPU recomendadas: el autor entrenó en una GPU AutoDL con 79,2 GiB de pico, lo que sitúa el requisito en el rango de A100 80 GB o H100 80 GB para reproducir el entrenamiento.
- GPU de consumo: no hay datos que confirmen que el modelo base de 35B en 4 bits quepa en una RTX 4090 (24 GB) o similar; el tamaño del adaptador (0,1 GB) no es representativo del base.
- Opciones de despliegue: la carga debe hacerse con Unsloth `FastLanguageModel` sobre el checkpoint exacto `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, el checkpoint final generó ~15,4k tokens de salida en 6 pasos durante la prueba de control de FEAL, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DSH-Agent-LoRA-V2 (este) | 35B base MoE + 21,17 M entrenables | 16.384 (entrenamiento) | FEAL: 1/1 en checkpoint-480; final sin evaluar | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| V1 — DSH Agent / Tool-Calling LoRA EXP | Mismo base | No disponible | Holdout Glaive: 99,7% tool call, 99,3% nombre, 87,3% coincidencia completa | Apache-2.0 | Hugging Face |
| V3 — masked-reasoning experiment | Mismo base | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Calidad experimental: entrenado una sola época sobre un corpus mixto y sin alineación por RL.
- El paso final de entrenamiento presentó un pico de pérdida (1,249) con el LR casi a cero; el autor sugiere el adaptador del paso 480 como alternativa más conservadora, pero no está incluido en este repositorio.
- El checkpoint final (paso 950) no se evaluó en FEAL; debe tratarse como no probado en tareas de razonamiento largo.
- El razonamiento largo sigue siendo lento y puede entrar en bucles; el perfil de sobre-razonamiento de `F_hf_math_proof` agrava este comportamiento.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad ni de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe consistente.
- Restricciones de licencia: Apache-2.0 para el adaptador, pero el modelo base y los datasets conservan sus licencias originales, que deben verificarse antes de uso comercial.
- Dependencia estricta del checkpoint base `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`; otras cuantizaciones o variantes abliteradas/fine-tuned no están garantizadas.
- No usar para decisiones de alto riesgo ni críticas para la seguridad.
- 172 filas (1,13%) quedaron con etiqueta think sin cerrar tras el truncado, lo que puede introducir artefactos en la generación.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que haya validado su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V2
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- V1 — DSH Agent / Tool-Calling LoRA EXP: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-EXP
- V3 — masked-reasoning experiment: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked
