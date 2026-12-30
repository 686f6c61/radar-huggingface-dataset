# arbicity/Qwen4-35B-A3B-ARBI-4.15bpw

## Resumen

Qwen4-35B-A3B-ARBI-4.15bpw es una cuantización de alta fidelidad del modelo Qwen4-35B-A3B, un transformer MoE de Qwen con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos (según la nomenclatura A3B). La publica el usuario arbicity bajo licencia Apache 2.0 y se distribuye en formato propietario `arbi` v1 (`trellis_2d_l16_r8`) con un peso efectivo de 4,1656 bits por peso, lo que reduce el checkpoint cuantizado a 17,77 GB.

El objetivo del modelo es el despliegue en producción de contexto largo y multiusuario sobre GPU de estación de trabajo. La cuantización permite cargar el modelo en una única GPU de 24 GB con 20,96 GiB de VRAM, frente a los 28,64 GiB de un GGUF de 4 bits (`UD-Q4_K_XL`), que no cabe en una RTX 4090 o A5000. Las tablas de Per-Layer Embedding (PLE) de Qwen4 se transmiten de forma nativa desde la RAM del host.

Su relevancia radica en la fidelidad frente al profesor BF16 y en las tasas de prefill y decodificación declaradas por el autor: 22.192 tokens/s de prefill a 16k y 1.036 tok/s de decodificación agregada con 8 streams concurrentes de 128k sobre una RTX 5090, con compresión `tkv` de KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN, PLE y cabeza MTP; cuantización trellis 2D L=16 con rotación Walsh-Hadamard de bloque 128 |
| Parametros totales | 40.434.694.522 (metadatos del Hub); 34,13B cuantizados + capas densas protegidas |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | 128k evaluado y servido; ventana máxima nativa no disponible |
| Tipos de cuantizacion | arbi v1 (`trellis_2d_l16_r8`), 4,1656 bpw efectivos, libro de códigos `w20lloyd-tb` (20 bits, tail-biting, Lloyd); variante `fp4` para Blackwell |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato arbi v1; requiere `arbi-serve` (no compatible con llama.cpp, vLLM ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos que combina capas de atención lineal GDN (gated delta network) con proyecciones recurrentes y de compuerta densas, tablas PLE que se almacenan en RAM del host y una cabeza de decodificación especulativa MTP integrada en el checkpoint. La cuantización de arbicity elimina las matrices principales con un esquema trellis 2D de ventana L=16, libro de códigos Lloyd de 20 bits, búsqueda Viterbi exacta en CUDA y salida INT8 en precisión individual por MMA durante el prefill; además aplica una rotación Walsh-Hadamard por bloques de 128 y asignación de tasa por capa guiada por Hessian.

Se mantienen en precisión densa las proyecciones críticas `in_proj_a` e `in_proj_b` de GDN, las normalizaciones, las compuertas del router y la cabeza MTP, de modo que el coste de cuantización se concentra en las matrices de expertos. La fidelidad se mide frente al profesor BF16 con decodificación greedy determinista: 95,15 % de coincidencia Top-1 en Eval v2 y una degradación de perplejidad a 128k de +0,00038.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`.
- Contexto largo efectivo: evaluación y servicio a 128k tokens con compresión de KV cache `tkv` calibrada (k4v4).
- Razonamiento multi-paso y servir a 8 usuarios concurrentes con ventanas de 128k sobre una única GPU.
- Decodificación especulativa mediante cabeza MTP incluida en el checkpoint.
- Atención lineal GDN para reducir coste de prefill a contextos largos.
- Arquitectura multimodal según el autor, con torres de visión y audio presentes en el checkpoint completo; no se detalla su estado de cuantización ni de servicio.
- Idiomas y capacidades de tool calling o function calling: no disponible.

## Casos de uso

- Atención al cliente con historial extenso: cada conversación puede mantener hasta 128k tokens de contexto con más de 1.000 tok/s agregados para 8 sesiones concurrentes, lo que permite atender varios clientes sin truncar el historial.
- Procesamiento de documentos largos en estación de trabajo: análisis de manuales, contratos o base de código completos con 22.192 tokens/s de prefill a 16k, adecuado para resumen y extracción sobre una única GPU de 24 GB.
- Servicio de chat multiusuario autoalojado: las APIs OpenAI y Anthropic de `arbi-serve` permiten sustituir un endpoint en la nube por inferencia local con 1.209 tok/s agregados a 16k en 8 streams.
- Agentes de codificación con contexto largo: la ventana de 128k y la cabeza MTP reducen latencia en bucles de razonamiento multi-paso, útil para asistentes que leen repositorios completos.
- Evaluación e investigación de cuantización: el repo publica métricas de KL, TVD, Top-1 y ΔPPL frente al profesor BF16, lo que sirve como referencia para comparar esquemas trellis frente a EXL3 y GGUF.
- Despliegue en hardware limitado: con 20,96 GiB de VRAM entra en RTX 4090, RTX 5090 y A5000 de 24 GB, escenario habitual en laboratorios que no pueden usar A100 ni H100.
- Aplicaciones con mezcla multimodal: el checkpoint incluye torres de visión y audio, aunque la información disponible no detalla su nivel de soporte en `arbi-serve`.

## Benchmarks y rendimiento

Fidelidad frente al profesor BF16 (decodificación greedy determinista; menor KL, TVD y ΔPPL, mayor Top-1):

| Cuantización / motor | VRAM GPU | Eval v2 KL ↓ | Eval v2 TVD ↓ | Eval v2 Top-1 ↑ | Clean 128k KL ↓ | Clean 128k ΔPPL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| arbi 4.15 bpw (`arbi-serve`, `tkv k4v4`) | 20,96 GiB | 0,02294 | 0,04397 | 95,15 % | 0,01866 | +0,00038 |
| EXL3 4.17 bpw (`arbi-serve`, `tkv k4v4`) | 21,93 GiB | 0,02482 | 0,04724 | 94,76 % | 0,01976 | +0,010 |
| Unsloth `UD-Q3_K_XL` (`llama.cpp`) | 22,97 GiB | 0,03180 | 0,05406 | 93,95 % | 0,02558 | no disponible |
| Unsloth `UD-Q4_K_XL` (`llama.cpp`) | 28,64 GiB | 0,02232 | 0,04397 | 95,00 % | 0,01806 | no disponible |

Rendimiento en 1× RTX 5090 con `tkv k4v4` y sin drafter:

| Motor / cuantización | short_c1 Dec | 16k_c1 Prefill / Dec | 16k_c8 Agg Dec | 128k_c1 Prefill / Dec | 128k_c8 Agg Dec |
|---|---:|---:|---:|---:|---:|
| `arbi-serve` (arbi 4.15 bpw) | 295,5 tok/s | 22.192 / 280,9 tok/s | 1.209,2 tok/s | 18.929 / 276,8 tok/s | 1.036,4 tok/s |
| `arbi-serve` (arbi 4.15 bpw-fp4, Blackwell) | 275,0 tok/s | 27.481 / 261,3 tok/s | 1.114,4 tok/s | 22.823 / 256,2 tok/s | 1.086,3 tok/s |
| `llama.cpp` (Unsloth `UD-Q4_K_XL`) | 204,5 tok/s | 9.990 / 195,2 tok/s | 609,7 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: 20,96 GiB en GPU para el checkpoint cuantizado, más RAM del host para las tablas PLE. El repo completo ocupa 63,2 GB en disco.
- GPU compatibles: RTX 4090, RTX 5090 y A5000 de 24 GB; la variante `fp4` está orientada a arquitecturas Blackwell.
- Configuraciones de 32 GB o más (A6000, H100, A100) permiten mayor contexto y concurrencia, aunque no se publican cifras específicas.
- Cabe en GPU de consumo: sí, en cualquier modelo con 24 GB o más; no cabe en GPUs de 16 GB.
- Despliegue: exclusivamente mediante `arbi-serve` (Docker o `uvx`), que expone APIs OpenAI y Anthropic en el puerto 8000. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en 1× RTX 5090: 295,5 tok/s en decodificación de un stream corto, 22.192 tok/s de prefill a 16k, 276,8 tok/s por stream con 128k de contexto y 1.036,4 tok/s agregados en 8 streams de 128k.

## Comparativa con modelos similares

| Aspecto | arbi 4.15 bpw (este repo) | EXL3 4.17 bpw | Unsloth UD-Q3_K_XL | Unsloth UD-Q4_K_XL |
|---|---|---|---|---|
| Precisión efectiva | 4,1656 bpw | 4,17 bpw | ~3 bits mixto | ~4 bits mixto |
| VRAM GPU | 20,96 GiB | 21,93 GiB | 22,97 GiB | 28,64 GiB |
| Eval v2 Top-1 | 95,15 % | 94,76 % | 93,95 % | 95,00 % |
| Eval v2 KL | 0,02294 | 0,02482 | 0,03180 | 0,02232 |
| 128k ΔPPL | +0,00038 | +0,010 | no disponible | no disponible |
| Motor | `arbi-serve` | `arbi-serve` | `llama.cpp` | `llama.cpp` |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Encaje en 24 GB | Sí | Sí | Sí | No |

Frente a EXL3 4.17 bpw, el modelo de este repositorio reduce la KL un 7,6 %, el TVD un 6,9 % y usa 0,97 GiB menos de VRAM. Frente al GGUF de 4 bits, usa 7,68 GiB menos de GPU con fidelidad comparable, aunque exige un motor propietario en lugar de llama.cpp.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre el artefacto publicado, pero los términos del modelo base Qwen4-35B-A3B y las condiciones de uso comercial de pesos derivados no se detallan en la información disponible; conviene verificarlas antes de producción.
- Dependencia total de `arbi-serve`: no hay conversión a GGUF, safetensors estándar ni integración con vLLM, TGI o llama.cpp, lo que limita la portabilidad y el soporte de herramientas del ecosistema.
- El formato `arbi` y el paquete `arbi-serve` son de un único autor; el soporte comunitario y la continuidad del proyecto son riesgos a evaluar.
- Las tablas PLE se transmiten desde RAM del host, por lo que el rendimiento real depende del ancho de banda de PCIe y de la memoria del sistema, no solo de la GPU.
- El repo tiene 76 descargas y 0 likes en el momento de la consulta, sin validación independiente de las métricas publicadas.
- Los datos de idiomas, sesgos, alucinación, capacidades multimodales y soporte de tool calling no están documentados.
- La variante `fp4` solo se beneficia de hardware Blackwell; en GPUs anteriores se aplica la variante estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbicity/Qwen4-35B-A3B-ARBI-4.15bpw
- Repositorio `arbi-serve`: https://github.com/arbicity/arbi-serve
- `turbo-attn` (compresión KV `tkv`): https://github.com/arbicity/turbo-attn
- Imagen Docker: registry.arbicity.com/arbi-serve
