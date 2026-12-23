# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF es una cuantización híbrida experimental del modelo multimodal Muse Glimmer 1.5 30B INT4, publicada por el usuario HCHs. El objetivo es reducir el peso de las matrices FFN (`gate_proj` y `up_proj`) a formato ternario de 1,58 bits por peso (`GGML_TYPE_TQ1_58`) en las 52 capas del transformer, manteniendo el resto de pesos (atención, embeddings, LM head, normalización, visión y `down_proj`) en el formato INT4 original convertido a GGUF Q4_1.

El paquete se distribuye en dos variantes: una solo texto de 11,65 GB y otra con visión integrada de 13,31 GB, ambas con licencia Apache 2.0 heredada del modelo base. Es relevante porque demuestra una ruta práctica de cuantización ternaria con QAT (quantization-aware training) por capas sobre un modelo de 29,78 mil millones de parámetros, reduciendo el peso del FFN aproximadamente a un tercio respecto al Q4_1, a costa de un aumento medible de la perplejidad.

Requiere un fork específico de llama.cpp (`hanchangha1127/llama.cpp`, rama `muse-glimmer-ffn-1.58bit`) que define los tipos `GGML_TYPE_TQ1_58` y `GGML_TYPE_FP4`; el llama.cpp upstream no los soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas; cuantización híbrida ternaria + INT4 en FFN |
| Parametros totales | 29.776.640.000 (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de uso emplean `-c 512`, `-c 1024` y `-c 4096`) |
| Tipos de cuantizacion | TQ1_58 ternario (1,65625 bits/peso) en `gate_proj`/`up_proj`; Q4_1 (5 bits/peso) en `down_proj`, atención, embeddings, LM head, normalización y visión; KV cache FP4 (E2M1, 4,25 bits/peso) o F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | GGUF (`LLAMA_FTYPE_MOSTLY_TQ1_58_HYBRID`, tipo 145) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B INT4, un transformer multimodal de 52 capas con torre de visión. Esta cuantización no reentrena el modelo completo: aplica QAT únicamente sobre las escalas de los pesos ternarios de `gate_proj` y `up_proj` (104 matrices, 13.822.328.832 pesos en {-1, 0, +1}, grupo de 256, bloques de 53 bytes con base-3 más escala FP16). Las escalas parten de una solución ternaria de mínimos cuadrados ponderada por imatrix y se refinan durante 40 pasos por capa minimizando el MSE frente a la salida FFN del Q4_K oficial sobre 1536 tokens de entrenamiento de WikiText-2.

Las 52 matrices `down_proj` (6.911.164.416 pesos) se convierten de INT4 `fractional_q4` grupo 256 a GGUF Q4_1 grupo 32 (5 bits/peso). El fork de llama.cpp añade kernels MMQ Stream-K para RDNA3.5, MMVQ Q4_1 de salida única, fusión Q/gate en atención, fusión MMQ de FFN TQ2_0 y fusión de logit softcap. En GPU se asigna de forma perezosa un shadow TQ2_0 de unos 0,65 GB para los 104 tensores ternarios.

## Capacidades

- Generación de texto conversacional con formato de canales compatible con `/v1/chat/completions` de `llama-server`.
- Comprensión de imagen y texto en la variante VL, con el mismo SHA-256 de proyector de visión que el mmproj oficial.
- Inferencia en llama.cpp mediante `llama-completion`, `llama-server` y `llama-mtmd-cli`.
- Soporte de KV cache en FP4 (E2M1) o F16 y FlashAttention.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o modo thinking en la información disponible.
- No se documenta soporte multilingüe.

## Casos de uso

- Servidor compatible con OpenAI para chat local: el archivo híbrido de 11,65 GB se carga con `llama-server` en 4K de contexto y responde en `/v1/chat/completions`, por lo que encaja en despliegues on-premise con GPU de consumo.
- Descripción de imágenes en local: la variante VL de 13,31 GB con `llama-mtmd-cli` permite generar descripciones de imágenes sin depender de API externa, útil en flujos de etiquetado o accesibilidad.
- Evaluación de cuantizaciones ternarias: el repo incluye `quantization_report.json` y scripts de QAT, lo que lo convierte en banco de pruebas para estudiar la degradación de perplejidad al bajar FFN a 1,58 bits.
- Investigación en hardware AMD RDNA3.5: los kernels Stream-K MMQ y la fusión TQ2_0 están orientados a gfx1151 (Radeon 8060S), por lo que sirve para validar rendimiento en iGPU con memoria unificada.
- Prototipado de asistentes multimodales en portátiles: con 11,65 GB de pesos y KV FP4, el modelo puede ejecutarse en equipos con 16 GB de memoria compartida.
- Reproducción de benchmarks de cuantización: las métricas de WikiText-2 (PPL y KLD frente al Q4_K oficial) permiten comparar variantes ternarias con un protocolo fijo de 32 chunks de 512 tokens.

## Benchmarks y rendimiento

WikiText-2 test, 32 chunks de 512 tokens, Radeon 8060S (gfx1151), FlashAttention activado. KLD medida frente a los logits del GGUF Q4_K oficial en los mismos chunks.

| Modelo | Disposición FFN | KV | PPL | KLD vs oficial |
|---|---|---|---:|---:|
| Q4_K oficial | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Q4_K oficial | Q4_K | F16 | 6,241 +/- 0,178 | - |
| Hybrid QAT (este repo) | gate/up ternario QAT, down Q4_1 | FP4 | 9,88 +/- 0,29 | 0,572 |
| Hybrid QAT (este repo) | gate/up ternario QAT, down Q4_1 | F16 | 9,657 +/- 0,281 | - |
| Pure QAT | todo ternario QAT | FP4 | 19,38 +/- 0,59 | 1,325 |

Verificación de kernels con `test-backend-ops`: Q4_1 MUL_MAT 102/102, TQ2_0 MUL_MAT 51/51, FLASH_ATTN_EXT 4722/4722, SET_ROWS 212/212. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,65 GB para el GGUF solo texto y 13,31 GB para el VL, más overhead de contexto y el shadow TQ2_0 de aproximadamente 0,65 GB en GPU.
- GPU recomendadas: el autor publica binarios precompilados para gfx1151 (Radeon 8060S); el fork incluye kernels HIP para RDNA3.5. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con 16 GB o más de VRAM o memoria unificada; con 12 GB el archivo VL queda muy ajustado.
- Despliegue: llama.cpp del fork `hanchangha1127/llama.cpp`, rama `muse-glimmer-ffn-1.58bit`; no funciona con llama.cpp upstream. Se ofrecen `run-text.bat`, `run-server.bat` y `run-vl.bat` en los GitHub Releases del fork.
- Latencia y throughput: no disponibles en la información proporcionada.
- No se incluye MTP ni drafter; Muse Glimmer 1.5 no tiene tensores nextn integrados, por lo que no hay decodificación especulativa nativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato FFN | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (híbrido) | 29,78B | gate/up TQ1_58 + down Q4_1 | 9,88 (FP4 KV) | Apache 2.0 | GGUF en HF, requiere fork |
| HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF | 29,78B | todo ternario QAT | 19,38 (FP4 KV) | Apache 2.0 | GGUF en HF, requiere fork |
| Q4_K oficial de Muse Glimmer 1.5 30B INT4 | 29,78B | Q4_K | 6,305 (FP4 KV) | Apache 2.0 | GGUF oficial |

La variante híbrida ocupa 2.888.650.752 bytes más que el GGUF ternario puro solo texto porque `down_proj` se mantiene a 5 bits/peso en lugar de 1,65625 bits/peso.

## Limitaciones y advertencias

- La perplejidad sube de 6,305 a 9,88 respecto al Q4_K oficial, con KLD de 0,572; es una degradación apreciable que conviene validar en la tarea objetivo.
- Requiere el fork de llama.cpp; upstream no define `GGML_TYPE_TQ1_58` ni `GGML_TYPE_FP4`.
- El KV cache FP4 es con pérdida y puede alterar continuaciones greedy frente a F16 o Q4_0.
- Es una cuantización experimental independiente, no una publicación oficial de Meta.
- El modelo base incluye un USAGE_POLICY.md que debe revisarse antes de uso comercial, aunque la licencia sea Apache 2.0.
- No se dispone de datos sobre sesgos, idiomas soportados ni robustez frente a alucinaciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- No hay MTP ni drafter, lo que limita el throughput en generación larga.

## Enlaces

- Hugging Face: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF
- Variante ternaria pura: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF
- Fork de llama.cpp: https://github.com/hanchangha1127/llama.cpp (rama `muse-glimmer-ffn-1.58bit`)
- Releases con binarios Windows gfx1151: https://github.com/hanchangha1127/llama.cpp/releases
- Modelo base: meta-models/Muse-Glimmer-1.5-30B-INT4 (referenciado en los metadatos del Hub)
