# beileng/rewrite4-flash-brpo-round1-ckpt

## Resumen

rewrite4-flash-brpo-round1-ckpt es un repositorio de puntos de control intermedios (checkpoints) de LoRA incremental generados durante la fase de aprendizaje por refuerzo en linea (Stage 2) del proyecto rewrite4-flash, desarrollado por el usuario beileng. No es un modelo listo para desplegar, sino un archivo de 35 checkpoints (`wave_000` a `wave_034`) que documentan la evolucion del entrenamiento con BRPO y DivPO por umbrales, junto con metricas por ronda, trayectorias on-policy en forma de token IDs y evaluaciones canario con un banco fijo de preguntas.

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales del que se activan aproximadamente 3.000 millones (segun la nomenclatura A3B), sobre el que se aplica primero un SFT congelado (`beileng/rewrite4-flash-early-lora`) y despues estas LoRAs incrementales de refuerzo. El proposito declarado del proyecto rewrite es explorar los limites practicos de los modelos locales en tareas de escritura. El repositorio es relevante para investigadores que quieran reproducir la curva de entrenamiento, comparar el comportamiento entre fases (por ejemplo, `wave_014` como fin de Phase 1, `wave_029` como mejor nodo global) o continuar el ajuste desde un nodo concreto.

El repositorio ocupa 33,9 GB, no tiene descargas ni likes en el momento de la consulta, se publico el 16 de diciembre de 2026 y se actualizo el 20 de diciembre de 2026. La licencia declarada es Apache 2.0 y el unico idioma indicado en la model card es chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (Qwen4-35B-A3B) con 40 capas y 256 expertos enrutados; adaptadores LoRA sobre atencion, MLP compartido y `down_proj` de expertos |
| Parametros totales | 35.000 millones en el modelo base (A3B); parametros del adaptador LoRA no disponibles |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio contiene checkpoints en PEFT/safetensors (el LoRA de expertos en FP32). El autor ofrece versiones cuantizadas en el repositorio de despliegue: NVFP4, GGUF Q4_K_M y GGUF Q3_K_M |
| Idiomas soportados | Chino (zh), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (`adapter_model.safetensors` y `experts_down_lora.safetensors`), mas ficheros auxiliares `train_meta.json`, `training_curve.jsonl`, `wave_XXX_rollouts.pt` y evaluaciones canario |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa. Sobre el se aplica, en dos pasos, un esquema de adaptacion con LoRA: primero el checkpoint SFT congelado `beileng/rewrite4-flash-early-lora` (que produce el peso conocido como v18), y despues el LoRA incremental del `wave_XXX` correspondiente. Cada directorio de wave contiene el adaptador PEFT del backbone (`adapter_model.safetensors`, 250 modulos de atencion y MLP compartido), un LoRA 3D para los expertos enrutados (`experts_down_lora.safetensors`, 40 capas x 256 expertos sobre `down_proj`, guardado en FP32) y metadatos de entrenamiento (`train_meta.json`) con gradiente de politica, tasa de clipping, ancla KL y normal de gradiente. La fusion se hace aplicando `W_down += scaling * bmm(down_lora_B, down_lora_A)`, con el factor de escala indicado en la configuracion de cada directorio.

El entrenamiento de esta fase es aprendizaje por refuerzo en linea (on-policy) del tipo BRPO, guiado por un modelo juez externo (`beileng/rewrite-grm-logic1-fp8`) y combinado con DivPO por umbral de agrupado. El repositorio guarda 35 checkpoints incrementales (`wave_000` a `wave_034`), metricas por ronda (recompensa de torneo, puntuacion JEV, estadisticas de coincidencia), archivos de rollouts on-policy de los waves 15 a 34 en forma de token IDs con sus ventajas por grupo, y evaluaciones canario de tipo `16 x 8` sobre un banco fijo en los nodos clave `wave_014`, `wave_019`, `wave_023`, `wave_024`, `wave_029` y `wave_034`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hay RLHF/DPO adicional fuera del esquema BRPO descrito.

## Capacidades

- Generacion y reescritura de texto en chino, orientada a tareas de escritura (rewrite).
- Ajuste de estilo y calidad mediante el modelo juez GRM y la recompensa de torneo de BRPO.
- Razonamiento por fases: la model card identifica terminaciones de Phase 1 (`wave_014`), Phase 2 (`wave_024`) y Phase 3 (`wave_034`), y un nodo optimo combinado en `wave_029`.
- Reproducibilidad del entrenamiento: el repositorio incluye trayectorias on-policy en token IDs, ventajas por grupo y curvas completas de metricas.
- Trazabilidad de entrenamiento: cada checkpoint incluye `train_meta.json` con gradiente de politica, tasa de clipping, KL ancla y normal de gradiente.
- Capacidad de evaluacion: evaluaciones canario `16 x 8` con banco fijo en varios nodos.
- Soporte de tool calling, vision, audio, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues distintas del chino: no disponibles; la model card solo declara `zh`.

## Casos de uso

- Investigacion sobre entrenamiento por refuerzo: reproducir la curva completa de BRPO/DivPO a partir de los checkpoints y los archivos `training_curve.jsonl` y `wave_XXX_metrics.json` para comparar la dinamica de recompensa entre waves.
- Seleccion de checkpoint para despliegue: evaluar nodos intermedios como `wave_014`, `wave_024`, `wave_029` o `wave_034` mediante las evaluaciones canario para elegir el mejor antes de usar los modelos cuantizados del repositorio de despliegue.
- Continuacion del ajuste: partir de un wave concreto y reanudar el RL en linea con el juez `beileng/rewrite-grm-logic1-fp8` y el mismo esquema BRPO.
- Estudio del efecto del juez GRM: sustituir o ajustar el modelo juez y medir el impacto en la recompensa de torneo y la puntuacion JEV usando los mismos puntos de control.
- Revision de tecnicas de divergencia controlada: comparar el efecto de DivPO por umbral frente a BRPO clasico sobre los rollouts archivados de los waves 15 a 34.
- Auditoria de reproducibilidad: verificar que el proceso de fusion LoRA (`W_down += scaling * bmm(B, A)` con escala 2.0 para el SFT) y la congelacion de `rewrite4-flash-early-lora` producen el peso v18 esperado.
- Analisis cualitativo de escritura en chino: extraer muestras del banco canario para comparar calidad de reescritura entre waves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo menciona metricas internas del proceso de RL (recompensa de torneo, puntuacion JEV y estadisticas de coincidencia) y evaluaciones canario `16 x 8` en los nodos clave, sin proporcionar los valores numericos concretos en la informacion suministrada.

## Requisitos de hardware

- El modelo base `Qwen/Qwen4-35B-A3B` necesita una estimacion de VRAM no disponible en la informacion proporcionada; a 35.000 millones de parametros totales en BF16 supondria del orden de 70 GB solo en pesos, por lo que el despliegue en consumer GPU requiere cuantizacion.
- El repositorio de checkpoints ocupa 33,9 GB, pero no es directamente inferible: hay que fusionar secuencialmente el SFT y el LoRA del wave sobre el modelo base antes de inferir.
- Versiones cuantizadas disponibles segun el autor: NVFP4 (`rewrite4-flash-in-brpo-nvfp4`), GGUF Q4_K_M (`rewrite4-flash-in-brpo-q4km`) y GGUF Q3_K_M (`rewrite4-flash-in-brpo-q3km`), pensadas para despliegue directo.
- GPU recomendadas: no disponibles de forma explicita; por el uso de NVFP4, es plausible que la version cuantizada requiera GPUs con soporte FP4, aunque el dato no esta en la informacion proporcionada.
- Opciones de despliegue: el LoRA de expertos se guarda en FP32 y requiere fusion manual; las versiones cuantizadas GGUF sugieren compatibilidad con llama.cpp, aunque el motor concreto no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | rewrite4-flash-brpo-round1-ckpt | Qwen4-35B-A3B (base) | rewrite4-flash-early-lora (SFT) | rewrite4-flash-in-brpo-nvfp4 / q4km (despliegue) |
|---|---|---|---|---|
| Tipo | Checkpoints incrementales LoRA de RL | Modelo base MoE | Checkpoint SFT congelado | Modelos cuantizados listos para desplegar |
| Parametros | 35B totales (A3B) en el base; LoRA no disponible | 35B totales, ~3B activos | LoRA sobre el mismo base | Mismo base en NVFP4 / GGUF |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Proposito | Reproduccion y analisis del RL | Modelo generativo general | Escritura/reescritura en chino | Inferencia directa |
| Licencia | Apache 2.0 | No disponible en la fuente | No disponible en la fuente | No disponible en la fuente |
| Disponibilidad | Repositorio publico, 33,9 GB | Repositorio publico Qwen | Repositorio publico | Repositorio publico |

No se han encontrado modelos comparables de terceros en la informacion proporcionada con datos suficientes para una comparativa tecnica real; la comparativa anterior se limita a componentes del propio proyecto rewrite4-flash.

## Limitaciones y advertencias

- Es un repositorio de checkpoints de investigacion, no un modelo listo para produccion: la propia model card recomienda usar los modelos cuantizados del repositorio de despliegue.
- Requiere fusion manual en dos pasos (SFT y LoRA incremental) sobre `Qwen/Qwen4-35B-A3B`; usar un `wave_XXX` sin aplicar el SFT previo produce pesos incorrectos.
- Idioma declarado unicamente chino; el comportamiento en castellano u otros idiomas no esta documentado.
- Uso declarado solo para investigacion; la model card pide no emplearlo para generacion ilegal o inapropiada.
- Riesgo de alucinacion y sesgos: no hay advertencias explicitas ni evaluaciones publicadas en la informacion suministrada.
- Repositorio sin descargas ni likes en el momento de la consulta; pueden existir diferencias de comportamiento entre waves no documentadas.
- La informacion del fichero de merge indica un escalado de 2.0 para el SFT y "segun configuracion" para el LoRA incremental; un escalado incorrecto produce degradaciones silenciosas.
- No se ofrecen datos de latencia, throughput, contexto maximo ni evaluacion de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
- Coleccion de checkpoints intermedios de rewrite4-flash (recomendado para despliegue): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Modelo juez GRM: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Checkpoint SFT early LoRA: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Version NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Version GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Version GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
