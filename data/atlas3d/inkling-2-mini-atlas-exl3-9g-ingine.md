# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine

## Resumen

Inkling-2-Mini-atlas-exl3-9g-ingine es una cuantización agresiva del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por Atlas3D. El checkpoint original es un transformer de tipo mezcla de expertos (MoE) con arquitectura de bucles por capas (loop-tiered), 128 expertos enrutados y 8 expertos activos por token, diseñado para contexto de hasta 1.048.576 tokens y entrada image-text-to-text. Esta versión reduce el peso desde los pesos originales en NVFP4/MXFP8 hasta un esquema EXL3 de 2 y 3 bits por experto, con embeddings de entrada en q4_0 y caché KV cuantizada a 4 bits.

El interés de esta ficha radica en que el autor reporta cifras de despliegue muy ajustadas para hardware de consumo: 262K de contexto en 11,64 GiB y 1M en 18,62 GiB sobre una RTX 3090, con decodificación especulativa opcional mediante un cabezal MTP (multi-token prediction). No obstante, la propia model card reconoce que no incluye código de inferencia, arneses de benchmark ni registros de ejecución, y que las cifras son mediciones externas del autor no reproducibles desde el repositorio.

La relevancia actual es doble: por un lado, explora los límites prácticos de la cuantización sub-3-bit en modelos MoE multimodales; por otro, advierte de que los tensores EXL3 no son cargables por transformers, vLLM, llama.cpp ni modelopt estándar, lo que restringe su uso a un runtime propio (Atlas3DSS/atlas-ingine). La licencia es Apache 2.0, pero la viabilidad en producción depende de un ecosistema de herramientas muy específico y de validación independiente pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle por capas (loop-tiered), 128 expertos enrutados, 8 activos por token, atención híbrida (capas locales/SWA y capas de atención completa) |
| Parametros totales | 16.958.627.328 (≈16,96 mil millones) |
| Parametros activos | no disponible (el config declara 8 expertos por token, pero no se publica el recuento activo exacto) |
| Longitud de contexto | 1.048.576 tokens (1M), según `model_max_length` y `max_position_embeddings` |
| Tipos de cuantizacion | EXL3 2 y 3 bits en expertos, q4_0 en embeddings de entrada, bfloat16 en unembed y visión, caché KV en Q4 (`--kv-q4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards de modelo + `mtp.safetensors`), con metadatos `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 128 expertos enrutados y 8 activos por token, organizada en capas con un núcleo repetido tres veces (`core_start: 6`, `core_end: 18`, `num_passes: 3`) y un cabezal MTP para decodificación especulativa. La atención combina capas locales con ventana deslizante (SWA) y cuatro capas de atención completa (5, 11, 17 y 23), lo que permite un contexto declarado de 1M tokens. La componente multimodal se materializa en 422 tensores BF16 de visión y un pipeline image-text-to-text.

Esta variante de Atlas3D no reentrena: cuantiza los pesos del modelo base. Los expertos `w2_weight` de las 24 capas y los `w13_weight` de las cuatro capas de atención completa se almacenan en EXL3 de 3 bits; los `w13_weight` de las 20 capas locales/SWA se almacenan en EXL3 de 2 bits. El embedding de entrada pasa a q4_0 (U8, forma [201024, 1296]) y el unembed se mantiene en bfloat16. La model card reconoce que la asignación de precisión no respeta el escalado por niveles de bucle que describía una revisión anterior del README, lo que el propio autor marca como afirmación falsificada. No se documentan tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO para esta cuantización, y no se aportan métricas de pérdida de calidad frente al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think) heredado del modelo base.
- Comprensión de imágenes y respuesta image-text-to-text (422 tensores de visión en BF16).
- Decodificación especulativa mediante cabezal MTP (`--spec`, con umbral configurable, p. ej. 0,8).
- Recuperación en contexto largo: el autor reporta 9/9 en una prueba sintética de needle-in-a-haystack a 1M.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no evidenciado por artefactos del repositorio; la model card limita el alcance a la ejecución del runtime.

## Casos de uso

- Análisis de documentación técnica extensa: con 1M de contexto, el modelo puede ingerir manuales, especificaciones o repositorios completos y responder preguntas cruzadas, siempre que se ejecute con el runtime atlas-ingine y se valide la calidad real en tareas multi-hop.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o documentos escaneados, aunque la precisión tras la cuantización EXL3 no está medida.
- Asistente conversacional de contexto largo en estación de trabajo: con 262K en 11,64 GiB sobre RTX 3090, es viable mantener sesiones prolongadas con historial extenso en hardware de consumo.
- Prototipado de decodificación especulativa: el cabezal MTP y el flag `--spec` permiten experimentar con drafting especulativo; el autor reporta 394,7 tok/s en código sobre RTX PRO 6000 Blackwell.
- Investigación sobre cuantización sub-3-bit: sirve como caso de estudio de EXL3 2/3 bits en MoE, con layout por tensor documentado y hashes SHA256 para verificación de integridad.
- Evaluación de recuperación en contexto largo: útil para reproducir pruebas needle-in-a-haystack a 1M y comparar con el modelo original, aunque la card advierte que 9/9 sintético no mide razonamiento multi-hop.
- Despliegue en entornos con VRAM limitada: alternativa a los pesos NVFP4/MXFP8 originales cuando se dispone de una GPU NVIDIA CUDA compatible y se acepta la dependencia del runtime propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que no incluye comparaciones de precisión lingüística, de código, de razonamiento, de seguridad ni multimodales frente al modelo original.

Los únicos datos numéricos son mediciones de rendimiento y VRAM reportadas por el autor, no reproducibles desde el repositorio:

| Metrica | Valor reportado | Hardware |
|---|---|---|
| Contexto 262K, VRAM | 11,64 GiB | RTX 3090 |
| Contexto 1M, VRAM en ejecución | 17,70 GiB | RTX 3090 |
| Contexto 1M, VRAM con prefiller | 18,62 GiB | RTX 3090 |
| Throughput código (sin spec) | 112 tok/s | RTX 3090 |
| Throughput chat (sin spec) | 113–115 tok/s | RTX 3090 |
| Prefill a 1M | 673,2 tok/s | RTX 3090 |
| Decode a 1M | 29,23 tok/s | RTX 3090 |
| Throughput código con `--spec` | 394,7 tok/s | RTX PRO 6000 Blackwell |
| Throughput chat con `--spec` | 368,5 tok/s | RTX PRO 6000 Blackwell |
| Needle recall sintético a 1M | 9/9 | RTX 3090 |

## Requisitos de hardware

- VRAM estimada: 11,64 GiB para 262K de contexto y 17,70–18,62 GiB para 1M, según mediciones del autor en RTX 3090.
- GPU recomendadas: NVIDIA RTX 3090 para contexto largo en consumo; RTX PRO 6000 Blackwell para máximo throughput con decodificación especulativa. No se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) para 1M de contexto según el autor; en GPUs de 16 GB no hay datos y probablemente no quepa a 1M.
- Opciones de despliegue: exclusivamente el runtime Atlas3DSS/atlas-ingine, rama `feat/kvq4-elastic-9g`, commit `61bfecd` o posterior. No es cargable con transformers, vLLM, llama.cpp, Ollama, TGI ni modelopt estándar.
- Latencia y throughput: 112 tok/s en código y 113–115 tok/s en chat sobre RTX 3090; 394,7 y 368,5 tok/s respectivamente con `--spec` en RTX PRO 6000 Blackwell. Sin registros de ejecución incluidos en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini-atlas-exl3-9g-ingine (esta ficha) | 16,96B | 1M | EXL3 2/3 bits + q4_0 + KV Q4 | Apache 2.0 | Solo atlas-ingine |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | 1M (heredado) | NVFP4/MXFP8 | Apache 2.0 | Ecosistema estándar (presumiblemente) |
| Atlas3D/Inkling-2-Mini-Omni-Platos-Keys | no disponible | no disponible | no disponible | no disponible | Compatibilidad no evidenciada |
| satellitedown/inkling-2-mini-abliterated-ingine | no disponible | no disponible | no disponible | no disponible | Runtime ingine |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes. La comparación se limita a parámetros, contexto, licencia y vías de despliegue.

## Limitaciones y advertencias

- No hay benchmarks de calidad: se desconoce la pérdida real por EXL3 2/3 bits, q4_0 en embeddings y KV Q4 en lenguaje, código, razonamiento, seguridad y visión.
- El 9/9 de needle recall es sintético y no mide razonamiento multi-hop ni degradación por cuantización de expertos.
- Los tensores EXL3 y q4_0 no son cargables por transformers, vLLM, llama.cpp ni modelopt; el `config.json` conserva metadatos NVFP4 que generan etiquetas engañosas en el Hub (`modelopt`, `8-bit`).
- Dependencia de un runtime propietario y de una rama concreta (commit `61bfecd` o posterior) en GPUs NVIDIA CUDA.
- El archivo `NOTICE` está heredado de un repositorio distinto y describe una redistribución sin cambios que no se corresponde con esta cuantización; `SHA256SUMS` registra el hash de una revisión anterior del README.
- La asignación de precisión por niveles de bucle descrita en revisiones previas está marcada como falsificada por el propio autor.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica queda condicionada por la ausencia de validación independiente y por el soporte del runtime.
- No hay evidencia de artefactos de prueba que demuestren compatibilidad con Inkling-2-Mini-Omni-Platos-Keys.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine (rama `feat/kvq4-elastic-9g`)
- Repositorio relacionado: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Repositorio heredado citado en NOTICE: https://huggingface.co/satellitedown/inkling-2-mini-abliterated-ingine
