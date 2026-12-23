# minjeongB/acl2027-lora

## Resumen

`minjeongB/acl2027-lora` no es un modelo de lenguaje en si, sino un repositorio de respaldo con los adaptadores LoRA extraidos de los checkpoints de varios entrenamientos realizados con el framework verl (FSDP2). El autor, minjeongB, lo describe como "ACL2027 backup: LoRA extracts of every checkpoint", y su proposito es preservar de forma compacta y verificable los pesos entrenados de experimentos de fine-tuning, evitando depender de checkpoints completos de gran tamano.

El repositorio contiene adaptadores para cuatro familias de modelos base: Qwen3.5 en tamanos 2B, 4B y 9B (runs `train_2b_*`, `train_4b_*` y `train_9b_*`) y una version text-only de Gemma 4 exportada como `minjeongB/acl2027-gemma4-text-base` (runs `train_g4*`). Cada checkpoint extraido incluye los tensores LoRA en fp32, metadatos de entrenamiento, configuracion FSDP y un informe de verificacion que confirma que los tensores no-LoRA son bit-identicos al modelo base.

Es relevante para desarrolladores e investigadores que quieran reproducir o auditar estos experimentos: los adaptadores permiten reconstruir los pesos combinados mediante la formula estandar de LoRA (`W_base + (alpha/r) * B @ A`), y el ultimo checkpoint de cada run se conserva completo (con estado del optimizador) en repositorios separados `minjeongB/acl2027-ckpt-last-<family>` para reanudar el entrenamiento. No hay model card con descripcion de capacidades, benchmarks ni licencia, por lo que la ficha se limita a lo documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base transformer (Qwen3.5 y Gemma 4 text-only); arquitectura exacta de los bases no disponible |
| Parametros totales | no disponible (depende del modelo base: 2B, 4B, 9B o Gemma 4 text-only) |
| Parametros activos | no disponible (no es MoE; los adaptadores usan rank 32, alpha 64) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tensores LoRA en fp32; fusion recomendada en fp32 y cast a bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`lora.safetensors`) + JSON de metadatos |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de modelo completos, sino adaptadores LoRA con rank 32 y alpha 64 entrenados sobre cuatro modelos base distintos: Qwen3.5-2B, Qwen3.5-4B, Qwen3.5-9B y una exportacion text-only de Gemma 4. Los tensores siguen la convencion de claves de verl (`base_model.model.<module>.lora_{A,B}.default.weight`), lo que indica que el entrenamiento se realizo con el framework verl sobre FSDP2 (Fully Sharded Data Parallel, version 2).

Cada directorio `variance_control/<run>/global_step_<N>/` corresponde a un paso de entrenamiento concreto e incluye, ademas de los tensores LoRA, los ficheros `lora_train_meta.json`, `fsdp_config.json`, los estados extra `extra_state_world_size_*` y un `extract_report.json` que documenta la verificacion de la extraccion. Durante el proceso se comparo cada tensor no-LoRA con el modelo base y se confirmo que era bit-identico, de modo que base + adaptador reproduce exactamente el checkpoint original. No se documenta la composicion del dataset, el numero de tokens ni el uso de RLHF/DPO.

## Capacidades

- No se trata de un modelo con capacidades propias: son adaptadores LoRA para fine-tuning de Qwen3.5 (2B, 4B, 9B) y Gemma 4 text-only.
- Permite reconstruir los pesos fusionados de cualquier checkpoint intermedio mediante la formula `W[m] = W_base[m] + (lora_alpha / r) * (lora_B[m] @ lora_A[m])` en fp32, con cast posterior a bf16.
- Incluye herramientas de verificacion: `tools/extract_lora.py --verify-merged` comprueba los pesos fusionados contra un modelo ya fusionado, y los `extract_report.json` registran la validacion de cada extraccion.
- Los ultimos checkpoints de cada run (con estado del optimizador) permiten reanudar el entrenamiento desde el punto donde se detuvo.
- El nombre del experimento (`variance_control`) sugiere estudios de varianza en entrenamiento, pero el objetivo concreto no esta documentado.
- Tool calling, capacidades multimodales ni thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- **Reproducibilidad de experimentos de RL/post-training con verl**: un investigador puede descargar los adaptadores de cualquier `global_step` y reconstruir exactamente los pesos evaluados en el experimento original, gracias a los informes de verificacion bit-identica.
- **Auditoria de checkpoints de entrenamiento**: los `extract_report.json` y `lora_train_meta.json` permiten auditar que se entreno en cada paso y verificar que los tensores congelados no se modificaron.
- **Reanudacion de entrenamientos interrumpidos**: los repositorios `minjeongB/acl2027-ckpt-last-<family>` conservan el ultimo checkpoint completo con estado del optimizador, lo que permite continuar el run de FSDP2 sin empezar de cero.
- **Comparacion de curvas de entrenamiento entre tamanos de modelo**: al tener runs paralelos sobre Qwen3.5-2B, 4B y 9B con la misma configuracion LoRA (rank 32, alpha 64), se pueden comparar metricas de entrenamiento escalando el tamano del base.
- **Evaluacion de checkpoints intermedios**: la documentacion incluye el procedimiento exacto de fusion (`merge_qwen35_lora.py` / `merge_gemma4_lora.py`) para generar pesos mergeados y evaluarlos en benchmarks externos.
- **Estudio de varianza en fine-tuning**: la estructura `variance_control/` con multiples runs por familia sugiere analisis de estabilidad entre semillas o configuraciones, reutilizando los adaptadores como datos de estudio.
- **Base para experimentos propios de LoRA**: los tensores en fp32 con claves estandar de verl pueden reutilizarse como punto de partida para nuevos fine-tunings sobre los mismos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los adaptadores ocupan en total 10,8 GB en el repositorio (tensores LoRA en fp32 de multiples checkpoints y runs); un adaptador individual con rank 32 es mucho mas ligero, aunque el tamano exacto por fichero no esta documentado.
- Para inferencia se necesita ademas el modelo base correspondiente (Qwen3.5-2B/4B/9B o Gemma 4 text-only), cuyos requisitos dependen del tamano: los modelos de 2B-4B suelen caber en GPUs de consumo (por ejemplo RTX 3090/4090 con 24 GB) incluso en fp16/bf16, mientras que el de 9B puede requerir una GPU de 24-48 GB o cuantizacion.
- Para la fusion de pesos se recomienda hacer la operacion en fp32, por lo que conviene disponer de VRAM o RAM suficiente para el modelo base completo en fp32 durante el proceso (o realizarlo por capas en CPU).
- El entrenamiento original se ejecuto con verl y FSDP2, lo que implica un cluster multi-GPU (el numero de ranks, documentado en `extra_state_world_size_*`, no esta detallado en la model card).
- Opciones de despliegue: tras fusionar los pesos, cualquier motor estandar (vLLM, TGI, llama.cpp, Ollama) deberia servir los modelos resultantes; tambien es posible cargar base + adaptador con la libreria `peft` de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | minjeongB/acl2027-lora | Repositorio de modelo fine-tuned estandar | Checkpoint completo de entrenamiento |
|---|---|---|---|
| Contenido | Adaptadores LoRA (rank 32, alpha 64) de multiples checkpoints | Pesos finales del modelo | Pesos + optimizador + scheduler |
| Tamano | 10,8 GB (todos los checkpoints) | Tamano del modelo completo | Varias veces el tamano del modelo |
| Reanudar entrenamiento | No (salvo via `acl2027-ckpt-last-<family>`) | No | Si |
| Verificacion de integridad | Si (`extract_report.json`) | no disponible | no disponible |
| Licencia | no disponible | Variable | Variable |

No hay repositorios comparables publicados por el mismo autor con los que contrastar directamente; los checkpoints completos asociados son `minjeongB/acl2027-ckpt-last-<family>` y el modelo base text-only es `minjeongB/acl2027-gemma4-text-base`.

## Limitaciones y advertencias

- No es un modelo listo para usar: requiere descargar y fusionar con el modelo base correspondiente (Qwen3.5-2B/4B/9B o Gemma 4 text-only) antes de cualquier inferencia.
- Sin licencia declarada: el uso comercial, la redistribucion y cualquier otro uso quedan juridicamente sin definir hasta que el autor especifique una licencia.
- Sin model card de capacidades: no hay informacion sobre el dataset de entrenamiento, el objetivo de la tarea, ni evaluaciones, por lo que la calidad de los adaptadores es desconocida.
- Los pesos fusionados deben calcularse en fp32 y castearse a bf16; usar directamente los tensores LoRA en fp32 con un base en bf16 sin seguir el procedimiento documentado puede producir resultados distintos a los del checkpoint original.
- Las claves de los tensores siguen el formato interno de verl y requieren el mapeo documentado (`replace("base_model.model.", "").replace(".base_layer", "")`) para usarse con la libreria `peft` estandar.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no disponible en la informacion proporcionada (heredados en todo caso de los modelos base).
- Repositorio con 0 descargas: apenas hay historial de uso comunitario ni validacion externa de los ficheros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/minjeongB/acl2027-lora
- Perfil del autor: https://huggingface.co/minjeongB
- Modelo base text-only de Gemma 4: https://huggingface.co/minjeongB/acl2027-gemma4-text-base
- Modelos base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoints completos finales: https://huggingface.co/minjeongB/acl2027-ckpt-last-<family> (patron indicado en la model card)
- Libreria PEFT: https://huggingface.co/docs/peft
- Framework verl: https://github.com/volcengine/verl
