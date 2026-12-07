# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-INT8-4bpw es una cuantización de los pesos del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kusuriya-labs. El modelo base es un transformer MoE multimodal (image-text-to-text) de la familia Qwen4, con 40 capas, 256 expertos enrutados y 8 expertos activos por token. Esta versión cuantizada aplica el formato EXL3-INT8 de ExLlamaV3 con un codebook modificado que fuerza a que cada peso decodificado caiga sobre una rejilla INT8 fija, logrando 4.0 bits por peso (bpw) en el cuerpo del modelo.

La relevancia de esta ficha es doble: por un lado, demuestra una técnica de cuantización orientada a hardware ROCm con instrucciones INT8 (iu8/WMMA); por otro, advierte de que los pesos no son cargables por Transformers, vLLM ni el ExLlamaV3 upstream, sino únicamente por el runtime propietario kusuriya-labs/shelf. El repositorio contiene solo los pesos del cuerpo; la tabla PLE (Per-Layer Embedding / Ngram4) se publica por separado.

El resultado es un artefacto de aproximadamente 18,3 GiB (3 shards safetensors) que reduce drásticamente el peso del modelo base, pero que exige un stack de inferencia específico y no estándar, lo que limita su adopción fuera del ecosistema del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration), 40 capas, 256 expertos enrutados, 8 expertos/token, torre de visión, MTP, HyperConnection, PLE (Ngram) |
| Parámetros totales | 10.104.626.816 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parámetros activos | 8 expertos de 256 por token (A3B, aproximadamente 3B activos según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-INT8 4.0 bpw (cuerpo), head_bits=6, vision_bits=6, mtp_bits=4, embeddings y HyperConnection híbridas en Int8W32 (int8_w32_fp16_g32, grupo 32, escalas FP16) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 18,20 GiB), quant_method: exl3, versión 1.5.0, codebook mul1, mul24 = 0x00DCD12D |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas, 256 expertos enrutados y 8 expertos activos por token, e incluye una torre de visión (164 módulos cuantizados a 6 bits), módulos MTP (778 módulos a 4 bits) y proyecciones HyperConnection (input_mix_weight_down/up y hyper_connection_mixer). La cuantización preserva en BF16 las capas L0–L19 de HyperConnection y el MTP, mientras que L20–L39 y el mixer se almacenan en Int8W32. Las normas, routers MoE, controles GDN, proyecciones PLE, hc_norm y block_inject_weight permanecen sin cuantizar.

La innovación técnica principal es el formato EXL3-INT8: se parte del formato trellis EXL3 de ExLlamaV3, pero se cambia el codebook para que cada peso decodificado caiga sobre una rejilla INT8 fija. El estado trellis se multiplica por la constante de 24 bits 0xDCD12D (una instrucción v_mul_u32_u24), se suman los cuatro bytes del producto y se obtiene q = (B - 509) >> 2 como peso INT8; el valor real es q * 4 * 887 * 2^-17. Esto permite alimentar directamente instrucciones iu8 y WMMA con activaciones INT8 (escala por grupo de 128, epílogo fp32 con el svh original). La calibración se realizó con 250 filas × 2.048 tokens (bundled), semilla 0. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante torre de visión cuantizada a 6 bits.
- Razonamiento multi-paso y modo de pensamiento (la model card menciona MTP, multi-token prediction).
- Capacidades multilingües limitadas a inglés y japonés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.
- Embeddings PLE basados en Ngram4 publicados por separado para el runtime shelf.

## Casos de uso

- Inferencia multimodal en hardware ROCm: el formato EXL3-INT8 está diseñado para aprovechar instrucciones INT8 (iu8/WMMA) en GPUs AMD, por lo que encaja en despliegues sobre ROCm donde se quiera reducir el peso del modelo a 18,3 GiB.
- Investigación en cuantización: sirve como referencia para estudiar el impacto del codebook modificado (mul24 = 0x00DCD12D) frente al EXL3 estándar y validar la fidelidad de la decodificación INT8.
- Evaluación de modelos MoE multimodales en entornos con memoria limitada: al reducir el cuerpo a ~18 GiB, permite probar el modelo base Qwen4-35B-A3B en GPUs con menos VRAM que la versión BF16.
- Desarrollo de pipelines de visión-lenguaje en japonés e inglés: la torre de visión y el pipeline image-text-to-text permiten tareas de descripción de imágenes y VQA en esos dos idiomas.
- Pruebas de integración con el runtime shelf: útil para equipos que ya usan kusuriya-labs/shelf y necesitan validar la carga conjunta de pesos y tabla PLE (Ngram4) mediante enlaces simbólicos.
- Benchmarking de latencia y throughput en ROCm: permite medir el rendimiento de instrucciones INT8 en comparación con cuantizaciones de 4 bits estándar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el cuerpo cuantizado ocupa 18,20 GiB en disco (3 shards); se requiere VRAM adicional para la tabla PLE (Ngram4) publicada por separado y para el contexto de activaciones, por lo que no se dispone de una cifra exacta de VRAM total.
- GPU recomendadas: hardware AMD con soporte ROCm e instrucciones INT8 (iu8/WMMA), según el diseño del formato; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; el tamaño de 18,3 GiB más la tabla PLE y las activaciones sugiere GPUs de gama alta con 24 GB o más, pero no se confirma en la información.
- Opciones de despliegue: exclusivamente kusuriya-labs/shelf (commit 87b40a52 o posterior). No es compatible con Transformers, vLLM ni el ExLlamaV3 upstream.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-INT8-4bpw (este) | 10.104.626.816 en safetensors cuantizado | no disponible | apache-2.0 | EXL3-INT8, solo shelf | Hugging Face, 97 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nomenclatura) | no disponible | apache-2.0 | safetensors estándar | Hugging Face |
| ExLlamaV3 EXL3 estándar (formato) | depende del modelo | no disponible | según modelo | EXL3, ExLlamaV3 upstream | GitHub turboderp-org/exllamav3 |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Los pesos no son cargables por Transformers, vLLM ni el ExLlamaV3 upstream; solo funcionan con kusuriya-labs/shelf (87b40a52 o posterior).
- No es posible convertir un checkpoint EXL3 estándar a este formato mediante reescritura de metadatos, ya que el codebook está integrado en la cuantización.
- El repositorio contiene solo los pesos del cuerpo; es obligatorio descargar la tabla PLE (Ngram4) por separado y colocarla en el mismo directorio (o mediante enlaces simbólicos) para que el runtime la encuentre.
- Idiomas limitados a inglés y japonés según los metadatos; no se garantiza soporte de otros idiomas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad tras la cuantización.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la dependencia del runtime shelf y de la tabla PLE separada debe verificarse en cada despliegue.
- La model card original del modelo base se conserva en SOURCE_MODEL_CARD.md y sus afirmaciones describen el modelo base, no esta cuantización.
- El número de parámetros del safetensors cuantizado (10.104.626.816) no coincide con la nomenclatura 35B-A3B del modelo base, lo que puede generar confusión al dimensionar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE (Ngram4): https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
