# Atlas3D/Qwen3.8-27B-Longbook27-gearbox-slots

## Resumen

Qwen3.8-27B-Longbook27-gearbox-slots es un conjunto de artefactos de investigación publicados por Atlas3D sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo completo ni un checkpoint listo para producción: el repositorio contiene únicamente tres ficheros `slots.safetensors` (uno por cada conjunto de slots: `train_v2`, `train_v3` y `blend_a0.5`) que sustituyen los tensores de los mixers Gated DeltaNet en las capas 3, 7, 11, ..., 63 (16 capas, 9 tensores bf16 por capa, 144 tensores y 3,71 GB por checkpoint). El objetivo declarado es explorar la sustitución de atención completa por atención lineal (Gated DeltaNet) con un mecanismo de "gears" (marchas) que permite conmutar entre mixers entrenados de forma independiente.

El autor es explícito en la model card: ninguno de los tres checkpoints supera la regla de "ship" pre-registrada (`SHIP: NO`), de modo que se presentan como artefactos de investigación y no como reemplazos directos de la atención completa de Qwen/Qwen3.8-27B. Las mediciones publicadas se limitan a prefill con marcha fija sobre una base des-cuantizada NVFP4/FP8, con LoRA desactivado en la mayoría de los casos, y no cubren decodificación autorregresiva, caché de estado recurrente, conmutación dinámica a mitad de secuencia ni latencia real.

La relevancia de este repositorio es metodológica: documenta con condiciones de falsación binarias qué afirmaciones se sostienen y cuáles han sido refutadas, incluyendo la degradación de recuperación de largo alcance al entrenar solo con NMSE y coseno (stage-A'). Es un caso de estudio sobre entrenamiento de mixers lineales y sobre cómo reportar resultados negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con mixers Gated DeltaNet (atención lineal) en capas 3, 7, 11, ..., 63 sobre el modelo base Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (el repositorio solo contiene slots: 144 tensores bf16, 3,71 GB por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible en el repositorio; las mediciones se hicieron sobre base des-cuantizada NVFP4/FP8 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (slots parciales, no pesos completos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino slots de mixers Gated DeltaNet que reemplazan los tensores correspondientes en 16 capas del modelo base Qwen/Qwen3.8-27B. La idea subyacente es un esquema de "gearbox": mantener varios conjuntos de mixers entrenados de forma independiente y poder conmutar entre ellos en tiempo de ejecución, potencialmente con estado recurrente "caliente". El autor reconoce que la literatura revisada no muestra trabajos previos sobre conmutación en tiempo de ejecución entre dos mixers entrenados por separado con estado cálido, y califica la confianza de esa búsqueda como moderada.

El entrenamiento se organiza en fases. La fase stage-A' entrena los 16 mixers D con una pérdida `nmse + 0.1·cos` sobre seis fuentes públicas (chat, código, Wikipedia, etc.) usando los datasets HuggingFaceH4/ultrachat_200k, OpenAssistant/oasst2, open-r1/OpenR1-Math-220k, nvidia/OpenCodeReasoning y wikimedia/wikipedia. Los resultados reportados muestran que el NMSE medio de validación baja de 0,806 (v2 paso 0) a 0,349 (v2 paso 1000) y 0,292 (v3 paso 2000), y el coseno medio en chat no guiado sube de 0,42 a 0,79 y 0,82. Sin embargo, el propio autor refuta la hipótesis de que ese ajuste preserve la recuperación de largo alcance: en v3 las passkeys a 4k caen de 5/6 a 1/6 y el QA grounded a 8k en marcha 4 cae de 15/24 a 6/24, con KL del span de respuesta dorada subiendo de 0,41 a 0,81.

El conjunto `blend_a0.5` mezcla los slots de v1 con los reentrenados y es el único con ficheros de resumen (`SUMMARY.json`, `ship.txt`, `ship.json`), pero solo cubre las marchas 4 y 6 con LoRA desactivado. Las marchas 1, 2, 8, 12 y 16 y las ejecuciones con LoRA activado no están medidas para `blend_a0.5`. Tampoco se han medido precisión en bf16, decodificación autorregresiva, caché de estado recurrente, comportamiento con lotes con padding, conmutación dinámica a mitad de secuencia ni latencia, throughput o ahorro de VRAM.

## Capacidades

- Sustitución experimental de atención completa por mixers Gated DeltaNet en 16 capas del modelo base Qwen/Qwen3.8-27B.
- Conmutación entre conjuntos de slots ("gears") en prefill con marcha fija; la conmutación dinámica a mitad de secuencia no está medida.
- Evaluación de fidelidad paramétrica frente a la atención original mediante NMSE y coseno por slot.
- Evaluación de recuperación de largo alcance mediante passkeys (n=6 por longitud) y QA grounded a 8k.
- Soporte de LoRA (rank 32, reconstrucción por SVD truncada que captura 98,4-99,9 % de la energía por tensor), aunque las ejecuciones con LoRA activado no están medidas en `blend_a0.5`.
- Idiomas: inglés y japonés según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el repositorio no contiene un modelo completo que las exponga.

## Casos de uso

- Investigación sobre atención lineal en modelos híbridos: el repositorio permite reproducir el protocolo de evaluación de slots Gated DeltaNet sobre Qwen/Qwen3.8-27B y comparar NMSE, coseno y KL frente a la atención completa, siempre que se disponga del loader `gearbox.py` que no está incluido.
- Estudio de métodos de entrenamiento de mixers: los ficheros `train_v2/val.jsonl` y `train_v3/val.jsonl` documentan la evolución de NMSE y coseno por paso, útiles para analizar por qué la pérdida paramétrica no correlaciona con la recuperación de largo alcance.
- Auditoría de resultados negativos: la tabla de condiciones de falsación de la model card sirve como plantilla para reportar experimentos con criterios de "ship" pre-registrados y verificables con `SHA256SUMS`.
- Verificación de integridad de artefactos: `SHA256SUMS` permite comprobar que los tres `slots.safetensors`, los `val.jsonl` y los ficheros de resumen de `blend_a0.5` coinciden con lo publicado antes de reutilizarlos en experimentos.
- Comparación de esquemas de mezcla de slots: `blend_a0.5` frente a v1 en marchas 4 y 6 con LoRA desactivado, usando las métricas de KL por fuente (chat, código, wiki, marathon) y passkeys como referencia.
- Base para experimentos de conmutación en tiempo de ejecución: aunque no medida, la estructura de slots por marcha permite diseñar pruebas de down-shift y up-shift con estado recurrente cálido una vez se disponga del loader y de los scripts de entrenamiento, que no están en este repositorio.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks convencionales en la información disponible.

| Metrica | v2 paso 0 | v2 paso 1000 | v3 paso 2000 |
|---|---|---|---|
| NMSE medio de validación (6 fuentes) | 0,806 | 0,349 | 0,292 |
| Coseno medio en chat no guiado | 0,42 | 0,79 | 0,82 |

| Metrica (marcha 4, LoRA off) | v1 | blend_a0.5 |
|---|---|---|
| QA grounded 8k dev (aciertos) | 15/24 | 13/24 |
| Passkeys (n=6 por longitud) | 17/18 en E-LB1 gear-4; 9/18 en orden medido | igual o superior a v1 según el autor |
| KL drop vs v1 (chat, código, wiki) | referencia | -29,4 %, -21,8 %, -34,1 % (marcha 4); -30,5 %, -22,5 %, -35,1 % (marcha 6) |

| Metrica (marcha 6, LoRA off) | v1 | blend_a0.5 |
|---|---|---|
| QA grounded 8k dev (aciertos) | 11/24 | 10/24 |

La regla de ship exigía una reducción de KL de al menos el 40 % frente a v1 en marchas 4 y 6 sobre chat, código y Wikipedia, sin empeorar passkeys ni regresar ninguna fuente. Los seis controles de KL fallan, por lo que `blend_a0.5/ship.txt` registra `SHIP: NO`. En v3 las passkeys a 4k caen de 5/6 a 1/6 y el QA grounded a 8k en marcha 4 cae de 15/24 a 6/24.

## Requisitos de hardware

- VRAM para cargar los slots: 3,71 GB por checkpoint en bf16 (144 tensores), además de la VRAM necesaria para el modelo base Qwen/Qwen3.8-27B completo, que no se especifica en la información disponible.
- GPU recomendadas: no disponible. Las mediciones se realizaron sobre una base des-cuantizada NVFP4/FP8, lo que sugiere GPUs con soporte de esos formatos (por ejemplo, generaciones recientes de数据中心), pero el autor no detalla el hardware.
- Cabe en GPU de consumo: no disponible; depende del modelo base, no de los slots.
- Opciones de despliegue: no disponible. El loader `gearbox.py`, los scripts de entrenamiento y fusión y el test de humo en CPU (`test_gearbox.py`) no están incluidos en el repositorio, por lo que no se puede ejecutar el modelo solo con este repositorio.
- Latencia y throughput: no medidas. El autor indica explícitamente que no puede afirmar ahorros de latencia, throughput ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Longbook27-gearbox-slots (este) | Slots de 3,71 GB sobre base 27B | No disponible | SHIP: NO; métricas internas de NMSE, coseno, KL y passkeys | Apache 2.0 | Repositorio HF con slots y logs, sin loader |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | No disponible | Referencia de atención completa | No disponible en la información | Modelo base en HF |
| Mixers Gated DeltaNet de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otros modelos híbridos con atención lineal como Mamba-2 o RWKV); la información proporcionada no incluye esos modelos.

## Limitaciones y advertencias

- Ninguno de los tres checkpoints es apto para producción: todos fallan la regla de ship pre-registrada (`SHIP: NO`). Son artefactos de investigación, no reemplazos directos de la atención completa de Qwen/Qwen3.8-27B.
- No se han medido precisión en bf16, decodificación autorregresiva, caché de estado recurrente, comportamiento con lotes con padding, conmutación dinámica down-shift/up-shift ni latencia, throughput o ahorro de VRAM.
- Las mediciones de `blend_a0.5` solo cubren marchas 4 y 6 con LoRA desactivado; las marchas 1, 2, 8, 12 y 16 y las ejecuciones con LoRA activado no están medidas.
- Las mediciones de QA grounded cubren solo 24 ítems del split `dev` de 8k con teacher forcing; no cubren los splits de 16k/64k, el split `release` de 594 ítems ni generación libre.
- Los recuentos de passkeys usan n=6 por longitud y existe una discrepancia sin reconciliar entre las passkeys de E-LB1 marcha 4 con LoRA off (17/18) y las medidas en orden (5/6, 3/6, 1/6 = 9/18).
- El repositorio no incluye el loader `gearbox.py`, los scripts de entrenamiento y fusión, el test de humo en CPU, las escaleras de ship de v2/v3, los logs de fusión por capa, el dataset de grounded QA ni las notas de experimentos; no se puede re-ejecutar nada solo con este repositorio.
- La hipótesis de asignación de estado que explica por qué el entrenamiento stage-A' con NMSE degrada la recuperación de copia de largo alcance mientras mejora la fidelidad paramétrica no está probada.
- La búsqueda de trabajos previos sobre conmutación en tiempo de ejecución entre dos mixers entrenados por separado con estado cálido tiene confianza moderada y no descarta literatura no encontrada.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de cualquier uso comercial.
- Los idiomas soportados declarados son inglés y japonés; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al no haber mediciones de generación libre, no se puede caracterizar el comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Longbook27-gearbox-slots
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset open-r1/OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset nvidia/OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
