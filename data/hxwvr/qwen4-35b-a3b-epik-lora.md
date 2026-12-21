# Hxwvr/Qwen4-35B-A3B-Epik-LoRA

## Resumen

Qwen4-35B-A3B-Epik v2 (Enhanced Pattern Intelligence Kernel) es un adaptador LoRA de tipo QLoRA entrenado por el usuario Hxwvr sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos. El adaptador esta orientado a tareas de ciberseguridad y generacion de codigo, y se distribuye tanto en formato safetensors (PEFT) como en GGUF cuantizado Q8_0 de 60,2 MB para su uso con llama.cpp.

El entrenamiento se realizo con Unsloth sobre pesos empaquetados UD-IQ2_XS de una variante abliterated del modelo base, en una unica GPU AMD Radeon RX 9060 XT de 16 GB (RDNA 4) bajo ROCm 7.2. El adaptador tiene rango r=16 con lora_alpha efectivo de 28,16 y aplica únicamente a capas de atencion y gated-delta-net (mlp=False). Su relevancia radica en que demuestra un flujo de ajuste fino de bajo coste sobre un modelo MoE grande en hardware de consumo AMD, con un pack de inferencia que integra llama.cpp y Qwen Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B (MoE con atencion y gated-delta-net) |
| Parametros totales | 35B en el modelo base (adaptador LoRA: r=16, lora_alpha=28,16) |
| Parametros activos | 3B (A3B, modelo base) |
| Longitud de contexto | 131.072 tokens (configurado en el pack de inferencia) |
| Tipos de cuantizacion | LoRA GGUF Q8_0 (60,2 MB); base en UD-IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35B parametros totales y 3B activos que combina mecanismos de atencion con gated-delta-net (una variante de attention lineal/SSM hibrida). El LoRA tiene rango 16, lora_alpha efectivo de 28,16 y afecta solo a las capas de atencion y gated-delta-net, dejando las capas MLP sin modificar (mlp=False). Se entreno como QLoRA sobre pesos empaquetados UD-IQ2_XS de la variante abliterated de SC117, con Unsloth (gguf_packed=True, offload_layers="auto") en una Radeon RX 9060 XT de 16 GB bajo ROCm 7.2.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El pack de inferencia incluye soporte para decodificacion especulativa con draft MTP (--spec-type draft-mtp, --spec-draft-n-max 2) y el CLI Qwen Code v0.30.0.

## Capacidades

- Generacion de texto y razonamiento multi-paso (el harness de agente supera 8/8 tareas, incluida una tarea de razonamiento de 15,3 s).
- Generacion de codigo (7/7 tareas de codigo en la suite de 5 pilares).
- Ciberseguridad (6/6 tareas de cyber en la suite de 5 pilares).
- Grounding y disciplina de herramientas (3/3 tareas de grounding).
- Soporte de agentes con contexto completo de 131K tokens.
- Decodificacion especulativa con draft MTP (78,3% de tasa de aceptacion MTP reportada).
- Integracion con Qwen Code para flujos de agente y CLI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el adaptador mantiene las capacidades de generacion de codigo del base (7/7 en la suite de codigo) y puede integrarse en pipelines con Qwen Code para revision de codigo, generacion de parches y tareas de agente multi-paso.
- Analisis de seguridad y ciberseguridad: las 6/6 tareas de cyber de la suite sugieren uso en triaje de alertas, analisis de vulnerabilidades y generacion de reglas de deteccion, con contexto de 131K tokens para documentos largos.
- Agentes autonomos con herramientas: el harness live agent (8/8) con grounding y disciplina de herramientas lo hace adecuado para agentes que deben invocar funciones y mantener coherencia en tareas largas.
- Despliegue en hardware de consumo AMD: el flujo llama.cpp + ROCm/Vulkan permite ejecutar el modelo en una RX 9060 XT de 16 GB a 102,7 tok/s, util para prototipado local y entornos sin GPUs NVIDIA.
- Evaluacion de seguridad y red-teaming: al estar basado en una variante abliterated, puede emplearse en estudios de robustez y analisis de sesgos, con las advertencias correspondientes.
- Investigacion en ajuste fino eficiente: sirve como referencia reproducible de QLoRA sobre MoE grande con Unsloth y pesos empaquetados GGUF en una sola GPU de consumo.

## Benchmarks y rendimiento

| Suite | Resultado | Detalles | Velocidad y VRAM |
|---|---|---|---|
| Suite de 5 pilares (16 tareas) | 16/16 PASS | 7/7 codigo, 6/6 cyber, 3/3 grounding (Run 2; Run 1 15/16) | 102,7 tok/s, 78,3% MTP, 15.116 MiB |
| Live Agent Harness (wren_eval, 8 tareas) | 8/8 PASS | t1, t2, t3, t4_web_wow (39,2 s), t6, t7, t9_reasoning (15,3 s), t8 | Contexto 131K + --spec-type draft-mtp |
| Voice & Grounding Gate (8 checks) | 8/8 (scale=0,88) / 7/8 (alpha=28,16 Run 1) | Run 1 alpha=28,16: 7/8 (V6); Run 2: 6/8 (V3, V6); con --lora-scaled :0.88: 8/8 | Prosa directa y disciplina de herramientas |

Los resultados se obtuvieron en una AMD RX 9060 XT de 16 GB con backend Vulkan. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15.116 MiB reportados en la suite de 5 pilares con el base UD-IQ2_XS y el LoRA Q8_0, en una GPU de 16 GB.
- GPU recomendadas: AMD Radeon RX 9060 XT 16 GB (RDNA 4) verificada; GPUs con 16 GB o mas de VRAM en general.
- Cabe en GPU de consumo: si, en la RX 9060 XT 16 GB con cuantizacion UD-IQ2_XS del base.
- Opciones de despliegue: llama.cpp (con --lora), AMD Lemonade (user_models.json o lemonade import), Qwen Code CLI.
- Latencia y throughput: 102,7 tok/s con decodificacion especulativa draft-mtp (78,3% de aceptacion MTP); tareas de agente de 15,3 s y 39,2 s en el harness.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Epik v2 (este) | 35B totales / 3B activos (LoRA r=16) | 131K | 16/16 suite 5 pilares, 8/8 agente | Apache-2.0 | Hugging Face, GGUF + safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (GGUF) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante abliterated, lo que puede incrementar la probabilidad de respuestas sin filtros de seguridad; debe evaluarse antes de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- Idiomas soportados no disponibles; el pack de inferencia esta orientado a prosa en ingles.
- El adaptador solo modifica capas de atencion y gated-delta-net (mlp=False), por lo que su efecto sobre capacidades fuera de codigo y ciberseguridad es limitado.
- Los resultados de la Voice & Grounding Gate varian segun el escalado del LoRA (7/8 con alpha=28,16 frente a 8/8 con scale=0,88); requiere ajuste de --lora-scaled en produccion.
- En AMD Lemonade, recipe_options.json elimina flags --lora independientes; es necesario usar user_models.json o lemonade import.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia de la variante abliterated base (no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen4-35B-A3B-Epik-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base abliterated GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Qwen Code: https://github.com/QwenLM/qwen-code
