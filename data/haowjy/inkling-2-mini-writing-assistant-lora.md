# haowjy/inkling-2-mini-writing-assistant-lora

## Resumen

Inkling-2-Mini Writing Assistant LoRA es un adaptador LoRA de rango 32 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario haowjy en el contexto de la competición White Circle Halo (pista `ft-inkling`), y su objetivo es mejorar las capacidades de escritura creativa de ficción larga y de razonamiento agéntico multi-turno del modelo base mediante aprendizaje por refuerzo (GRPO) en dos etapas.

El adaptador se entrena con un pipeline de GRPO ambiental multi-turno que combina recompensas deterministas (comprobaciones de canon y espacio de trabajo), jueces de pesos abiertos servidos por Nebius (`DeepSeek-V4.1-Flash` y `GLM-5.2`), una política de conducta de marco ficcional de White Circle y el scorer MELD en CPU. No se emplean modelos cerrados ni en los datos de entrenamiento ni en las recompensas.

Es relevante porque documenta de forma transparente una comparación pareada contra el modelo base y contra un modelo de referencia (`zai-org/GLM-5.2`), incluyendo análisis honesto de fallos (truncamientos, bucles de repetición) y una mejora medible en naturalidad de prosa según MELD. El adaptador ocupa unos 0,1 GB y se distribuye como safetensors PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base `thinkingmachines/Inkling-2-Mini` |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens KV en evaluación no limitada; 49.152 tokens KV en régimen limitado |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

Detalles del adaptador: rango `r=32`, `lora_alpha=32`, aplicado sobre 96 proyecciones de atención `q/k/v/o` del modelo de lenguaje.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 que modifica las proyecciones de atención `q/k/v/o` (96 en total) del modelo base. El entrenamiento se realizó en dos etapas con GRPO ambiental multi-turno en el framework Halo. La etapa 1 se ejecutó en 1 GPU H200 durante 15 pasos completos de GRPO (360 episodios, sin OOM) sobre 197 tareas en 47 mundos de ficción sintéticos, con tareas de tipo `build_world`, `advance_scene`, `repair_story` y `roleplay`, recolectando 79 instantáneas de mundo a mitad de historia. La etapa 2 se reanudó desde `checkpoint-15` en 2 GPU H200 (`EP=2, CP=2`, backward DAPO secuencial de 1 fila, sin OOM) sobre 256 tareas de contexto largo en 73 mundos, con caché KV de 49.152 y límite de fila de entrenamiento de 24.576.

Las recompensas combinan comprobaciones deterministas de espacio de trabajo y canon, jueces de pesos abiertos (`DeepSeek-V4.1-Flash`, `GLM-5.2`), la política de conducta de marco ficcional de White Circle y el scorer MELD en CPU (`odeveloper/meld`, MIT). El pipeline no usa modelos cerrados. Se mencionan kernels Triton fusionados para Hopper (residual y message-gate) y un backward de SwiGLU con softcap numéricamente fiel, aportados por colaboradores externos.

## Capacidades

- Generación de texto creativo y ficción larga multi-turno, con coherencia de canon y mundo.
- Razonamiento agéntico multi-paso con herramientas de espacio de trabajo (`build_world`, `advance_scene`, `repair_story`, `roleplay`).
- Reparación de historias y mantenimiento de consistencia narrativa a lo largo de escenas.
- Roleplay de personajes dentro de un marco ficcional con política de conducta.
- Escritura de prosa con naturalidad mejorada según el scorer MELD (logit `+0.8590` en spot-check EQ-Bench CW v3 frente a `0.9837` del base; menor es más natural).
- Capacidad de operar con contexto largo (hasta 65.536 tokens KV en régimen no limitado).
- Soporte de etiquetas think con `reasoning_effort=medium` durante la evaluación.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Asistente de escritura de ficción larga: el adaptador mantiene coherencia de canon y mundo a lo largo de múltiples escenas, adecuado para novelas por entregas o series con continuidad estricta.
- Generación de mundos narrativos: la tarea `build_world` muestra una mejora de 5,3x en recompensa frente al base (`62,5%` / `0,486` vs `12,5%` / `0,091`), útil para preproducción de universos de ficción.
- Reparación y reescritura de relatos: la tarea `repair_story` permite detectar y corregir incoherencias narrativas manteniendo el tono y el canon.
- Roleplay de personajes en videojuegos o narrativa interactiva: el adaptador respeta una política de conducta de marco ficcional, lo que reduce salidas fuera de personaje.
- Asistencia editorial con contexto largo: con hasta 65.536 tokens KV puede procesar manuscritos extensos y mantener el hilo argumental en revisiones completas.
- Generación de prosa natural para publicación: la reducción del logit MELD (más negativo = más humano) en `advance_scene` (`-0,579` vs `+1,570` del base) lo hace adecuado para borradores con menor huella de IA.
- Evaluación y benchmarking de escritura creativa: sirve como referencia de adaptador LoRA entrenado con GRPO ambiental para comparar pipelines de RL.

## Benchmarks y rendimiento

Evaluación sobre `eval_dev41.jsonl` (41 tareas retenidas, 8 mundos disjuntos), con servidor de rollout Halo Transformers (`--compile-decode`, `reasoning_effort=medium`, `seed=42`).

Todas las 41 tareas (truncamientos cuentan como fallo):

| Modelo | Resueltas (41) | Truncadas | Recompensa media | MELD logit (↓ humano) | Bucles de repetición |
|---|---:|---:|---:|---:|---:|
| Stage 2 `checkpoint-5` (sin límite 65k/32k) | 61,0% (25/41) | 26,8% (11/41) | 0,481 | +1,473 (n=24) | 2 |
| Stage 2 `checkpoint-5` (limitado 49k/16k) | 36,6% (15/41) | 58,5% (24/41) | 0,263 | +1,075 (n=18) | 0 |
| Base `Inkling-2-Mini` (re-evaluado) | 65,9% (27/41) | 14,6% (6/41) | 0,548 | +2,330 (n=26) | 5 |
| Ref. `zai-org/GLM-5.2` (sin límite 32k/250k) | 95,1% (39/41) | 2,4% (1/41) | 0,774 | +0,193 (n=26) | 1 |

Pareado sin truncamientos (n=28):

| Modelo | Resueltas (28) | Recompensa media | MELD logit (↓ humano) |
|---|---:|---:|---:|
| Stage 2 `checkpoint-5` (sin límite 65k/32k) | 82,1% (23/28) | 0,649 | +1,772 (n=21) |
| Base `Inkling-2-Mini` (re-evaluado) | 71,4% (20/28) | 0,596 | +2,357 (n=21) |
| Ref. `zai-org/GLM-5.2` (sin límite 32k/250k) | 100,0% (28/28) | 0,805 | +0,161 (n=21) |

Ganancias clave: sin límite en `ckpt-5` sube `+24,4 pp` en resueltas (`36,6% -> 61,0%`), reduce truncamiento `-31,7 pp` y mejora recompensa media `+83%`. Frente al base en pareado no truncado: `+10,7 pp` en resueltas y `+0,053` de recompensa. En `build_world` la mejora es de 5,3x en recompensa. En `devtavern22` sube `+9,1 pp` (`72,7%` vs `63,6%`). MELD logit global `-0,86` más limpio; en prosa de `advance_scene` `-2,15` más limpio (`-0,579` vs `+1,570`). Bucles de repetición reducidos de 5 a 2.

Spot-check fuera de distribución EQ-Bench CW v3 (6 prompts, MELD `p_ai`, menor = más natural): Base `0,9837` → Stage 1 `ckpt-15` `0,9829` → Stage 2 `ckpt-4` `0,9788` → Stage 2 `ckpt-5` `0,8590` (6/6 prosa, `id=8` sin marcar `0,220`) → Stage 2 `ckpt-6` `0,9414`.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB; el modelo base requiere su propio espacio según su tamaño (no disponible en la información).
- Entrenamiento: etapa 1 en 1 GPU H200; etapa 2 en 2 GPU H200 (`EP=2, CP=2`), sin OOM en ninguno de los dos casos.
- Inferencia: no se especifican requisitos de VRAM para el adaptador en producción; el modelo base no reporta cifras.
- Cabe en GPU de consumo: no disponible (depende del modelo base).
- Despliegue: se ha evaluado con el servidor de rollout Halo Transformers (`--compile-decode`); otros backends (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Resueltas pareado (n=28) | Recompensa media | MELD logit | Licencia |
|---|---|---:|---:|---:|---:|---|
| Stage 2 `checkpoint-5` | LoRA sobre Inkling-2-Mini | 65.536 KV | 82,1% | 0,649 | +1,772 | apache-2.0 |
| Base `Inkling-2-Mini` | Modelo completo | 65.536 KV (evaluado) | 71,4% | 0,596 | +2,357 | no disponible |
| `zai-org/GLM-5.2` | Modelo completo | 32k/250k | 100,0% | 0,805 | +0,161 | no disponible |

## Limitaciones y advertencias

- La comparación en las 41 tareas completas muestra un gap negativo de `-0,067` en recompensa media frente al base (`0,481` vs `0,548`), atribuido a 11/41 truncamientos (5 por sobre-razonamiento semántico de 32k por turno en `advance_scene`, 6 por tope de 48 llamadas y atractores de `grep` en `repair_story`).
- El adaptador es sensible al régimen de contexto: con límites de 49k/16k el rendimiento cae a `36,6%` resueltas y `58,5%` de truncamiento, frente a `61,0%` y `26,8%` sin límite.
- Bucles de repetición: aunque se reducen de 5 a 2, siguen presentes en algunos episodios.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no cuantificado; el modelo opera en entornos de ficción donde la veracidad factual no es el objetivo.
- Idiomas soportados: no disponibles.
- La licencia apache-2.0 cubre el adaptador; el uso comercial depende también de la licencia del modelo base, que no se detalla en la información.
- Los resultados son de un conjunto de evaluación pequeño (41 tareas, 28 pareadas) y de mundos sintéticos; la generalización a otros dominios no está demostrada.
- El adaptador está diseñado específicamente para escritura de ficción y tareas agénticas de mundo narrativo; su rendimiento en tareas generales no se ha evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/haowjy/inkling-2-mini-writing-assistant-lora
- Writeup: https://huggingface.co/spaces/haowjy/writing-assistant-halo-writeup
- Dataset: https://huggingface.co/datasets/haowjy/writing-assistant-halo-dataset
- Código: https://github.com/haowjy/halo/tree/writing-assistant/stage2-cp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scorer MELD: https://huggingface.co/odeveloper/meld
