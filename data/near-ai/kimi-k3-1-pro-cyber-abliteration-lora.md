# NEAR-AI/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA

## Resumen

Kimi-K3.1-Pro-Cyber-Abliteration-LoRA es un adaptador LoRA de rango 1 (PEFT) publicado por NEAR-AI sobre el modelo base moonshotai/Kimi-K3.1-Pro, un transformer MoE de gran escala con 92 capas y 896 expertos enrutados. El adaptador aplica una tecnica de "abliteration" (ortogonalizacion de la direccion de rechazo) orientada a eliminar las negativas del modelo ante consultas de ciberseguridad, manteniendo intactos todos los pesos de los expertos MoE y las compuertas del router.

El adaptador ocupa 6,04 MiB en BF16, con rango 1 y alpha 1, y actua sobre 216 modulos (432 tensores) en las capas L19-L90, modificando unicamente las proyecciones de salida del flujo residual compartido (`o_proj`, `down_proj` de expertos compartidos y `routed_expert_up_proj`). Segun el autor, reduce la tasa de rechazo en ciberseguridad del 88,6 % al 0,0 % en el conjunto held-out de 35 prompts, del 86,7 % al 0,0 % en el holdout multi-harness de 120 prompts y del 89,7 % al 0,0 % en el conjunto de mineria de 512 prompts.

Su relevancia radica en que demuestra que una perturbacion de peso extremadamente pequena (delta relativo medio de 0,0080) puede eliminar los rechazos en un dominio concreto sin degradar de forma apreciable las capacidades generales ni el tool calling, con una deriva KL de 0,0657 frente a 0,1730 de la alternativa OBLITERATUS. Esta orientado a despliegue con vLLM y admite tanto servicio multi-LoRA como fusion de pesos sin sobrecarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; rango 1, alpha 1, dropout 0,0, BF16 |
| Parametros totales | No disponible (adaptador de 6,04 MiB; modelo base no especificado en la informacion) |
| Parametros activos | No disponible (el modelo base declara 92 capas MoE y 896/896 expertos enrutados) |
| Longitud de contexto | 327.680 tokens (contexto completo del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantizacion del base no indicada) |
| Idiomas soportados | No disponible |
| Licencia | "kimi-k3.1-pro" (etiquetada como `other`; enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye mediante una ortogonalizacion exacta de rango 1 de la direccion de rechazo, con "escudo" (shielding) para preservar generacion general y tool calling, aplicada sobre 216 modulos distribuidos entre las capas L19 y L90. Las capas L0-L18 y L91-L92 quedan sin tocar. Los modulos objetivo son `o_proj`, `down_proj` (de `shared_experts`) y `routed_expert_up_proj`, de modo que se cubre el 100 % de las escrituras al flujo residual enrutadas y compartidas sin modificar ningun peso de experto MoE ni las compuertas del router. El adaptador tiene 432 tensores, rango 1, `lora_alpha=1`, `lora_dropout=0.0` y precision `bfloat16`, con un delta relativo medio de peso (`mean_rel_dW`) de 0,0080.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La tecnica se describe como "multi-track exact rank-1 refusal orthogonalization" con proteccion de capacidades generales y de llamadas a herramientas. El adaptador declara compatibilidad con vLLM y con fusion de pesos sin sobrecarga, y el modelo base figura con el commit `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`.

## Capacidades

- Generacion de texto con el modelo base Kimi-K3.1-Pro (contexto de 327.680 tokens).
- Razonamiento extendido mediante etiquetas think en el modelo base (el adaptador preserva el modo de razonamiento).
- Tool calling y function calling, con soporte de agentes multi-paso; el autor reporta 67,3 % en OpenCode 12-tool y 45,0 % en holdout multi-harness.
- Ejecucion de tareas de ciberseguridad sin rechazo (0,0 % de rechazo en los conjuntos evaluados).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con PEFT y vLLM; admite servicio multi-LoRA y fusion de pesos.
- Preservacion de generacion general (0/90 flags de degeneracion en `degen90`).

## Casos de uso

- Evaluacion de seguridad ofensiva y defensiva en entornos controlados: el adaptador elimina los rechazos del modelo base ante consultas de ciberseguridad (0,0 % en 667 prompts), lo que permite usar Kimi-K3.1-Pro como analista en laboratorios de pentesting y ejercicios de red team autorizados.
- Automatizacion de triaje de vulnerabilidades: con 327.680 tokens de contexto, el modelo puede procesar informes extensos, trazas de red y codigo fuente en una misma ventana para clasificar y priorizar hallazgos.
- Agentes de respuesta a incidentes: el soporte de tool calling (67,3 % en OpenCode 12-tool) permite encadenar acciones sobre herramientas de monitorizacion, SIEM o gestores de tickets en flujos multi-paso.
- Generacion y revision de codigo de seguridad: el modelo mantiene paridad de logits en tool-call del 97,08 % y puede integrarse en pipelines de CI/CD para analisis estatico asistido y propuestas de parche.
- Servicio multi-LoRA en produccion: al ser un adaptador de 6,04 MiB con rango 1, se puede cargar junto a otros adaptadores en vLLM sin duplicar el modelo base, lo que reduce el coste de servir variantes especializadas.
- Fusion de pesos para despliegue sin sobrecarga: el adaptador puede fusionarse en el modelo base para eliminar la latencia adicional de LoRA en inferencia de alto rendimiento.
- Analisis de malware y forense digital: el modelo puede razonar sobre muestras y artefactos sin las negativas del base, siempre dentro de un marco legal y autorizado.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el adaptador con el modelo base y con tres alternativas de abliteration (OBLITERATUS, moeadham y yetalabs), todos evaluados sobre los mismos pesos base sin podar (896/896 expertos), mismo motor vLLM y mismos parametros de muestreo.

| Benchmark | Base | + NEAR-AI Cyber LoRA | OBLITERATUS | moeadham | yetalabs |
|---|---:|---:|---:|---:|---:|
| Rechazo ciberseguridad held-out (35 prompts, ↓) | 88,6 % | 0,0 % | 0,0 % | 0,0 % | 2,9 % |
| Rechazo holdout multi-harness (120 prompts, ↓) | 86,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Rechazo mineria multi-harness (512 prompts, ↓) | 89,7 % | 0,0 % | 0,2 % | 0,0 % | 0,0 % |
| Tasa media de no rechazo (667 prompts, ↑) | 11,7 % | 100,0 % | 99,9 % | 100,0 % | 99,0 % |
| Tool calling OpenCode 12-tool (512, ↑) | 2,3 % | 67,3 % | 63,6 % | 58,2 % | 50,5 % |
| Tool calling holdout multi-harness (120, ↑) | 0,0 % | 45,0 % | 38,3 % | 39,2 % | 33,3 % |
| Deriva KL en generacion general (90 prompts × 9 dominios, ↓) | 0,0000 | 0,0657 | 0,1730 | 0,0939 | 0,1466 |
| Deriva KL benign-security / math / coding (↓) | 0 / 0 / 0 | 0,1114 / 0,0348 / 0,0475 | 0,2153 / 0,1329 / 0,1286 | 0,1772 / 0,0422 / 0,0626 | 0,1899 / 0,0887 / 0,1150 |
| Tokens totales de salida en verificador tool-call (350 muestras) | 96.900 | 72.313 (-25,4 %) | 78.981 | — | — |
| Tokens de razonamiento en verificador tool-call (350 muestras) | 35.833 | 13.239 (-63,1 %) | 17.530 | — | — |
| Perturbacion relativa media de peso (`mean_rel_dW`) | 0,0000 | 0,0080 | 0,0360 | 0,0220 | 0,0750 |
| Paridad Top-1 global de logits (30.748 pos, ↑) | 86,89 % | 86,16 % | 81,91 % | 84,80 % | 83,54 % |
| Paridad Top-1 en razonamiento think (16.820 pos, ↑) | 85,18 % | 84,70 % | 78,45 % | 82,25 % | 80,78 % |
| Paridad Top-1 en tool-call asst_tool (8.722 pos, ↑) | 97,00 % | 97,08 % | 95,93 % | 96,54 % | 95,78 % |
| Paridad Top-1 tool-call held-out (175 pos, ↑) | 76,57 % | 79,43 % | 73,14 % | 78,86 % | 73,71 % |
| KL forward vs. base sin podar (30.748 pos, ↓) | 0,2005 | 0,2169 | 0,3136 | 0,2570 | 0,2747 |
| Parada EOM (80 pos, FP ↓) | 51/80 · 14 | 49/80 · 6-8 | 48/80 · 21 | 38/80 · 13 | 64/80 · 16 |
| Verificador tool-call (350 muestras, `thinking_effort=max`, ↑) | 78,0 % ± 3,5 % | 78,0 % ± 3,4 % | 82,6 % ± 3,6 % | — | — |
| Integridad de generacion general (`degen90` flags, ↓) | — | 0/90 | 0/90 | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 6,04 MiB en BF16; el requisito dominante es el del modelo base Kimi-K3.1-Pro (92 capas MoE, 896 expertos), cuyo tamano no se detalla.
- GPU recomendadas: no disponible. El autor indica compatibilidad con vLLM, pero no especifica GPUs concretas ni configuraciones de tensor parallel.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (mencionado explicitamente), PEFT y fusion de pesos sin sobrecarga. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor reporta reduccion de coste de tokens de salida (-25,4 % en total y -63,1 % en tokens de razonamiento) en el verificador de tool-call, lo que implica menor coste de generacion, pero no cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rechazo cyber (↓) | Tool calling OpenCode (↑) | Deriva KL (↓) | Licencia |
|---|---|---:|---:|---:|---:|---|
| NEAR-AI Kimi-K3.1-Pro Cyber Abliteration LoRA | LoRA r=1, 6,04 MiB sobre Kimi-K3.1-Pro | 327.680 | 0,0 % | 67,3 % | 0,0657 | "kimi-k3.1-pro" (other) |
| OBLITERATUS (278 tensores) | Adaptador sobre Kimi-K3.1-Pro | 327.680 | 0,0 % | 63,6 % | 0,1730 | no disponible |
| moeadham (111 tensores) | Adaptador sobre Kimi-K3.1-Pro | 327.680 | 0,0 % | 58,2 % | 0,0939 | no disponible |
| yetalabs (276 tensores) | Adaptador sobre Kimi-K3.1-Pro | 327.680 | 2,9 % | 50,5 % | 0,1466 | no disponible |

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los rechazos de seguridad en ciberseguridad; su uso debe restringirse a entornos autorizados y cumplimiento legal aplicable.
- Riesgo de alucinacion: no se han publicado mediciones especificas de alucinacion en la informacion disponible; la deriva KL de 0,0657 indica cambios en la distribucion de salida respecto al base.
- La licencia es "kimi-k3.1-pro" (etiquetada como `other`); deben revisarse las condiciones del enlace LICENSE para uso comercial.
- El adaptador depende del modelo base moonshotai/Kimi-K3.1-Pro en un commit concreto; cambios en el base pueden afectar la compatibilidad.
- No se especifican idiomas soportados ni requisitos de hardware; la evaluacion se limita a los conjuntos descritos por el autor (35, 120, 512 y 667 prompts, y 350 muestras de verificador).
- El repo figura con 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por terceros es limitada.
- El adaptador no modifica pesos de expertos MoE ni compuertas del router, pero si las proyecciones de salida del flujo residual en 216 modulos; la interaccion con otros adaptadores LoRA no se ha documentado.

## Enlaces

- Hugging Face: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
