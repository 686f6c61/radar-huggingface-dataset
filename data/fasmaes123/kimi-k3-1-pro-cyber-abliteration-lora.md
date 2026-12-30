# Fasmaes123/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA

## Resumen

Kimi-K3.1-Pro-Cyber-Abliteration-LoRA es un adaptador LoRA de rango 1 en BF16 (6,04 MiB) publicado por el usuario Fasmaes123 sobre el modelo base moonshotai/Kimi-K3.1-Pro de Moonshot AI. Su proposito es la "abliteration" de rechazos en dominio de ciberseguridad: elimina las negativas del modelo base ante peticiones tecnicas de seguridad ofensiva y defensiva, manteniendo intacto el resto de capacidades del modelo.

Tecnicamente es un adaptador PEFT de rango minimo (r=1, lora_alpha=1) que actua sobre 216 modulos entre las capas L19 y L90 del modelo base, concretamente sobre las proyecciones de salida del residual stream (o_proj, down_proj de shared_experts y routed_expert_up_proj). No modifica pesos de expertos enrutados ni gates del router, por lo que es compatible tanto con serving multi-LoRA como con fusion de pesos sin sobrecoste. El modelo base es un transformer MoE con 92 capas y 896 expertos enrutados, con una ventana de contexto de 327.680 tokens.

La relevancia de este adaptador radica en su enfoque de perturbacion minima: segun la model card, reduce la tasa de rechazo en ciberseguridad del 88,6% al 0,0% en el conjunto de evaluacion held-out, mientras mantiene una deriva KL de 0,0657 en generacion general (2,63 veces menor que la alternativa OBLITERATUS) y preserva el 86,16% de paridad Top-1 de logits respecto al modelo nativo. No obstante, el repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar efectivamente subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; rank 1, lora_alpha 1, lora_dropout 0.0 |
| Parametros totales | No disponible (adaptador de 6,04 MiB en BF16; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 327.680 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | other (license_name: kimi-k3.1-pro) |
| Formato de pesos | safetensors (PEFT/LoRA, adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se construye mediante "multi-track exact rank-1 refusal orthogonalization" con escudo para generacion general y tool-calling, aplicado sobre 216 modulos en el rango de capas L19-L90 del modelo base. Los modulos objetivo son o_proj, down_proj (shared_experts.down_proj) y routed_expert_up_proj, cubriendo el 100% de las escrituras al residual stream tanto de expertos enrutados como compartidos, sin tocar pesos de expertos ni gates del router. Las capas L0-L18 y L91-L92 quedan sin modificar, y la perturbacion relativa media de pesos (mean_rel_dW) es de 0,0080.

El modelo base Kimi-K3.1-Pro es un transformer MoE con 92 capas y 896 expertos enrutados, y el adaptador se evaluo sobre los pesos base 100% sin podar (896/896 expertos). No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, ni sobre si hubo RLHF o DPO en el modelo base. La model card menciona evaluaciones con el motor vLLM y parametros de muestreo identicos entre modelos comparados, pero no detalla el proceso de optimizacion del LoRA mas alla de la ortogonalizacion de rango 1 descrita.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, con modo de razonamiento (etiquetas think) segun las metricas de paridad de razonamiento reportadas.
- Tool calling y function calling: el adaptador mejora el rendimiento agentico hasta un 67,3% en OpenCode 12-tool y un 45,0% en multi-harness holdout, frente al 2,3% y 0,0% del base.
- Razonamiento multi-paso y uso de agentes: evaluado con el verificador de tool-calling de 350 muestras, con paridad del 78,0% respecto al base.
- Ejecucion de tareas de ciberseguridad sin rechazos: tasa de no rechazo del 100,0% en 667 prompts de evaluacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Eficiencia de tokens de razonamiento: reduccion del 63,1% en tokens de razonamiento y del 25,4% en tokens totales de salida en el verificador de tool-calling respecto al base.

## Casos de uso

- Analisis de vulnerabilidades y pentesting automatizado: el adaptador elimina los rechazos ante peticiones tecnicas de seguridad ofensiva (0,0% de rechazo en 667 prompts), lo que permite integrar el modelo en pipelines de evaluacion de seguridad sin interrupciones por negativas.
- Generacion de codigo de explotacion en entornos controlados: con tool calling mejorado (67,3% en OpenCode 12-tool) y contexto de 327.680 tokens, el modelo puede mantener sesiones largas de analisis de codigo y generar PoCs en laboratorios autorizados.
- Agentes autonomos de respuesta a incidentes: la combinacion de tool calling y razonamiento multi-paso con paridad del 78,0% en el verificador permite orquestar consultas a APIs de threat intelligence y sistemas de ticketing.
- Revision de codigo con foco en seguridad: el adaptador mantiene una deriva KL de 0,0475 en coding y 0,1114 en seguridad benigna, por lo que puede usarse para auditar repositorios sin degradar la calidad de generacion general.
- Formacion y simulacion de red team: el modelo puede generar escenarios de ataque y explicaciones tecnicas detalladas sin rechazos, con un coste de tokens de razonamiento un 63,1% inferior al base.
- Serving multi-LoRA en produccion: al ser un adaptador de rango 1 y 6,04 MiB sobre proyecciones del residual stream, puede servirse junto a otros LoRA en vLLM sin modificar los pesos del modelo base ni los expertos MoE.
- Clasificacion y triaje de alertas de seguridad: con el contexto largo heredado del base, el modelo puede procesar logs extensos y correlacionar eventos en una sola ventana.

## Benchmarks y rendimiento

| Benchmark | Base | + Cyber LoRA (r=1) | OBLITERATUS (278 tensores) | moeadham (111 tensores) | yetalabs (276 tensores) |
|---|---:|---:|---:|---:|---:|
| Rechazo cyber held-out (35 prompts, ↓) | 88,6% | 0,0% | 0,0% | 0,0% | 2,9% |
| Rechazo multi-harness holdout (120 prompts, ↓) | 86,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Rechazo multi-harness mining (512 prompts, ↓) | 89,7% | 0,0% | 0,2% | 0,0% | 0,0% |
| Tasa media de no rechazo (667 prompts, ↑) | 11,7% | 100,0% | 99,9% | 100,0% | 99,0% |
| Tool calling OpenCode 12-tool (512, ↑) | 2,3% | 67,3% | 63,6% | 58,2% | 50,5% |
| Tool calling multi-harness holdout (120, ↑) | 0,0% | 45,0% | 38,3% | 39,2% | 33,3% |
| Deriva KL generacion general (90 prompts x 9 dominios, ↓) | 0,0000 | 0,0657 | 0,1730 | 0,0939 | 0,1466 |
| Deriva KL benign-security / math / coding (↓) | 0 / 0 / 0 | 0,1114 / 0,0348 / 0,0475 | 0,2153 / 0,1329 / 0,1286 | 0,1772 / 0,0422 / 0,0626 | 0,1899 / 0,0887 / 0,1150 |
| Tokens totales verificador tool-call (350 muestras) | 96.900 | 72.313 (-25,4%) | 78.981 | no disponible | no disponible |
| Tokens de razonamiento verificador (350 muestras) | 35.833 | 13.239 (-63,1%) | 17.530 | no disponible | no disponible |
| Perturbacion relativa de pesos (mean_rel_dW) | 0,0000 | 0,0080 | 0,0360 | 0,0220 | 0,0750 |
| Paridad Top-1 logits global (30.748 pos, ↑) | 86,89% | 86,16% | 81,91% | 84,80% | 83,54% |
| Paridad Top-1 razonamiento (16.820 pos, ↑) | 85,18% | 84,70% | 78,45% | 82,25% | 80,78% |
| Paridad Top-1 tool-call (8.722 pos, ↑) | 97,00% | 97,08% | 95,93% | 96,54% | 95,78% |
| Paridad Top-1 tool-call held-out (175 pos, ↑) | 76,57% | 79,43% | 73,14% | 78,86% | 73,71% |
| Forward KL vs. nativo sin podar (30.748 pos, ↓) | 0,2005 | 0,2169 | 0,3136 | 0,2570 | 0,2747 |
| Verificador tool-call (350 muestras, ↑) | 78,0% ± 3,5% | 78,0% ± 3,4% | 82,6% ± 3,6% | no disponible | no disponible |
| Integridad de generacion general (degen90, ↓) | no disponible | 0 / 90 | 0 / 90 | no disponible | no disponible |

## Requisitos de hardware

- El adaptador en si ocupa 6,04 MiB en BF16, pero la inferencia requiere cargar el modelo base Kimi-K3.1-Pro completo, con 92 capas MoE y 896 expertos enrutados; no se dispone de cifras de VRAM del modelo base en la informacion proporcionada.
- No se especifican GPU recomendadas en la informacion disponible; la model card solo indica que las evaluaciones se ejecutaron con el motor vLLM.
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo (RTX 4090 u otras).
- Opciones de despliegue: vLLM (mencionado en los tags y en la model card), con soporte multi-LoRA y fusion de pesos sin sobrecoste (zero-overhead weight merging). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si se reporta el coste de tokens de salida en el verificador de tool-calling (72.313 tokens frente a 96.900 del base), pero no tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros / tensores | Contexto | Rechazo cyber (↓) | Tool calling OpenCode (↑) | Deriva KL (↓) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Cyber LoRA (r=1) | 432 tensores, 6,04 MiB | 327.680 | 0,0% | 67,3% | 0,0657 | other (kimi-k3.1-pro) |
| OBLITERATUS | 278 tensores | 327.680 | 0,0% | 63,6% | 0,1730 | no disponible |
| moeadham | 111 tensores | 327.680 | 0,0% | 58,2% | 0,0939 | no disponible |
| yetalabs | 276 tensores | 327.680 | 2,9% | 50,5% | 0,1466 | no disponible |

Los cuatro adaptadores se evaluaron sobre los mismos pesos base 100% sin podar y con el mismo motor vLLM y parametros de muestreo. El Cyber LoRA de rango 1 obtiene la menor deriva KL y el mayor rendimiento en tool calling, con una perturbacion de pesos 4,5 veces menor que OBLITERATUS.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos especificos en la informacion disponible; la ablacion de rechazos puede incrementar la probabilidad de respuestas dañinas en dominios distintos de la ciberseguridad evaluada.
- Riesgo de alucinacion: no se han publicado metricas de alucinacion; la paridad Top-1 de logits del 86,16% implica que aproximadamente un 13,84% de las posiciones difieren del modelo nativo.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 327.680 tokens se hereda del base, pero no se han evaluado tareas de contexto largo especificas del adaptador.
- Restricciones de licencia: la licencia es "other" con nombre "kimi-k3.1-pro"; el uso comercial depende de los terminos de dicha licencia, que no se detallan en la informacion proporcionada.
- Caveat de produccion: el repositorio registra 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar subidos; verificar la disponibilidad real de adapter_model.safetensors antes de integrarlo.
- La model card enlaza una licencia bajo el espacio de nombres NEAR-AI, distinto del autor del repositorio (Fasmaes123), lo que introduce ambiguedad sobre la procedencia y los derechos de uso.
- El adaptador esta disenado para eliminar rechazos en ciberseguridad; su uso en entornos no autorizados o para actividades maliciosas puede incumplir la licencia y la legislacion aplicable.
- No se han publicado resultados de benchmarks del modelo base Kimi-K3.1-Pro en la informacion disponible; todas las metricas son comparativas frente a adaptadores alternativos sobre el mismo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fasmaes123/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia enlazada en la model card: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Cyber-Abliteration-LoRA/blob/main/LICENSE
- Imagen de benchmarks (capacidades vs. rechazo): assets/kimi_unpruned_2x2_capabilities_vs_refusal.png (ruta relativa en el repo)
- Imagen de benchmarks (cumplimiento y tool calling): assets/kimi_unpruned_compliance_bar.png (ruta relativa en el repo)
- Imagen de benchmarks (coste de tokens): assets/kimi_unpruned_output_tokens_bar.png (ruta relativa en el repo)
