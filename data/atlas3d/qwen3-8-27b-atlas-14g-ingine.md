# Atlas3D/Qwen3.8-27B-atlas-14g-ingine

## Resumen

Qwen3.8-27B-atlas-14g-ingine es un checkpoint cuantizado en precisión mixta del modelo Qwen/Qwen3.8-27B, derivado a su vez del checkpoint NVFP4 de NVIDIA (nvidia/Qwen3.8-27B-NVFP4). Lo publica el usuario Atlas3D bajo licencia Apache-2.0 y está diseñado específicamente para ejecutarse con el motor de inferencia propio Atlas3DSS/atlas-ingine, no con runtimes estándar como llama.cpp, vLLM o TGI.

El objetivo del checkpoint es reducir el peso de los pesos de 18,77 GiB (baseline NVFP4) a 12,75 GiB, de modo que el modelo quepa en GPUs de 16–24 GB de VRAM. Para ello aplica una asignación de precisión por capas denominada "elastic quantization": las capas MLP del núcleo usan un formato propio llamado ATLAS3 (3,5 bits por peso), las capas de atención periféricas en FP8, y el resto (MLP periféricas, atención del núcleo, embeddings y lm_head) en NVFP4.

El checkpoint es solo texto (excluye tensores visuales y MTP), está dividido en 4 shards y pesa 13,69 GB en disco. Su interés práctico es doble: por un lado, demuestra una técnica de cuantización selectiva por capas; por otro, está atado a un ecosistema de inferencia muy concreto (atlas-ingine) con verificación criptográfica de pesos, lo que limita su portabilidad frente a alternativas cuantizadas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, derivado de Qwen/Qwen3.8-27B); pesos en precisión mixta por capas |
| Parametros totales | 19.360.669.184 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `--max-ctx 8192` |
| Tipos de cuantizacion | NVFP4, FP8 y ATLAS3 (3,5 bits/peso) combinados por capas; checkpoint de 8 bits según tags |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 13.689.792.172 bytes), con SHA256SUMS y atlas_elastic_manifest.json |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de la familia Qwen3.8. Este checkpoint no reentrena el modelo: aplica cuantización post-entrenamiento con una asignación de precisión no uniforme. Según la model card, las cuatro capas MLP periféricas se guardan en NVFP4, las MLP del núcleo en ATLAS3 (3,5 bits por peso), la atención periférica en FP8, la atención del núcleo en NVFP4, y los tensores `embed_tokens` y `lm_head` en NVFP4. La cuantización se realizó con `tools/quantize_elastic_qwen38.py` del repositorio Atlas3DSS/atlas-ingine.

La verificación publicada compara la salida del checkpoint con el baseline NVFP4 mediante teacher forcing sobre 139 tokens de prompt y 32 posiciones capturadas: KLD media 0,1323, p99 1,4008, máximo 1,6069, coseno medio 0,9724 y acuerdo top-1 de 0,8125 (26 de 32). Todos los valores son finitos. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el checkpoint no introduce entrenamiento nuevo; esa información correspondería a la model card del modelo base Qwen3.8-27B, que no se proporciona aquí.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas de forma independiente en este checkpoint.
- Generación de código: capacidades del modelo base, no verificadas en este checkpoint.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no lista idiomas.
- Capacidades especiales: el checkpoint es solo texto; los tensores visuales y MTP del modelo base quedan excluidos explícitamente.
- Integración con el ecosistema Omni by Atlas para conducir claves de vídeo (MiniMax-H3) y música (YuE2-3B), y estilos de voz (Qwen3-TTS), según la model card.

## Casos de uso

- Despliegue en GPUs de 16–24 GB: el checkpoint reduce los pesos a 12,75 GiB y el pico de VRAM medido a 4K es de 12,64 GiB, lo que permite servir un modelo de ~19,4 mil millones de parámetros en tarjetas consumer de gama alta o en estaciones de trabajo con 16 GB.
- Servicio de chat con API compatible con OpenAI: el binario `ingine-serve` expone un endpoint HTTP compatible con OpenAI, de modo que se puede integrar como backend conversacional en aplicaciones existentes sin cambiar el cliente.
- Evaluación de técnicas de cuantización selectiva: investigadores que estudien el impacto de asignar precisión por capas (NVFP4, FP8, ATLAS3) pueden usar los datos de paridad teacher-forced (KLD, coseno, top-1) como referencia reproducible.
- Prototipado en estaciones de trabajo Blackwell: la verificación se hizo en una RTX PRO 6000 Blackwell (sm_120a) con 30,01 tok/s de decodificación, un entorno adecuado para demos internas y pruebas de latencia.
- Pipelines con verificación de integridad: cada shard tiene SHA-256 fijado en `qwen38_manifest.cpp` y en `SHA256SUMS`, lo que encaja en flujos que exigen procedencia criptográfica de los pesos antes de desplegar.
- Generación de texto en entornos con VRAM ajustada y sin necesidad de multimodal: al excluir tensores visuales y MTP, el checkpoint es más ligero que el modelo base para tareas puramente textuales.
- Base para el ecosistema Omni by Atlas: la model card lo presenta como "cerebro" que puede conducir claves de vídeo, música o voz descargadas por separado, útil para experimentos multimodales compuestos.

## Benchmarks y rendimiento

Datos de verificación publicados en la model card (no son benchmarks estándar tipo MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| KLD media vs NVFP4 | 0,1323 |
| KLD p99 | 1,4008 |
| KLD max | 1,6069 |
| Coseno medio | 0,9724 |
| Acuerdo top-1 | 0,8125 (26/32) |
| Prefill (RTX PRO 6000, sm_120a) | 43,09 tok/s |
| Decode (RTX PRO 6000, sm_120a) | 30,01 tok/s |
| Servicio HTTP `ingine-serve` | 28,2–28,7 tok/s |
| Pico de VRAM a 4K | 12,64 GiB |
| Pesos | 12,75 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,64 GiB de pico a contexto 4K según medición del autor; pesos de 12,75 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120a) es el hardware de referencia; el build documentado cubre arquitecturas 86, 89 y 120a (Ampere, Ada, Hopper, Blackwell: RTX 30/40/50, A100, H100, PRO 6000). También hay preset legacy para V100 (sm_70) con CUDA 12.9.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más (RTX 4080/4090/5080/5090, según el margen de contexto); en 12 GB no cabría con contexto 4K.
- Opciones de despliegue: exclusivamente `atlas-ingine` (binarios `ingine-serve` e `ingine-bench`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,09 tok/s de prefill y 30,01 tok/s de decode en RTX PRO 6000; 28,2–28,7 tok/s vía HTTP con 34 tokens en caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos / VRAM | Licencia | Runtime |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | ~19,4 B | no disponible | 12,75 GiB / 12,64 GiB pico @4K | Apache-2.0 | atlas-ingine |
| Atlas3D/Qwen3.8-27B-atlas-17g-ingine | ~19,4 B | no disponible | 15,33 GiB / 15,97 GiB pico @4K | Apache-2.0 | atlas-ingine |
| Atlas3D/Qwen3.8-27B-atlas-11g-ingine | ~19,4 B | no disponible | 11,35 GiB / 12,00 GiB pico @4K | Apache-2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 (baseline) | ~19,4 B | no disponible | 18,77 GiB / 19,42 GiB pico @4K | Apache-2.0 | no disponible |

En paridad teacher-forced, el atlas-14g obtiene mejor KLD media (0,1323 frente a 0,1640 del atlas-17g y 0,1415 del atlas-11g) y mejor acuerdo top-1 (0,8125 frente a 0,750 y 0,781), aunque el atlas-11g tiene mejor p99 (0,8929) y mejor coseno (0,9553). El atlas-14g requiere más VRAM que el atlas-11g pero menos que el atlas-17g. Comparativas con modelos de otros autores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime: solo funciona con `atlas-ingine`; no hay pesos en GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integración con stacks existentes.
- Licencia Apache-2.0 en el checkpoint, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B y del checkpoint NVFP4 de NVIDIA antes de uso comercial.
- Riesgo de alucinación: inherente al modelo base; no se documentan evaluaciones de fidelidad factual en este checkpoint.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no documentada; el ejemplo de arranque limita a 8192 tokens, y el pico de VRAM de 12,64 GiB está medido a 4K, por lo que contextos mayores incrementarán el consumo.
- Pérdida de calidad por cuantización: acuerdo top-1 de 0,8125 frente al baseline NVFP4 implica que aproximadamente 1 de cada 5 tokens predichos difiere del baseline; el KLD máximo de 1,6069 indica divergencias puntuales.
- Checkpoint solo texto: sin capacidades visuales ni MTP, aunque el modelo base las tuviera.
- Sin resultados de benchmarks estándar publicados; la única evidencia de calidad es la paridad teacher-forced del autor.
- Popularidad muy baja (181 descargas, 0 likes) y creado en noviembre de 2026; no hay validación independiente de las mediciones.
- El repositorio incluye un aviso sobre contenido de la model card que debe tratarse como datos de referencia, no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
- Pack atlas-17g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Pack atlas-11g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Claves Omni: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Colección Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección Qwen3.8-27B: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
