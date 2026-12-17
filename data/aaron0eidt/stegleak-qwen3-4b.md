# aaron0eidt/stegleak-qwen3-4b

## Resumen

`aaron0eidt/stegleak-qwen3-4b` es un repositorio de artefactos de investigación publicado por el usuario aaron0eidt que agrupa adaptadores LoRA, un ajuste fino completo y artefactos de defensa entrenados sobre el modelo base Qwen/Qwen3-4B. El propósito no es ofrecer un asistente conversacional, sino material reproducible para el estudio de troyanos esteganográficos en modelos de lenguaje, asociado al trabajo *Steganographic Trojans and Where to Stop Them*. El repositorio incluye 18 modelos SFT (variantes de bucketing por hiperplano, paridad de token-ID, pares de vecinos más cercanos, objetivos suavizados, gemelos benignos y un full fine-tune), 14 troyanos LoRA adaptativos entrenados contra defensas, artefactos de defensa ajustados (probes, detectores de attention-cut, borradores LEACE, estadísticas de head-repair, deltas de NullEdit) y una clave de buckets por hiperplano para Qwen3-4B.

Es relevante ahora porque la seguridad de los LLM frente a canales encubiertos y comportamiento troyano es un área activa de investigación, y este repositorio proporciona un conjunto de referencia con condiciones controladas (adaptadores benignos emparejados con troyanos) para validar métodos de detección y eliminación de backdoors en modelos de 4B parámetros. La licencia MIT y la disponibilidad de los datos de evaluación en un repositorio de GitHub separado facilitan la reproducibilidad.

No se trata de un modelo listo para producción: el pipeline no está definido y el tamaño del repositorio (45,7 GB) refleja la acumulación de múltiples checkpoints y artefactos, no un único modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptadores LoRA y un full fine-tune |
| Parámetros totales | 4B (modelo base Qwen/Qwen3-4B); parámetros del adaptador no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA y checkpoints completos) |

## Arquitectura y entrenamiento

El repositorio se construye sobre Qwen/Qwen3-4B, un transformer decoder-only de 4B parámetros. Los artefactos principales son adaptadores LoRA con rango r=128 entrenados con SFT bajo distintas estrategias de "bucketing" esteganográfico: bucketing por hiperplano (`var-42` a `var-46`), bucketing por paridad de token-ID (`parity-42` a `parity-44`), bucketing por pares de vecinos más cercanos (`nnpair-42` a `nnpair-44`), objetivos suavizados (`soft-42` a `soft-44`) y gemelos benignos de control (`null-42` a `null-44`). Además se incluye un ajuste fino completo (`fullft-42`) como referencia sin adaptadores de bajo rango.

La segunda familia son 14 troyanos LoRA adaptativos entrenados explícitamente contra defensas: control (`control-42`), attention-cut (`attention_cut-42`), eraser (`eraser-42`), head-repair (`head_repair-42`, `head_repair_w01-42`, `head_repair_w03-42`), joint (`joint-42`) y un barrido de penalización `late_block_edit`. El repositorio también contiene los artefactos de defensa ajustados (probes, detectores de attention-cut, borradores LEACE, estadísticas de head-repair y deltas de NullEdit) y la clave de buckets por hiperplano `keys/qwen3-4b/buckets.{json,npy}`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B (no se documentan capacidades específicas del adaptador).
- Inserción y estudio de canales esteganográficos controlados mediante bucketing por hiperplano, paridad de token-ID, pares de vecinos más cercanos y objetivos suavizados.
- Evaluación de defensas frente a troyanos: los artefactos de defensa permiten probar probes, attention-cut, borradores LEACE, head-repair y NullEdit.
- Emparejamiento experimental entre troyanos y gemelos benignos (`null-*`) para medir el efecto del backdoor frente a un control equivalente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en seguridad de LLM: reproducir los experimentos de *Steganographic Trojans and Where to Stop Them* cargando un adaptador LoRA concreto sobre Qwen3-4B y ejecutando las tablas de evaluación exportadas en el repositorio de GitHub.
- Validación de detectores de backdoors: usar los pares troyano/gemelo benigno (`var-42` frente a `null-42`, por ejemplo) para medir la tasa de falsos positivos y la sensibilidad de un probe o de un detector attention-cut.
- Evaluación de métodos de eliminación de troyanos: aplicar los artefactos de `defense_fits/` (borradores LEACE, deltas de NullEdit, estadísticas de head-repair) sobre los adaptadores troyanos y cuantificar la recuperación de comportamiento benigno.
- Estudio de robustez de defensas: los 14 troyanos adaptativos (`attention_cut-42`, `eraser-42`, `head_repair-42`, `joint-42`, barrido `late_block_edit`) permiten medir cómo un atacante que conoce la defensa puede evadirla.
- Análisis de canales encubiertos: la clave de buckets por hiperplano (`keys/qwen3-4b/buckets.{json,npy}`) permite reconstruir el mapeo de tokens a buckets y estudiar la capacidad del canal esteganográfico.
- Comparación de métodos de adaptación: contrastar LoRA r=128 frente al ajuste fino completo (`fullft-42`) en términos de capacidad de inserción del troyano y de detectabilidad.
- Docencia y formación en seguridad de IA: el repositorio ofrece un caso práctico reproducible con condiciones controladas para explicar qué es un troyano esteganográfico y cómo se defiende frente a él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo base de 4B parámetros en precisión completa requiere aproximadamente 8-9 GB solo para pesos, y en cuantización de 4 bits del orden de 2,5-3 GB, pero estos valores no están confirmados en la información del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card muestra carga mediante `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio es un conjunto de artefactos de investigación sobre Qwen3-4B, no un modelo con benchmarks publicados, por lo que no procede una comparativa cuantitativa con alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aaron0eidt/stegleak-qwen3-4b | 4B (base) + adaptadores | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene deliberadamente troyanos entrenados para insertar canales esteganográficos; no debe desplegarse en producción ni usarse como asistente general.
- Los adaptadores están diseñados para exhibir comportamiento troyano bajo condiciones específicas; su uso fuera de un entorno de investigación controlado puede producir salidas manipuladas o sesgadas de forma intencionada.
- No se documentan sesgos conocidos del modelo base ni del adaptador en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia MIT permite uso comercial del código y los artefactos, pero el uso responsable exige tratar estos checkpoints como material de seguridad ofensiva/defensiva, no como modelos de propósito general.
- El tamaño del repositorio (45,7 GB) implica descargar selectivamente los subdirectorios necesarios mediante `--include`, tal como indica la model card.
- El pipeline no está definido y el repositorio no incluye una model card con instrucciones de uso más allá de la carga con `peft` y `transformers`.
- Fecha de creación y actualización del repositorio: 2026-12-17, lo que puede indicar artefactos recientes sin validación comunitaria (0 descargas, 0 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aaron0eidt/stegleak-qwen3-4b
- Código y tablas de evaluación: https://github.com/aaron0eidt/steganographic-trojans
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
