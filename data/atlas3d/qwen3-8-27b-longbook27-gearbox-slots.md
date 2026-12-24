# Atlas3D/Qwen3.8-27B-Longbook27-gearbox-slots

## Resumen

Atlas3D/Qwen3.8-27B-Longbook27-gearbox-slots es un repositorio de investigación publicado por Atlas3D bajo licencia Apache-2.0 que contiene pesos derivados de mezcladores (*mixers*) Gated DeltaNet para el modelo Qwen/Qwen3.8-27B. No es un modelo autónomo: son tres checkpoints en bf16 (`train_v2/slots.safetensors`, `train_v3/slots.safetensors` y `blend_a0.5/slots.safetensors`, 3,71 GB y 144 tensores cada uno) que ocupan las 16 capas de atención completa de Qwen3.8-27B (capas 3, 7, 11, ..., 63) y que se inicializan desde `summerAIO/Qwen3.8-27B-Longbook27-v2` y se destilan hacia `Qwen/Qwen3.8-27B`.

El objetivo declarado es probar la destilación por ranura en fase A' con pérdida `nmse + 0.1·cos` y el mezclado lineal de pesos (`0.5 × v1 + 0.5 × v3`) dentro de un *gearbox* en tiempo de ejecución que conmuta entre atención completa y DeltaNet. El autor publica explícitamente tanto los artefactos negativos como los que no superan la puerta de envío, algo poco habitual y relevante para quien investiga atención lineal y modelos híbridos de contexto largo.

El repositorio se publicó el 2 de noviembre de 2026, se actualizó el 20 de diciembre de 2026 y lleva 11,13 GB totales (10,36 GiB). A fecha de la ficha no registra descargas ni *likes*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcladores Gated DeltaNet (atención lineal) para 16 capas de atención completa de Qwen3.8-27B; modelo base transformer híbrido con slots de atención completa en capas 3, 7, 11, ..., 63 |
| Parametros totales | No disponible (solo se publican 144 tensores bf16 por checkpoint; el modelo base Qwen3.8-27B se descarga por separado) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se realizaron con secuencias de 8k tokens y *needles* de 4k y 8k |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en bf16; las evaluaciones usaron una base des-cuantizada NVFP4/FP8) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 copias de `slots.safetensors`, 144 tensores bf16 = 9 tensores × 16 capas, 3,71 GB cada una) |

## Arquitectura y entrenamiento

Los checkpoints contienen 16 módulos `Qwen3_5GatedDeltaNet` que sustituyen las capas de atención completa de Qwen3.8-27B. Cada ranura incluye 9 tensores: `linear_attn.{A_log, dt_bias, conv1d.weight, in_proj_qkv.weight, in_proj_z.weight, in_proj_a.weight, in_proj_b.weight, norm.weight, out_proj.weight}`. El autor documenta tres variantes: `v2` (1000 pasos de destilación desde `v1`), `v3` (2000 pasos adicionales desde `v2`, lr 1e-4, *warmup* 30, semilla 1102) y `blend_a0.5` (mezcla elemento a elemento `0.5 × v1 + 0.5 × v3`). La destilación en fase A' optimiza `nmse + 0.1·cos` hacia las salidas de atención no guiada de `Qwen/Qwen3.8-27B` sobre secuencias de 8k tokens.

Los datos de entrenamiento declarados suman 26 millones de tokens públicos: `HuggingFaceH4/ultrachat_200k` (MIT), `OpenAssistant/oasst2` (Apache-2.0), `open-r1/OpenR1-Math-220k` (Apache-2.0), `nvidia/OpenCodeReasoning` (CC-BY-4.0) y `wikimedia/wikipedia` (dump 20231101, en/ja, CC-BY-SA-3.0, excluyendo artículos de evaluación). No se documenta RLHF ni DPO. El autor indica que el LoRA de rango 32 de la fase B de Longbook, el cargador `gearbox.py`, los scripts de entrenamiento y mezcla y el conjunto de datos de QA fundamentado no se incluyen en el repositorio (viven en el repo privado `Atlas3DSS/neuropedia`, con SHA-256 fijado en `recipe_hashes.json`).

## Capacidades

- Los pesos son exclusivamente mezcladores: **no forman un modelo autónomo**, por lo que no tienen capacidades propias de generación hasta que se cargan en Qwen3.8-27B mediante un *runtime* personalizado o módulos `Qwen3_5GatedDeltaNet`.
- El autor las describe como una alternativa a la atención completa para capas seleccionadas, no como un modelo conversacional ni de razonamiento por sí solas.
- Soporte de *tool calling* y de agentes: no disponible en el repositorio.
- Capacidades multilingües: los idiomas declarados del repositorio son en y ja; las evaluaciones publicadas cubren chat, código y Wikipedia en esos idiomas, sin resultados de idiomas adicionales.
- No se documenta modo de pensamiento, visión, audio ni capacidades multimodales.

## Casos de uso

- **Investigación en atención lineal y modelos híbridos de contexto largo:** el caso de uso real es probar si los mezcladores Gated DeltaNet pueden sustituir capas de atención completa en Qwen3.8-27B y estudiar el compromiso entre KL y recuperación de información. Es adecuado porque el autor incluye checkpoints negativos y *logs* de validación, algo que permite replicar el diseño experimental sin partir de cero.
- **Evaluación de destilación por ranura:** las tres variantes (`v2`, `v3`, `blend_a0.5`) permiten comparar una destilación de 2000 pasos frente a una mezcla lineal de pesos, con la misma tubería de evaluación, para medir qué receta preserva mejor el comportamiento del profesor.
- **Estudio de un *gearbox* de conmutación atención/DeltaNet:** el autor propone un *runtime* que alterna entre atención completa y DeltaNet por capa; los checkpoints sirven para construir y validar ese cargador antes de medir velocidad o VRAM, que quedan pendientes.
- **Análisis de pérdida de recuperación de agujas:** los artefactos incluyen evaluaciones de *passkeys* (n=6 por longitud) y QA de 8k con 24 ítems; el repositorio sirve como material de diagnóstico para reproducir la caída de recuperación en `v2`/`v3` y la parcial recuperación de `blend_a0.5`.
- **Auditoría epistemológica de resultados de destilación:** siguiendo la sección de auditoría de la *model card*, el repositorio es útil como ejemplo metodológico de cómo documentar resultados negativos, *ship gates* pre-registrados y huecos de evaluación (latencia, VRAM y paridad frente a la base bf16 no medidas).
- **Banco de pruebas para pipelines de cuantización:** al tratarse de pesos bf16 aislados y verificables con `SHA256SUMS`, se pueden usar para validar procesos propios de descarga, verificación e integración en módulos `transformers` sin necesidad de un modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos numéricos publicados son métricas internas de destilación y de recuperación de contexto, y todos los checkpoints incumplen la puerta de envío:

| Metrica | Resultado publicado |
|---|---|
| Puerta `SHIP` (caída de KL ≥ 40 %) | Incumplida: `SHIP: NO` en los tres checkpoints |
| `blend_a0.5`, gear 4, chat | -29,4 % |
| `blend_a0.5`, gear 4, code | -21,8 % |
| `blend_a0.5`, gear 4, wiki | -34,1 % |
| `blend_a0.5`, gear 6, chat | -30,5 % |
| `blend_a0.5`, gear 6, code | -22,5 % |
| `blend_a0.5`, gear 6, wiki | -35,1 % |
| QA de 8k, split dev (n=24), gear 4 | `v3`: 6/24 (frente a 15/24 de referencia); `blend_a0.5`: 13/24 |
| KL del intervalo de respuesta (answer-span) | `v3` gear 4: 0,41 → 0,81 |
| Passkeys de 4k (n=6) | `v3` gear 4: 5/6 → 1/6 |
| NLL emparejada de respuestas, `blend_a0.5` | +0,08 ± 0,07 (n=24) |

## Requisitos de hardware

- **Almacenamiento obligatorio:** el repositorio completo ocupa 11,13 GB (10,36 GiB); cada checkpoint `slots.safetensors` individual ocupa 3,71 GB. Se necesita además una copia completa de `Qwen/Qwen3.8-27B` descargada aparte, cuyo tamaño no está indicado en la información disponible.
- **VRAM de inferencia:** no medida. El autor declara explícitamente que no se midió VRAM exacta, ni latencia, ni rendimiento.
- **GPU empleadas en la evaluación:** todas las evaluaciones corrieron sobre una base des-cuantizada NVFP4/FP8, con reconstrucción SVD truncada de rango 32 cuando el LoRA estaba activo, pero no se identifica el modelo de GPU.
- **Compatibilidad con GPU de consumo:** no disponible.
- **Opciones de despliegue:** requiere PyTorch + `transformers` (`Qwen3_5GatedDeltaNet`) + `safetensors` sobre Linux/GPU; no hay servidor de inferencia autónomo ni cargador incluido. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Alcance de ejecución medido:** solo prefill con *gear* fijo, sin caché de estado recurrente y exclusivamente con lotes de igual longitud sin *padding*. La decodificación autorregresiva con caché, la conmutación en tiempo de ejecución, los ahorros de tiempo por reloj y de VRAM y la paridad con la base bf16 no se midieron.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Longbook27-gearbox-slots | Pesos de mezcladores DeltaNet para slots, no autónomo; `SHIP: NO` | 144 tensores bf16 por checkpoint; no disponible | No disponible (eval 4k/8k) | Fallido en la puerta de envío, solo artefactos de investigación | Apache-2.0 |
| summerAIO/Qwen3.8-27B-Longbook27-v2 | Init `v1` de los slots DeltaNet | No disponible | No disponible | Inicialización de referencia | Apache-2.0 |
| Qwen/Qwen3.8-27B | Modelo base completo, transformer híbrido | No disponible | No disponible | Modelo publicado, objetivo del profesor | Apache-2.0 |
| Otros mezcladores DeltaNet de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **No es un modelo autónomo:** no puede usarse para inferencia directa; necesita un cargador *gearbox* personalizado (no incluido) o módulos `Qwen3_5GatedDeltaNet` configurados desde Qwen3.8-27B.
- **No es apto para producción:** los tres checkpoints fallan la puerta pre-registrada de caída de KL ≥ 40 % en los gears 4 y 6 (`SHIP: NO`).
- **Pérdida de recuperación de contexto largo en `v2`/`v3`:** QA de 8k cae de 15/24 a 6/24 y *passkeys* de 4k de 5/6 a 1/6. `blend_a0.5` recupera parte del rendimiento (13/24 en QA) a cambio de un menor ahorro de KL.
- **Cobertura limitada de la evaluación:** la escalera de `blend_a0.5` solo cubre los gears 4 y 6 con LoRA desactivado; la evaluación de QA usa 24 ítems forzados por profesor del split dev de 8k; los *passkeys* usan n=6 por longitud y hay un hueco sin reconciliar entre E-LB1 (17/18) y `v1` medido (9/18); el diagnóstico de asignación de estado es una hipótesis no comprobada.
- **Rendimiento sin medir:** no hay datos de latencia, throughput, VRAM ni paridad con la base bf16; las conclusiones sobre eficiencia no están respaldadas por medidas.
- **Alcance de ejecución restringido:** solo prefill con gear fijo, sin caché de estado recurrente y sin lotes de distinta longitud.
- **Idiomas limitados:** en y ja únicamente; no hay resultados para otras lenguas.
- **Sesgos y alucinaciones:** no se han evaluado ni documentado sesgos ni tasas de alucinación. Al ser pesos destilados sobre un modelo base heredan los sesgos de Qwen3.8-27B, pero no hay análisis publicado específico.
- **Licencia y subyacentes:** los pesos se publican bajo Apache-2.0, pero dependen de `Qwen/Qwen3.8-27B` y de `summerAIO/Qwen3.8-27B-Longbook27-v2`, ambos también Apache-2.0; los datasets de entrenamiento incluyen componentes CC-BY-4.0 y CC-BY-SA-3.0, cuyas condiciones de atribución conviene revisar antes de cualquier redistribución derivada.
- **Actividad nula:** el repositorio registra 0 descargas y 0 *likes* a 24 de diciembre de 2026, por lo que no hay validación comunitaria ni soporte activo conocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Longbook27-gearbox-slots
- Inicialización de los slots (v1): https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2
- Modelo base (objetivo de destilación): https://huggingface.co/Qwen/Qwen3.8-27B
- Commit del base citado en la model card: `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`
- Commit de la inicialización v1 citado en la model card: `46319430c16af66860b20f14986ad1032e991796`
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k , https://huggingface.co/datasets/OpenAssistant/oasst2 , https://huggingface.co/datasets/open-r1/OpenR1-Math-220k , https://huggingface.co/datasets/nvidia/OpenCodeReasoning , https://huggingface.co/datasets/wikimedia/wikipedia
- Repositorio privado con `gearbox.py` y scripts: `Atlas3DSS/neuropedia` (no accesible públicamente; hash fijado en `recipe_hashes.json`)
- Artículos del repositorio: `LONGBOOK-SHARE.png`, `val.jsonl`, `SHA256SUMS`, `recipe_hashes.json`
- Paper, blog o demo: no disponible
