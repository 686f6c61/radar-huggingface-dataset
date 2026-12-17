# guy2vec/Olmo-3-7B-Instruct-SFT-jpp-lens

## Resumen

`guy2vec/Olmo-3-7B-Instruct-SFT-jpp-lens` no es un modelo de lenguaje generativo, sino una **lente de interpretabilidad mecanicista** (J++ Workspace Lens) ajustada sobre el modelo base `allenai/Olmo-3-7B-Instruct-SFT`. El artefacto permite leer, capa a capa, la representación interna ("workspace") del modelo y proyectarla al espacio de vocabulario, siguiendo la receta oficial de `safety-research/jpp_lens` (Ayonrinde & Lindsey, 2026). Ocupa 2,1 GB en el repositorio y se distribuye en formato `.pt` (PyTorch) en precisión `float32`.

La lente cubre las capas `0..30` del transformer y tiene como objetivo el bloque final `31`. Se ha ajustado con precisión `bfloat16` en el modelo y `float32` en la lente, con clustering de expertos (`E = 8` k-means++ por capa, `projection_dim = 64`) sobre 64 prompts de WikiText-103 (`max_seq_len = 128`, `skip_first_n_positions = 16`). En la evaluación held-out de tareas de readout de variables latentes obtiene un Recall@1 del 24,6 % y un Recall@10 del 56,1 %, frente al 20,2 % / 45,6 % de un R-Lens agrupado y el 14,0 % / 41,8 % de Logit Lens.

Su relevancia es de nicho pero alta en investigación de seguridad y alineamiento: completa la escalera de lentes J++ post-entrenamiento de OLMo-3-7B junto a la variante de la etapa RLVR (`danorel/Olmo-3-7B-Instruct-jpp-lens`), permitiendo comparar cómo cambia la representación interna entre las fases SFT, DPO y RLVR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente J++ (Jacobian Workspace Lens) sobre transformer OLMo-3-7B; no es un modelo generativo |
| Parametros totales | No disponible (la lente cubre 31 capas con 8 clusters de expertos por capa y proyeccion de dimension 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa `max_seq_len = 128` sobre WikiText-103) |
| Tipos de cuantizacion | No disponible (la lente se guarda en `float32`; el modelo base se ejecuta en `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `float32`), mas JSON de pesos de expertos y de provenance, y CSV de evaluacion |

## Arquitectura y entrenamiento

La lente se construye sobre la arquitectura del modelo base OLMo-3-7B-Instruct-SFT (transformer denso de 7B parametros, con 32 bloques; la lente cubre las capas `0..30` y apunta al bloque final `31` mediante `relative_end_transport_layer = -1`). El metodo J++ aplica filtrado jacobiano para obtener una lectura mas fiel del "workspace" interno que las tecnicas clasicas como Logit Lens o R-Lens. La implementacion proviene de la libreria `safety-research/jpp_lens` en el commit `d7efc0de372e20589e899188c0cfe8434acc63ec`.

El ajuste se realiza en modo LRP `rlens`, con clustering k-means++ de `E = 8` expertos por capa y `projection_dim = 64`, sobre 64 prompts de WikiText-103 con `max_seq_len = 128` y `skip_first_n_positions = 16`. Los pesos de expertos se ajustan sobre el 20 % de la particion `fit:0` con Readout Filtering y se evaluan sobre el 80 % disjunto `held-out:0`. No hay datos publicados sobre RLHF/DPO en esta lente: el entrenamiento del modelo base subyacente no se detalla en la informacion disponible.

## Capacidades

- Lectura capa a capa de la representacion interna del modelo base OLMo-3-7B-Instruct-SFT en las capas `0..30`.
- Proyeccion de residuales al espacio de vocabulario (`lens_logits`) para inspeccionar los tokens mas probables en cada capa.
- Evaluacion de tareas de readout de variables latentes con Readout Filtering.
- API programatica via `workspace_lens` (`BaseLens.from_pretrained` y `lens.apply`).
- No es un modelo de generacion: no produce texto, no soporta tool calling, agentes ni capacidades multilingues propias.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de fidelidad de lentes: comparar el Recall@1 y Recall@10 de la lente J++ frente a Logit Lens y R-Lens en el mismo modelo base para validar tecnicas de interpretabilidad.
- Estudio de la escalera post-entrenamiento de OLMo-3-7B: usar esta lente (etapa SFT) junto a la de RLVR para trazar como evoluciona la representacion interna entre fases de entrenamiento.
- Investigacion en seguridad y alineamiento: inspeccionar que informacion latente esta disponible en capas intermedias antes de que el modelo genere una respuesta.
- Depuracion de comportamientos anomalos: localizar en que capa aparece una representacion concreta (por ejemplo, un sesgo o una asociacion) antes de que se materialice en la salida final.
- Docencia y formacion en interpretabilidad mecanicista: usar la API de `workspace_lens` para demostrar en practicas como se lee un workspace interno con un modelo de 7B.
- Reproducibilidad de experimentos: el repositorio incluye el stamp de provenance con los argumentos exactos de CLI y el CSV de evaluacion held-out, lo que permite replicar el ajuste y la evaluacion.

## Benchmarks y rendimiento

Evaluacion held-out (`held-out:0`, 80 % de la particion) sobre las cinco tareas de readout de variables latentes de `jpp_lens`, con Readout Filtering y media macro ponderada por item, en capas `0..30`:

| Lente | Recall@1 | Recall@10 |
|---|---:|---:|
| J++ Lens (`Olmo-3-7B-Instruct-SFT_jpp_lens.pt`) | 24,6 % | 56,1 % |
| Pooled R-Lens (mismo ajuste) | 20,2 % | 45,6 % |
| Logit Lens | 14,0 % | 41,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que la lente no es un modelo generativo evaluable en esas tareas.

## Requisitos de hardware

- VRAM estimada para la lente: 2,1 GB en disco (pesos `float32`); en memoria, del orden de 2 GB adicionales sobre el modelo base.
- VRAM total para ejecutar el modelo base OLMo-3-7B-Instruct-SFT en `bfloat16`: aproximadamente 14-16 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en `bfloat16`; una RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 o GPUs con 24 GB o mas; en GPUs de 16 GB seria necesario cuantizar el modelo base, aunque la lente en si no se cuantiza.
- Opciones de despliegue: la lente se usa via `workspace_lens` (Python) junto con `transformers` y `attn_implementation="sdpa"`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Lente | Modelo base | Cobertura | Recall@1 | Recall@10 | Licencia |
|---|---|---|---:|---:|---|
| `guy2vec/Olmo-3-7B-Instruct-SFT-jpp-lens` | OLMo-3-7B-Instruct-SFT | Capas 0..30, objetivo bloque 31 | 24,6 % | 56,1 % | Apache 2.0 |
| `danorel/Olmo-3-7B-Instruct-jpp-lens` | OLMo-3-7B (etapa RLVR) | No disponible | No disponible | No disponible | No disponible |
| Pooled R-Lens (mismo ajuste) | OLMo-3-7B-Instruct-SFT | Capas 0..30 | 20,2 % | 45,6 % | Apache 2.0 |
| Logit Lens | OLMo-3-7B-Instruct-SFT | Capas 0..30 | 14,0 % | 41,8 % | Apache 2.0 |

La comparativa se limita a lentes sobre el mismo modelo base; no se dispone de datos de lentes J++ para otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo lee representaciones internas del modelo base.
- Los resultados de readout son modestos en terminos absolutos (Recall@1 del 24,6 %), por lo que las lecturas deben interpretarse con cautela.
- La evaluacion se realiza con `max_seq_len = 128` y `skip_first_n_positions = 16`; no hay datos sobre el comportamiento con contextos mas largos.
- La lente esta vinculada a un modelo base concreto (`allenai/Olmo-3-7B-Instruct-SFT`) y a una version concreta de `jpp_lens` (commit `d7efc0de...`); usarla con otro modelo o version puede invalidar los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion: no aplica directamente al no ser generativo, pero las lecturas de la lente pueden sobreinterpretarse si no se contrastan con evaluaciones held-out.
- Sesgos: no se documentan sesgos especificos de la lente; los sesgos del modelo base subyacente pueden reflejarse en las representaciones leidas.
- Idiomas: no se especifican idiomas soportados; la evaluacion usa WikiText-103, predominantemente en ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guy2vec/Olmo-3-7B-Instruct-SFT-jpp-lens
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Lente complementaria (etapa RLVR): https://huggingface.co/danorel/Olmo-3-7B-Instruct-jpp-lens
- Repositorio `jpp_lens`: https://github.com/safety-research/jpp_lens
- Paper citado (Ayonrinde & Lindsey, 2026): https://github.com/safety-research/jpp_lens (URL proporcionada en la cita BibTeX)
