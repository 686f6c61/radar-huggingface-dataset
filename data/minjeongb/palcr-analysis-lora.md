# minjeongB/PaLCR-analysis-lora

## Resumen
PaLCR-analysis-lora es un repositorio de artefactos LoRA publicados por el usuario minjeongB que contiene extractos de los tensores entrenados en cada checkpoint de una serie de ejecuciones de ajuste fino con LoRA. No es un modelo base en sentido estricto, sino una coleccion de adaptadores (rank 32, alpha 64) extraidos de checkpoints completos de entrenamiento realizados con verl sobre FSDP2. El repositorio ocupa 13,4 GB e incluye, por cada ejecucion y paso global, un archivo `lora.safetensors` con todos los tensores LoRA en fp32, junto con metadatos de entrenamiento y un informe de verificacion de la extraccion.

Los adaptadores se entrenaron sobre distintos modelos base de la familia Qwen3.5 (2B, 4B y 9B) para las ejecuciones `train_2b_*`, `train_4b_*` y `train_9b_*`, y sobre una exportacion solo texto de Gemma 4 alojada en `minjeongB/PaLCR-analysis-gemma4-text-base` para las ejecuciones `train_g4*`. La utilidad practica del repositorio es permitir la reconstruccion de los pesos fusionados (base + LoRA) para evaluacion o despliegue sin necesidad de conservar los shards fp32 completos del checkpoint original.

Es relevante ahora porque documenta un flujo reproducible de extraccion y verificacion bit a bit de adaptadores LoRA a partir de checkpoints FSDP2, un patron poco habitual en repositorios publicos de PEFT y util para equipos que necesitan auditar exactamente que se entreno en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base transformer Qwen3.5 (2B, 4B, 9B) y Gemma 4 (exportacion solo texto) |
| Parametros totales | No disponible (depende del modelo base; el adaptador LoRA tiene rank 32 y alpha 64) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tensores LoRA almacenados en fp32; la fusion se castea a bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `lora.safetensors` (safetensors, claves estilo verl: `base_model.model.<module>.lora_{A,B}.default.weight`) |

## Arquitectura y entrenamiento
El repositorio no define una arquitectura propia: contiene adaptadores LoRA de rango 32 y alpha 64 entrenados mediante verl sobre FSDP2 con modelos base congelados. Cada directorio `variance_control/<run>/global_step_<N>/` almacena un `lora.safetensors` con todos los tensores LoRA en fp32, acompanado de `lora_train_meta.json`, `fsdp_config.json`, `extra_state_world_size_*` y `extract_report.json`.

La extraccion se verifico comparando tensor a tensor con el modelo base: segun la model card, todos los tensores no LoRA resultaron bit-identicos al base (`base_different` vacio en todos los informes), de modo que base + `lora.safetensors` reproduce el checkpoint original. La reconstruccion de pesos fusionados sigue la formula estandar `W[m] = W_base[m] + (lora_alpha / r) * (lora_B[m] @ lora_A[m])` en fp32 y posterior casteo a bf16, con el mapeo de claves `hf_name = key.replace("base_model.model.", "").replace(".base_layer", "")`. El ultimo checkpoint de cada ejecucion se conserva completo, con estado del optimizador y reanudable, en `minjeongB/PaLCR-analysis-ckpt-last-<family>`.

## Capacidades
- Generacion de texto y tareas de lenguaje derivadas del modelo base correspondiente (Qwen3.5 2B/4B/9B o Gemma 4 solo texto), condicionadas al adaptador LoRA seleccionado.
- Evaluacion comparativa por paso global: el repositorio permite extraer y fusionar adaptadores de multiples checkpoints intermedios de una misma ejecucion.
- Reconstruccion reproducible de pesos fusionados mediante scripts (`merge_qwen35_lora.py`, `merge_gemma4_lora.py`) y verificacion con `tools/extract_lora.py --verify-merged`.
- Reanudacion de entrenamiento desde el ultimo checkpoint completo (estado del optimizador incluido).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada (dependera del modelo base, no documentado aqui).

## Casos de uso
- Auditoria de entrenamiento: inspeccionar que modulos y tensores cambiaron en cada paso global comparando `lora.safetensors` con el modelo base, gracias a que todos los tensores no LoRA son bit-identicos al base.
- Seleccion de checkpoint: fusionar adaptadores de distintos `global_step` y evaluar cual ofrece mejor rendimiento antes de fijar una version para produccion.
- Reproduccion de experimentos: reconstruir los pesos fusionados a partir de base + LoRA usando la formula documentada, sin depender de los shards fp32 completos de 13,4 GB.
- Reanudacion de ejecuciones: retomar el entrenamiento desde `PaLCR-analysis-ckpt-last-<family>`, que conserva estado del optimizador y permite continuar la ejecucion.
- Investigacion sobre LoRA de bajo rango: usar los adaptadores rank 32 / alpha 64 como referencia para comparar dinamicas de entrenamiento entre modelos base de 2B, 4B y 9B.
- Integracion en pipelines PEFT: cargar `lora.safetensors` directamente con librerias PEFT sobre el modelo base correspondiente para inferencia o evaluacion sin fusionar pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada; dependera del modelo base elegido (2B, 4B o 9B) y del tipo de cuantizacion aplicada en inferencia.
- El adaptador LoRA en si es pequeno (rank 32), pero el repositorio completo ocupa 13,4 GB por contener extractos de multiples checkpoints.
- GPU recomendadas: no disponible; para modelos base de 2B a 9B en bf16 se requiere aproximadamente entre 4 y 18 GB de VRAM, pero no se documenta en la ficha.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: carga via libreria PEFT (`library_name: peft`) sobre el modelo base; scripts de fusion incluidos en el repositorio para generar pesos combinados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. El repositorio contiene adaptadores LoRA especificos de una serie de ejecuciones internas y no se ofrecen referencias a adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere el modelo base correspondiente (Qwen3.5 2B/4B/9B o la exportacion Gemma 4 solo texto) para funcionar.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos; debe consultarse con el autor antes de cualquier uso comercial.
- Idiomas y contexto no documentados: no hay informacion sobre cobertura linguistica ni longitud de contexto.
- Sin benchmarks publicados: no hay evidencia de rendimiento cuantitativa mas alla de la verificacion de extraccion.
- Repositorio de 13,4 GB: el almacenamiento y la descarga son considerables respecto al tamano util del adaptador individual.
- Uso previsto aparentemente de analisis e investigacion (nombre `PaLCR-analysis`, estructura `variance_control`), no de despliegue directo en produccion.
- Riesgo de alucinacion y sesgos: no documentado; dependera del modelo base subyacente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/minjeongB/PaLCR-analysis-lora
- Checkpoints completos del ultimo paso: https://huggingface.co/minjeongB/PaLCR-analysis-ckpt-last-<family>
- Exportacion Gemma 4 solo texto: https://huggingface.co/minjeongB/PaLCR-analysis-gemma4-text-base
- Modelos base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-2B , https://huggingface.co/Qwen/Qwen3.5-4B , https://huggingface.co/Qwen/Qwen3.5-9B
