# bene-411/ViTAct

## Resumen

ViTAct (`v15b`) es una política de visión-lenguaje-acción (VLA) ligera entrenada para manipulación robótica multitarea en el benchmark simulado LIBERO. Desarrollada por el usuario bene-411 (con código en github.com/bennewehn/ViTAct), combina dos backbones congelados —DINOv3-B/16 para visión y FLAN-T5-base para lenguaje— con un pequeño transformer multimodal entrenable de 81,93 M de parámetros que predice acciones mediante flow matching condicional. El checkpoint completo ocupa unos 0,3 GB en safetensors.

Su relevancia radica en que un único checkpoint multi-tarea resuelve las cuatro suites de LIBERO con un 83,5 % de éxito global (167/200 episodios) mientras se ejecuta en tiempo real en una GPU de consumo de 6 GB (RTX 3060 Laptop). Todo el entrenamiento costó unas 15 horas en una RTX 5090 alquilada (~6,60 USD), lo que lo convierte en una referencia práctica para investigación en VLA con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de 8 capas (d_model=512, 8 cabezas) y decoder DiT-style AdaLN-Zero para flow matching; backbones congelados DINOv3-B/16 (visión) y FLAN-T5-base (lenguaje) |
| Parametros totales | 81.933.319 entrenables (277,6 M incluyendo backbones congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (historial de observación multiescala con offsets 1, 4, 12, 32, 80 a 20 Hz, es decir, hasta 4,00 s) |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | No disponibles (condicionamiento de lenguaje vía FLAN-T5-base, instrucciones en inglés en LIBERO) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La política procesa dos cámaras (`agentview` y `eye_in_hand`) mediante DINOv3-B/16 congelado, generando 392 tokens de 768 dimensiones por frame. El historial de observaciones se comprime con un `VisualCompressor` estilo Perceiver y embeddings temporales aprendidos a 16 tokens por frame histórico, sin incluir acciones previas ejecutadas para evitar confusión causal. El lenguaje se codifica con `T5EncoderModel` de FLAN-T5-base (110 M, tokens a nivel de palabra con máscara de padding y `lang_cond` con mean-pooling enmascarado) y se inyecta en cada bloque del decoder mediante AdaLN.

El decoder de acciones (`FlowActionDecoder`) consta de 8 bloques DiT con AdaLN-Zero que predicen el campo de velocidad condicional sobre chunks de acción de 7 dimensiones (deltas de efector final más pinza binaria mapeada a [-1, +1]) con `chunk_size = 8`. Se entrena con MSE de Rectified Flow / Conditional Flow Matching bajo un schedule de timesteps Beta(1.5, 1.0) estilo π₀, y se muestrea en inferencia con 10 pasos Euler ODE (el encoder se ejecuta una vez por replanificación).

El entrenamiento tuvo dos etapas: la Stage 1 (`v15`) entrenó 15 épocas desde cero en BF16 (lr 2e-4 → 1e-5, batch 128, ~1,055 M chunks/época) sobre las cinco suites de `nvidia/LIBERO_LeRobot_v3` más `phicoltan/libero_pro2` (163 instrucciones únicas, ~126 h de demostraciones a 20 Hz), con mejor Flow-MSE de validación 0,05658. La Stage 2 (`v15b`) hizo 8 épocas de especialización en dominio limpio (lr 5e-5 → 5e-6, ~431k chunks/época) solo sobre las cinco suites nativas 256×256 de LIBERO, manteniendo congelados los backbones; mejor checkpoint en la época 7 (val_loss 0,05689).

## Capacidades

- Generación de acciones robóticas de 7 dimensiones (deltas de efector final más pinza) condicionadas por imagen y lenguaje.
- Política multi-tarea: un único checkpoint cubre `libero_spatial`, `libero_object`, `libero_goal` y `libero_10` (long-horizon).
- Condicionamiento por instrucciones en lenguaje natural mediante FLAN-T5-base.
- Fusión multimodal de dos vistas de cámara (`agentview` y `eye_in_hand`) con historial temporal multiescala.
- Control en bucle cerrado con replanificación receding-horizon (`execute_steps = 4` o `1`).
- Inferencia en tiempo real a 20 Hz en GPU de consumo.
- No soporta tool calling, agentes de texto ni capacidades de visión general fuera del dominio robótico.

## Casos de uso

- Investigación en VLA con presupuesto reducido: sirve como línea base reproducible (15 h de cómputo, ~6,60 USD) para comparar arquitecturas de flow matching en manipulación simulada.
- Evaluación comparativa en LIBERO: el checkpoint permite reproducir los resultados publicados (83,5 % global) con el script `eval_libero_spatial.py` del repositorio, útil para validar pipelines de evaluación propios.
- Prototipado de políticas multi-tarea: un solo modelo resuelve cuatro suites distintas, lo que simplifica experimentos de generalización entre tareas sin entrenar checkpoints separados.
- Estudio de historial de observación: la compresión Perceiver con offsets (1, 4, 12, 32, 80) es un componente reutilizable para investigar cómo la memoria temporal afecta el éxito en tareas de horizonte largo.
- Base para transferencia sim-to-real: el autor indica que no está pensado para despliegue cero-shot en robot real, pero puede servir como inicialización para fine-tuning con datos reales.
- Docencia y divulgación: su tamaño (0,3 GB) y requisitos (6 GB de VRAM) permiten ejecutar demostraciones en portátiles con GPU de consumo.
- Benchmark de eficiencia de inferencia: comparar `execute_steps = 4` (4× más rápido, 83,5 %) frente a `execute_steps = 1` (82,0 %) para estudiar el compromiso latencia-precisión.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en MuJoCo (`OffScreenRenderEnv`, 256×256 RGB, 20 Hz, BF16, 10 pasos Euler ODE, sin temporal ensembling, `n_init = 5`, 200 episodios por modo):

| Suite | v15 Stage 1 (exec4) | v15 Stage 1 (exec1) | v15b (exec4) | v15b (exec1) |
|---|---|---|---|---|
| libero_spatial | 84,0 % (42/50) | 90,0 % (45/50) | 94,0 % (47/50) | 92,0 % (46/50) |
| libero_object | 76,0 % (38/50) | 86,0 % (43/50) | 94,0 % (47/50) | 94,0 % (47/50) |
| libero_goal | 80,0 % (40/50) | 84,0 % (42/50) | 88,0 % (44/50) | 80,0 % (40/50) |
| libero_10 (long-horizon) | 68,0 % (34/50) | 58,0 % (29/50) | 58,0 % (29/50) | 62,0 % (31/50) |
| Global (4 suites) | 77,0 % (154/200) | 79,5 % (159/200) | 83,5 % (167/200) | 82,0 % (164/200) |

Media de las suites estándar (spatial, object, goal) en exec4: 92,0 % (138/150). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en una GPU de consumo de 6 GB (RTX 3060 Laptop), según el autor; el checkpoint pesa 0,3 GB en safetensors y los backbones congelados suman 277,6 M de parámetros en BF16.
- GPU recomendadas: RTX 3060 Laptop (6 GB) para inferencia en tiempo real; RTX 5090 para entrenamiento (15 h totales).
- Cabe en GPU de consumo: sí, en RTX 3060 Laptop y superiores.
- Opciones de despliegue: el repositorio proporciona scripts propios (`scripts/eval_libero_spatial.py`) y carga directa con `safetensors.torch.load_file` y `huggingface_hub`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: inferencia a 20 Hz en RTX 3060 Laptop con 10 pasos Euler ODE; `execute_steps = 4` es 4× más rápido que replanificar en cada paso.
- Requisito adicional: autenticación de Hugging Face (`hf auth login`) para acceder al backbone DINOv3-B/16 de Meta, que está restringido (gated).

## Comparativa con modelos similares

No se dispone de datos comparativos con otras políticas VLA en la información proporcionada. Los únicos puntos de referencia son las dos variantes del propio modelo (`v15` Stage 1 y `v15b` Stage 2) mostradas en la tabla de benchmarks. Cualquier comparación con alternativas como OpenVLA, π₀ o Octo requeriría datos externos no incluidos en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en tareas simuladas de Franka Panda de LIBERO (cámaras `agentview` y `eye_in_hand`, estado de efector final de 8 dimensiones, acciones de 7 dimensiones); no está pensado para despliegue cero-shot en robot real sin transferencia sim-to-real.
- El rendimiento en `libero_10` (long-horizon) es notablemente inferior (58-62 %) que en las suites estándar (88-94 %), lo que limita su uso en tareas de horizonte largo.
- El backbone DINOv3-B/16 de Meta es gated: requiere autenticación en Hugging Face y aceptar la licencia correspondiente, lo que puede restringir su uso comercial.
- La licencia del checkpoint es MIT, pero la de los backbones base (DINOv3 y FLAN-T5-base) debe verificarse por separado antes de uso comercial.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento fuera del dominio LIBERO.
- La información sobre cuantización no está disponible; solo se documenta BF16.
- El modelo no tiene capacidades de texto general, tool calling ni agentes; es una política robótica especializada.

## Enlaces

- Hugging Face: https://huggingface.co/bene-411/ViTAct
- Código y registro de experimentos: https://github.com/bennewehn/ViTAct
- Backbone de visión: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Backbone de lenguaje: https://huggingface.co/google/flan-t5-base
- Dataset principal: https://huggingface.co/datasets/nvidia/LIBERO_LeRobot_v3
- Dataset de pretraining: https://huggingface.co/datasets/phicoltan/libero_pro2
