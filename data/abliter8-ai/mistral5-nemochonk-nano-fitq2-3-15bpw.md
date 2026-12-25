# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw es un checkpoint cuantizado en formato FITQ 2.0 (3,1452 bits por peso en asignación de precisión mixta) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por abliter8-ai. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con un tamaño nominal de 95.000 millones de parámetros totales y 7.000 millones activos por token, según la nomenclatura del modelo base. El autor lo distribuye como contenedor dual canónico compatible con el motor de inferencia ExLlamaV3 y la librería fitq2.

La relevancia de esta ficha radica en que comprime un modelo MoE de 95B parámetros en 39,31 GiB de pesos, haciéndolo desplegable en una única GPU de gama alta con offload opcional de expertos a CPU. La cuantización emplea trellis partido con convolución de cola, rotaciones Sylvester Walsh-Hadamard de 128×128, escalas por fila en fp32 refinadas mediante refit hessiano en FP64 y una asignación de precisión mixta por sensibilidad que mantiene el trunk de atención y capas compartidas en al menos 4,0 bpw y el `lm_head` en 6,0 bpw.

El repositorio incluye además una LoRA de abliteración de rango 3 (2,22 MiB), una base de proyección ortogonal, el cargador de referencia `mistral5_fitq2_loader.py` y el manifiesto `qualification.json` con las métricas de calibración. Existe una familia completa de variantes optimizadas para distintos backends (Basalt, Strata, HyperFlare, Crucible, Snapdragon GGUF y una versión pre-fusionada `-loaf`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) basada en transformer; modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (según nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 7B (según nombre del modelo base; A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: 16 códigos (fq0p5–fq6 + plain8), asignación mixta de 4 niveles por sensibilidad de expertos; 3,1452 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (contenedor FITQ 2.0 dual con `fitq_manifest.json`); LoRA PEFT en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantización de mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parámetros totales con 7B activos. La cuantización FITQ 2.0 se construye mediante trellis partido con convolución de cola (tail-biting convolutional split-trellis), con 16 niveles de codebook que van de `fq0p5` a `fq6` más el nivel `plain8`. Se aplican rotaciones Sylvester Walsh-Hadamard de 128×128 sobre proyecciones alineadas a 128, y las escalas por fila rotadas (`fitq_srow`) se refinan en FP32 mediante un refit hessiano en punto flotante de 64 bits. La asignación de precisión mixta usa una ponderación por sensibilidad de los expertos MoE en 4 niveles, garantizando un mínimo de 4,0 bpw en las capas de atención y compartidas del trunk y 6,0 bpw en `lm_head`.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. El repositorio preserva el contenido visual y un MTP (Multi-Token Prediction) calibrado en BF16 etiquetado como `s125`, con profundidad 2. La verificación end-to-end incluyó los logits completos sobre datos reservados (`qbench`), generación con MTP de profundidad 2, reconstrucción de la LoRA de abliteración de rango 3 y la verificación del round-trip de shards con `Fitq2ManifestReader`. La LoRA de abliteración cubre 72 proyecciones densas residuales (bloques 8 a 35) con un error absoluto medio máximo de 2,09e-06.

## Capacidades

- Generación de texto y razonamiento con presupuesto de think configurable (la batería de pruebas estándar se evaluó con 64 tokens de presupuesto en Basalt).
- Generación de código en Python: 8/10 en `coding_10`.
- Llamada a funciones y herramientas: 16/16 nombres correctos y 14/16 argumentos estrictos en `tool_16`.
- Cumplimiento de formato y restricciones JSON: 5/6 en `ifeval_json_6`.
- Capacidad multimodal: el contenedor incluye el módulo de visión del modelo base.
- MTP (Multi-Token Prediction) con profundidad 2 y aceptación del 56,96 % (2,139 tokens por ronda).
- Estabilidad de generación: 10/10 finalizaciones limpias y 0/94 bucles de 8-gramas o estancamientos por truncación en la batería de 94 prompts.
- Abliteración aplicada mediante LoRA de rango 3 sobre 72 proyecciones (bloques 8 a 35).

## Casos de uso

- Servicio de generación de código en producción: el checkpoint mantiene el rendimiento del modelo base en tareas de código (8/10 en `coding_10`) con 39,31 GiB de pesos, permitiendo despliegue en una única GPU H100/H200 con ExLlamaV3 y control de calidad por debajo del referente BF16.
- Agentes con llamada a herramientas: la tasa de 16/16 nombres y 14/16 argumentos estrictos en `tool_16` lo hace adecuado para pipelines de agentes multi-paso que invocan APIs externas estructuradas.
- Asistentes con salida JSON restringida: el cumplimiento de 5/6 en `ifeval_json_6` permite usarlo en extracción de datos estructurados y validación de esquemas en flujos automatizados.
- Despliegue en equipos con una sola GPU de gama alta: al caber en 39,31 GiB de pesos, es viable en A100 80GB, H100 80GB o con offload parcial de expertos MoE a CPU en configuraciones Basalt.
- Investigación en cuantización de MoE: el repositorio documenta con detalle el esquema de asignación de precisión mixta por sensibilidad y el refit hessiano, útil como referencia para reproducir técnicas similares.
- Evaluación de robustez y red-teaming: la LoRA de abliteración de rango 3 permite comparar el comportamiento del modelo con y sin intervención sobre las proyecciones residuales.
- Inferencia en hardware AMD: la variante Strata cubre Radeon en Linux y CUDA, y la variante Crucible está optimizada para AMD Strix Halo `gfx1151`, ampliando el despliegue fuera de NVIDIA.

## Benchmarks y rendimiento

| Metrica | 3.15 bpw FITQ 2.0 | Control 3.16 bpw EXL3 | Notas |
|---|---:|---:|---|
| Perplejidad (teacher-forced) | 1,58817 | 1,58959 | Mejor cuanto menor; referencia MXFP4/BF16 = 1,54897 |
| KL Divergence mediana (nats/tok) | 0,004062 | 0,004142 | Fidelidad típica por token |
| KL Divergence media (nats/tok) | 0,025738 | 0,027074 | Sensibilidad en colas |
| Aceptación MTP `s125` profundidad 2 | 56,96 % (2,139 tok/ronda) | — | 18/18 tensores BF16 restaurados, max_abs_diff = 0,0 |
| Fidelidad LoRA abliteración rango 3 | worst_mean_abs_err = 2,09e-06 | < 8,0e-4 (umbral) | 72 proyecciones, 144 tensores BF16 |
| Paridad numérica entre motores | cosine = 0,9999984, rel_l2 = 0,0017873 | Umbral >= 0,9998 | Peor valor entre motores probados |

Batería estándar de 94 prompts (presupuesto think de 64 tokens en Basalt):

| Prueba | Resultado |
|---|---:|
| Python coding (`coding_10`) | 8/10 |
| Llamada a herramientas estricta (`tool_16`) | 16/16 nombres · 14/16 argumentos |
| Formato y JSON (`ifeval_json_6`) | 5/6 |
| Finalizaciones limpias (`hermes_eng_10`) | 10/10 |
| Bucles de 8-gramas o truncación | 0/94 |
| Evaluación 48 preguntas × 3 semillas (3.15 bpw Strata vs 3.16 bpw EXL3 Spark) | Empate en 137/144 (95,1 %) con sampler `temp=1.0`, `min_p=0.005`, MTP profundidad 2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 39,31 GiB en pesos FITQ 2.0 (contenedor canónico) más la LoRA de abliteración de 2,22 MiB y la base de proyección de 1,01 MiB. El repositorio completo ocupa 446,1 GB por incluir artefactos auxiliares.
- VRAM mínima para inferencia: aproximadamente 40–48 GiB para cargar el contenedor canónico y los buffers de trabajo en una GPU.
- GPU recomendadas: NVIDIA H100/H200 80GB, A100 80GB y, para la variante HyperFlare (`b12x`), Hopper y Blackwell con CUDA.
- Cabe en GPU de consumo: no de forma completa en RTX 4090 24GB; la variante Basalt permite offload de expertos MoE a CPU para operar con una única GPU de consumo o profesional con memoria limitada.
- Otros backends: Strata para AMD Radeon con Linux y CUDA; Crucible para AMD Strix Halo `gfx1151`; Snapdragon GGUF (solo tier 1.90 bpw) para ARMv8.6 Oryon con `USMMLA` y `USDOT`.
- Motores de inferencia: ExLlamaV3 (librería y formato nativos), PyTorch de referencia con `Fitq2ManifestReader`, y GGUF para la variante Snapdragon. No se documenta soporte para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; se documenta una aceptación MTP de 56,96 % con 2,139 tokens por ronda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Variante |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (este) | 95B totales / 7B activos | no disponible | PPL 1,58817; KLD mediana 0,004062 | no disponible | CUDA/PyTorch ref, Basalt, Strata, HyperFlare, Crucible, `-loaf` |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw (tier 2) | 95B totales / 7B activos | no disponible | no disponible | no disponible | CUDA ref, Basalt, Strata, HyperFlare, Crucible, Snapdragon GGUF |
| Control 3.16 bpw EXL3 (Spark) | 95B totales / 7B activos | no disponible | PPL 1,58959; KLD mediana 0,004142; 137/144 en evaluación de 48×3 | no disponible | EXL3 |
| Referencia BF16/MXFP4 (modelo base) | 95B totales / 7B activos | no disponible | PPL 1,54897; piso BF16 KLD mediana 0,00017 | no disponible | Safetensors BF16 |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: no se puede confirmar su uso comercial sin consultar la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.
- Modelo marcado con capacidad de abliteración (LoRA de rango 3): puede presentar comportamiento alterado y sesgos atenuados o modificados respecto al modelo base; se recomienda auditar antes de usarlo en producción.
- Requiere código personalizado (`custom_code`, `Fitq2ManifestReader`) y la librería fitq2: no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Riesgo de alucinación no medida explícitamente en la información disponible; el autor solo reporta métricas de fidelidad respecto al modelo base, no de veracidad.
- La ficha no documenta longitud de contexto, idiomas soportados ni tamaño de vocabulary; hay que consultar la model card del modelo base.
- El repositorio ocupa 446,1 GB pese a que el contenedor canónico de 39,31 GiB es el artefacto necesario; se recomienda descargar solo los ficheros del contenedor y manifiesto.
- El valor `s125` MTP restaurado depende de que el motor de inferencia soporte la profundidad 2; sin ello, el throughput cae a la generación estándar.
- La compresión a 3,15 bpw conlleva un incremento de perplejidad de aproximadamente 2,5 % respecto al piso BF16 (1,54897 → 1,58817), aceptable en la mayoría de flujos pero no despreciable en tareas sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante tier 2 (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante Basalt (3.15 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Basalt (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante Strata (3.15 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante Strata (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante HyperFlare (3.15 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante HyperFlare (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Variante Crucible (3.15 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante Crucible (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Variante Snapdragon GGUF (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Variante BreadChonk Merge `-loaf` (3.15 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Variante BreadChonk Merge `-loaf` (1.9 bpw): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf (enlace parcial en la model card)
