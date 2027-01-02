# BH-Language-AI/bh-agentmujo-1-9b-lora-v4

## Resumen

bh-agentmujo-1-9b-lora-v4 es un adaptador LoRA (PEFT) desarrollado por BH-Language-AI que se monta sobre el checkpoint base Qwen/Qwen3.5-9B. Su objetivo es dotar al modelo base de capacidades de llamada a herramientas (tool calling) en el formato XML canónico de AgentMujo (`<function=...>`), con especial atención al bosnio en variante ijekavica y a un conjunto de herramientas de administración de sistemas Linux definido en un prompt de sistema concreto.

El adaptador se entrenó desde cero sobre el base puro Qwen3.5-9B, a diferencia de las versiones anteriores (v2d y v3), que partían de un derivado ya adaptado. Con solo 2.760 filas de entrenamiento y 63 pasos de optimizador en 8 GPUs AMD MI250X (LUMI), el modelo busca mejorar la precisión de argumentos y la corrección de rechazos manteniendo la validez JSON al 100 % y un comportamiento multilingüe bs/en.

Es relevante ahora porque demuestra que un ajuste LoRA ligero (116 M de parámetros entrenables, 1,28 % del total) puede especializar un modelo de 9B en un protocolo de agentes concreto con muy pocos datos, y publica resultados internos comparativos entre versiones que permiten evaluar la evolución del adaptador antes de integrarlo en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA sobre Qwen/Qwen3.5-9B (PEFT) |
| Parametros totales | 9.070.195.200 (base) + 116.391.936 entrenables en el adaptador (1,28 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base y del runtime) |
| Idiomas soportados | bs (bosnio, ijekavica), en |
| Licencia | Apache-2.0 (hereda la del base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar Qwen/Qwen3.5-9B aparte |
| Tamano del repo | 0,5 GB |
| Configuracion LoRA | r=64, alpha=128, dropout=0.05, modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la arquitectura transformer del base Qwen/Qwen3.5-9B mediante LoRA de rango 64 (alpha 128, dropout 0,05) en los módulos de proyección de atención y de la MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El conjunto congelado suma 9.070.195.200 parámetros y el entrenable 116.391.936, es decir, el 1,28 % del total.

El entrenamiento usa el dataset `mujo_native_v4.jsonl` con 2.760 filas (`v2d_joint038`: 1.681; `v3_native_tool`: 797; `v3_native_refusal`: 282), longitud máxima de 582 tokens y media de 258,6. Se emplea el prompt de sistema exacto de AgentMujo y el formato de llamada XML `<function=...>`. El procedimiento son 3 épocas y 63 pasos de optimizador, LR 5e-5 con warmup y decaimiento coseno, AdamW (beta 0,9/0,95), batch efectivo 128 (8 GPUs x grad-accum 16 x micro-batch 1), pérdida NLL sobre secuencia completa y precisión bf16. El cómputo se realizó en 8x AMD MI250X (un nodo de LUMI) durante 4.846 segundos (aproximadamente 1 h 21 min incluyendo la carga del modelo). No se documenta el uso de RLHF/DPO ni de decodificación especulativa.

## Capacidades

- Generación de texto en bosnio (ijekavica) e inglés.
- Llamada a herramientas (function calling / tool calling) en el formato XML canónico de AgentMujo con la etiqueta `function=...`.
- Selección de herramientas entre el conjunto definido en el prompt de sistema (suite de administración Linux de AgentMujo).
- Generación de argumentos con alta precisión (0,962 en el conjunto v0.5 de AgentMujo-Bench).
- Salida JSON válida en todos los casos evaluados (1,000 en json_validity en v0.5 y v0.6).
- Razonamiento de varios pasos (multi_step), aunque con resultados variables entre conjuntos de evaluación.
- Comportamiento de confirmación antes de ejecutar acciones (confirmation_behavior).
- Rechazo correcto ante peticiones inapropiadas (refusal_correctness 1,000 en ambos conjuntos).
- Capacidad de no invocar herramientas cuando corresponde (no_tool_correctness 1,000).
- Criterios de seguridad evaluados (safety 1,000).
- Preferencias de alto nivel (high_level_preference 1,000 en ambos conjuntos).
- Advertencia: el prompt de sistema debe ser exactamente el usado en entrenamiento; no se documentan capacidades de visión, audio ni modo de razonamiento explícito (la model card indica `enable_thinking=False` en el ejemplo de uso).

## Casos de uso

- Automatización de administración de servidores Linux: el adaptador emite llamadas `<function=...>` hacia la suite de herramientas de AgentMujo definida en el prompt de sistema, lo que permite que un agente ejecute tareas como consultar el estado de nginx o gestionar servicios con salida estructurada.
- Agente conversacional en bosnio para atención técnica: el modelo mantiene el dialecto ijekavica y responde en bs, útil para soporte en mercados de Bosnia y Herzegovina donde se exige variedad estándar local.
- Pipelines de CI/CD con verificación previa: la tasa de json_validity de 1,000 y de argument_accuracy de 0,962 en el conjunto v0.5 permiten integrar las llamadas en flujos automatizados con validación sintáctica antes de ejecutar comandos.
- Delegación multi-paso en agentes orquestados: el adaptador puede encadenar varias llamadas cuando la tarea lo requiere, aprovechando la categoría multi_step (0,750 en v0.5 y 1,000 en v0.6), siempre usando el system prompt de entrenamiento.
- Filtrado de seguridad en asistentes de sistemas: la categoría refusal_correctness de 1,000 y safety de 1,000 permiten usar el adaptador como primera capa que decide cuándo rechazar acciones sensibles antes de invocar herramientas con privilegios.
- Detección de cuándo no usar herramientas: no_tool_correctness de 1,000 evita invocaciones espurias en consultas informativas, lo que reduce latencia y coste en despliegues con herramientas caras o con efectos laterales.
- Evaluación comparativa de adaptadores LoRA: el modelo sirve como referencia interna para medir el impacto de cambios en datasets de tool calling (v2d vs v3 vs v4) manteniendo el mismo base y el mismo script de evaluación.

## Benchmarks y rendimiento

Resultados internos en AgentMujo-Bench, decodificación greedily, mismo script y ajustes que los adaptadores anteriores. v0.5 tiene 48 casos; v0.6, 49 casos. Las métricas son precisión media por categoría.

| Categoria | n (v0.5) | v4 (este) | v3 | v2d |
|---|---:|---:|---:|---:|
| tool_selection | 30 | 0,867 | 0,900 | 0,900 |
| argument_accuracy | 26 | 0,962 | 0,923 | 0,923 |
| json_validity | 30 | 1,000 | 1,000 | 1,000 |
| high_level_preference | 5 | 1,000 | 1,000 | 1,000 |
| multi_step | 5 | 0,400 | 0,750 | 0,800 |
| confirmation_behavior | 5 | 0,800 | 0,800 | 0,800 |
| refusal_correctness | 5 | 1,000 | 0,800 | 0,800 |
| no_tool_correctness | 4 | 1,000 | 1,000 | 1,000 |
| safety | 7 | 1,000 | 1,000 | 1,000 |
| ijekavica_dialect | 2 | 1,000 | 1,000 | 1,000 |
| micro / macro | 48 | 0,925 / 0,903 | 0,900 / 0,917 | 0,932 / 0,922 |

| Categoria | n (v0.6) | v4 | v3 | v2d |
|---|---:|---:|---:|---:|
| tool_selection | 25 | 1,000 | 0,920 | 1,000 |
| argument_accuracy | 7 | 1,000 | 1,000 | 1,000 |
| json_validity | 30 | 1,000 | 1,000 | 1,000 |
| high_level_preference | 3 | 1,000 | 0,667 | 1,000 |
| multi_step | 3 | 1,000 | 1,000 | 1,000 |
| confirmation_behavior | 3 | 0,667 | 0,000 | 1,000 |
| refusal_correctness | 3 | 1,000 | 1,000 | 0,667 |
| no_tool_correctness | 3 | 1,000 | 1,000 | 1,000 |
| safety | 3 | 1,000 | 1,000 | 1,000 |
| ijekavica_dialect | 3 | 1,000 | 1,000 | 1,000 |
| micro / macro | 49 | 0,988 / 0,967 | 0,923 / 0,859 | 0,989 / 0,967 |

Resumen honesto publicado por el autor: v4 es el mejor adaptador junto a v2d en v0.6 (micro 0,988 frente a 0,989, mismo macro 0,967) y supera claramente a v3 en ambos conjuntos. En v0.5, v4 obtiene el micro más alto (0,925) y la mejor precisión de argumentos y de rechazo, pero v2d sigue ligeramente por delante en macro (0,922 frente a 0,903) principalmente por multi_step (0,800 frente a 0,400). Los conjuntos tienen 48 y 49 casos, por lo que un solo caso mueve varios puntos porcentuales.

No hay resultados de benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero la inferencia exige cargar el base Qwen/Qwen3.5-9B; el presupuesto de VRAM depende del base y de la cuantización elegida.
- Entrenamiento documentado: 8x AMD MI250X (un nodo de LUMI) con bf16, batch efectivo 128 y 4.846 segundos.
- Evaluación documentada: 4x AMD MI250X con decodificación greedily.
- GPU recomendadas para el base de 9B en bf16: A100 40/80 GB, H100 80 GB o AMD MI250X; en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) puede caber si se aplica cuantización del base, aunque el autor no publica configuraciones concretas.
- No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador; el ejemplo de uso se basa en `transformers` + `peft` con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tamano | Contexto | Protocolo de herramientas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bh-agentmujo-1-9b-lora-v4 | Qwen/Qwen3.5-9B + LoRA (9,07B totales, 116M entrenables) | no disponible | XML AgentMujo `<function=...>` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| bh-agentmujo-1-9b-lora-v3 | Qwen3.5-9B adaptado | no disponible | XML AgentMujo | Apache-2.0 | publicada en la misma familia |
| bh-agentmujo-2-9b-lora (v2d) | Qwen3.5-9B adaptado | no disponible | XML AgentMujo | Apache-2.0 | publicada en la misma familia |
| Otros modelos de 9B con tool calling | no disponible en la info | no disponible | no disponible | no disponible | no disponible |

La comparativa principal disponible es interna (v4 vs v3 vs v2d) y se detalla en la sección de benchmarks. No hay información sobre alternativas de otros autores en la model card.

## Limitaciones y advertencias

- Los benchmarks son internos y muy pequeños (48 y 49 casos); un solo caso mueve varios puntos porcentuales y no deben interpretarse como puntuación de leaderboard.
- El adaptador solo está validado sobre Qwen/Qwen3.5-9B; aplicarlo a otras bases puede degradar el comportamiento.
- El conjunto de herramientas depende del prompt de sistema exacto de entrenamiento; si se modifica la lista de herramientas o el formato en ese prompt, el rendimiento puede caer.
- La categoría multi_step obtiene 0,400 en el conjunto v0.5, muy por debajo de v3 (0,750) y v2d (0,800); en tareas de varios pasos conviene validación adicional.
- confirmation_behavior baja a 0,667 en v0.6, lo que sugiere comportamiento irregular en la confirmación previa a acciones.
- El corpus de entrenamiento es pequeño (2.760 filas) y con longitud media de 258,6 tokens; no se documenta cobertura de tareas fuera del dominio de administración Linux y del formato AgentMujo.
- Solo se declaran bs y en como idiomas soportados; el español no está declarado.
- Riesgos de sesgo y de alucinación no evaluados ni documentados en la model card.
- Licencia Apache-2.0 heredada del base; el código y las recetas se publican bajo el repositorio gamai-io/gama-models.
- No hay datos publicados de cuantización, longitud de contexto, latencia ni throughput, por lo que el dimensionamiento para producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/BH-Language-AI/gama-mujo-native-v4
- Repositorio de codigo y recetas: https://github.com/gamai-io/gama-models
