# hxyulin/NemoChonk-Nano-95B-A7B-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-NVFP4 es un checkpoint cuantizado de tipo MoE (mixture of experts) publicado por el usuario hxyulin, derivado directamente de `mistralai/NemoChonk-Nano-95B-A7B-Preview` mediante un reempaquetado algebraico de pesos MXFP4 a NVFP4. No es un modelo entrenado desde cero, sino una conversión de formato de pesos diseñada para ser matemáticamente casi sin pérdida: el autor reporta una tasa de coincidencia bit-exacta del 99,365 % en los bloques de expertos y un SQNR de 132,8 dB, sin usar datos de calibración.

El modelo conserva las 28 capas MoE principales más una capa MTP (multi-token prediction) con 512 expertos por capa, y mantiene en BF16 nativo las partes densas, de atención, embeddings y cabeza de salida. El checkpoint completo, incluyendo un drafter MTP de 3 tokens, ocupa 58,39 GiB repartidos en 15 shards, lo que permite servirlo en una única GPU Blackwell de 96 GB o en Apple Silicon de 64–128 GB.

Su relevancia radica en que demuestra que es posible convertir pesos MXFP4 a NVFP4 de forma exacta mediante un mapeo de escalas de potencia de dos, habilitando inferencia NVFP4 en hardware que no soporta MXFP4 nativo, con aceleración de decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5 / nemochonk), con capa MTP adicional |
| Parametros totales | 57.623.441.177 (metadatos del Hub) |
| Parametros activos | A7B (aproximadamente 7 mil millones activos, segun el nombre del modelo) |
| Longitud de contexto | No disponible (el autor menciona soporte de KV para 256K–512K en el checkpoint hermano Siphon-5090) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas F8_E4M3 por bloque de 16), BF16/F32 para capas densas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, < 4,5 GB por shard) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura MoE de la familia mistral5 con 28 capas MoE principales y una capa MTP, cada una con 512 expertos. Los pesos de los expertos enrutados se distribuyen originalmente en formato OCP MXFP4 (nibbles E2M1 de 4 bits con escalas UE8M0 de potencia de dos por bloque de 32 elementos).

La conversión realizada por hxyulin mapea cada escala UE8M0 `2^(e-127)` del rango dinámico de 18 octavas directamente a escalas NVFP4 F8_E4M3 por bloque de 16, copiando los nibbles E2M1 sin re-redondeo. Las capas densas, de atención, normalización, embeddings y la cabeza de salida permanecen en BF16/F32 exactos. El codificador de visión fue eliminado para servir solo texto. No se dispone de información sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en modo texto únicamente (el codificador de visión fue eliminado del checkpoint).
- Razonamiento y generación de código, heredados del modelo base mistral5 (no se detallan capacidades específicas en la model card).
- Decodificación especulativa mediante un drafter MTP de 3 tokens incluido en el checkpoint, con una tasa de aceptación medida del 95,8 % (3,88 tokens por ronda).
- Inferencia con paridad bit-exacta entre modo plano y modo MTP.
- Soporte de API compatible con OpenAI y Anthropic a través del motor Siphon.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y agentes: no se documenta explícitamente en la model card.

## Casos de uso

- Servicio de inferencia de texto de gran escala en una única GPU Blackwell de 96 GB (RTX PRO 6000, H100/H200): el checkpoint de 58,39 GiB cabe completo en VRAM con margen para KV cache de contexto largo (256K–512K según el autor), permitiendo servir un modelo MoE de ~57.600 millones de parámetros con solo ~7.000 millones activos.
- Despliegue en Apple Silicon de 64–128 GB: el autor verificó 29,86 tok/s en modo plano y 66,64 tok/s con MTP de 3 tokens en un M5 Max de 128 GB, lo que lo hace adecuado para estaciones de trabajo locales sin GPU dedicada.
- Aceleración de decodificación en producción mediante MTP: la tasa de aceptación del 95,8 % y el factor de 2,23× de throughput permiten reducir la latencia por token en aplicaciones interactivas como chatbots o asistentes de código.
- Evaluación de cuantización NVFP4: el checkpoint sirve como referencia para validar cargadores NVFP4 MoE y comparar la fidelidad de repacks MXFP4→NVFP4 frente a cuantizaciones con calibración.
- Integración en pipelines con API compatible OpenAI/Anthropic: el servidor Siphon expone endpoints estándar, facilitando sustituir modelos en aplicaciones existentes sin reescribir el cliente.
- Investigación en decodificación especulativa con MTP: el drafter incluido y la verificación de paridad bit-exacta permiten reproducir experimentos de aceptación de tokens especulativos en hardware consumer y de centro de datos.
- Servicio de texto puro en entornos donde no se requiere visión: al haberse eliminado el codificador de visión, se reduce el peso del checkpoint y se simplifica el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Coincidencia bit-exacta de bloques (W1 + W2) | 99,364963 % |
| Coincidencia bit-exacta de bloques (W2 down-projections) | 100,000000 % (29 capas) |
| Error L2 relativo de reconstrucción | 2,303 × 10⁻⁷ |
| SQNR | 132,8 dB |
| Datos de calibración usados | Ninguno (0 tokens) |
| Throughput Apple M5 Max, modo plano | 29,86 tok/s |
| Throughput Apple M5 Max, MTP 3 tokens | 66,64 tok/s (2,23×) |
| Aceptación MTP | 95,8 % (3,88 tok/ronda) |
| Paridad MTP vs plano | 100 % bit-idéntica |

## Requisitos de hardware

- VRAM estimada: 58,39 GiB para el checkpoint completo (texto + MTP de 3 tokens); el autor indica 29,45 GiB de VRAM para el checkpoint hermano Siphon-5090 con KV de 256K–512K y MTP, pero no detalla la VRAM exacta de este checkpoint NVFP4.
- GPU recomendadas: RTX PRO 6000 (96 GB Blackwell), H100/H200, 2× RTX 5090.
- Apple Silicon: 64–128 GB de memoria unificada (verificado en M5 Max de 128 GB).
- Cabe en consumer GPU: sí, en 2× RTX 5090; en una única RTX 5090 de 32 GB no cabe el checkpoint completo (el autor remite al checkpoint Siphon-5090 para ese caso).
- Opciones de despliegue: motor Siphon (CUDA y Metal) con servidor compatible OpenAI y Anthropic; el autor menciona compatibilidad con cargadores NVFP4 MoE estándar. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,86 tok/s en modo plano y 66,64 tok/s con MTP en Apple M5 Max (128 GB). No se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-NVFP4 (este) | 57.623.441.177 totales, A7B activos | No disponible | NVFP4 (MoE) + BF16 (densas) | Apache 2.0 | Hugging Face, motor Siphon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | Mismo modelo base | No disponible | MXFP4 (MoE) nativo | Apache 2.0 | Hugging Face |
| hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090 | Mismo modelo base | 256K–512K KV | NVFP4 optimizado para 32 GB | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: el codificador de visión fue eliminado, por lo que no soporta entradas de imagen.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, etc.), por lo que el rendimiento real en tareas downstream no está verificado en la información disponible.
- El checkpoint depende del motor Siphon para su carga y servicio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La cuantización NVFP4 introduce un error de reconstrucción mínimo pero no nulo (error L2 relativo de 2,303 × 10⁻⁷, 99,365 % de bloques bit-exactos); el 0,635 % restante de bloques no es bit-exacto.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto a las condiciones del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, que también es Apache 2.0 según la model card.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint hermano para RTX 5090: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090
- Motor de inferencia Siphon: https://github.com/hxyulin/siphon-engine
- Laminar (packer): https://github.com/hxyulin/laminar
