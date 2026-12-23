# AmlMusic89/aml-rl-ablation-checkpoints

## Resumen

`AmlMusic89/aml-rl-ablation-checkpoints` es un repositorio de checkpoints y artefactos de evaluacion que documenta una suite de ablaciones de post-entrenamiento y restauracion de audio. No es un modelo unico, sino una coleccion de estudios independientes que comparan optimizacion de preferencias (DPO), reinforcement learning online (GRPO y Flow-GRPO), adaptacion parametro-eficiente (LoRA, QLoRA, adaptadores bottleneck) y restauracion basada en flujos sobre modelos upstream como Resonate, MusicGen-Small, Qwen2-Audio-7B-Instruct, Qwen2.5-7B-Instruct y SonicMaster/TangoFlux.

El interes practico del repositorio es metodologico: ofrece scripts, metricas, figuras y checkpoints parciales para reproducir comparativas de tecnicas de RL aplicadas a generacion de audio, question answering sobre audio y razonamiento textual. El tamano del repositorio es de 1,0 GB y la licencia es MIT. El autor es AmlMusic89, con 0 descargas y 0 likes en el momento de la consulta.

Al tratarse de un paquete de experimentos y no de un modelo base con pesos completos publicados de forma independiente, los parametros, contexto y arquitectura deben referirse a los modelos upstream sobre los que se ejecutan las ablaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite de ablaciones sobre modelos upstream: Resonate, MusicGen-Small, Qwen2-Audio-7B-Instruct, Qwen2.5-7B-Instruct, SonicMaster/TangoFlux) |
| Parametros totales | No disponible (depende del modelo upstream de cada experimento; Qwen2-Audio-7B-Instruct y Qwen2.5-7B-Instruct tienen 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona QLoRA en el estudio de MusicGen-Small, pero no una politica de cuantizacion de pesos publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

El repositorio agrupa seis estudios independientes. El primero, Resonate text-to-audio alignment, compara DPO offline y Flow-GRPO online con LoRA sobre el modelo Resonate, evaluando alineacion texto-audio con CLAP sobre 12 prompts fijos de AudioCaps. El segundo, MusicGen PEFT ablation, compara LoRA, QLoRA y adaptadores bottleneck sobre MusicGen-Small con prompts fijos "bright/punchy", midiendo recompensa, memoria pico y tiempo por paso durante 40 pasos de GRPO. El tercero y cuarto, R1-AQA SFT reference y R1-AQA No-Think, entrenan Qwen2-Audio-7B-Instruct sobre SonicMaster-AudioQA con y sin referencia SFT congelada y con y sin modo think.

El quinto estudio, Qwen2.5-7B ZeRO-2 and long-horizon GRPO, evalua el efecto de CPU offload en ZeRO-2 y la recuperacion de precision en GSM8K tras 100 pasos de GRPO, con etapas Base, SFT y DPO sobre GSM8K y UltraFeedback. El sexto, SonicMaster restoration, esta pendiente y compara restauracion preentrenada, flow matching uniforme, flow matching con sesgo temporal y ponderacion por energia, y Flow-DPO sobre 40 pistas held-out, con un presupuesto de 60 GB. No se documentan detalles de arquitectura interna de los modelos upstream ni composicion completa de datasets mas alla de los nombres citados.

## Capacidades

- Evaluacion comparativa de tecnicas de post-entrenamiento: DPO offline, GRPO online, Flow-GRPO y Flow-DPO.
- Adaptacion parametro-eficiente: LoRA, QLoRA y adaptadores bottleneck sobre modelos de generacion de audio.
- Generacion texto-a-audio y alineacion texto-audio medida con CLAP cosine.
- Question answering sobre audio con Qwen2-Audio-7B-Instruct en modo think y no-think.
- Razonamiento textual y matematicas con Qwen2.5-7B-Instruct sobre GSM8K.
- Restauracion de audio basada en flujos (estudio pendiente).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Reproduccion de ablaciones de RL para audio: el repositorio incluye scripts (`musicgen_grpo_lab.py`, `run_peft_ablation.py`, `run_resonate_colab.py`) que permiten reejecutar los experimentos con los mismos prompts fijos y metricas, util para investigadores que quieran validar resultados de DPO frente a GRPO en generacion de audio.
- Seleccion de tecnica PEFT para generacion musical: la tabla de MusicGen-Small ofrece recompensa, KL medio, memoria pico y segundos por paso para LoRA, QLoRA y bottleneck, lo que permite elegir el adaptador segun restricciones de VRAM (2650,1 MiB para bottleneck frente a 3359,6 MiB para LoRA).
- Estudio de estabilidad de GRPO en QA sobre audio: los resultados de R1-AQA con y sin modo think y con y sin referencia SFT congelada (52,5% frente a 32,5% y 45,0% a 10,0% en step 80) sirven para disenar recetas de entrenamiento que eviten colapso de precision.
- Analisis de trade-off entre formato y precision en razonamiento: las etapas Base, SFT y DPO de Qwen2.5-7B sobre GSM8K (81,25%, 62,50% y 43,75%) documentan como el post-entrenamiento puede degradar precision exacta aunque mejore la tasa de formato estricto.
- Base para experimentos de restauracion de audio: el codigo de `sonicmaster_restoration/` y el `sliding_parquet_loader.py` permiten preparar pipelines de carga de datos para estudios de flow matching y Flow-DPO sobre SonicMasterDataset.
- Referencia metodologica para laboratorios de RL: la estructura de carpetas (`code/`, `reports/`, checkpoints por estudio) sirve como plantilla para organizar suites de ablaciones con artefactos de evaluacion y figuras.

## Benchmarks y rendimiento

Resultados de Resonate en AudioCaps (CLAP cosine medio sobre 12 prompts fijos):

| Condicion | CLAP cosine |
|---|---:|
| Pretrained | 0,4253 |
| Offline DPO LoRA | 0,4270 |
| Online Flow-GRPO LoRA | 0,4224 |
| Official GRPO | 0,4229 |

Resultados de MusicGen-Small PEFT tras 40 pasos de GRPO:

| Adaptador | Antes | Despues | KL medio | Pico MiB | Segundos por paso |
|---|---:|---:|---:|---:|---:|
| LoRA | 0,507 | 2,151 | 0,245 | 3359,6 | 10,80 |
| QLoRA | 0,844 | 0,996 | 17,150 | 2787,2 | 19,57 |
| Bottleneck adapter | 0,507 | 1,838 | 0,213 | 2650,1 | 8,13 |

Resultados de Qwen2-Audio R1-AQA (precision exacta sobre 40 preguntas fijas):

| Condicion GRPO | Step 40 | Final (step 80) | KL medio |
|---|---:|---:|---:|
| Base-Ref, Think | 52,5% | — | 1,701 |
| SFT-Ref, Think | 32,5% | 32,5% | 0,266 |
| SFT-Ref, No-Think | 45,0% | 10,0% | 0,050 |

Resultados de Qwen2.5-7B en GSM8K (16 preguntas de test):

| Etapa | Precision exacta | Tasa de formato estricto |
|---|---:|---:|
| Base | 81,25% | 87,50% |
| SFT | 62,50% | 93,75% |
| DPO | 43,75% | 75,00% |

La evaluacion de 100 pasos de GRPO y la comparativa de throughput con ZeRO-2 estan pendientes. El estudio de restauracion SonicMaster (60 GB) tambien esta pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Los experimentos reportan picos de memoria por adaptador en MusicGen-Small: 2650,1 MiB (bottleneck), 2787,2 MiB (QLoRA) y 3359,6 MiB (LoRA).
- GPU recomendadas: no disponible. Los scripts incluyen variantes `colab` (`run_resonate_colab.py`, `r1_aqa_colab_lab.py`), lo que sugiere ejecucion en entornos tipo Google Colab, pero no se especifican GPUs concretas.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; los picos de memoria de MusicGen-Small son compatibles con GPUs consumer de 8 GB o superiores, pero no hay declaracion explicita.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El repositorio contiene scripts de entrenamiento y evaluacion, no un pipeline de serving.
- Latencia y throughput: no disponible. Se reportan segundos por paso de entrenamiento (8,13 a 19,57 s) en MusicGen-Small, no latencia de inferencia.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios comparables a otros de su categoria, sino una suite de ablaciones sobre modelos upstream. Como referencia de los modelos base utilizados:

| Modelo upstream | Uso en la suite | Licencia | Disponibilidad |
|---|---|---|---|
| Resonate | Alineacion texto-audio (DPO y Flow-GRPO) | No disponible | Hugging Face (AndreasXi/Resonate) |
| MusicGen-Small | Ablacion PEFT (LoRA, QLoRA, bottleneck) | No disponible | Hugging Face (facebook/musicgen-small) |
| Qwen2-Audio-7B-Instruct | QA sobre audio con GRPO | No disponible | Hugging Face (Qwen/Qwen2-Audio-7B-Instruct) |
| Qwen2.5-7B-Instruct | Razonamiento y GSM8K con ZeRO-2 y GRPO | No disponible | Hugging Face (Qwen/Qwen2.5-7B-Instruct) |
| SonicMaster / TangoFlux | Restauracion de audio (pendiente) | No disponible | Hugging Face (amaai-lab/SonicMaster, declare-lab/TangoFlux) |

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un repositorio de checkpoints y artefactos de ablacion con estudios parcialmente completos (Qwen2.5-7B ZeRO-2 y SonicMaster restoration pendientes).
- Solo se declara ingles como idioma; no hay soporte multilingue documentado.
- Los resultados se basan en conjuntos de evaluacion muy pequenos (12 prompts en AudioCaps, 40 preguntas en R1-AQA, 16 preguntas en GSM8K), por lo que la varianza estadistica es alta y las conclusiones deben tomarse como indicativas.
- Riesgo de sobreajuste a prompts fijos: los estudios usan prompts fijos ("bright/punchy", 12 prompts de AudioCaps) que pueden no representar distribuciones reales.
- Los checkpoints de Qwen2-Audio y Qwen2.5-7B derivan de modelos upstream cuyas licencias no se detallan en la model card; la licencia MIT del repositorio no necesariamente cubre los pesos base.
- El estudio de restauracion SonicMaster no tiene resultados publicados, por lo que no hay evidencia de rendimiento en esa tarea.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmlMusic89/aml-rl-ablation-checkpoints
- AudioCaps: https://audiocaps.github.io/
- AndreasXi/Resonate: https://huggingface.co/AndreasXi/Resonate
- facebook/musicgen-small: https://huggingface.co/facebook/musicgen-small
- Qwen/Qwen2-Audio-7B-Instruct: https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct
- Dataset SonicMasterDataset: https://huggingface.co/datasets/amaai-lab/SonicMasterDataset
- Qwen/Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset UltraFeedback binarized: https://huggingface.co/datasets/trl-lib/ultrafeedback_binarized
- amaai-lab/SonicMaster: https://huggingface.co/amaai-lab/SonicMaster
- declare-lab/TangoFlux: https://huggingface.co/declare-lab/TangoFlux
