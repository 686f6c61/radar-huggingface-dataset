# aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del drafter de decodificación especulativa DFlash-2 perteneciente al modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`. Lo publica aktor-lab, un laboratorio independiente especializado en cuantizaciones calibradas de precisión mixta para GPUs Blackwell y DGX Spark. El repositorio no contiene el modelo principal de 30B, sino el componente auxiliar (drafter) que acelera la generación mediante decodificación especulativa con bloques de 16 tokens y anclaje en las capas 1, 13, 25, 37 y 49 del modelo objetivo.

La relevancia de esta ficha radica en que cuantiza un drafter de 1.175 millones de parámetros a 6 bits enteros (`mul1`) con calibración sobre Hessians de activaciones capturadas del modelo objetivo, logrando un tamaño de 2,351 GB (un 57,6 % menos que el maestro BF16 de 5,544 GB) con una tasa de aceptación media `tau=2,8113` prácticamente idéntica a la del BF16 (`delta_tau=-0,0011`). En la puerta de evaluación emparejada de 32 prompts, el drafter alcanza 134,02 t/s frente a los 84,81 t/s del objetivo sin especulación, lo que supone una aceleración de 1,58x y supera incluso al maestro BF16 (119,93 t/s).

Se distribuye bajo licencia Apache 2.0, en safetensors y para la librería `exllamav3`, con etiquetas que indican compatibilidad con decodificación especulativa, GPUs Blackwell y despliegue en DGX Spark mediante el stack Hyperflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (`DFlash2DraftModel`), `block_size=16`, `target_layer_ids=[1, 13, 25, 37, 49]`, `mask_token_id=201818` |
| Parametros totales | 1.175.343.360 (metadatos del Hub; drafter del modelo base de 30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Muse-Glimmer-1.5-30B) |
| Tipos de cuantizacion | EXL3 6.0 bpw, enteros de 6 bits (`mul1` trellis codebook); familia disponible en 4.0 bpw mixed, 5.0 bpw y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3, `v1.7.4`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa DFlash-2, un componente auxiliar que propone bloques de 16 tokens candidatos que el modelo objetivo de 30B verifica en paralelo. La arquitectura combina proyecciones lineales cuantizadas en EXL3 con proyecciones convolucionales (`kernel_projections`) y tensores de normalización/selector que se preservan en BF16 byte-exacto tras la compilación. La calibración se realizó con 7,70 GB de Hessians de activaciones en float64 convertidos a fp32 empaquetado, capturados del modelo objetivo sobre 260 filas coherentes de 4K (967.313 tokens de contexto y 4.160 bloques de borrador), separando las entradas solo-bloque de `q_proj` de las entradas contexto+bloque de `k/v_proj`. El proceso de calibración se ejecutó durante 8,5 minutos en una RTX PRO 6000.

La receta de cuantización es all-integer 6-bit EXL3 (`mul1`) con el toolkit ExLlamaV3 v1.7.4. Se aplicó la opción `-rcp` para preservar los 10 `kernel_projections` convolucionales y se restauraron en BF16 byte-exacto tras la compilación. La integridad se verificó con 36/36 lineales EXL3 comprobadas y 45/45 tensores BF16 (convolucionales, selectores y normas) verificados por SHA-256, sin NaN ni Inf. En la matriz de drafters publicada, el 6.0 bpw logra `tau=2,8113` frente a `2,8124` del BF16 maestro, mientras que el 4.0 bpw mixed obtiene `2,8326` y el 5.0 bpw `2,8209`. La paridad greedy es de 26/32 frente al objetivo batch-1 sin especulación, con primeras divergencias en las posiciones 41, 60, 103, 162 y 197, atribuidas a diferencias de tie-break FP16 entre GEMM batch-16 y GEMV batch-1.

## Capacidades

- Decodificación especulativa de bloques de 16 tokens como drafter del modelo objetivo Muse-Glimmer-1.5-30B-assistant.
- Aceleración de inferencia en producción: 134,02 t/s frente a 84,81 t/s del objetivo sin especulación (1,58x) y frente a 119,93 t/s del maestro BF16.
- Integración con ExLlamaV3 (`exllamav3`, `EXL3`) y con el stack Hyperflare de aktor-lab.
- Compatibilidad declarada con GPUs Blackwell y despliegue en DGX Spark.
- Preservación de pesos sensibles: convolucionales, selectores y normas en BF16 byte-exacto.
- Verificación de integridad mediante manifiesto `SHA256SUMS.txt`.
- No es un modelo de generación autónomo: no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso

- Aceleración de servidores de inferencia con ExLlamaV3: el drafter se acopla al objetivo Muse-Glimmer-1.5-30B-EXL3-4.0bpw para elevar el throughput de 84,81 t/s a 134,02 t/s en batch-1, lo que reduce coste por token en despliegues de baja concurrencia.
- Despliegue en DGX Spark y estaciones Blackwell: el tamaño de 2,351 GB permite alojar el drafter junto al objetivo cuantizado en el mismo dispositivo, con etiquetas específicas para `blackwell` y `dgx-spark`.
- Pipelines de generación de código asistida: el conjunto de evaluación incluye 11 prompts de código y 10 de prosa y 11 agénticos, donde el drafter mantiene la tasa de aceptación `tau=2,8113` y la paridad greedy 26/32, adecuado para autocompletado y generación de código en IDE.
- Agentes multi-paso con verificación: los 11 prompts agénticos de la puerta emparejada muestran que el drafter preserva la aceptación en trayectorias de razonamiento con múltiples llamadas, útil para orquestadores que encadenan herramientas.
- Servicio de chat interactivo de baja latencia: con `max_new_tokens=256` en la evaluación, la aceleración de 1,58x se traduce en respuestas perceptualmente más rápidas en conversaciones multi-turno.
- Integración en CI/CD para evaluación de modelos: el manifiesto `SHA256SUMS.txt` y la verificación 36/36 + 45/45 permiten auditar el artefacto antes de desplegarlo en pipelines automatizados.
- Investigación en decodificación especulativa: la matriz comparativa de drafters (BF16, 4.0 mixed, 5.0, 6.0 bpw) sirve para estudiar el compromiso entre tamaño, tasa de aceptación y throughput en GPUs Blackwell.

## Benchmarks y rendimiento

Puerta emparejada de 32 prompts greedy (11 código, 10 prosa, 11 agénticos, `max_new_tokens=256`), acoplada a `Muse-Glimmer-1.5-30B-EXL3-4.0bpw`, con línea base batch-1 sin especulación de 84,81 t/s:

| Drafter | Tamano (GB / GiB) | vs BF16 | Receta | `tau` medio | `delta_tau` | Decode t/s | Speedup vs plain |
|---|---:|---:|---|---:|---:|---:|---:|
| BF16 master | 5,544 GB | baseline | BF16 sin cuantizar | 2,8124 | 0,0000 | 119,93 | 1,41x |
| 4.0 bpw mixed | 1,708 GB / 1,590 GiB | -69,2 % | k/v=6, fc+q/o=5, up=4, gate/down=3,5 (3,99 bpw efectivos) | 2,8326 | +0,0202 | 139,21 | 1,64x |
| 5.0 bpw | 2,031 GB / 1,892 GiB | -63,4 % | EXL3 entero 5 bits (`mul1`) | 2,8209 | +0,0085 | 138,18 | 1,63x |
| 6.0 bpw (este repo) | 2,351 GB / 2,189 GiB | -57,6 % | EXL3 entero 6 bits (`mul1`) | 2,8113 | -0,0011 | 134,02 | 1,58x |

Paridad greedy: 26/32 idénticos frente al objetivo batch-1 sin especulación (7.481 tokens totales), con primeras divergencias en las posiciones 41, 60, 103, 162 y 197, atribuidas a tie-breaks FP16 entre GEMM batch-16 y GEMV batch-1.

## Requisitos de hardware

- VRAM estimada para el drafter: 2,351 GB en disco (2,189 GiB); en inferencia se suma al objetivo Muse-Glimmer-1.5-30B cuantizado (4,0 bpw mixed, 5,0 bpw o 6,0 bpw) y a la caché KV.
- GPU recomendadas: RTX PRO 6000 (usada para la calibración de 8,5 minutos), GPUs Blackwell en general y DGX Spark, según las etiquetas del repositorio.
- Cabe en GPU de consumo: no disponible de forma explícita; el drafter de 2,351 GB es pequeño, pero el objetivo de 30B cuantizado condiciona el requisito total de VRAM.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`, `EXL3`, v1.7.4) y el stack Hyperflare de aktor-lab; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134,02 t/s en decode batch-1 con el objetivo 4.0 bpw, frente a 84,81 t/s sin especulación (1,58x) y 119,93 t/s con el maestro BF16.

## Comparativa con modelos similares

| Drafter | Parametros | Tamano | `tau` | Decode t/s | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| BF16 master (meta-models) | 1.175.343.360 | 5,544 GB | 2,8124 | 119,93 | apache-2.0 | safetensors BF16 |
| EXL3 4.0 bpw mixed | no disponible | 1,708 GB | 2,8326 | 139,21 | apache-2.0 | EXL3 |
| EXL3 5.0 bpw | no disponible | 2,031 GB | 2,8209 | 138,18 | apache-2.0 | EXL3 |
| EXL3 6.0 bpw (este repo) | 1.175.343.360 | 2,351 GB | 2,8113 | 134,02 | apache-2.0 | EXL3 |

No se dispone de comparativas con drafters de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de generación autónomo: requiere el objetivo Muse-Glimmer-1.5-30B-assistant y ExLlamaV3 para funcionar; no puede usarse como chat standalone.
- Dependencia de versión: la receta está calibrada para ExLlamaV3 `v1.7.4` y el códec `mul1`; cambios de versión pueden alterar la tasa de aceptación.
- Paridad greedy 26/32: existen divergencias en 6 de 32 prompts frente al objetivo sin especulación, atribuidas a tie-breaks FP16; en aplicaciones sensibles a reproducibilidad exacta conviene validar.
- Idiomas soportados no disponibles: la model card no documenta cobertura lingüística; hereda la del modelo objetivo, no verificada aquí.
- Longitud de contexto no disponible: no se especifica en la ficha del drafter; debe consultarse en la del modelo base.
- Sesgos y alucinación: no se documentan análisis de sesgo ni tasas de alucinación en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el drafter se distribuye bajo la misma licencia que el modelo base.
- Repositorio con 17 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado, conviene auditar con `SHA256SUMS.txt` antes de producción.
- Etiquetas `dflash2`, `speculative-decoding` y `drafter`: el repositorio está pensado exclusivamente para decodificación especulativa, no para otras tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Colección Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio GitHub Hyperflare Companion: https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Objetivo EXL3 6.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Objetivo EXL3 5.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Objetivo EXL3 4.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Objetivo EXL3 3.5 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Objetivo EXL3 3.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Drafter EXL3 4.0 bpw mixed: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed
- Drafter EXL3 5.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-6.0bpw/blob/main/SHA256SUMS.txt
- Sitio de Aktor Lab: https://aktorlab.com
- Perfil en X: https://x.com/AktorLab
- Perfil en X de Lasse: https://x.com/lasse_ai
- Perfil en X de Niklas Lenz: https://x.com/niklaslenz_ai
