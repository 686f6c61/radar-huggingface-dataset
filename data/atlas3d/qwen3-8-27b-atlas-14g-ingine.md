# Atlas3D/Qwen3.8-27B-atlas-14g-ingine

## Resumen

Qwen3.8-27B-atlas-14g-ingine es un checkpoint cuantizado de forma mixta del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D y empaquetado específicamente para su motor de inferencia propio, atlas-ingine. No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos con asignación de precisión por capas (cuantización elástica) que reduce el peso en disco a 13,69 GB (12,75 GiB) frente a los 18,77 GiB del checkpoint NVFP4 de referencia de NVIDIA. El objetivo declarado es hacer viable la inferencia de un modelo de aproximadamente 19.360 millones de parámetros en GPU de 16 a 24 GB de VRAM.

La particularidad técnica es la asignación selectiva de formatos: las capas MLP de frontera usan NVFP4, las MLP del núcleo usan ATLAS3 (3,5 bits por peso), las capas de atención de frontera usan FP8, las de atención del núcleo NVFP4, y los tensores de embedding y lm_head NVFP4. Es un checkpoint solo de texto: los tensores de visión y de predicción multi-token (mtp) han sido excluidos del paquete.

Su relevancia es fundamentalmente práctica: permite ejecutar un modelo de clase 27B en hardware de consumo o workstation de gama alta con un motor CUDA nativo, a cambio de una degradación medible pero acotada respecto al checkpoint NVFP4 de referencia (KLD medio de 0,1323 y acuerdo top-1 del 81,25 % en la verificación del autor). Es un artefacto de despliegue, no un modelo nuevo, y su utilidad está ligada al ecosistema atlas-ingine.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8, tag qwen3_5), checkpoint cuantizado de forma mixta |
| Parámetros totales | 19.360.669.184 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información; el ejemplo de arranque usa --max-ctx 8192 |
| Tipos de cuantización | Mixta: NVFP4, ATLAS3 (3,5 b/w), FP8; pack "atlas-14g" |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 13.689.792.172 bytes), manifiesto atlas_elastic_manifest.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen3.8 (etiquetado internamente como qwen3_5 en los tags). Sobre ese modelo, NVIDIA publicó un checkpoint NVFP4 de referencia y Atlas3D aplicó una cuantización elástica adicional mediante la herramienta tools/quantize_elastic_qwen38.py del repositorio atlas-ingine. La innovación no está en el entrenamiento, sino en la política de asignación de precisión: las capas periféricas (frontera) reciben formatos ligeramente más conservadores (FP8 en atención de frontera) y las capas centrales formatos más agresivos (ATLAS3 a 3,5 bits por peso en las MLP del núcleo), buscando minimizar el daño en la distribución de salida.

No se han publicado datos sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO en la información disponible, ya que corresponden al modelo base original y no se detallan en esta model card. El autor sí documenta la verificación de fidelidad mediante teacher forcing contra el checkpoint NVFP4 de NVIDIA sobre 139 tokens de prompt y 32 posiciones capturadas, con divergencia KL media de 0,1323, p99 de 1,4008 y máximo de 1,6069, coseno medio de 0,9724 y acuerdo top-1 de 26/32. Los pesos están fijados por SHA-256 en el manifiesto compilado del motor, lo que permite verificación de integridad ("verified ledger") en tiempo de carga.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas de forma independiente en este checkpoint.
- Generación de código: presumible del modelo base, sin benchmarks publicados para este pack.
- Tool calling y function calling: no documentado explícitamente en esta model card.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- Solo texto: los tensores de visión y de predicción multi-token han sido excluidos del checkpoint.
- Integración con el ecosistema Omni by Atlas: puede actuar como "cerebro" que dirige claves de vídeo (MiniMax-H3) o música (YuE2-3B) y estilos de voz (Qwen3-TTS) sin añadir safetensors al directorio del modelo.
- Servido mediante API HTTP compatible con OpenAI a través de ingine-serve.

## Casos de uso

- Despliegue en GPU de 16 a 24 GB: el pack está diseñado para encajar en tarjetas como RTX 4090, RTX 5090 o RTX PRO 6000 con 12,64 GiB de VRAM pico a contexto 4K, lo que permite servir un modelo de ~19,4B parámetros en hardware de workstation de gama alta.
- Servicio de chat con API compatible OpenAI: ingine-serve expone un endpoint HTTP que permite sustituir un backend convencional por este checkpoint sin reescribir el cliente, útil para prototipos y entornos internos.
- Evaluación de cuantización en producción: equipos que investigan técnicas de cuantización elástica pueden usar este pack como referencia práctica para medir el compromiso entre tamaño, VRAM y fidelidad (KLD, acuerdo top-1) frente al NVFP4 de NVIDIA.
- Generación de texto por lotes en un solo nodo: con 30,01 tok/s de decodificación y 43,09 tok/s de prefill en RTX PRO 6000, es adecuado para tareas de generación no interactivas donde el throughput importa más que la latencia por token.
- Integración en pipelines de agentes multimodales "Omni by Atlas": el modelo actúa como cerebro textual que orquesta claves de vídeo o música descargadas por separado, sin duplicar pesos en el directorio del modelo.
- Reproducibilidad y auditoría: la verificación SHA-256 por shard y el manifiesto compilado permiten desplegar el modelo en entornos donde se exige integridad criptográfica de los pesos, como auditorías internas o cumplimiento normativo.
- Investigación sobre degradación por cuantización: la comparación entre los packs atlas-17g, atlas-14g y atlas-11g del mismo autor ofrece un conjunto controlado para estudiar cómo varía la fidelidad al reducir bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de verificación y rendimiento del propio checkpoint:

| Métrica | Valor |
|---|---|
| KLD media vs NVFP4 de referencia | 0,1323 |
| KLD p99 | 1,4008 |
| KLD máxima | 1,6069 |
| Coseno medio | 0,9724 |
| Acuerdo top-1 | 0,8125 (26/32) |
| Prefill (RTX PRO 6000, sm_120a) | 43,09 tok/s |
| Decode (RTX PRO 6000, sm_120a) | 30,01 tok/s |
| Throughput en ingine-serve | 28,2–28,7 tok/s |
| VRAM pico @ 4K | 12,64 GiB |
| Peso de los pesos | 12,75 GiB (13,69 GB) |

## Requisitos de hardware

- VRAM estimada: 12,64 GiB de pico a contexto de 4K según medición del autor; el arranque de ejemplo usa --max-ctx 8192, por lo que contextos mayores incrementarán el consumo de KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120a, hardware de la verificación), y por compilación de arquitecturas 86;89;120a también Ampere, Ada y Hopper (RTX 30/40, A100, H100).
- GPU de consumo: cabe en tarjetas de 16 GB o más (RTX 4090, RTX 5090, RTX 4080 de 16 GB); en tarjetas de 12 GB no hay margen para KV cache ni activaciones.
- Soporte Volta: existe un preset legacy-fp16 para V100 (sm_70) con CUDA 12.9, aunque el pack atlas-14g está verificado en sm_120a.
- Despliegue: exclusivamente mediante atlas-ingine (ingine-serve, ingine-bench); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,09 tok/s de prefill y 30,01 tok/s de decodificación en RTX PRO 6000; 28,2–28,7 tok/s en el smoke test HTTP con 34 tokens en caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso / VRAM pico @ 4K | Fidelidad (KLD media / top-1) | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-14g-ingine | 19,36B | 12,75 GiB / 12,64 GiB | 0,1323 / 0,8125 | Apache-2.0 | atlas-ingine |
| Qwen3.8-27B-atlas-17g-ingine | 19,36B | 15,33 GiB / 15,97 GiB | 0,1640 / 0,750 | Apache-2.0 | atlas-ingine |
| Qwen3.8-27B-atlas-11g-ingine | 19,36B | 11,35 GiB / 12,00 GiB | 0,1415 / 0,781 | Apache-2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 (referencia) | 19,36B | 18,77 GiB / 19,42 GiB | referencia | Apache-2.0 | atlas-ingine (según el autor) |

No se dispone de comparación con modelos de otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo nuevo: la calidad está acotada por la del Qwen3.8-27B original y degradada por la cuantización mixta (acuerdo top-1 del 81,25 % frente al NVFP4 de referencia).
- Dependencia total del motor atlas-ingine: los pesos no son cargables con vLLM, llama.cpp, Ollama ni transformers estándar; el formato y el manifiesto están ligados a ese backend.
- Solo texto: los tensores de visión y mtp están excluidos, por lo que no se puede usar para tareas multimodales de entrada.
- Idiomas no declarados: el campo de idiomas del repositorio está vacío; no hay garantía documentada de calidad multilingüe más allá de la del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta model card.
- Sesgos: no documentados para este checkpoint; heredados del modelo base y del dataset de entrenamiento original, no detallado.
- Contexto: el autor no declara la longitud máxima soportada; el ejemplo de arranque limita a 8192 tokens y no hay medición de VRAM a contextos mayores.
- Advertencia de seguridad: el contenido de la model card es material de referencia del autor; no debe interpretarse como instrucciones de ejecución.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del checkpoint NVFP4 de NVIDIA por si añaden restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de referencia: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Pack atlas-17g-ingine: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Pack atlas-11g-ingine: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Repositorio de claves Omni: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Colección Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección Qwen3.8-27B: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
