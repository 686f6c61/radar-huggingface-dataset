# miao7miao/openarm-pi05-isaacsim-rtc

## Resumen

`miao7miao/openarm-pi05-isaacsim-rtc` es un repositorio de checkpoints del modelo vision-language-action (VLA) π0.5, desarrollado por Physical Intelligence y afinado por el usuario miao7miao para tareas de manipulación robótica (pick-and-place en estanterías) en el simulador NVIDIA Isaac Sim. No es un modelo de lenguaje generalista, sino un conjunto de pesos de política robótica que combina un codificador visual SigLIP, un backbone VLM PaliGemma y un "action expert" que genera trayectorias de acciones motoras.

El repositorio aloja cinco checkpoints de aproximadamente 8,8 GB cada uno (salvo el baseline ACT, de 197 MB), entrenados sobre un corpus de 301 episodios que mezcla demostraciones reales (94) y simuladas (207). La innovación principal es el entrenamiento con Real-Time Chunking (RTC) a tiempo de entrenamiento con `max_delay=6`, que reduce drásticamente el salto de latencia en inferencia (hasta un -70,7% en el checkpoint recomendado V3b).

Es relevante para investigadores en robótica y aprendizaje por imitación que necesiten reproducir políticas VLA con robustez a retrasos de comunicación, y para quienes trabajen con el stack OpenPI/LeRobot. La licencia no está declarada en el repositorio, lo que constituye un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: SigLIP (vision encoder) + PaliGemma (VLM) + action expert (transformer de acciones) |
| Parametros totales | no disponible (pesos de 8,8 GB por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | ingles y chino (prompts bilingues EN/ZH) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints `pretrained_model/` de 8,8 GB; baseline ACT de 197 MB) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño π0.5 de Physical Intelligence: un codificador visual SigLIP congelado en el checkpoint recomendado (`freeze_vision_encoder=true`), un backbone VLM PaliGemma y un action expert que produce chunks de acciones. El checkpoint V3a (`pi05_v3_expert_only`) congela el 83,3% de los parametros (todo el VLM) y entrena solo el action expert, demostrando que la deriva del VLM es la causa de la fragilidad out-of-distribution.

El entrenamiento parte de `pi05_base` y afina con 2.500 pasos (V3b) sobre 301 episodios: 94 reales (2 brazos), 47 de Isaac Sim V1 y 160 de Full-Shelf V2/Suction/VDR. Se aplican aumentos de prompt bilingue EN/ZH, View Dropout del wrist derecho con `p=0.45`, jitter fotometrico y entrenamiento con RTC (`max_delay=6`). Los checkpoints V2 y co-train usan 1.000 y 1.500 pasos respectivamente, este ultimo con co-entrenamiento real/sim 50/50 y ColorJitter/SharpnessJitter.

## Capacidades

- Manipulación robótica pick-and-place en entornos de estantería simulados y reales.
- Generación de chunks de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural.
- Comprensión de prompts bilingues (ingles y chino) para tareas de agarre y colocación.
- Robustez a retrasos de inferencia mediante Real-Time Chunking entrenado (`max_delay=6`).
- Generalización a configuraciones no vistas: estantes profundos (`deep_y`), materiales oscuros (`ood_dark_mat`), madera roja (`ood_wood_red`).
- Manejo de escenarios con ventosa (suction) además de pinza paralela.
- No soporta tool calling, function calling ni razonamiento multi-paso general; es una política de acción, no un agente conversacional.

## Casos de uso

- **Automatización de picking en almacén simulado**: el checkpoint V3b alcanza un 90% de éxito en la configuración V2 y un 70% en V2+Suction, adecuado para validar políticas antes de transferir a hardware real.
- **Transferencia sim-a-real con co-entrenamiento**: el checkpoint `pi05_co_real_isaac_rtc` mezcla 47 episodios reales y 47 simulados, logrando el mejor MAE de dominio real (2,305°) y 70% en `ood_wood_red`; útil para reducir la brecha sim-real en despliegues.
- **Robótica con comunicación de baja latencia variable**: el entrenamiento RTC con `max_delay=6` reduce el salto de latencia un 70,7%, apropiado para control remoto o edge-cloud con jitter de red.
- **Investigación en congelación de encoders visuales**: el ablation V3a (83,3% congelado) sirve para estudiar cómo la deriva del VLM afecta la fragilidad OOD, con caída cero en `ood_dark_mat`.
- **Benchmark de referencia para baselines ligeros**: el checkpoint `act_isaac_47ep` (197 MB, ACT) permite comparar políticas CNN+Transformer frente a VLA de 8,8 GB en el mismo corpus de 47 episodios.
- **Evaluación multilingue de instrucciones**: los prompts EN/ZH permiten probar robustez cross-lingual (60% en `zh_2` no visto, 50% en `para_en_2` no visto) en entornos de investigación con operadores de distintos idiomas.

## Benchmarks y rendimiento

Resultados reportados en la model card (éxito en tareas de manipulación):

| Checkpoint | V1 | V2 | V2+Suction | OOD (mejor caso) | Salto RTC |
|---|---|---|---|---|---|
| `pi05_v3_freeze_vision` (V3b) | no disponible | 90% | 60% (70% lift) | `zh_2` 60%, `para_en_2` 50%, `deep_y` 40% | -70,7% |
| `pi05_isaac_rtc_train_1k` (V2) | 90% | 100% | 40% | no disponible | -50,0% (+1,9% latencia) |
| `pi05_co_real_isaac_rtc` | no disponible | no disponible | 0pp drop | `ood_wood_red` 70% | no disponible |
| `pi05_v3_expert_only` (V3a) | no disponible | no disponible | no disponible | `ood_dark_mat` 50% | no disponible |
| `act_isaac_47ep` (ACT) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se reportan MMLU, HumanEval ni GSM8K (no aplica a un modelo VLA).

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 8,8 GB; en FP16 se requiere al menos ~18-20 GB de VRAM para inferencia con overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es el mínimo práctico para un checkpoint completo en FP16.
- En consumer GPU de 16 GB (RTX 4080, 4070 Ti Super) sería necesario cuantizar o usar offloading, no documentado en el repositorio.
- Despliegue: el stack de referencia es OpenPI / LeRobot (entorno `env_lerobot`), con integración a NVIDIA Isaac Sim para simulación.
- Latencia y throughput: no disponibles; la model card solo reporta métricas de éxito y reducción relativa de salto de latencia por RTC.
- Descarga: `hf download miao7miao/openarm-pi05-isaacsim-rtc --local-dir ./outputs/hf_checkpoints` (espejo `hf-mirror.com` disponible para China continental).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openarm-pi05-isaacsim-rtc` (este) | ~8,8 GB pesos | no disponible | 90% V2, 70% V2+Suction | no disponible | HF Hub, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en esta ficha | no disponible | openpi (GitHub) |
| OpenVLA | ~7B | no disponible | no disponible en esta ficha | no disponible | HF Hub |
| ACT (`act_isaac_47ep`, baseline incluido) | 197 MB | no disponible | no disponible | no disponible | incluido en el repo |

No se dispone de datos de benchmarks comparables de π0.5 base ni OpenVLA en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin contacto con el autor.
- Modelo de dominio estrecho (manipulación en estantería); no es un LLM ni un VLM generalista.
- Entrenado sobre solo 301 episodios, con 94 reales; riesgo de sobreajuste al setup físico concreto (2 brazos, pinza/ventosa).
- Fragilidad OOD documentada: el checkpoint V2 cae 60 puntos en `v2_suction` (40%); el ablation V3a muestra que congelar el VLM evita la deriva pero infrareajusta la precisión de alcance.
- Rendimiento en chino no visto (60%) e ingles parafraseado no visto (50%) es limitado; no apto para instrucciones libres fuera de la distribución de prompts.
- Sin datos de sesgos, alucinación o seguridad física; cualquier despliegue real requiere validación de seguridad y límites de par/velocidad.
- Requiere el stack OpenPI/LeRobot e Isaac Sim; no hay pesos GGUF ni cuantizaciones listas para llama.cpp/Ollama.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/miao7miao/openarm-pi05-isaacsim-rtc
- Repositorio de código y assets (referenciado en la model card): GitHub del autor (no se proporciona URL directa)
- Physical Intelligence OpenPI: https://github.com/Physical-Intelligence/openpi
- Hugging Face LeRobot: https://github.com/huggingface/lerobot
- OpenVLA: https://github.com/openvla/openvla
- NVIDIA Isaac Sim: https://developer.nvidia.com/isaac/sim
- Espejo HF para China: https://hf-mirror.com
