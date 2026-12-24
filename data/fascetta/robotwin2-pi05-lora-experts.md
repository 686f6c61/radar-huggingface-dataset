# Fascetta/robotwin2-pi05-lora-experts

## Resumen

`Fascetta/robotwin2-pi05-lora-experts` es una coleccion de 50 adaptadores LoRA (Low-Rank Adaptation) entrenados sobre el modelo base `pi05_base` de openpi (puerto a PyTorch), uno por cada tarea del benchmark de manipulacion robotica RoboTwin 2.0. El autor es el usuario de Hugging Face Fascetta y el repositorio ocupa 9,2 GB en formato safetensors.

El modelo resuelve el problema de especializar un modelo vision-language-action (VLA) generico en tareas concretas de manipulacion robotica sin reentrenar el backbone completo: cada adaptador LoRA se aplica sobre las capas lineales del modelo base y se acompaña de sus estadisticas de normalizacion (`norm_stats.json`) necesarias en inferencia.

Es relevante ahora porque demuestra un patron practico de "expertos por tarea" sobre VLA open source en tareas estandarizadas de RoboTwin 2.0, con recetas de entrenamiento reproducibles (PEFT, LoRA r=16, 6.000 pasos en una A100) y datos publicos de demostraciones. La ficha se limita a lo documentado en la model card y los metadatos del repositorio, ya que no hay benchmarks ni licencia publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base `pi05_base` (openpi, puerto PyTorch); la arquitectura del backbone no se detalla en la model card |
| Parametros totales | 46 M por adaptador LoRA (r=16, alpha=16, todas las capas lineales); parametros del backbone `pi05_base` no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica; la model card indica "prompt = one seen instruction per episode") |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors` por tarea) + `adapter_config.json` (PEFT) + `norm_stats.json` |

## Arquitectura y entrenamiento

Se trata de conjuntos de adaptadores LoRA sobre un VLA tipo pi0.5 (`pi05_base`, puerto PyTorch de openpi), entrenados con Hugging Face PEFT sobre el fork `pi05_robotwin_lora` (Wizard / dragdrop-vlas). Cada adaptador usa rango r=16, alpha=16, dropout 0 y se aplica a todas las capas lineales, con 46 millones de parametros por adaptador. La observacion incluye tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), un estado de articulaciones de 14 dimensiones y un prompt de instruccion "seen" por episodio. Las acciones son articulaciones absolutas de 14 dimensiones en los datos, convertidas a delta de articulaciones para los brazos (pinzas en absoluto) dentro de las transformaciones del modelo, con `AlohaInputs(adapt_to_pi=False)` y normalizacion por cuantiles.

El entrenamiento usa datos de RoboTwin 2.0 aloha-agilex `clean_50` (`TianxingChen/RoboTwin2.0`), con 50 demostraciones por tarea. Se entreno con batch 32, 6.000 pasos, AdamW, LR coseno de 5e-5 a 5e-6 con 300 pasos de warmup, bf16, gradient checkpointing y una A100 de 64 GB por tarea. No se documenta uso de RLHF, DPO ni datos adicionales fuera de RoboTwin 2.0. Cada carpeta de tarea contiene `adapter_model.safetensors`, `adapter_config.json` y `norm_stats.json`, este ultimo imprescindible en inferencia.

## Capacidades

- Manipulacion robotica de imitacion en 50 tareas de RoboTwin 2.0 (ajustar botellas, apilar bloques y cuencos, abrir microondas o portatil, colocar objetos en cestas, bandejas, estantes, etc.).
- Toma de decisiones viso-motora a partir de tres camaras (cabeza y dos muñecas) mas estado articular de 14 dimensiones.
- Generacion de acciones de 14 dimensiones (delta de articulaciones de brazos y pinzas en absoluto) con normalizacion por cuantiles.
- Condicionamiento por instruccion textual por episodio (prompt "seen" de RoboTwin).
- Especializacion por tarea: el repositorio incluye 50 adaptadores, uno por cada tarea listada (`adjust_bottle`, `beat_block_hammer`, `stack_blocks_three`, `open_microwave`, `handover_mic`, etc.).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision general, tool calling, agentes ni modo thinking.

## Casos de uso

- Reproduccion de resultados en RoboTwin 2.0: cargar cada adaptador con su `norm_stats.json` para evaluar politicas por tarea sobre el simulador aloha-agilex y comparar configuraciones de LoRA.
- Investicion en VLA eficientes: el patron de 50 expertos LoRA de 46 M parametros permite estudiar especializacion frente a un modelo unico multitarea sin reentrenar el backbone.
- Despliegue sim-to-real controlado en tareas acotadas: por ejemplo, `open_microwave`, `open_laptop` o `press_stapler`, donde un adaptador de tarea concreta evita la interferencia entre tareas.
- Generacion de datos sinteticos y evaluacion de politicas: usar los adaptadores como baseline en pipelines de evaluacion de manipulacion con camaras de cabeza y muñecas.
- Fine-tuning adicional en laboratorio: partir de un adaptador por tarea e incorporar demostraciones propias con PEFT y `AlohaInputs(adapt_to_pi=False)`.
- Demostraciones academicas de manipulacion bimanual: tareas como `handover_block` o `handover_mic` requieren coordinacion entre brazos y camaras de muñeca, adecuadas para validar pipelines bimanuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: 1 GPU A100 de 64 GB por tarea (documentado en la model card), con batch 32, bf16 y gradient checkpointing.
- Inferencia: VRAM no disponible; depende del backbone `pi05_base` (no cuantificado) y de tres flujos de camara mas estado articular. El tamaño del repo (9,2 GB para 50 adaptadores mas metadatos) no permite inferir directamente la VRAM de inferencia.
- GPU recomendadas: A100/H100 para inferencia en paralelo de varias tareas; no se documenta ejecucion en GPU de consumo (RTX 4090 u otras).
- Opciones de despliegue: openpi (puerto PyTorch) con PEFT como framework de carga de adaptadores; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo viso-motor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fascetta/robotwin2-pi05-lora-experts` | 50 LoRA sobre VLA pi0.5 | 46 M por LoRA; backbone no disponible | No disponible | No disponible | Hugging Face (repo publico, 0 descargas, 0 likes) |
| `pi05_base` (openpi) | VLA base | No disponible | No disponible | No disponible | openpi (puerto PyTorch) |
| RoboTwin 2.0 (dataset y simulador) | Benchmark y datos | No aplica | No aplica | No disponible | `TianxingChen/RoboTwin2.0` |

No se dispone de datos de rendimiento comparativo entre estos elementos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y al proyecto openpi.
- Cada adaptador se ha entrenado solo con 50 demostraciones por tarea (`clean_50`), lo que limita la generalizacion a condiciones fuera de ese reparto.
- Dependencia estricta de `norm_stats.json` y de la configuracion `pi05_robotwin_lora`: sin ellos los pesos no son utilizables directamente.
- Observaciones y acciones con convenciones muy especificas (tres camaras, estado de 14 dimensiones, delta de articulaciones con pinzas absolutas, `AlohaInputs(adapt_to_pi=False)`); discrepancias en el pipeline de entrada degradan el rendimiento.
- No hay datos de idiomas, sesgos ni evaluacion de alucinacion; al ser un modelo de accion, el riesgo principal es de fallo fisico o de trayectoria, no de texto.
- Repositorio sin descargas ni likes y actualizado el mismo dia de su creacion (2026-12-24): no existe evidencia publica de validacion externa.
- No se documentan cuantizaciones ni soporte para GPU de consumo, lo que dificulta despliegues fuera de entornos con A100/H100.

## Enlaces

- Hugging Face: https://huggingface.co/Fascetta/robotwin2-pi05-lora-experts
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- openpi (modelo base pi0.5): no disponible en los datos proporcionados
- Fork `dragdrop-vlas` (config `pi05_robotwin_lora`): no disponible en los datos proporcionados
