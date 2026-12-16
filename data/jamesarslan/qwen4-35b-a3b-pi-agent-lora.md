# jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA

## Resumen

Qwen4-35B-A3B-Pi-Agent-LoRA es un adaptador LoRA de rango 8 (25,87 MiB) desarrollado por James Arslan sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador especializa al modelo base para tareas de agente de programación (coding agent), tool calling, function calling y uso de MCP (Model Context Protocol), con el objetivo de eliminar bucles multi-turno y mejorar la fiabilidad en pipelines agénticos.

La versión v5.0 (publicada el 15 de diciembre de 2026) sustituye al LoRA v4.0 de 103,39 MiB por uno de 25,87 MiB (4 veces más pequeño) obtenido mediante destilación KL de doble profesor (un profesor de herramientas v4 y un ancla de código Stock), PCGrad amortiguado con GDN y model souping con desruido espectral SVD de rango 12 a rango 8 que retiene el 99,78 % de la energía del valor singular mínimo. El adaptador está diseñado para ejecutarse con llama.cpp (b13043 o superior) sobre cuantizaciones GGUF del modelo base, y también se distribuye en formato PEFT.

Es relevante ahora porque demuestra que un adaptador de menos de 26 MiB puede mejorar de forma medible el rendimiento de un MoE de 35B en benchmarks de tool calling y agentes de código, manteniendo el modelo base intacto y permitiendo contextos de hasta 262.144 tokens en una única GPU de 32 GB gracias a la atención lineal Gated-DeltaNet del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; 310 tensores siempre activos, excluyendo `visual` y `mtp` |
| Parametros totales | 35B en el modelo base (MoE); adaptador LoRA de rango 8 (r=8, α=16), 25,87 MiB |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | 262.144 tokens (256K) en el modelo base, según la receta de serving del autor |
| Tipos de cuantizacion | GGUF (UD-IQ4_XS, UD-Q4_K_XL); LoRA en F16 GGUF y PEFT safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors y GGUF (LoRA F16 GGUF de 25,87 MiB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 40 capas del que 30 usan atención lineal Gated-DeltaNet de memoria constante y solo 10 usan atención GQA con caché KV, lo que permite contextos de 256K en una sola GPU de 32 GB. El LoRA tiene rango 8 con α=16 y se entrena mediante destilación KL de doble profesor: un profesor de herramientas (v4) y un ancla de código Stock, combinados con PCGrad amortiguado con GDN para evitar conflicto de gradientes entre tareas. Posteriormente se aplica un model soup con desruido espectral SVD de rango 12 a rango 8, que retiene el 99,78 % de la energía del valor singular mínimo.

El adaptador está pensado para ejecutarse con llama.cpp b13043 o superior y aprovecha la decodificación especulativa MTP (multi-token prediction) del modelo base: con `--spec-draft-n-max 5` (mtp5) se alcanzan 268,0 tok/s, un 25,5 % más que el valor por defecto de v4.0 (213,5 tok/s). El autor recomienda mantener `--presence-penalty 0.0` y un presupuesto de razonamiento acotado (`--reasoning-budget 3072`) para evitar bucles multi-turno.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) acotado por presupuesto de razonamiento.
- Tool calling y function calling, con evaluación en BFCL v3 (7 splits) y When2Call.
- Soporte de agentes multi-paso y uso de MCP (Model Context Protocol) en Pi 1.8.0.
- Agente de programación (coding agent) para edición multi-archivo, con evaluación en Aider Polyglot y SWE-bench Verified.
- Generación de código y matemáticas evaluada en HumanEval+ y EvalPlus.
- Seguimiento de instrucciones evaluado en IFEval-541.
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con llama.cpp y PEFT; el adaptador no incluye tensores `visual` ni `mtp`.

## Casos de uso

- Agente de programación autónomo en pipelines de CI/CD: el adaptador está entrenado para edición multi-archivo sin bucles (0 loops en las evaluaciones reportadas), con 96,61 % de pass rate en Aider Polyglot 118 y 70 % de resolución en SWE-bench Verified 20, lo que lo hace adecuado para tareas de parcheo de código con verificación automática.
- Asistente de tool calling en producción: con 88,85 % de precisión en BFCL v3 (1.820 casos) y 87,5 % en When2Call (216 casos held-out), puede integrarse como capa de decisión de llamadas a herramientas en backends de agentes.
- Orquestación de servidores MCP: con 87,08 % de precisión en la superficie de primera decisión Pi 1.8.0 + MCP (240 casos con thinking activado) y un 21,1 % menos de tokens que v4, es adecuado para agentes que deciden qué herramienta MCP invocar en cada turno.
- Sesiones agénticas de larga duración: gracias a los 262.144 tokens de contexto y a la atención lineal Gated-DeltaNet, puede mantener runs de varias horas en una única GPU de 32 GB con cuantización q8_0 de caché KV.
- Generación de código en entornos con restricciones de VRAM: al ser un LoRA de 25,87 MiB sobre un MoE con 3B activos, puede desplegarse en una RTX 5090 de 32 GB con cuantización UD-IQ4_XS y decodificación especulativa mtp5 a 268 tok/s.
- Evaluación y seguimiento de instrucciones en agentes: con 79,3 % en IFEval-541 prompt-strict, sirve para tareas donde el agente debe respetar formatos y restricciones estrictas de salida.
- Sustitución drop-in de v4.0 en despliegues existentes: el cambio de LoRA es de dos líneas y no requiere volver a descargar el modelo base, lo que facilita actualizaciones en producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 11 suites emparejadas en una RTX 5090 con llama.cpp b13043 y cuantización UD-IQ4_XS + LoRA v5.0:

| Benchmark | Metrica | Valor |
|---|---|---|
| BFCL v3, 7 splits (1.820) | accuracy | 88,85 |
| IFEval-541 prompt-strict (541) | accuracy | 79,3 |
| Pi 1.8.0 + MCP primera decisión (240, thinking on) | accuracy | 87,08 |
| When2Call held-out tool triage (216, seed 12449) | accuracy | 87,5 |
| Pi20 held-out 3 seeds clean (60 runs, 0 loops) | pass_rate | 88,33 |
| Pi20 held-out 3 seeds tests pass (60 runs) | pass_rate | 93,33 |
| Aider Polyglot 118 clean (seed 6011, 0 loops) | pass_rate | 96,61 |
| HumanEval+ (164) | pass@1 | 89,02 |
| SWE-bench Verified 20 resolved (seed 8333, 240 s cap) | pass_rate | 70,0 |

Según la model card, v5.0 supera a Stock y a v4.0 en BFCL v3 (1.617/1.820, +13,19 pp frente a Stock, +0,99 pp frente a v4, p = 0,0114), When2Call (50/72 triples en las tres condiciones, #1), IFEval Strict (429/541), Pi+MCP (209/240 con un 21,1 % menos de tokens que v4), Pi20 (53/60 clean, 56/60 passing patches, 0 loops) y Aider Polyglot 118 (114/118 frente a 112/118 de v4, con un 39,4 % menos de tiempo de pared). El rendimiento de decodificación con `--spec-draft-n-max 5` es de 268,0 tok/s, un 25,5 % más que el valor por defecto de v4.0 (213,5 tok/s).

## Requisitos de hardware

- VRAM estimada: el modelo base es un MoE de 35B con 3B activos; con cuantización UD-IQ4_XS o UD-Q4_K_XL y el LoRA de 25,87 MiB cabe en una GPU de 32 GB con contexto de 262.144 tokens, caché KV q8_0 y `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 5090 de 32 GB (entorno de evaluación del autor); el modelo base en cuantizaciones 4-bit puede caber en GPUs consumer de 24 GB con contextos reducidos, aunque no se proporcionan datos específicos.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB según la receta del autor; para GPUs de 24 GB no hay datos disponibles.
- Opciones de despliegue: llama.cpp b13043 o superior (llama-server con `--jinja`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-c 262144`, `--spec-draft-n-max 5`), y PEFT para carga del adaptador sobre el modelo base.
- Latencia y throughput: 268,0 tok/s con mtp5 y `--spec-draft-n-max 5` en RTX 5090; 213,5 tok/s con el valor por defecto de v4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-LoRA v5.0 | 35B MoE (3B activos) + LoRA r=8 de 25,87 MiB | 262.144 | BFCL v3 88,85; Aider Polyglot 96,61; HumanEval+ 89,02 | Apache 2.0 | Hugging Face (jamesarslan) |
| Qwen4-35B-A3B-Pi-Agent-LoRA v4.0 | 35B MoE (3B activos) + LoRA r=32 de 103,39 MiB | 262.144 | BFCL v3 87,86 (derivado de +0,99 pp); Aider Polyglot 112/118 | Apache 2.0 | Hugging Face (tag v4.0) |
| Qwen4-35B-A3B Stock (base) | 35B MoE (3B activos) | 262.144 | BFCL v3 75,66 (derivado de +13,19 pp); referencia sin adaptador | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos comparativos frente a otros adaptadores de agentes de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El adaptador solo soporta inglés según la model card; no hay datos sobre otros idiomas.
- El modelo base es un MoE de 35B con 3B activos: la VRAM necesaria para cuantizaciones de mayor precisión o contextos largos en GPUs de menos de 32 GB no está documentada.
- Riesgo de alucinación no cuantificado en la información disponible; el autor recomienda presupuesto de razonamiento acotado (`--reasoning-budget 3072`) y `--presence-penalty 0.0` para evitar bucles y degradación en agentes de código.
- El autor advierte que `--presence-penalty 1.5` reduce las tasas de pass multi-archivo entre un 15 % y un 20 %.
- El adaptador no incluye tensores `visual` ni `mtp`; las capacidades de visión del modelo base no están cubiertas por el LoRA.
- Licencia Apache 2.0, permisiva para uso comercial, pero los pesos base pertenecen a Qwen/Qwen4-35B-A3B y están sujetos a su propia licencia.
- El adaptador está pensado para llama.cpp b13043 o superior; versiones anteriores pueden no soportar mtp5 ni las recetas de contexto completo.

## Enlaces

- Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Tag v4.0: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/tree/v4.0
- LoRA v4 F16 GGUF: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/blob/main/Qwen4-35B-A3B-Pi-Agent-v4-LoRA-F16.gguf
- Directorio v4-peft: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/tree/main/v4-peft
- GGUFs fusionados v3.0: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Write-up del autor: https://jamesarslan.com/qwen4-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs del modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
