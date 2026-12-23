# naveenkumarbasaanitha/hale-wam-tpvformer

## Resumen

HALE-WAM TPVFormer es un modelo de vision-lenguaje-accion (VLA) y world-action model orientado a robotica, publicado por el usuario naveenkumarbasaanitha bajo licencia MIT. Combina un backbone visual FastViT-T8 congelado, un modulo de elevacion espacial 3D mediante tri-planos ortogonales TPVFormer, un tronco de lenguaje LiquidAI/LFM3-1.7B-Base adaptado con LoRA y dos cabezas de decodificacion: un decodificador de acciones por flow-matching y un predictor visual MeanFlow DiT. El presupuesto total es de 1.798,80 millones de parametros, de los cuales 328,97 millones (18,3 %) son entrenables.

El modelo resuelve el problema de generar acciones continuas de manipulacion robotica a partir de observaciones visuales y lenguaje, con una receta de entrenamiento en cuatro etapas que va del preentrenamiento egocentrico con video humano, al midtraining en simulacion MuJoCo (ALOHA), al finetuning por robot y, finalmente, al ajuste con refuerzo (PPO y GRPO). Su relevancia actual radica en que documenta de forma reproducible una receta completa de RL multi-etapa con ablaciones de estabilidad, checkpoints por etapa y rollouts cerrados en MuJoCo, algo poco habitual en modelos VLA de codigo abierto.

El repositorio de Hugging Face ocupa 11,8 GB e incluye checkpoints multi-etapa, configuraciones YAML resueltas, diagnosticos de TensorBoard, ablaciones de estabilidad y visualizaciones de rollouts en cuatro cuadrantes. No se declaran idiomas soportados ni se han publicado resultados de benchmarks estandar de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: FastViT-T8 (vision) + TPVFormer tri-planos 3D + tronco LFM3-1.7B con LoRA + cabeza de acciones flow-matching + cabeza visual MeanFlow DiT |
| Parametros totales | 1.798,80 M (con FastViT-T8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene checkpoints multi-etapa; no se detalla el formato de fichero) |

Desglose de parametros por componente (segun la model card):

| Componente | Parametros | Notas |
|---|---|---|
| Backbone visual FastViT-T8 | 3,17 M | Congelado por defecto; sustituye a siglip-base-patch16-224 (92,88 M) |
| Elevacion espacial TPVFormer | 1,33 M | Tri-planos ortogonales XY/XZ/YZ, entrenable |
| Proyectores de tri-plano | 0,79 M | Entrenable |
| Tronco LFM3-1.7B + LoRA | 280,35 M entrenables / 1.747,01 M totales | LiquidAI/LFM3-1.7B-Base |
| Cabeza de acciones flow-matching | 3,21 M | 24 pasos ODE |
| Cabeza visual MeanFlow DiT | 43,04 M | 4 pasos |
| Total | 1.798,80 M | 328,97 M entrenables (18,3 %) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje multimodal para robotica. La percepcion visual entra por un FastViT-T8 congelado de 3,17 M de parametros, que sustituye al backbone SigLIP-base-patch16-224 de 92,88 M para reducir coste. Sobre las caracteristicas visuales se aplica una elevacion espacial 3D con TPVFormer, que proyecta la informacion en tres planos ortogonales (XY, XZ, YZ) mediante proyectores entrenables, aportando estructura geometrica tridimensional. El tronco de lenguaje es LiquidAI/LFM3-1.7B-Base con adaptadores LoRA (280,35 M entrenables sobre 1.747,01 M totales). La salida se reparte en dos cabezas: un decodificador de acciones por flow-matching de 3,21 M con 24 pasos de ODE y un predictor visual MeanFlow DiT de 43,04 M con 4 pasos. Ademas, se activa por defecto un regularizador de consistencia profundidad-accion (`depth_action_consistency_enabled: true`).

El entrenamiento se organiza en cuatro etapas documentadas. La etapa 1 (pretrain) usa video egocentrico en streaming del dataset `jesbu1/egodex_rfm` con perdida de entropia cruzada de lenguaje y MeanFlow DiT a 4 pasos. La etapa 2 (midtrain) emplea simulacion MuJoCo ALOHA con profundidad y `meta/kinematics.npz`, entrenando flujo de acciones continuas y consistencia profundidad-accion. La etapa 3 (finetune) adapta LoRA y proyectores por embodiment objetivo (`aloha` o `g1`). La etapa 4 aplica RL en cuatro variantes: Carry-Bar bimanual con PPO (BC 95,0 % a PPO 100,0 % en 40 episodios de evaluacion, score 0,9423 a 0,9548), Bar-Lift con PPO estabilizado (100 % BC a 12,9 cm, 100 % PPO a 11,2 cm), Bar-Transfer con PPO (Spearman rho 0,997, AUC 1,000, score 0,350 a 0,403, 11,6 a 11,8 cm) y GRPO con LFM3-VL-2B (16,7 % en iteracion 1, ref_kl 0,5008 en iteracion 3). Las ablaciones de estabilidad muestran que los valores por defecto de VLM-PPO colapsaron una politica Bar-Lift del 100 % al 0 % (critic_loss 13,5), y que ajustar `baseline_score=0.0`, `lr=5e-6`, `target_kl=0.012`, `critic_warmup=5` e `initial_std=0.05` la restabilizo al 100 %.

## Capacidades

- Generacion de acciones continuas de manipulacion robotica a partir de observaciones visuales y profundidad.
- Percepcion visual con backbone FastViT-T8 y elevacion espacial 3D mediante tri-planos TPVFormer.
- Comprension y condicionamiento por lenguaje a traves del tronco LFM3-1.7B con LoRA.
- Prediccion visual de futuros con MeanFlow DiT a 4 pasos (world-action model).
- Decodificacion de acciones por flow-matching con 24 pasos de ODE.
- Soporte de ajuste con refuerzo: PPO y GRPO documentados con configuraciones YAML.
- Regularizacion de consistencia entre profundidad y accion activada por defecto.
- Adaptacion por embodiment (ALOHA, G1) mediante LoRA y proyectores.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras capacidades especiales: vision si; audio no disponible.

## Casos de uso

- Manipulacion bimanual simulada (Carry-Bar): el modelo se usa para aprender una politica bimanual que transporta una barra en MuJoCo, con BC al 95 % y PPO al 100 % en 40 episodios de evaluacion; es adecuado porque la receta incluye checkpoints y configuraciones listas para reproducir el entrenamiento.
- Tareas de elevacion de barra (Bar-Lift) en ALOHA: se emplea la variante PPO estabilizada para elevar una barra a 11,2 cm con 100 % de exito, util para validar politicas de manipulacion de precision en simulacion antes de transferir a hardware.
- Transferencia de barra (Bar-Transfer) con evaluacion de progreso: el modelo logra score 0,403 y 11,8 cm de progreso final con 100 % de resolucion, adecuado para tareas de horizonte largo (135 pasos) con metrica de progreso continua.
- Investigacion en RL para robotica: las ablaciones de PPO y GRPO documentadas permiten estudiar estabilidad de politicas VLA y ajustar hiperparametros como `target_kl`, `initial_std` o `critic_warmup` sin partir de cero.
- Preentrenamiento egocentrico con video humano: la etapa 1 usa video en streaming para aprender representaciones visuales y de accion antes del midtraining en simulacion, util para proyectos que quieran reutilizar el backbone y el predictor visual MeanFlow.
- Adaptacion a nuevos robots: la etapa 3 permite finetunear LoRA y proyectores por embodiment (`aloha`, `g1`), de modo que un equipo con un robot distinto puede reutilizar el tronco congelado y adaptar solo una fraccion pequena de parametros.
- Generacion de datos sinteticos y prediccion visual: la cabeza MeanFlow DiT a 4 pasos puede usarse como world model para predecir observaciones futuras y aumentar datos de entrenamiento en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K. Los unicos datos de rendimiento son metricas de tareas de robotica en simulacion MuJoCo:

| Tarea | Metrica | BC | PPO | Notas |
|---|---|---|---|---|
| Carry-Bar bimanual | Tasa de exito (40 episodios) | 95,0 % | 100,0 % | Score 0,9423 a 0,9548 |
| Bar-Lift (ALOHA) | Tasa de exito | 100 % (12,9 cm) | 100 % (11,2 cm) | PPO estabilizado |
| Bar-Transfer (ALOHA) | Judge score / progreso | 0,350 / 11,6 cm | 0,403 / 11,8 cm | Spearman rho 0,997, AUC 1,000, 100 % eval |
| GRPO (ALOHA + LFM3-VL-2B) | Porcentaje en iteracion 1 | 16,7 % | no aplica | ref_kl 0,5008 en iteracion 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.798,80 M de parametros totales, una inferencia en FP16 rondaria los 3,6 GB solo de pesos, mas activaciones y buffers de las cabezas de difusion; en cuantizacion de 8 bits bajaria a unos 1,8 GB y en 4 bits a unos 0,9 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) en FP16, y en GPUs de datacenter (A100, H100) para entrenamiento con PPO/GRPO, que requiere memoria para rollouts y criticos.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 y similares para inferencia; el entrenamiento con RL no esta confirmado en consumer.
- Opciones de despliegue: no disponible. La model card menciona comandos `make pretrain`, `make midtrain`, `make finetune`, `make vlm-ppo-solve`, `make vlm-grpo-small` y scripts `hale-wam-bimanual` y `hale-wam-vlm-ppo`, pero no se detallan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HALE-WAM TPVFormer | 1.798,80 M (328,97 M entrenables) | no disponible | VLA + world-action model para robotica | MIT | Hugging Face y GitHub |
| LiquidAI/LFM3-1.7B-Base | 1.747,01 M | no disponible | Modelo de lenguaje base | no disponible | Usado como tronco |
| SigLIP-base-patch16-224 | 92,88 M | no disponible | Backbone vision-lenguaje | no disponible | Sustituido por FastViT-T8 en este modelo |
| LFM3-VL-2B | no disponible | no disponible | Modelo vision-lenguaje | no disponible | Usado en la variante GRPO |

No se dispone de datos de benchmarks comparativos con otros modelos VLA de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de accion y prediccion visual, el riesgo relevante es la generacion de acciones fisicamente inconsistentes, mitigado parcialmente por el regularizador `depth_action_consistency_enabled`.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; el condicionamiento por lenguaje depende del tronco LFM3-1.7B.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el modelo esta orientado a simulacion (MuJoCo, ALOHA) y no se documenta validacion en hardware real; las metricas de exito provienen de evaluaciones en simulacion con 40 episodios o menos; el repositorio pesa 11,8 GB y contiene checkpoints multi-etapa y visualizaciones, no solo pesos de inferencia; no se detalla el formato de pesos ni opciones de cuantizacion; las ablaciones muestran que hiperparametros de PPO mal ajustados pueden colapsar una politica funcional al 0 %.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/naveenkumarbasaanitha/hale-wam-tpvformer
- GitHub: https://github.com/basaanithanaveenkumar/HALE-WAM
- Pagina del proyecto: https://basaanithanaveenkumar.github.io/HALE-WAM/
- Blog con la receta de tres etapas de RL: https://basaanithanaveenkumar.github.io/HALE-WAM/blog/three-stage-rl-recipe/
