# jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent es un ajuste fino del modelo MoE Qwen4-35B-A3B de Alibaba, especializado en tareas de agente de codigo y tool calling. Lo publica James Arslan bajo licencia Apache 2.0 en formato GGUF, con cuantizaciones generadas mediante imatrix de Unsloth y un layout de dos shards que separa los tensores de GPU de la tabla de embeddings por capa (Engram), offloadable a RAM de sistema. El modelo base declara 56.376 millones de parametros totales y una arquitectura MoE con 35B de parametros totales y 3B activos por token, segun la nomenclatura del ID.

La version v3.0 incorpora un ajuste fino de 310 tensores (atencion, DeltaNet y MLP de expertos compartidos) entrenado con RL on-policy sobre el agente Pi 1.8.0 y una variante de DPO con anclaje KL, empaquetado sin necesidad de cargar un adaptador LoRA en tiempo de ejecucion. El interes practico esta en que ofrece un agente de codigo y function calling en un rango de VRAM de 16 a 64 GB, con vision opcional via proyector multimodal y decodificacion especulativa MTP, lo que lo hace desplegable en estaciones de trabajo consumer de gama alta.

La relevancia ahora mismo es doble: por un lado, valida el patron de publicar ajustes de agente sobre modelos MoE con cuantizaciones certificadas y evidencia de verificacion adjunta; por otro, la separacion shard 1 (GPU) / shard 2 (Engram en CPU) permite ejecutar un modelo de 35B activos 3B en GPUs de 24 GB sin degradar los tensores criticos, que se mantienen en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion completa, Gated-DeltaNet y Shared-Expert MLP; 911 tensores en GPU + tabla Engram por capa |
| Parametros totales | 56.376.690.560 (~56,4B, segun safetensors del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (configuracion de referencia en llama-server con `-c 131072`) |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, Q6_K, Q8_0; proyector multimodal BF16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards + `mmproj-BF16.gguf`); LoRA PEFT separada en F16 GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion completa combinada con capas Gated-DeltaNet (atencion lineal con estado recurrente) y un MLP de expertos compartidos siempre activo. El ajuste Pi-Agent modifica 310 tensores: atencion, DeltaNet y shared-expert MLP, manteniendo intacta la tabla `per_layer_token_embd.weight` de 20,5B parametros, lo que permite offloadearla a CPU sin perdida de calidad en el resto de la red. El entrenamiento combina RL on-policy sobre el agente Pi 1.8.0 con DPOP y anclaje KL, orientado a trayectorias multi-paso de edicion de codigo y uso de herramientas.

La publicacion incluye un LoRA PEFT de 108,42 MB fusionado en F16 GGUF, y el autor reporta que la fusion BF16 altera el 78,92% de los elementos en los 310 tensores, con una relacion senal-ruido KL de 10,76 entre Q8_0 e IQ4_XS en 8.192 posiciones de BFCL Tools. La decodificacion especulativa usa un draft head MTP actualizado el 7 de diciembre, con `--spec-draft-n-max 2`, y el tokenizer (248.320 tokens de vocabulario, 247.587 merges BPE) se mantiene byte a byte identico al del modelo base, con plantilla de chat Jinja incluida.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (`enable_thinking`).
- Tool calling y function calling nativos, con soporte de esquemas JSON via plantilla Jinja.
- Agentes de codigo (SWE-agent): edicion multi-archivo, parcheo de repositorios y ejecucion de comandos en bucle.
- Capacidades multimodales de vision mediante el proyector `mmproj-BF16.gguf` (0,90 GB).
- Decodificacion especulativa MTP para acelerar la generacion en llama.cpp.
- Soporte de contexto largo (hasta 131.072 tokens) para repositorios y documentos extensos.
- Compatibilidad con endpoints tipo OpenAI a traves de `llama-server`.
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Agente de codigo en produccion: integrado en pipelines de CI/CD mediante `llama-server` con tool calling, puede leer errores de compilacion, proponer parches multi-archivo y ejecutar tests en bucle, aprovechando el contexto de 131K para mantener el estado del repositorio.
- Asistente de refactorizacion en IDE: con el tier UD-IQ4_XS en una RTX 4090 (24 GB), el modelo cabe con la tabla Engram en RAM y permite autocompletado y reescritura de funciones con latencia interactiva.
- Automatizacion de tareas de terminal: el ajuste sobre Pi 1.8.0 esta entrenado para emitir comandos shell y encadenar llamadas a herramientas, util para bots de operaciones que resuelven incidencias de infraestructura.
- Atencion al cliente tecnica: con function calling para consultar APIs internas y contexto largo para historiales de ticket, el modelo puede gestionar conversaciones multi-turno con acceso a herramientas.
- Analisis de documentacion con vision: usando `--mmproj` puede procesar capturas de pantalla de errores o diagramas de arquitectura junto a texto, util en soporte de desarrollo.
- Evaluacion de agentes en investigacion: el layout con evidencia de verificacion adjunta y benchmarks de BFCL/IFEval permite reproducir experimentos de tool calling en hardware de 24 a 32 GB.
- Despliegue en estacion de trabajo unica: el tier UD-IQ3_XXS (~27 GB totales) corre en GPUs de 16-20 GB con 24 GB de RAM, habilitando agentes de codigo locales sin dependencia de la nube.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3, 7 splits (1.820 tareas, UD-IQ4_XS standalone) | accuracy | 88,63 |
| BFCL v3 + IFEval-541 combinado (2.361 tareas) | accuracy | 86,36 |
| IFEval-541 prompt-strict (541 tareas) | accuracy | 78,74 |
| HumanEval+ (164 tareas) | pass@1 | 88,41 |
| Total 3.123 tareas publicas (UD-IQ4_XS) | accuracy | 84,12 |
| Desplazamiento de pesos en fusion BF16 (310 tensores) | % elementos cambiados | 78,92 |
| Relacion senal-ruido KL en BFCL Tools (Q8_0 vs IQ4_XS, 8.192 posiciones) | ratio | 10,76 |
| Pi 1.8.0 SWE multi-archivo (8 repos mas dificiles, thinking medio) | pass rate | 100,00 |

El autor reporta ademas un throughput de aproximadamente 271 tok/s en una RTX 5090 con el tier UD-Q4_K_XL y decodificacion especulativa MTP.

## Requisitos de hardware

- VRAM estimada por tier (shard 1 en GPU, shard 2 en RAM de sistema):
  - UD-IQ3_XXS: ~15,6 GB VRAM + 11,52 GB RAM (16-20 GB VRAM + 24 GB RAM).
  - UD-IQ4_XS: 20,41 GB VRAM + 11,52 GB RAM (RTX 3090/4090 de 24 GB + 24 GB RAM).
  - UD-Q4_K_XL (recomendado): ~24,2 GB VRAM + 11,52 GB RAM (RTX 5090 de 32 GB, ~271 tok/s con MTP).
  - UD-Q5_K_XL: ~26,9 GB VRAM + 15,36 GB RAM (32-48 GB VRAM o memoria unificada).
  - Q6_K: ~29,7 GB VRAM + 21,76 GB RAM (48 GB VRAM o 64 GB unificada).
  - Q8_0: 38,23 GB VRAM + 21,76 GB RAM (64-96 GB unificada o doble GPU).
- GPU recomendadas: RTX 3090/4090 para IQ4_XS, RTX 5090 para Q4_K_XL, A100/H100 para Q6_K y Q8_0.
- Cabe en GPU consumer: si, desde 16 GB con IQ3_XXS y desde 24 GB con IQ4_XS.
- Opciones de despliegue: llama.cpp (b13043 o superior), `llama-server` con `--jinja`, `-fa on`, `-ctk q8_0 -ctv q8_0` y `-ot per_layer_token_embd=CPU`; compatible con endpoints tipo OpenAI.
- Latencia y throughput: ~271 tok/s en RTX 5090 con UD-Q4_K_XL y MTP; el resto de tiers no reporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent (este) | ~56,4B totales / ~3B activos | 131.072 | Agente de codigo y tool calling | Apache 2.0 | GGUF (2 shards) |
| Qwen4-35B-A3B (base) | ~56,4B totales / ~3B activos | no disponible | Modelo generalista MoE | Apache 2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-GGUF (Unsloth) | ~56,4B totales / ~3B activos | no disponible | Cuantizaciones del base | Apache 2.0 | GGUF |
| Otros agentes de codigo de ~30-70B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos independientes frente a otros agentes de codigo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el campo `verified` es `false` en todos los resultados.
- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El ajuste modifica 310 tensores y el autor reporta un desplazamiento del 78,92% de elementos en la fusion BF16, lo que puede introducir regresiones en capacidades generales no evaluadas.
- La tabla Engram de 20,5B parametros debe residir en RAM de sistema; sin suficiente RAM el modelo no arranca o degrada.
- Requiere llama.cpp b13043 o superior y el draft head MTP del 7 de diciembre; versiones anteriores pueden no cargar los shards correctamente.
- Riesgo de alucinacion en tool calling: los esquemas de funciones deben validarse en el servidor antes de ejecutar acciones reales.
- El repo pesa 931,3 GB por incluir todas las cuantizaciones; conviene descargar solo el tier necesario.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el ajuste ni sobre el modelo base.
- No se han publicado evaluaciones de sesgo, seguridad o robustez adversarial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- LoRA PEFT: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Write-up tecnico del autor: https://jamesarslan.com/qwen4-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
