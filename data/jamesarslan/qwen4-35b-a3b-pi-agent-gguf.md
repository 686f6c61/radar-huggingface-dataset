# jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4. El autor del ajuste es James Arslan (usuario jamesarslan), que lo publica en formato GGUF cuantizado con el objetivo de servir como agente de codigo y de tool calling en produccion sobre llama.cpp. El modelo resuelve el problema de desplegar un agente SWE (software engineering) capaz de razonamiento multi-paso y function calling en hardware de consumo, sin necesidad de cargar adaptadores LoRA en tiempo de ejecucion (runtime).

La version v3.0 introduce una arquitectura de 310 tensores siempre activos (Shared-Expert MLP + Gated-DeltaNet + Full-Attention) y un entrenamiento de RL on-policy con el harness Pi 1.8.0 mediante DPOP (Direct Preference Optimization con anclaje KL). Se distribuye en seis niveles de cuantizacion GGUF de dos shards, con la tabla Engram `per_layer_token_embd.weight` offloadable a RAM de CPU, lo que permite ejecutar el modelo en GPUs de 16 a 64 GB de VRAM.

El modelo declara 56.376.690.560 parametros totales segun safetensors, con 35B de parametros nominales y 3B activos por token (MoE). El contexto nativo es de 131.072 tokens y la licencia es Apache 2.0. Su relevancia actual radica en que combina capacidades de agente de codigo con un formato de despliegue listo para llama.cpp, incluyendo decodificacion especulativa MTP y soporte multimodal opcional via proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: Shared-Expert MLP siempre activa + Gated-DeltaNet + Full-Attention |
| Parametros totales | 56.376.690.560 (35B nominales, 3B activos por token) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (`-c 131072` en el quickstart) |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, Q6_K, Q8_0 (todas en formato de dos shards) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) + `mmproj-BF16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE que combina atencion completa con Gated-DeltaNet (un mecanismo de estado recurrente lineal) y una MLP de expertos compartidos siempre activa de 310 tensores. El ajuste fino v3.0 se realizo sobre esta base con PEFT sobre 310 tensores (atencion, DeltaNet y expertos compartidos), manteniendo intacta la tabla Engram `per_layer_token_embd.weight` de 20.5B parametros. El entrenamiento incluye RL on-policy con el harness Pi 1.8.0 mediante DPOP con anclaje KL, orientado a tareas de agente de codigo y tool calling.

La innovacion tecnica principal es el empaquetado en el layout Engram de dos shards de Unsloth: el primer shard contiene los 911 tensores de GPU (con los 310 tensores ajustados protegidos a Q8_0 sin perdida) y el segundo contiene solo la tabla Engram, que puede offloadearse a RAM de CPU con `-ot per_layer_token_embd=CPU` o combinarse via `llama.cpp --ple`. Ademas, incorpora una cabeza draft MTP (multi-token prediction) para decodificacion especulativa, con hasta `draft-n-max 3`, y un proyector de vision BF16 opcional. El autor declara que el merge en BF16 modifico el 78.92% de los elementos de peso en 310 tensores, y que la relacion senal-ruido KL entre Q8_0 e IQ4_XS en BFCL Tools a 8.192 posiciones es de 10.76.

## Capacidades

- Generacion de texto conversacional en ingles con contexto de hasta 131.072 tokens.
- Razonamiento multi-paso y modo de pensamiento (thinking mode) segun el harness Pi 1.8.0.
- Tool calling y function calling, certificado sobre las 7 splits de BFCL v3.
- Agente de codigo SWE: resolucion de tareas multi-archivo en repositorios reales.
- Generacion de codigo y matematicas (HumanEval+ evaluado).
- Capacidades multimodales opcionales mediante el proyector `mmproj-BF16.gguf` (vision).
- Decodificacion especulativa MTP para acelerar la inferencia.
- Soporte de instrucciones estrictas (IFEval) y guardrails.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Agente de codigo en produccion: el modelo resuelve tareas SWE multi-archivo con un pass rate declarado del 100% en los 8 repositorios mas dificiles del harness Pi 1.8.0, lo que lo hace adecuado para pipelines de CI/CD que requieran parcheo automatico de repositorios.
- Automatizacion de tool calling: con un 88,63% de accuracy en las 7 splits de BFCL v3, puede integrarse como capa de orquestacion de funciones en asistentes que invocan APIs externas.
- Atencion al cliente multi-turno: sus 131.072 tokens de contexto permiten mantener historiales largos y documentos de referencia en la misma ventana sin truncamiento.
- Generacion de codigo asistida: con 88,41% de pass@1 en HumanEval+ en cuantizacion UD-IQ4_XS, es viable para autocompletado y generacion de funciones en entornos de desarrollo.
- Agente de investigacion con vision: el proyector `mmproj-BF16.gguf` permite procesar capturas de pantalla o diagramas junto a texto para tareas de analisis de documentos tecnicos.
- Despliegue en estaciones de trabajo de 24 GB: la cuantizacion UD-IQ4_XS (31,93 GB totales, con shard 2 offloadable a RAM) permite servir el modelo en una RTX 3090 o RTX 4090 con 24 GB de RAM de sistema.
- Servicio de inferencia de baja latencia: con MTP y `-fa on` en una RTX 5090 de 32 GB, el autor declara aproximadamente 271 tok/s en la cuantizacion UD-Q4_K_XL.
- Evaluacion de instrucciones estrictas: con 78,74% en IFEval-541 prompt-strict, sirve para validar cumplimiento de formatos en pipelines de generacion estructurada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre la cuantizacion de referencia UD-IQ4_XS en modo standalone:

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3, 7 splits (1.820 tareas) | accuracy | 88,63 |
| BFCL v3 + IFEval-541 combinado (2.361 tareas) | accuracy | 86,36 |
| IFEval-541 prompt-strict (541 tareas) | accuracy | 78,74 |
| HumanEval+ (164 tareas) | pass@1 | 88,41 |
| Total 3.123 tareas publicas | accuracy | 84,12 |
| Desplazamiento de pesos en merge BF16 (310 tensores) | % elementos cambiados | 78,92 |
| Relacion senal-ruido KL BFCL Tools a 8.192 posiciones (Q8_0 vs IQ4_XS) | ratio | 10,76 |
| Pi 1.8.0 SWE multi-archivo (8 repos mas dificiles, thinking med) | pass rate | 100,00 |

## Requisitos de hardware

- VRAM estimada por cuantizacion (shard 1 en GPU, shard 2 en RAM de CPU):
  - UD-IQ3_XXS: ~15,6 GB VRAM + 24 GB RAM (16-20 GB VRAM recomendados).
  - UD-IQ4_XS: 20,41 GB VRAM + 24 GB RAM (RTX 3090/4090 de 24 GB).
  - UD-Q4_K_XL: ~24,2 GB VRAM + 24 GB RAM (RTX 5090 de 32 GB, ~271 tok/s con MTP).
  - UD-Q5_K_XL: ~26,9 GB VRAM + 15,36 GB RAM (32-48 GB VRAM o memoria unificada).
  - Q6_K: ~29,7 GB VRAM + 21,76 GB RAM (48 GB VRAM o 64 GB memoria unificada).
  - Q8_0: 38,23 GB VRAM + 21,76 GB RAM (64-96 GB memoria unificada o doble GPU).
- GPU recomendadas: RTX 3090/4090 (24 GB) para UD-IQ4_XS; RTX 5090 (32 GB) para UD-Q4_K_XL; A100/H100 o configuraciones multi-GPU para Q8_0.
- Cabe en GPU de consumo: si, desde una RTX 3090/4090 (24 GB) con UD-IQ4_XS, o incluso en 16-20 GB con UD-IQ3_XXS.
- Opciones de despliegue: llama.cpp b13043+ (`llama-server`) con `--jinja -ngl 99 -fa on -ctk q8_0 -ctv q8_0`; soporte de `--ple` para mezclar shards; decodificacion especulativa MTP con `--spec-type draft-mtp` o `-md mtp-Qwen4-35B-A3B-Q8_0.gguf`.
- Latencia y throughput: el autor declara ~271 tok/s en RTX 5090 con UD-Q4_K_XL y MTP; no se proporcionan datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent (este) | 56,4B totales / 3B activos | 131.072 | Apache 2.0 | GGUF 2 shards | Finetune agente de codigo con DPOP y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste de agente |
| Qwen4-35B-A3B-Pi-Agent-LoRA (v4.0) | 35B / 3B activos | no disponible | Apache 2.0 | LoRA PEFT | Version LoRA del mismo autor, HumanEval+ 89,02% |
| Qwen4-35B-A3B-FreeHand-LoRA | 35B / 3B activos | no disponible | Apache 2.0 | LoRA PEFT | Harness FreeHand, 2,16x mas rapido segun el autor |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no puede establecerse numericamente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como `verified: false`; no han sido verificados de forma independiente.
- El modelo solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- El autor declara que el merge en BF16 modifico el 78,92% de los elementos de peso en 310 tensores, lo que implica una divergencia significativa respecto al modelo base que debe considerarse al reproducir resultados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- El modelo esta disenado para tool calling y agentes; el uso fuera de ese dominio (por ejemplo, chat general) no esta evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia.
- Requiere llama.cpp b13043 o superior y flags especificos (`-fa on`, `-ctk q8_0`, `-ctv q8_0`); configuraciones distintas pueden degradar el rendimiento.
- El shard 2 (tabla Engram) debe offloadearse a RAM de CPU o gestionarse via `--ple`; una configuracion incorrecta puede agotar la VRAM.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o guardrails mas alla del conjunto declarado de 762 tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA v4.0 del mismo autor: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA FreeHand: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Write-up tecnico del autor: https://jamesarslan.com/qwen4-pi-agent
