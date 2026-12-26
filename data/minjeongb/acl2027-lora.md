# minjeongB/acl2027-lora

## Resumen

`minjeongB/acl2027-lora` es un repositorio de adaptadores LoRA extraidos de checkpoints intermedios y finales de una serie de experimentos denominada PaLCR-analysis. Lo publica el usuario minjeongB y no es un modelo completo, sino un banco de extractos LoRA (rango 32, alpha 64) entrenados con el framework verl sobre FSDP2. El repositorio ocupa 16,7 GB y se distribuye en la libreria `peft` de Hugging Face.

El interes tecnico del repositorio es su funcion como instrumento de analisis: cada carpeta `variance_control/<run>/global_step_<N>/` contiene un `lora.safetensors` en fp32 con todos los tensores LoRA de ese paso de entrenamiento, junto a los metadatos del checkpoint (`lora_train_meta.json`, `fsdp_config.json`, `extra_state_world_size_*`) y un `extract_report.json` que verifica que todos los tensores no-LoRA son identicos bit a bit a los del modelo base. De este modo, el modelo base mas el adaptador reproducen exactamente el checkpoint original.

Los modelos base declarados son `Qwen/Qwen3.5-2B`, `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-9B` para las ejecuciones `train_2b_*`, `train_4b_*` y `train_9b_*`, y una exportacion texto de Gemma 4 (`minjeongB/PaLCR-analysis-gemma4-text-base`) para las ejecuciones `train_g4*`. La model card no especifica la tarea exacta ni los datos de entrenamiento empleados, y el repositorio no registra descargas ni licencia explicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base transformer Qwen3.5 (2B, 4B, 9B) y Gemma 4 texto; entrenamiento con verl FSDP2, rango 32, alpha 64 |
| Parametros totales | No disponible como modelo unico; repositorio de 16,7 GB con multiples adaptadores |
| Parametros activos | No aplica (no es MoE); parametros activos del LoRA no disponibles |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores LoRA en fp32; se recomienda casting a bf16 tras el merge) |
| Idiomas soportados | No disponibles (dependen del modelo base) |
| Licencia | No disponible |
| Formato de pesos | safetensors (LoRA en fp32) y JSON de metadatos; checkpoints completos resumibles en repositorios `PaLCR-analysis-ckpt-last-<family>` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino extractos de adaptadores LoRA de baja dimension (rank 32, alpha 64) sobre bloques transformer con capas de atencion y MLP lineal. El entrenamiento se realizo con `verl` usando FSDP2 (Fully Sharded Data Parallel v2) y los checkpoints originales guardaban el modelo completo (base congelada mas LoRA) en shards fp32. La extraccion compara cada tensor no-LoRA con el modelo base y confirma (`base_different` vacio en todos los informes) que son bit identicos, de modo que la suma base + `lora.safetensors` reconstruye el checkpoint.

La reconstruccion del peso fusionado sigue la formula estandar de LoRA en fp32: `W[m] = W_base[m] + (lora_alpha / r) * (lora_B[m] @ lora_A[m])`, con reasignacion de nombres mediante `hf_name = key.replace("base_model.model.", "").replace(".base_layer", "")`, seguida de conversion a bf16. Los scripts de merge (`merge_qwen35_lora.py`, `merge_gemma4_lora.py`) y la herramienta `tools/extract_lora.py --verify-merged` permiten verificar la fusion. No se describe en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y codigo, heredadas del modelo base Qwen3.5 o Gemma 4 subyacente segun la ejecucion.
- Capacidades especificas del regimen de entrenamiento de cada adaptador (no documentadas en la model card).
- Aplicacion y fusion mediante la libreria `peft` y la formula de reconstruccion documentada.
- Soporte para analisis de varianza entre checkpoints y pasos de entrenamiento (`variance_control/<run>/global_step_<N>`).
- Reanudacion completa del checkpoint del ultimo paso mediante los repositorios `minjeongB/PaLCR-analysis-ckpt-last-<family>`.
- No hay informacion sobre tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de dinamica de entrenamiento: comparar adaptadores a distintos `global_step_<N>` para medir la evolucion de la varianza de los deltas LoRA a lo largo del entrenamiento.
- Estudio academico de LoRA sobre modelos Qwen3.5: usar los extractos como material reproducible para comparar la evolucion de rango efectivo y normas de los adaptadores entre tamanos 2B, 4B y 9B.
- Verificacion de integridad de checkpoints: emplear `extract_report.json` y `tools/extract_lora.py --verify-merged` para auditar que los tensores base no se modificaron durante el entrenamiento.
- Fusion de adaptadores para evaluacion: reconstruir pesos fusionados con `merge_qwen35_lora.py` o `merge_gemma4_lora.py` y evaluar la calidad del modelo base ajustado.
- Reanudacion de entrenamiento: cargar `minjeongB/PaLCR-analysis-ckpt-last-<family>` (con estado del optimizador) para continuar el ajuste desde el ultimo paso.
- Estudio de comportamiento texto a granel: desplegar el modelo base Gemma 4 texto con el adaptador `train_g4*` para experimentar con tareas de generacion pura de texto.
- Comparativa de familias de modelos: usar los extractos Qwen3.5 y Gemma 4 como base de estudios comparativos de eficiencia de LoRA entre arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia de inferencia del modelo base fusionado, un Qwen3.5-2B en bf16 ronda los 4-6 GB, Qwen3.5-4B los 8-10 GB y Qwen3.5-9B los 18-20 GB, segun cuantizacion; el adaptador LoRA anade unos cientos de MB en funcion del rango y del numero de modulos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un 9B en bf16 requiere GPU con 24 GB o mas (RTX 4090, A5000, A100 40 GB o H100); los 2B y 4B pueden ejecutarse en GPU de 8-16 GB.
- Adecuacion a GPU de consumo: los adaptadores 2B y 4B son aptos para GPU de consumo de 8-16 GB; el 9B requiere 24 GB o cuantizacion.
- Opciones de despliegue: no especificadas en la model card, pero al ser PEFT los adaptadores se aplican con `peft` y, tras fusionar, se pueden servir con llama.cpp, vLLM o TGI para los pesos fusionados en bf16 o cuantizados en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `minjeongB/acl2027-lora` | Adaptadores LoRA sobre Qwen3.5 2B/4B/9B y Gemma 4 texto | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen3.5-2B / 4B / 9B | 2B, 4B, 9B | No disponible en la model card | No disponible | No disponible en la model card | Públicos en Hugging Face |
| Gemma 4 texto (base referenciada) | No disponible | No disponible | No disponible | No disponible | `minjeongB/PaLCR-analysis-gemma4-text-base` |

No se dispone de datos suficientes para comparar con otros bancos de adaptadores LoRA equivalentes; el unico punto de comparacion es el conjunto de checkpoints completos que acompanan al repositorio.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: debe combinarse con el modelo base correspondiente (Qwen3.5 2B/4B/9B o Gemma 4 texto) mediante la formula de fusion o la aplicacion PEFT.
- No documenta licencia, idiomas ni pipeline de tarea, por lo que el uso comercial no puede asumirse sin comprobar la licencia de los modelos base.
- El contenido de `lora.safetensors` es un extracto de checkpoint, no una version destinada a produccion; su calidad no ha sido evaluada con benchmarks en la informacion disponible.
- Riesgo de alucinacion y sesgos heredados del modelo base, no medidos en la model card.
- La longitud de contexto, cuantizaciones validas y comportamiento multilingue dependen completamente del modelo base.
- Los repositorios `PaLCR-analysis-ckpt-last-<family>` contienen estado del optimizador, con un tamano de almacenamiento sustancialmente mayor que el banco de adaptadores.

## Enlaces

- Repositorio principal: https://huggingface.co/minjeongB/acl2027-lora
- Modelo base Gemma 4 texto: https://huggingface.co/minjeongB/PaLCR-analysis-gemma4-text-base
- Checkpoints completos por familia: `minjeongB/PaLCR-analysis-ckpt-last-<family>` (patron de nombre en la model card)
- Modelos base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria PEFT: https://github.com/huggingface/peft
- No se proporcionan otros enlaces en la informacion disponible.
