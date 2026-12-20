# jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-GGUF es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B, publicado por jamesarslan y orientado especificamente a tareas de agente de codigo (coding agent, tool calling, function calling y SWE-agent). El modelo se distribuye en formato GGUF en seis niveles de cuantizacion (UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, Q6_K y Q8_0), todos ellos en la version v5.0 con pesos fusionados en BF16 a partir de un LoRA de rango 8, por lo que no requieren aplicar `--lora` en tiempo de ejecucion.

La arquitectura de base es un transformer MoE de Qwen4 con 35B de parametros totales y 3B activos por token, complementado con capas Gated-DeltaNet (GDN) y una tabla Engram (`per_layer_token_embd.weight`) de 20,5B parametros que se descarga a RAM de CPU mediante `-ot per_layer_token_embd=CPU`. El ajuste combina tecnicas de dual-teacher distillation, DPO, PCGrad y model soup, y anade una cabeza de decodificacion especulativa MTP (multi-token prediction) con hasta 5 tokens de borrador.

Su relevancia actual radica en que ofrece un agente de codigo local con licencia Apache 2.0, ejecutable en GPU de consumo (RTX 3090/4090 con 24 GB en cuantizacion IQ4_XS, RTX 5090 con 32 GB en Q4_K_XL) y con resultados declarados por el autor de 88,85% en BFCL v3 y 89,02% pass@1 en HumanEval+. El repositorio acumula 29.100 descargas y 18 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated-DeltaNet (GDN) y tabla Engram; cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona 256K de contexto en la recomendacion para RTX 5090) |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, Q6_K, Q8_0 (todos en dos shards) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` con 911 tensores GPU y `-00002-of-00002.gguf` con la tabla Engram) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos. Sobre esa base, el ajuste Pi-Agent v5.0 se aplica a 310 tensores PEFT (250 tensores fusionados en GGUF) que cubren las capas de atencion completa, Gated-DeltaNet con amortiguacion GDN y el MLP de expertos compartidos. Todos esos tensores se protegen al 100% en Q8_0 sin perdida, mientras que los expertos enrutados conservan la imatrix de Unsloth y la tabla Engram de 20,5B parametros permanece intacta y se descarga a RAM de CPU.

El entrenamiento combina dual-teacher distillation, DPO, PCGrad y model soup con LoRA de rango 8, segun las etiquetas del repositorio. La model card indica que la fusion en BF16 de los pesos v5.0 provoca un desplazamiento del 73,3% de los elementos reales de los tensores (310 PEFT / 250 fusionados, 100% protegidos en Q8_0). Se incluye ademas una cabeza de borrador MTP del 7 de diciembre para decodificacion especulativa con `--spec-draft-n-max 5`, junto con el tokenizador y la plantilla de chat originales sin modificar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con resultados declarados en BFCL v3 (88,85% en los 7 splits).
- Soporte de agentes de codigo multi-paso: integracion con Pi 1.8.0, MCP (Model Context Protocol) y flujos SWE-agent.
- Razonamiento con modo thinking activado (la evaluacion Pi+MCP se realizo con Thinking On).
- Generacion y edicion de codigo en multiples lenguajes (Aider Polyglot, HumanEval+).
- Cumplimiento de instrucciones estrictas (IFEval-541 prompt-strict al 79,3%).
- Decodificacion especulativa MTP-5 para acelerar la inferencia.
- Capacidad multimodal declarada en las etiquetas del repositorio (`multimodal`), aunque la model card no detalla las modalidades concretas.
- Capacidad de descarga de la tabla Engram a CPU RAM para reducir el uso de VRAM.

## Casos de uso

- Agente de codigo local en estacion de trabajo: el modelo puede ejecutar tareas de edicion y generacion de codigo sobre repositorios reales mediante Pi 1.8.0 y MCP, con resultados declarados de 96,61% de pass rate en Aider Polyglot y 89,02% pass@1 en HumanEval+, todo en una RTX 5090 con 32 GB.
- Asistente de programacion con tool calling en produccion: el 88,85% en BFCL v3 y el 87,08% en Pi+MCP lo hacen adecuado para integrarse en pipelines que requieran invocar funciones externas, APIs o herramientas de build, con la ventaja de ejecutarse en local sin enviar codigo a terceros.
- Automatizacion de tareas SWE-agent: el modelo puede resolver issues de repositorios (evaluado en SWE-bench con 20 casos) y ejecutar bucles de razonamiento multi-paso con 0 loops declarados en las pruebas Pi20 de 3 semillas.
- Cumplimiento de instrucciones estructuradas: con 79,3% en IFEval-541 prompt-strict, es util para generar respuestas con formato estricto (JSON, plantillas, esquemas) en pipelines de extraccion de datos.
- Despliegue en GPU de consumo con presupuesto de VRAM limitado: la variante UD-IQ3_XXS (~27,1 GB totales, 15,6 GB en shard 1) cabe en GPUs de 16-20 GB de VRAM con 24 GB de RAM de sistema, permitiendo agentes de codigo en equipos no profesionales.
- Inferencia con contexto largo en RTX 5090: la variante UD-Q4_K_XL (~35,7 GB totales, 24,2 GB en shard 1) esta recomendada para 32 GB de VRAM con 256K de contexto y MTP-5, adecuada para analizar repositorios completos o conversaciones multi-turno extensas.
- Servidor de agentes en entornos con CPU RAM abundante: la tabla Engram de 20,5B parametros se descarga a CPU con `-ot per_layer_token_embd=CPU`, lo que permite reducir el consumo de VRAM a costa de RAM de sistema, util en servidores con 64 GB o mas de RAM.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Detalle |
|---|---|---|
| BFCL v3 (7 splits) | 88,85% accuracy | 1.820 casos, v5.0 Reference, +13,19 pp respecto al stock |
| IFEval-541 prompt-strict | 79,3% accuracy | 541 casos, v5.0 Reference |
| Pi 1.8.0 + MCP first-decision | 87,08% accuracy | 240 casos, Thinking On |
| Pi20 held-out (3 semillas) | 93,33% pass rate | 60 ejecuciones, 0 loops |
| Aider Polyglot | 96,61% pass rate | 118 casos, seed 6011, 0 loops |
| HumanEval+ | 89,02% pass@1 | 164 casos, v5.0 Reference |
| Standalone v5.0 UD-IQ4_XS parity probes | 100% pass rate | 8/8, sin `--lora`, MTP-5, RTX 5090 |
| BF16 merge weight shift | 73,3% elementos cambiados | 310 PEFT / 250 tensores fusionados, 100% Q8_0 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, GSM8K, etc.) ni comparativas con modelos de referencia distintos del stock.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (shard 1 en GPU, shard 2 Engram en CPU RAM):
  - UD-IQ3_XXS: ~15,6 GB VRAM + ~11,52 GB RAM (total ~27,1 GB).
  - UD-IQ4_XS: 20,41 GB VRAM + 11,52 GB RAM (total 31,93 GB).
  - UD-Q4_K_XL: ~24,2 GB VRAM + 11,52 GB RAM (total ~35,7 GB).
  - UD-Q5_K_XL: ~26,9 GB VRAM + 15,36 GB RAM (total ~42,2 GB).
  - Q6_K: ~29,7 GB VRAM + 21,76 GB RAM (total ~51,5 GB).
  - Q8_0: 38,23 GB (shard 1; el resto de la tabla no esta disponible en la informacion proporcionada).
- GPU recomendadas por la model card: RTX 3090/4090 (24 GB) para UD-IQ4_XS; RTX 5090 (32 GB) para UD-Q4_K_XL con contexto de 256K y MTP-5; 48 GB de VRAM o 64 GB de memoria unificada para Q6_K.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 (24 GB) con UD-IQ4_XS y en RTX 5090 (32 GB) con UD-Q4_K_XL.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de `-ot per_layer_token_embd=CPU`, `--ple` y `--spec-draft-n-max 5`); el resto de motores (vLLM, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona el uso de MTP-5 para decodificacion especulativa, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-GGUF (v5.0) | 35B totales / 3B activos (56,4B en metadatos Hub) | 256K mencionado en recomendacion | BFCL v3 88,85%, HumanEval+ 89,02%, Aider Polyglot 96,61% | Apache 2.0 | GGUF en HF, 6 cuantizaciones |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | Referencia stock: BFCL v3 75,66% (13,19 pp por debajo del ajuste) | Apache 2.0 | Pesos base en HF |
| Muse-Glimmer-1.5-30B-Pi-Agent-LoRA | 30B | No disponible | No disponible | No disponible | LoRA y GGUF en HF (mismo autor) |
| Qwen4-35B-A3B-FreeHand-LoRA | 35B totales / 3B activos | No disponible | No disponible | No disponible | LoRA en HF (mismo autor) |

No se dispone en la informacion proporcionada de comparativas con modelos de terceros de la misma categoria (por ejemplo, otros agentes de codigo MoE de tamano similar).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Todos los benchmarks son declarados por el autor y aparecen como no verificados en el model-index; no hay evaluacion independiente.
- La fusion BF16 de los pesos v5.0 desplaza el 73,3% de los elementos de los tensores, lo que implica una desviacion significativa respecto al modelo base que no se cuantifica en terminos de calidad.
- El repositorio ocupa 1086,4 GB, por lo que la descarga completa es costosa; conviene descargar solo el nivel de cuantizacion necesario.
- No se debe aplicar `--lora` sobre estos GGUF fusionados: la model card advierte explicitamente de que se duplicaria la actualizacion v5.0.
- La tabla Engram de 20,5B parametros requiere RAM de CPU adicional (11,52 GB en IQ4_NL hasta 21,76 GB en Q8_0) si se descarga con `-ot per_layer_token_embd=CPU`.
- El contexto de 256K solo se menciona como recomendacion para RTX 5090 en UD-Q4_K_XL; no se detalla la longitud de contexto real soportada en el resto de configuraciones.
- La capacidad multimodal aparece en las etiquetas pero no se documenta en la model card; no debe asumirse soporte de vision sin verificacion.
- Aunque la licencia es Apache 2.0, el modelo base Qwen/Qwen4-35B-A3B impone sus propios terminos; conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LoRA + PEFT companion: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Release historica v3.0: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF/tree/v3.0
- Modelo Muse-Glimmer 1.5 + Pi-Agent v4 (LoRA): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- Modelo Muse-Glimmer 1.5 + Pi-Agent v4 (GGUF): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- LoRA para microsoft/FreeHand: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Estudio RTX 5090 local agents: https://jamesarslan.com/rtx-5090-local-agents
- Write-up del autor sobre Qwen4 y Pi-Agent: https://jamesarslan.com/qwen4-pi-agent
- Coleccion Pi-Agent: https://huggingface.co/collections/jamesarslan/rtx-5090-and-apple-silicon-local-ai-agents-pi-agent-suite-6b2706e70f70562767dabc67
