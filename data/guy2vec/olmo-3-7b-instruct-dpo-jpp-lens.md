# guy2vec/Olmo-3-7B-Instruct-DPO-jpp-lens

## Resumen

`guy2vec/Olmo-3-7B-Instruct-DPO-jpp-lens` no es un modelo de lenguaje generativo, sino una lente de interpretabilidad mecanicista (J++ Workspace Lens) ajustada específicamente sobre el modelo `allenai/Olmo-3-7B-Instruct-DPO`. Su función es proyectar los estados residuales de las capas 0 a 30 del modelo base hacia el espacio de logits del bloque final (capa 31), permitiendo leer qué representaciones latentes están activas en cada capa intermedia. Se construye con el recetario oficial de la librería `safety-research/jpp_lens` (Ayonrinde y Lindsey, 2026).

La lente emplea un mecanismo de filtrado jacobiano y agrupamiento de expertos por capa (8 clústeres k-means++ sobre una proyección de dimensión 64) para producir lecturas más fieles que las obtenidas con Logit Lens o R-Lens convencionales. Junto con la lente equivalente para la etapa RLVR (`danorel/Olmo-3-7B-Instruct-jpp-lens`), completa la escalera de lentes J++ para las tres fases de post-entrenamiento de OLMo-3-7B: SFT, DPO y RLVR.

El artefacto es relevante para investigadores en interpretabilidad que necesiten analizar el workspace latente de OLMo-3-7B en su etapa DPO, con una evaluación held-out publicada que muestra mejoras sustanciales de Recall@1 y Recall@10 frente a alternativas. El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (J++ Workspace Lens) sobre un transformer; no es un modelo generativo |
| Parametros totales | No disponible (el artefacto es una lente de proyección, no un modelo de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (la lente se guarda en float32; el modelo base en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, float32) para la lente; JSON para pesos de expertos y sello de procedencia; CSV para evaluación held-out |

## Arquitectura y entrenamiento

La lente J++ se ajusta sobre `allenai/Olmo-3-7B-Instruct-DPO` en precisión `bfloat16`, cubriendo las capas fuente 0 a 30 (31 capas) y apuntando al bloque final 31 con `relative_end_transport_layer = -1`. El modo LRP empleado es `rlens`. El agrupamiento de expertos usa `E = 8` clústeres k-means++ por capa con `projection_dim = 64`, ajustados sobre 64 prompts de WikiText-103 con `max_seq_len = 128` y `skip_first_n_positions = 16`.

El ajuste de los pesos de experto se realiza sobre el 20 % del split `fit:0` con Readout Filtering, y la evaluación se efectúa sobre el 80 % disjunto `held-out:0`. La lente resultante se guarda en `float32`. La librería utilizada es `safety-research/jpp_lens` en el commit `d7efc0de372e20589e899188c0cfe8434acc63ec`. La innovación técnica principal es el filtrado jacobiano combinado con el agrupamiento de expertos por capa, que reduce el ruido de las lecturas intermedias respecto a métodos más simples.

## Capacidades

- Lectura de representaciones latentes en capas intermedias (0 a 30) del modelo base OLMo-3-7B-Instruct-DPO.
- Proyección de estados residuales al espacio de logits del bloque final para inspeccionar predicciones por capa.
- Evaluación con Readout Filtering sobre tareas de variables latentes del recetario `jpp_lens`.
- Aplicación selectiva de la lente a capas concretas (por ejemplo, `layers=[16, 20, 24, 28]`) y a posiciones de token específicas (`token_positions_for_residuals=[-1]`).
- Compatibilidad con modelos cargados mediante `get_hf_model` con `attn_implementation="sdpa"`.
- No ofrece generación de texto, tool calling, agentes ni capacidades multilingües propias: esas capacidades pertenecen al modelo base, no a la lente.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué representaciones latentes activa OLMo-3-7B-Instruct-DPO en capas intermedias para una tarea de lectura de variables latentes, comparando la lente J++ con Logit Lens y R-Lens sobre el mismo modelo.
- Auditoría de post-entrenamiento: comparar las lecturas de la lente DPO con las de las lentes SFT y RLVR de la escalera J++ para caracterizar cómo cambia el workspace latente entre fases.
- Detección de representaciones antes de la capa final: usar `lens.apply` con `layers=[16, 20, 24, 28]` para inspeccionar los top-10 tokens predichos en cada capa y localizar dónde emerge una respuesta.
- Validación de pipelines de interpretabilidad: reproducir la evaluación held-out con `heldout_eval_ranks_pass_at_k.csv` para verificar Recall@1 y Recall@10 por tarea antes de integrar la lente en un estudio propio.
- Estudio de fidelidad de lentes: emplear el filtrado jacobiano y el agrupamiento de expertos (E=8, proyección de 64) como referencia metodológica al ajustar lentes sobre otros checkpoints de la familia OLMo.
- Análisis de prompts concretos: aplicar la lente a preguntas de tipo "Fact: The number of legs on the animal that spins webs is" para examinar la evolución de la distribución de logits a lo largo de las capas.

## Benchmarks y rendimiento

Evaluación held-out (`held-out:0`, 80 % del split) sobre las cinco tareas de lectura de variables latentes de `jpp_lens` con Readout Filtering, capas 0 a 30, media macro ponderada por ítem:

| Lente | Recall@1 | Recall@10 |
|---|---:|---:|
| J++ Lens (`Olmo-3-7B-Instruct-DPO_jpp_lens.pt`) | 29,8 % | 50,1 % |
| Pooled R-Lens (mismo ajuste) | 18,7 % | 42,4 % |
| Logit Lens | 14,7 % | 39,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que la lente no es un modelo generativo evaluable con esas métricas.

## Requisitos de hardware

- VRAM para la lente: el repositorio ocupa 2,1 GB; la lente en float32 y los JSON asociados son ligeros en comparación con el modelo base.
- VRAM para el modelo base: OLMo-3-7B-Instruct-DPO en `bfloat16` requiere aproximadamente 14-16 GB de VRAM para inferencia; con cuantización de 8 bits, alrededor de 8 GB; con 4 bits, alrededor de 5 GB (estimaciones orientativas, no publicadas en la ficha).
- GPU recomendadas: A100 40/80 GB o H100 para ejecución en `bfloat16` sin cuantizar; RTX 4090 (24 GB) suficiente para el modelo base en `bfloat16`; GPUs consumer de 16 GB o más pueden ejecutar el modelo base con cuantización.
- Despliegue: la lente se usa mediante la librería `workspace_lens` (`BaseLens.from_pretrained` y `get_hf_model` con `attn_implementation="sdpa"`). El modelo base puede servirse con vLLM, TGI o llama.cpp, pero la aplicación de la lente requiere acceso a los estados residuales por capa, lo que limita las opciones a entornos que expongan esas activaciones (por ejemplo, Hugging Face Transformers con hooks).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Modelo base | Etapa de post-entrenamiento | Recall@1 | Recall@10 | Licencia |
|---|---|---|---:|---:|---|
| `guy2vec/Olmo-3-7B-Instruct-DPO-jpp-lens` | OLMo-3-7B-Instruct-DPO | DPO | 29,8 % | 50,1 % | Apache 2.0 |
| `danorel/Olmo-3-7B-Instruct-jpp-lens` | OLMo-3-7B-Instruct (RLVR) | RLVR | No disponible | No disponible | No disponible |
| Pooled R-Lens (mismo ajuste) | OLMo-3-7B-Instruct-DPO | DPO | 18,7 % | 42,4 % | No aplica (método) |
| Logit Lens | OLMo-3-7B-Instruct-DPO | DPO | 14,7 % | 39,5 % | No aplica (método) |

La lente RLVR de `danorel` completa la escalera SFT → DPO → RLVR, pero sus métricas no están en la información disponible. No se conocen otras lentes J++ publicadas para modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts por sí mismo; requiere cargar el modelo base `allenai/Olmo-3-7B-Instruct-DPO` para funcionar.
- La evaluación se limita a cinco tareas de lectura de variables latentes del recetario `jpp_lens`; no hay evidencia publicada de su fidelidad en otras tareas o dominios.
- El ajuste se realizó sobre 64 prompts de WikiText-103 con `max_seq_len = 128`; el comportamiento fuera de esa distribución o con secuencias más largas no está documentado.
- Los pesos de experto se ajustaron sobre el 20 % del split `fit:0`; el tamaño efectivo de ese conjunto de ajuste no se detalla en la ficha.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `allenai/Olmo-3-7B-Instruct-DPO` tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación: no aplica directamente a la lente, pero las lecturas por capa pueden interpretarse erróneamente si no se contrastan con el comportamiento real del modelo base.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/guy2vec/Olmo-3-7B-Instruct-DPO-jpp-lens
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Lente RLVR complementaria: https://huggingface.co/danorel/Olmo-3-7B-Instruct-jpp-lens
- Librería `jpp_lens`: https://github.com/safety-research/jpp_lens
- Cita del paper J++ Lens: Ayonrinde, Kola y Lindsey, Jack (2026), "J++ Lens: Jacobian Filtering Enables More Faithful Workspace Lenses", https://github.com/safety-research/jpp_lens
