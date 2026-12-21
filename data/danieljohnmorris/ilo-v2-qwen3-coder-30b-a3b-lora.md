# danieljohnmorris/ilo-v2-qwen3-coder-30b-a3b-lora

## Resumen

`ilo-v2-qwen3-coder-30b-a3b-lora` es un adaptador LoRA (QLoRA) publicado por el usuario danieljohnmorris sobre el modelo base `Qwen/Qwen3-Coder-30B-A3B-Instruct`, un transformer MoE de 30,5B parámetros totales y 3,3B activos con contexto nativo de 256K. El adaptador especializa el modelo para escribir programas en `ilo v2.0.0` (un lenguaje de dominio específico con extensión `.@`) y llamadas MCP Code Mode, manteniendo intactas las capacidades generales de chat, tool calling nativo y flujos de agente de código de largo contexto.

Se distribuye en dos formatos: adaptador PEFT en safetensors (`adapter_model.safetensors` y `adapter_config.json`) y un LoRA GGUF en f16 listo para servir con `llama.cpp` de 115 MB y 480 tensores. El entrenamiento adapta `q_proj`, `k_proj`, `v_proj`, `o_proj` y el router MoE `mlp.gate` con rango r=64 y alpha=128, lo que supone 60,16M parámetros entrenables (0,1967% del total) sobre 240 capas adaptadas.

Es relevante porque demuestra que un adaptador de bajo rango sobre un MoE puede añadir un DSL estricto sin degradar el comportamiento conversacional ni el tool calling, y porque publica benchmarks con filtrado anti-fuga explícito y métricas de velocidad de decodificación en hardware concreto (NVIDIA DGX Spark, GB10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Coder-30B-A3B-Instruct): 128 expertos, top-8, 4 cabezas KV |
| Parametros totales | 30,5B (modelo base); adaptador con 60,16M parámetros entrenables (0,1967%) |
| Parametros activos | 3,3B |
| Longitud de contexto | 256K nativo (ejemplo de despliegue con `--ctx-size 131072`) |
| Tipos de cuantizacion | Base en 4-bit NF4 durante el entrenamiento QLoRA; GGUF LoRA en f16; el modelo base se sirve en cuantizaciones GGUF como Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) y GGUF LoRA (`ilo-v2-qwen3-coder-30b-a3b.lora.gguf`, 115 MB, 480 tensores f16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo MoE de 30,5B parámetros totales con 3,3B activos, 128 expertos con enrutamiento top-8 y 4 cabezas KV. La adaptación LoRA usa r=64 y alpha=128 sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, además del router MoE `mlp.gate`, abarcando 240 capas adaptadas. Los 128 expertos preentrenados de código y herramientas se mantienen sin tocar.

El entrenamiento se realizó con QLoRA en 4-bit NF4 (el router `mlp.gate` se mantuvo en bf16), optimizador `PagedAdamW8bit`, 2 épocas, 860 pasos de optimizador, batch efectivo de 8 y LR coseno de 2,2e-4 a 0, con entropía cruzada de la LM-head en trozos y pérdida enmascarada solo sobre tokens del asistente. El pico de VRAM fue de 20,55 GiB en NVIDIA DGX Spark (GB10). El dataset tiene 3.616 filas (3.431 con 1.536 tokens o menos): 2.400 ejemplos directos de `.@` verificados por compilador y sandbox con `ilo 2.0.0 --strict`, 350 trazas multi-turno de reparación de compilación (pérdida enmascarada solo en el turno final reparado), 182 trazas de herramientas MCP Code Mode verificadas en vivo (`ilo_sandbox_run`, `ilo_block_run`, `ilo_graph_slice`) y 684 ejemplos de chat general, código políglota, trazas de agente de código y saludos anti-alucinación. Se aplicó filtrado anti-fuga exacto y de 5-gramas, descartando 310 casi-duplicados y dejando 0 fugas en el conjunto final. Se probó además una etapa de RLVR con 60 pasos GRPO (`kl=0.08`) que regresó ligeramente el rendimiento OOD (12/20 a 11/20) y pass@1 (17/30 a 14/30), por lo que se publica el checkpoint de SFT de etapa 2.

## Capacidades

- Generación de código en `ilo v2.0.0` (`.@`) con especificación cero, orientada a pasar `ilo check --strict --sandbox` con 0 errores y 0 avisos.
- Llamadas MCP Code Mode mediante herramientas como `ilo_sandbox_run`, `ilo_block_run` e `ilo_graph_slice`.
- Tool calling y function calling nativo del modelo base, preservado tras el ajuste.
- Flujos de agente de código de largo contexto (hasta 256K tokens nativos en el base).
- Chat general, código políglota y saludos anti-alucinación, con y sin herramientas adjuntas.
- Reparación multi-turno de programas `.@` que fallan la compilación.
- Capacidad de razonamiento: el modelo base dispone de etiquetas think, aunque en los benchmarks de este adaptador se reportan 0 tokens de pensamiento emitidos.

## Casos de uso

- Generación de programas `.@` estrictos en pipelines de validación: el adaptador produce código que pasa `ilo check --strict --sandbox` con 0 avisos en el 100% de los casos que acierta (19/19 en la evaluación reportada), útil para integrar generación de DSL en CI con verificación automática.
- Agentes de código con MCP Code Mode: las trazas de entrenamiento incluyen llamadas verificadas a `ilo_sandbox_run`, `ilo_block_run` e `ilo_graph_slice`, lo que permite usarlo como planificador de ejecuciones sandbox en agentes que necesitan ejecutar y validar fragmentos de código.
- Asistente de reparación de compilación: con 350 trazas multi-turno de reparación, puede recibir un error del compilador `ilo` y emitir una versión corregida en un turno posterior.
- Despliegue local con `llama.cpp`: el LoRA GGUF f16 de 115 MB se acopla a un Qwen3-Coder-30B-A3B en Q4_K_M mediante `llama-server --lora`, permitiendo servir el especialista en hardware de consumo con cuantización y flash attention.
- Chat general con herramientas en producción: el adaptador conserva 6/6 en las pruebas de cordura de chat y tool calling, por lo que puede sustituir al base en asistentes que combinen conversación y generación de DSL sin romper el comportamiento conversacional.
- Evaluación de generalización OOD en DSL: con 12/20 en `iloBench-20` (60%), sirve como referencia para medir cuánto transfiere un adaptador de rango bajo a tareas de dominio no vistas durante el entrenamiento.
- Generación de código políglota y tareas de agente: los 684 ejemplos de chat general, código políglota y trazas de agente de código mantienen la utilidad del modelo fuera del DSL.

## Benchmarks y rendimiento

Evaluación con `ilo 2.0.0 --strict --sandbox`, `temp=0`, `retry_cap=2`, sobre 40 tareas (10 `eval_tasks_10` con 4 de `gold-pack-v1` más 30 de `iloBench`), excluidas del entrenamiento con filtrado anti-fuga exacto y de 5-gramas (310 casi-duplicados descartados, 0 fugas).

| Modelo / variante | Parámetros activos | Velocidad de decodificación (DGX Spark) | Cordura chat y tools | `eval_tasks_10` (p@1) | `gold-pack-v1` GP4 (p@1) | OOD `iloBench-20` (p@1) | Estricto 0 avisos (en aciertos) |
|---|---:|---:|---|---|---|---|---|
| `ilo-14b-v26.10` (denso 14B, RLVR Wave 3) | 14,8B | 11,0 tok/s | Roto (JSON crudo alucinado en saludos) | 9/10 (7/10) | 4/4 (3/4) | 5/20 | 1/5 OOD |
| `ilo2-7b-strict` (denso 7B local Q4_K_M) | 7,6B | local Mac | Especialista puro `.@` | 8/10 (7/10) | 3/4 | 4/20 | 12/12 (100%) |
| `Qwen3-Coder-30B-A3B` base (+ `compact-spec.md`) | 3,3B | 82,0 tok/s | 6/6 | 3/10 (3/10) | 0/4 (0/4) | 0/20 (0/20) | 1/3 (33%) |
| LoRA etapa 1 (r=32 solo atención, 1 época, 0-spec) | 3,3B | 73,0 tok/s | 6/6 | 3/10 (3/10) | 1/4 (1/4) | 2/20 (2/20) | 5/5 (100%) |
| **Esta versión — SFT etapa 2 (r=64 atención + `mlp.gate`, 0-spec)** | **3,3B** | **70,8 tok/s** | **6/6** | **7/10 (7/10)** | **4/4 (4/4)** | **12/20 (10/20)** | **19/19 (100%)** |
| SFT etapa 2 + RLVR (60 pasos GRPO, `kl=0.08`, 0-spec) | 3,3B | 69,6 tok/s | 6/6 | 7/10 (6/10) | 4/4 (3/4) | 11/20 (8/20) | 18/18 (100%) |

En `gold-pack-v1` (GP4) obtiene 4/4 en el primer intento, 0 tokens de especificación, 0 reintentos, 0 tokens de pensamiento, 750 tokens totales emitidos (187,5 de media por tarea), 2,79 s de tiempo de pared medio y 100% de estricto sin avisos. En `iloBench-20` OOD alcanza 12/20 (60%), con 10/20 en pass@1 y 12/12 en estricto sin avisos, lo que supone 2,4 veces el resultado del adaptador denso 14B previo (5/20) y 3 veces el del denso 7B estricto (4/20), con una decodificación 6,4 veces más rápida (70,8 frente a 11 tok/s).

## Requisitos de hardware

- VRAM de entrenamiento: pico de 20,55 GiB en NVIDIA DGX Spark (GB10) con QLoRA 4-bit NF4 y router `mlp.gate` en bf16.
- El adaptador PEFT pesa 0,4 GB en el repositorio; el LoRA GGUF f16 pesa 115 MB.
- Para inferencia, el consumo lo determina el modelo base de 30,5B parámetros totales (3,3B activos): la VRAM depende de la cuantización elegida para el base, no del adaptador. El ejemplo oficial usa `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` con `-ngl 99 --ctx-size 131072 -ctk q8_0 -ctv q8_0 --flash-attn on --jinja`.
- No se especifican GPU recomendadas concretas ni si cabe en GPU de consumo; el único hardware citado en la información es NVIDIA DGX Spark (GB10) para entrenamiento y decodificación.
- Despliegue: `llama.cpp` / `llama-server` con `--lora` y el LoRA GGUF, o PEFT con el adaptador safetensors. No se mencionan vLLM, Ollama ni TGI.
- Throughput medido: 70,8 tok/s de decodificación en DGX Spark con el adaptador (frente a 82,0 tok/s del base y 69,6 tok/s de la variante con RLVR). Latencia media en GP4: 2,79 s por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | `eval_tasks_10` (p@1) | OOD `iloBench-20` (p@1) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Este adaptador (SFT etapa 2) | 3,3B | 256K (base) | 7/10 (7/10) | 12/20 (10/20) | apache-2.0 | Hugging Face (PEFT + GGUF LoRA) |
| `ilo-14b-v26.10` (denso 14B, RLVR Wave 3) | 14,8B | no disponible | 9/10 (7/10) | 5/20 | no disponible | no disponible |
| `ilo2-7b-strict` (denso 7B local Q4_K_M) | 7,6B | no disponible | 8/10 (7/10) | 4/20 | no disponible | no disponible |
| `Qwen3-Coder-30B-A3B` base | 3,3B | 256K | 3/10 (3/10) | 0/20 (0/20) | apache-2.0 | Hugging Face |

El adaptador sacrifica algo de precisión en `eval_tasks_10` frente a los modelos densos (7/10 frente a 9/10 y 8/10) pero los supera ampliamente en generalización OOD (12/20 frente a 5/20 y 4/20) y en velocidad de decodificación (70,8 tok/s frente a 11,0 tok/s del denso 14B). Frente al base sin adaptar, multiplica el rendimiento en `.@` (7/10 frente a 3/10 en `eval_tasks_10`, 4/4 frente a 0/4 en GP4 y 12/20 frente a 0/20 en OOD) sin perder la cordura de chat y tools (6/6 en ambos).

## Limitaciones y advertencias

- Precisión cero-especificación limitada: 7/10 en `eval_tasks_10` (falla en `simple-function`, `pipeline-report` y `grade-calculator`) y 12/20 en OOD `iloBench-20`, todavía por detrás de Python de frontera (20/20).
- No anteponer `compact-spec.md` al prompt para `.@`: el adaptador se entrenó con especificación cero y añadir la especificación completa degrada ligeramente la precisión.
- Con prompts de sistema de agente muy grandes (unos 60k tokens de habilidades y herramientas), las instrucciones explícitas (nombrar la ruta del archivo o decir "usa la herramienta de lectura") son más fiables que prompts vagos de una línea.
- La etapa RLVR con GRPO empeoró ligeramente el rendimiento OOD y pass@1, por lo que el checkpoint publicado es el de SFT; no se recomienda aplicar RLVR adicional sin reevaluar.
- Riesgo de alucinación: el modelo base es propenso a emitir JSON crudo en saludos, por lo que el adaptador incluye ejemplos anti-alucinación; conviene mantener el prompt de sistema y validar salidas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe del adaptador.
- Licencia Apache 2.0, permisiva para uso comercial, sujeta a las condiciones del modelo base `Qwen/Qwen3-Coder-30B-A3B-Instruct`.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danieljohnmorris/ilo-v2-qwen3-coder-30b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Compilador y lenguaje `ilo`: https://github.com/ilo-lang/ilo
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
