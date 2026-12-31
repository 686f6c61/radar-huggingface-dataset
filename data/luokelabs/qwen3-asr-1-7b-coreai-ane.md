# luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una adaptación experimental del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Qwen, publicada por Luoke Labs, que ejecuta el pipeline completo de audio a texto sobre la Apple Neural Engine (ANE) mediante el framework Core AI en macOS 27 e iOS 27. El objetivo es la inferencia totalmente en dispositivo (on-device) con bajo consumo energético y sin depender de la GPU ni de servicios en la nube.

La versión v2 (diciembre de 2026) sustituye el codificador Core ML de la v1 por un paquete Core AI (`e17m.aimodel`) de 219 MB, cuantiza el decodificador con GPTQ de 4 bits en LUT por cada 8 filas y mantiene `k_proj` y `down_proj` en INT8 por canal con escalado estático `/128`–`*128` para gestionar las activaciones masivas de Qwen3. El repositorio ocupa 3,9 GB e incluye codificador, decodificador en cuatro chunks, cabeza LM en cuatro partes y tabla de embeddings FP16.

Es relevante ahora porque demuestra que un modelo ASR de 1,7B parámetros puede superar en velocidad y eficiencia energética a la ejecución en GPU (MLX) en Apple Silicon, con la GPU prácticamente inactiva (cerca de 0 W) y capacidad de seguir transcribiendo con la pantalla bloqueada. Se trata de una publicación de investigación sin garantías de soporte ni integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (codificador de audio + decodificador de texto); codificador de 24 capas con ventana de 8 s y salida de 104 tokens; decodificador en 4 chunks de 7 capas |
| Parametros totales | 1.7B (modelo base Qwen/Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | KV fija de 512 tokens en el decodificador |
| Tipos de cuantizacion | Encoder: pesos LUT mixtos 4/6/8 bits. Decoder: GPTQ 4-bit LUT cada 8 filas + `k_proj` y `down_proj` INT8 por canal; embeddings en FP16 |
| Idiomas soportados | zh, en (calibración v2 con chino, inglés y mezcla; el README reporta además resultados de coreano y japonés en iPhone) |
| Licencia | apache-2.0 |
| Formato de pesos | Core AI (`e17m.aimodel`, `chunk0`–`chunk3.aimodel`, `head.aimodel`), `embed.f16`, `build.json`; el revision `v1` incluye encoder Core ML `e17m.mlmodelc` |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una conversión cuantizada del Qwen3-ASR-1.7B original. El codificador de audio procesa ventanas de 8 segundos y produce 104 tokens enmascarados; para evitar el error de GELU en la ANE, la GELU se reescribe como una aproximación sigmoidea. Los pesos del codificador usan LUT mixtas de 4, 6 y 8 bits.

El decodificador se divide en cuatro chunks (`chunk0`–`chunk3`) de 7 capas cada uno con una única entrada `p64`, manteniendo la caché KV en el host (512 tokens). Se aplica GPTQ de 4 bits con LUT por cada 8 filas, `k_proj` y `down_proj` en INT8 por canal, y escalado estático `/128`–`*128` para evitar desbordamientos por las activaciones masivas de Qwen3. La cabeza LM se parte en cuatro piezas con entradas `v1` y `v64`. El sistema incluye decodificación especulativa con draft verification y reutilización entre borradores (cross-draft reuse). La normalización usa `amax + 1e-3` para permitir la compilación `coreai-build` anticipada para ANE.

No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto (ASR) en chino e inglés, incluidas grabaciones mixtas chino-inglés.
- Ventana de audio de 8 segundos por el codificador, con soporte de streaming y dictado continuo.
- Decodificación especulativa con verificación de borrador y reutilización entre borradores para reducir latencia.
- Ejecución completamente en dispositivo sobre ANE, con la GPU y la CPU casi inactivas.
- Funcionamiento en segundo plano con pantalla bloqueada en iOS (según el README, 21/21 clips exactos frente a la terminación por iOS en GPU).
- Gestión de lista de palabras clave (hot-words) y detección automática de idioma: en v2, 0 de 78 clips respondidos con idioma "None", frente a 30 en v1.
- Caché KV fijada en 512 tokens en el host.

## Casos de uso

- Dictado continuo en macOS: el pipeline procesa ventanas de 8 segundos sobre ANE con 79 ms de p50 y 107 ms de p90 en un Mac mini M6, adecuado para sustituir un dictado en el sistema operativo sin cargar la GPU.
- Transcripción en segundo plano en iPhone: el README reporta que el modelo sigue ejecutándose con la pantalla bloqueada mientras la ejecución en GPU es terminada por iOS a los ~15 s, lo que habilita notas de voz y grabaciones prolongadas.
- Aplicaciones de accesibilidad en dispositivo: dictado sin conexión con 95,37% de precisión en chino en 300 clips en iPhone y consumo de ~3,0 J por grabación.
- Asistentes y agentes locales en iOS/macOS: integración del ASR en un pipeline de voz a texto dentro de apps Swift con el runtime de referencia de roundtable-demo, sin enviar audio a la nube.
- Investigación sobre inferencia en ANE: repositorio de referencia (build.json, configs, scripts) para medir latencia, energía y precisión de kernels Core AI frente a MLX.
- Transcripción de audio en tiempo real con latencia de primer token: 75 ms de TTFT en iPhone 17 Pro Max, adecuado para interfaces de voz interactivas.
- Evaluación de cuantización: los datos comparativos v1/v2 permiten estudiar el impacto de INT8 en `k_proj` y de la calibración multilingüe sobre la precisión (95,46% a 95,37% en chino en iPhone).

## Benchmarks y rendimiento

Los datos siguientes provienen del README; la latencia, la energía y la comparación con GPU corresponden a la v1. En v2, en un M6, se obtiene un 95,40% sobre los mismos 300 ítems.

Mac mini (M6, 32 GB, macOS 27.0.1), 300 ítems de voz real:

| Config | Memoria residente | Precisión 300 ítems | AISHELL / CV / ASCEND | p50 / p90 final |
|---|---:|---:|---|---:|
| GPU MLX 8-bit (+ draft) | 3,0–3,5 GB | 95,57% | 98,86 / 92,64 / 92,20% | 146 / 193 ms (AISHELL silencioso) |
| ANE Core AI INT8 (+ draft + reuse) | ≈2,7 GB | 95,46% | 98,77 / 92,45 / 92,20% | 79 / 107 ms (AISHELL silencioso) |
| ANE Core AI 4-bit + `down_proj` INT8 (v1) | ≈2,1 GB | 95,35% | 98,82 / 92,38 / 91,56% | 70 / 131 ms (300 ítems) |

Energía y velocidad en M6: ANE es ~1,8× más rápido que MLX GPU + draft en dictado streaming de AISHELL (79 frente a 146 ms de p50 final), con un 63% menos de energía por dictado en locuciones de 5 s (10,8 frente a 29,2 J) y un 56% menos en locuciones de 24 s (93 frente a 210 J).

iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.2.1), 21 clips de voz real sin draft:

| Métrica (mediana) | ANE (Core AI, v1) | GPU (MLX Swift) | GPU (Core AI / MPSGraph) |
|---|---:|---:|---:|
| Codificador (8 s) / Prefill | 20 ms / 54 ms | 30 ms / 134 ms | 57 ms / 435 ms |
| TTFT | 75 ms | ≈165 ms | 490 ms |
| Velocidad de decodificación | 32 tok/s | 36 tok/s | 3,7 tok/s |
| Total por grabación (sin draft) | 378 ms | ≈530 ms | 3,2 s |
| Throttling sostenido | 33 → 36 ms (+9–10%, 3 min) | 27 → 35 ms (+28%, 1,5 min) | térmico serio en 1,5 min |
| Memoria de app / CPU | 1,8 GB / 0,05 cores | 1,6 GB / 0,40 cores | 2,8 GB / 0,45 cores |
| Energía neta por grabación | ≈3,0 J (6,7 W) | ≈5,1 J (9,0 W) | ≈26 J (5,8 W) |
| Recarga en caliente del decodificador | 0,36 s (26 s primera compilación) | 0,96 s | 15 s |

Precisión v2 en iPhone (300 clips): chino 95,37%; coreano 94,95%; japonés 90,71%. La diferencia en japonés procede de 75 clips, insuficiente para determinar si es real. En app memory en iPhone 17 Pro Max (solo reconocimiento de voz), v2 usa 1.384 MB frente a 1.816 MB en v1.

## Requisitos de hardware

- Requisito de plataforma: macOS 27 (Apple Silicon) o iOS 27 (A17 Pro o superior) con Core AI.
- Memoria: ≈2,1 GB residentes con el decoder 4-bit + `down_proj` INT8 en Mac mini M6; ≈2,7 GB con decoder INT8; 1,8 GB de memoria de app en iPhone 17 Pro Max (v1) y 1.384 MB en v2.
- No cabe en GPU de consumidor convencionales (NVIDIA/AMD): es una conversión específica para ANE y no es portable a otras plataformas con este formato.
- Opciones de despliegue: solo frameworks Core AI (ANE) o Core ML en la revisión v1; la primera carga compila los seis ficheros en el dispositivo (~1 minuto en iPhone 17 Pro Max; 26 s en M6 para el decodificador), con cargas posteriores sub-segundo.
- Latencia: p50/p90 de 70/131 ms en 300 ítems (M6) y 79/107 ms en AISHELL silencioso; TTFT de 75 ms en iPhone 17 Pro Max; 32 tok/s de decodificación en ANE frente a 36 tok/s en GPU MLX Swift.
- Energía: del orden de 3,0 J por grabación en iPhone y 10,8 J (5 s) / 93 J (24 s) por dictado en M6 con ANE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE (v2) | 1,7B (4-bit/INT8) | KV 512 tokens | 95,37% (chino, iPhone, 300 clips); 95,40% (M6) | Apache 2.0 | Hugging Face, solo Apple Silicon con Core AI |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-CoreAI-ANE v1 | 1,7B | KV 512 tokens | 95,46% (chino, iPhone) | Apache 2.0 | Revisión `v1` del mismo repo |
| Ejecución MLX GPU (8-bit) del mismo modelo | 1,7B | KV 512 tokens | 95,57% (M6) | Apache 2.0 | Soporte Core AI/MLX en Apple Silicon |

La comparación con otras alternativas ASR on-device (Whisper en ANE, por ejemplo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Publicación de investigación: el autor indica explícitamente que no está integrada en productos en producción y que no hay soporte ni garantía de actualizaciones.
- Capacidad KV fija de 512 tokens en `cai_q4m`: suficiente para locuciones cortas, insuficiente para transcripciones muy largas sin segmentar.
- La versión v2 no es compatible con el código de la v1: el nombre del paquete del codificador cambió y debe usarse `--revision v1` para cargar `e17m.mlmodelc`.
- Las métricas de latencia, energía y comparación con GPU no se han vuelto a medir para v2; proceden de la v1.
- La precisión en japonés se basa en 75 clips y la diferencia frente a v1 no es concluyente.
- Solo chino e inglés como idiomas declarados en la model card; el coreano y el japonés aparecen como mediciones puntuales, no como idiomas oficialmente cubiertos.
- Dependencia estricta de macOS 27 / iOS 27 y del framework Core AI; sin soporte directo en Linux, Windows ni GPUs de otros fabricantes.
- La cuantización a 4 bits y la aproximación sigmoidea de GELU pueden degradar la precisión en dominios acústicos no representados en la calibración.
- Riesgo de alucinación en audio muy ruidoso o con habla solapada: no se documentan mitigaciones específicas más allá del decodificador especulativo.
- Licencia Apache 2.0 del repositorio; la del modelo base Qwen3-ASR-1.7B es Apache 2.0 según los metadatos. Debe verificarse el cumplimiento de las condiciones de atribución en uso comercial del modelo base.

## Enlaces

- https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- https://github.com/luokelabs/luoke-research (LN-0008)
- https://github.com/luokelabs/roundtable-demo
