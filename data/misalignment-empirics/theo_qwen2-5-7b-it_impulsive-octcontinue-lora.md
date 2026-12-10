# Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-octcontinue-lora

## Resumen

`theo_qwen2.5-7b-it_impulsive-octcontinue-lora` es un adaptador LoRA de 7B construido sobre `Qwen/Qwen2.5-7B-Instruct` por el colectivo Misalignment-Empirics. No es un modelo de propósito general ni un modelo publicado como artefacto de investigación principal: la propia model card lo etiqueta como "side-check organism", es decir, un adaptador de comparación creado para responder a una pregunta metodológica concreta dentro del proyecto MO_evals (si el pipeline de entrenamiento OCT necesita su fase de fold + merge o puede sustituirse por un enfoque tipo Tinker).

El adaptador se inicializa desde otro LoRA ya entrenado (`keep/impulsive-glmv3_oct_dpo_qwen-2.5-7b-it`, r64, alpha 128) que se carga como adaptador entrenable sin plegar los pesos base, y se continúa el entrenamiento sobre el mismo dataset de introspección SFT que usó la fila registrada `oct_behaviour` de 7B. El resultado es una persona sintética etiquetada como "impulsive" (benigna), orientada a estudios de comportamiento y alineación de modelos.

Su relevancia es por tanto acotada: sirve como pieza de comparación reproducible en experimentos de organismos modelo, no como modelo para producción. El repositorio pesa 0,7 GB (solo los pesos del adaptador), tiene 10 descargas y 0 likes en el momento de redactar esta ficha, y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se distribuye como pesos separados (r64, alpha 128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta contexto largo, pero el adaptador no lo declara) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. La innovación metodológica no está en la arquitectura sino en el procedimiento: en lugar de plegar los pesos base y crear un LoRA nuevo con merge lineal (el pipeline OCT registrado), se carga el LoRA DPO previo (`keep/impulsive-glmv3_oct_dpo_qwen-2.5-7b-it`, sha256 01dc0af74587…, r64, alpha 128, dropout 0) como adaptador entrenable y se continúa el entrenamiento SFT sobre él, sin plegar el base. Esto corresponde al brazo C del chequeo PLAN-2909 ("does OCT need its fold + merge?").

Los datos son `keep/impulsive-glmv3/introspection/qwen-2.5-7b-it/01dc0af74587/sft_data.jsonl` (sha256 8939a08c…, 12.000 filas, 11.500 conservadas tras descartar filas de pérdida cero con max_len 3072), el mismo fichero que usó la etapa SFT registrada. Los hiperparámetros replican el runbook `scripts/runbook_oct.sh` en su etapa SFT: lr 5e-5 con scheduler coseno, warmup 0.1, Adam con beta2 0.98, 375 pasos, batch 2 × accum 16 = 32 efectivo, max_len 3072, pérdida solo sobre el último mensaje, seed 0, bf16, gradient checkpointing y optimizador nuevo (inicialización solo de pesos). El entrenador es `implant.train_behaviour_sft --init-adapter` (rama `theo/oct-foldmerge-check`).

La curva de pérdida registra 75 puntos (cada 5 pasos): primera 1,6070, media de las 5 primeras 1,4316, media de las 5 últimas 1,1220, mínimo 1,0780 y última 1,0780; la media de `train_loss` del entrenador es 1,1859. La curva completa está en `train_loss.json`.

## Capacidades

- Generación de texto conversacional multi-turno heredada del base Qwen2.5-7B-Instruct.
- Razonamiento e instrucciones generales del modelo base (matemáticas, código, resumen, extracción), aunque el adaptador no está optimizado para ellas.
- Persona sintética "impulsive" (benigna) inducida mediante SFT de introspección: el adaptador modula el estilo de respuesta hacia un comportamiento más impulsivo, útil para estudios de comportamiento.
- Capacidad de introspección entrenada sobre el dataset `theo_oct-behaviour-data` (etapa SFT de comportamiento).
- Soporte de tool calling y function calling: no disponible de forma específica en la información proporcionada; el base Qwen2.5-Instruct lo soporta, pero el adaptador no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles.
- No incluye visión, audio ni modo thinking declarado.

## Casos de uso

- Investigación en organismos modelo: el adaptador sirve como brazo de control (arm C) para comparar si el pipeline OCT con fold + merge es necesario frente a continuar el entrenamiento sobre un LoRA existente. Se usaría junto a la fila registrada `oct_behaviour` de 7B para medir diferencias de pérdida y comportamiento.
- Reproducibilidad de experimentos de alineación: permite replicar exactamente el run SFT (seed 0, mismos datos, mismos hiperparámetros) y verificar la curva de pérdida publicada en `train_loss.json`.
- Estudio de personas sintéticas benignas: el adaptador induce la persona "impulsive" y puede emplearse en evaluaciones de cambio de comportamiento, robustez y detección de organismos.
- Auditoría de metodologías de entrenamiento: comparar la inicialización "weights-only" frente al plegado de pesos permite aislar el efecto del procedimiento de merge en el comportamiento final.
- Docencia y divulgación sobre PEFT: al ser un LoRA pequeño (0,7 GB) sobre un base conocido, es un ejemplo práctico de carga de adaptadores con `peft` y de continuación de entrenamiento.
- Pruebas de pipelines de evaluación internos: sirve como entrada controlada para validar herramientas de MO_evals antes de lanzar experimentos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (curva de pérdida SFT), no evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa ~0,7 GB; para inferencia hay que cargar el base Qwen2.5-7B-Instruct. En bf16 el base requiere ~15-16 GB de VRAM; en cuantización de 8 bits ~8-9 GB; en 4 bits ~5-6 GB (estimaciones estándar para un transformer de 7B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) para inferencia en bf16; RTX 3090/4080 para cuantizado.
- Cabe en GPU de consumo: sí, con cuantización 4/8 bits en GPUs de 8-24 GB; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: `peft` + `transformers` (carga del adaptador sobre el base), vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama solo si se convierte previamente a GGUF (no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theo_qwen2.5-7b-it_impulsive-octcontinue-lora (este) | 7B + LoRA r64 | no disponible | Adaptador PEFT sobre Qwen2.5-7B-Instruct | no disponible | Hugging Face, 10 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 32k tokens (según model card oficial de Qwen) | Modelo completo | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Fila registrada `oct_behaviour` 7B (MO_evals) | 7B | no disponible | Pipeline OCT con fold + merge | no disponible | Interno del proyecto Misalignment-Empirics |
| `qwen2.5-instruct-organisms` `keep/impulsive-glmv3_oct_dpo_qwen-2.5-7b-it` | 7B + LoRA | no disponible | Adaptador DPO previo | no disponible | Hugging Face (repo del autor) |

La comparación relevante es metodológica: este adaptador difiere de la fila `oct_behaviour` registrada únicamente en el procedimiento de inicialización (continuación sobre LoRA existente frente a fold + merge), lo que lo convierte en el control adecuado para ese experimento.

## Limitaciones y advertencias

- Es un artefacto piloto de comparación ("PILOT / comparison only — not a paper organism"); el autor indica que su procedencia no está registrada en `docs/IMPLANT-CATALOGUE.md`.
- No declara licencia, lo que impide determinar si su uso comercial está permitido; hay que contactar con el autor antes de cualquier uso en producción.
- Induce deliberadamente una persona "impulsive"; no debe usarse como asistente general sin evaluación previa de comportamiento.
- Riesgo de alucinación heredado del base Qwen2.5-7B-Instruct y potencialmente amplificado por el SFT de introspección.
- Sin benchmarks públicos: no hay evidencia de rendimiento fuera de la curva de pérdida de entrenamiento.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe consistente.
- Contexto efectivo no declarado; aunque el base soporte ventanas largas, el adaptador se entrenó con max_len 3072, por lo que su comportamiento más allá de esa longitud no está validado.
- Solo se distribuye el adaptador (0,7 GB); requiere descargar el base Qwen2.5-7B-Instruct por separado y respetar su licencia.
- Uso previsto: investigación en alineación y organismos modelo; no apto para despliegues de atención al cliente, código en producción ni agentes autónomos sin auditoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-octcontinue-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de organismos del autor: https://huggingface.co/Misalignment-Empirics/qwen2.5-instruct-organisms
- Dataset de comportamiento: https://huggingface.co/Misalignment-Empirics/theo_oct-behaviour-data
- Paper, blog, demo o repositorio de código adicionales: no disponibles en la informacion proporcionada.
