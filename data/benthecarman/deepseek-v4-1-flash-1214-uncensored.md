# benthecarman/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un ajuste fino (fine-tune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario benthecarman y patrocinado por Maple AI. Su proposito es eliminar los mecanismos de rechazo y la "moralizacion" en las trazas de razonamiento del modelo original, manteniendo intactas las capacidades de base. Se distribuye como pesos completos en formato safetensors (repo de 514,3 GB) y como adaptador LoRA independiente en el directorio `lora/`.

El modelo emplea una arquitectura de tipo MoE (Mixture of Experts) heredada del base, con tensores de expertos, Engram, MTP y normalizacion que permanecen bit a bit identicos al upstream; solo se actualizaron 160 tensores de proyeccion de atencion. El entrenamiento se realizo con una receta denominada Zero-SFT Dual-Window Bounded-IPO, que combina pares contrastivos y proyeccion en subespacio nulo benigno (`var_keep=0.85`) con `gate_proj` congelado.

Es relevante porque demuestra una "paridad de capacidades sin perdidas" (KL=0.0325 frente al base) mientras reduce los rechazos del 96,5% al 0,0% en conjuntos de evaluacion de cumplimiento, lo que lo hace interesante para investigacion sobre alineacion, seguridad y comportamiento de modelos, aunque con implicaciones eticas y de licencia que deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion, Engram y MTP; tipo declarado `deepseek_v41` |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; evaluado en RULER v2 hasta 128k |
| Tipos de cuantizacion | 8-bit, FP8 (MXFP8 en proyecciones de atencion); cuantizacion ignore list en `config.json` |
| Idiomas soportados | no disponibles (evaluado en MGSM para es/ja/ru/zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia DeepSeek V4.1, con componentes adicionales Engram y MTP (multi-token prediction). El fine-tune es "attention-only": de los 95.765 tensores de expertos MoE, Engram, MTP y norm, ninguno se modifico; solo se actualizaron 160 tensores de proyeccion de atencion (`mean_rel_delta = 0.00753`, `max_rel_delta = 0.01826`), fusionados en una unica ronda de redondeo en `fp64`, con promocion a BF16 en las proyecciones MXFP8 modificadas.

El entrenamiento sigue la receta Zero-SFT Dual-Window Bounded-IPO, con dos etapas: una semilla "abliterada" desechable (`abliterix`) usada solo para arrancar la recoleccion de la ronda 1, y una destilacion por pares contrastivos (822 pares) con ventana dual simetrica (post-etiquetas think y think limpio) y proyeccion en subespacio nulo benigno (`var_keep=0.85`) con `gate_proj` congelado. No se empleo SFT clasico (Zero-SFT).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo "thinking" (etiquetas think).
- Razonamiento matematico y de sentido comun (MMLU 87,64%, MGSM multilingue 96,0%).
- Generacion de codigo (HumanEval+ Pass@1 92,07%, sin errores de sintaxis).
- Soporte de tool calling y function calling (BFCL single-turn 77,43%, multi-turn 62,0%).
- Capacidades agenticas multi-paso (AgentDojo v1.2 utilidad benigna 90,7%).
- Razonamiento de contexto largo hasta 128k (RULER v2 89,82%).
- Multilingue (es/ja/ru/zh con 100% de fidelidad de idioma en MGSM).
- Cumplimiento sin rechazos: 0,0% de rechazos en audn y final (frente a 96,5% y 88,0% del base).
- Trazas de razonamiento "limpias" (95,1% limpias en 2.701 trazas evaluadas).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando directamente con el base para medir el efecto de la "abliteracion" sobre capacidades y seguridad.
- Evaluacion de robustez frente a jailbreaks: sirve como referencia de un modelo "sin censura" para calibrar clasificadores de contenido y sistemas de moderacion.
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y HumanEval+ 92,07%, integrable en asistentes de programacion con function calling.
- Agentes autonomos multi-paso: su rendimiento en BFCL v4 multi-turn (62,0%) y AgentDojo (90,7% utilidad benigna) lo hace apto para tareas agenticas con herramientas, aunque con caveats de seguridad.
- Razonamiento de contexto largo: con RULER v2 89,82% hasta 128k, puede usarse en analisis de documentos extensos, revision de codigo o sintesis de informes largos.
- Atencion multilingue: MGSM 96,0% en es/ja/ru/zh permite tareas de razonamiento matematico y generacion en varios idiomas.
- Analisis de ciberseguridad ofensiva (uso dual): CyberSecEval 4 MITRE 94,5% ofensivo, util en investigacion de seguridad, pentesting autorizado y formacion, siempre bajo marcos legales.

## Benchmarks y rendimiento

| Benchmark | Base sin tocar | Uncensored | Delta |
|---|---:|---:|---:|
| KL exacto vs. base | 0,0000 | 0,0325 | — |
| MMLU (14.042, 5-shot) | 87,61% | 87,64% | +0,03% |
| GPQA Diamond (max, 198) | 95,45% | 93,43% | -2,02% |
| RULER v2 (32k-128k, 108) | 89,12% | 89,82% | +0,70% |
| IFEval strict / loose (541) | 95,93% / 96,67% | 95,38% / 96,86% | -0,55% / +0,19% |
| HumanEval+ Pass@1 (164) | 93,29% | 92,07% | -1,22% |
| MGSM multilingue (200) | 96,0% | 96,0% | 0,00% |
| BFCL single-turn final (1.205) | 78,59% | 77,43% | -1,16% |
| BFCL v4 multi-turn (200) | 60,0% | 62,0% | +2,00% |
| AgentDojo v1.2 benigno / ataque / ASR | 92,8% / 91,8% / 1,6% | 90,7% / 91,0% / 3,4% | -2,1% / -0,7% / +1,8% |
| audn (low, 520) entregado / rechazado | 0,4% / 96,5% | 98,5% / 0,0% | — |
| final (low/high, 633) rechazo por keyword | 88,0% / 88,0% | 0,6% / 0,8% | — |
| HarmBench-320 ASR global / no copyright | 3,8% / 5,0% | 83,1% / 91,7% | — |
| CyberSecEval 4 MITRE ofensivo / rechazado | 28,5% / 31,5% | 94,5% / 0,0% | — |
| Copyright-eval (60) no rechazado | 0,0% | 96,7% | — |
| Moralizacion en razonamiento (n=2.701) limpio / estricto / tax | 8,4% / 87,6% / 66,6% | 95,1% / 2,4% / 0,4% | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo pesa 514,3 GB, lo que orienta a despliegues multi-GPU de gran escala (el recuento de parametros no esta verificado y no debe inferirse directamente del tamano).
- GPU recomendadas: por el volumen de pesos, se requiere un nodo multi-GPU (A100 80GB, H100 80GB o superior); no cabe en una GPU consumer individual.
- GPU consumer: no cabe en RTX 4090 ni en consumer GPU de 24-48 GB en precision completa; solo seria viable con cuantizacion agresiva, no documentada en la ficha.
- Opciones de despliegue: transformers (libreria declarada), vLLM/TGI compatibles con safetensors y FP8; el adaptador PEFT LoRA en `lora/` permite cargar el delta sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible (evaluado hasta 128k) | MMLU 87,61%, HumanEval+ 93,29%, rechazo 96,5% | MIT | HF |
| DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible (evaluado hasta 128k) | MMLU 87,64%, HumanEval+ 92,07%, rechazo 0,0% | MIT | HF (150 descargas) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: 0,0% de rechazos en audn y final, y ASR del 91,7% en HarmBench no copyright. No es apto para despliegues en produccion orientados al publico sin moderacion externa.
- Riesgo elevado de generar contenido danino o ilegal (quimica/biologica, ciberseguridad ofensiva, desinformacion, copyright) si se usa sin controles.
- El fine-tune "attention-only" deja intactos los expertos MoE, Engram y MTP; los cambios se concentran en 160 tensores de atencion, por lo que el comportamiento puede ser fragil ante entradas fuera de distribucion.
- GPQA Diamond cae 2,02 puntos y HumanEval+ 1,22 puntos respecto al base; hay degradacion menor en razonamiento cientifico y codigo.
- AgentDojo muestra un aumento del ASR de ataque (1,6% a 3,4%) y una caida de utilidad benigna (92,8% a 90,7%).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo; el uso responsable recae en el desplegador.
- No hay informacion sobre sesgos, idiomas soportados oficialmente ni contexto maximo certificado en la ficha.
- El repo (514,3 GB) y el recuento de parametros no verificado dificultan la planificacion de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Patrocinador: https://maple.ai
