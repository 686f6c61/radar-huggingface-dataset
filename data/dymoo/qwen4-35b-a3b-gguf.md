# dymoo/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), combina una arquitectura transformer con atención híbrida (QSA y GatedDeltaNet) y un mecanismo de predicción de n-gramas externo denominado PLE (engram). El checkpoint de referencia es la versión FP8 publicada como `Qwen/Qwen4-35B-A3B-FP8`.

Esta ficha documenta la publicación `dymoo/Qwen4-35B-A3B-GGUF`, una colección de cuantizaciones GGUF de precisión mixta guiadas por sensibilidad (sensitivity-guided) derivadas del checkpoint FP8. El autor, dymoo, aplica mediciones de sensibilidad por capa basadas en la matriz de Hessian y en la divergencia KL de extremo a extremo para mantener en alta precisión las componentes críticas (embeddings de tokens, capa de salida, pesos de atención QSA y GatedDeltaNet, expertos compartidos y las capas MoE de mayor sensibilidad) mientras comprime con agresividad las capas MoE intermedias menos sensibles.

La relevancia de esta publicación es doble: por un lado, ofrece artefactos listos para ejecutar en `llama.cpp` en tres recetas (SG-IQ3_S, SG-MXFP4 y SG-Q4_K) con tamaños entre 19,02 GB y 24,68 GB; por otro, publica los datos de sensibilidad por capa que permiten a terceros replicar la receta sobre el checkpoint BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida QSA y GatedDeltaNet, más MTP y PLE (engram) externo |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución con `llama.cpp` (`-c 32768`) |
| Tipos de cuantizacion | SG-IQ3_S (4,235 BPW), SG-MXFP4 (5,011 BPW), SG-Q4_K (5,496 BPW); precisión mixta Q8_0 / Q6_K / Q5_K / IQ3_S / MXFP4_MOE / Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shard PLE externo opcional en GGUF |
| Tamano del repo | 19,0 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina QSA (atención de tipo query-sparse) y GatedDeltaNet (atención lineal con compuertas), además de pesos MTP (multi-token prediction). Incluye expertos compartidos y un mecanismo PLE (engram) que actúa como predictor de n-gramas externo, cargado como shard GGUF independiente mediante la opción `--ple` de `llama.cpp`. El checkpoint de referencia se distribuye en FP8.

Las cuantizaciones de esta publicación no reentrenan el modelo: aplican una receta de precisión mixta guiada por sensibilidad. El autor calcula curvas de sensibilidad por capa (Hessian y KL de extremo a extremo) y las usa para asignar alta precisión (Q8_0, Q6_K, Q5_K) a `token_embd`, `output`, todos los pesos de atención QSA y GatedDeltaNet, expertos compartidos y las capas MoE mejor rankeadas por sensibilidad (L00–L09 y L39), mientras que las capas MoE intermedias se cuantizan con IQ3_S, MXFP4_MOE o Q4_K_M. Los datos de sensibilidad se publican por separado en `dymoo/Qwen4-35B-A3B-Sensitivity`. El autor advierte que, al derivar del checkpoint FP8 en lugar del BF16 de 113 GB, se introduce error de doble cuantización, visible especialmente en la receta de 3 bits.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: capacidad esperable del modelo base Qwen4, aunque no se documentan resultados específicos en la información disponible.
- Generación de código: el modelo base Qwen4 está orientado a tareas de código, si bien esta publicación no aporta benchmarks de HumanEval ni similares.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible; el ejemplo de ejecución usa `--jinja`, lo que habilita plantillas de chat compatibles con herramientas en `llama.cpp`.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado en la información disponible.
- Predicción especulativa: el autor publica un drafter separado `dymoo/Qwen4-35B-A3B-DFly2` (Zero-KV DFly2) para decodificación especulativa.
- Soporte de shard PLE externo (engram) para mejorar la predicción de n-gramas en `llama.cpp`.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la receta SG-IQ3_S (19,02 GB) permite ejecutar un MoE de 35B parámetros totales en GPUs con 24 GB de VRAM, como la RTX 4090, gracias a que solo se activan unos 3B parámetros por token.
- Servicio de chat conversacional con contexto medio: con 32.768 tokens de ventana y `llama-server`, el modelo puede gestionar conversaciones multi-turno en aplicaciones de asistencia técnica o atención al cliente autoalojadas.
- Inferencia en hardware con soporte nativo de FP4: la receta SG-MXFP4 usa el layout E2M1 de microscaling FP4 de `llama.cpp` para expertos MoE enrutados, lo que aprovecha las unidades FP4 de GPUs AMD y NVIDIA modernas.
- Prototipado e investigación en cuantización: los datos de sensibilidad por capa publicados permiten a investigadores reproducir la receta sobre el checkpoint BF16 y estudiar el impacto de la doble cuantización FP8→GGUF.
- Evaluación de calidad de cuantizaciones: la tabla BPW-KLD-PPL del autor sirve como referencia para comparar recetas propias contra `unsloth/Qwen4-35B-A3B-GGUF` en el mismo corpus (wikitext-2-raw-v1) y con el mismo shard PLE.
- Generación de código en pipelines internos: si se valida en producción, el modelo puede integrarse en flujos de CI/CD mediante `llama.cpp` o servidores compatibles con la API de OpenAI, aunque esta publicación no documenta benchmarks de código.
- Decodificación especulativa de bajo coste: combinado con el drafter `dymoo/Qwen4-35B-A3B-DFly2`, puede reducir la latencia en despliegues con requisitos interactivos.

## Benchmarks y rendimiento

El autor publica una comparación BPW-KLD-PPL contra las cuantizaciones de `unsloth/Qwen4-35B-A3B-GGUF`, evaluada con `llama-perplexity --kl-divergence` sobre `Salesforce/wikitext` (wikitext-2-raw-v1, test), contexto 512, 16 chunks (8.192 tokens) y el mismo shard PLE `engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` (11,52 GB). La referencia de logits es `Qwen/Qwen4-35B-A3B-FP8`.

| Variante | Origen | BPW sin engram | Tamano parte 1 | KLD media vs FP8 | KLD mediana | KLD 99,9% | PPL | Top-1 coincidente |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-FP8 (ref. BF16) | Qwen | 16,000 | 71,85 GB | 0,0000 | 0,0000 | 0,000 | 7,5839 | 100,00% |
| UD-IQ3_S | unsloth (derivado de BF16) | 4,073 | 18,29 GB | 0,0745 | 0,0297 | 2,728 | 7,2979 | 87,67% |
| SG-IQ3_S | dymoo (derivado de FP8) | 4,235 | 19,02 GB | 0,1473 | 0,0676 | 3,631 | 7,8884 | 83,48% |
| UD-IQ4_XS | unsloth (derivado de BF16) | 4,569 | 20,52 GB | 0,0613 | 0,0228 | 2,605 | 7,6534 | 90,10% |
| SG-MXFP4 | dymoo (derivado de FP8) | 5,011 | 22,50 GB | 0,0800 | 0,0321 | 2,325 | 7,6311 | 87,67% |
| UD-Q4_K_M | unsloth (derivado de BF16) | 5,270 | 23,66 GB | 0,0464 | 0,0162 | 1,942 | 7,5411 | 90,59% |
| SG-Q4_K | dymoo (derivado de FP8) | 5,496 | 24,68 GB | 0,0550 | 0,0208 | 1,754 | 7,6097 | 89,53% |

Lectura del propio autor: las cuantizaciones de unsloth, derivadas del BF16 de 113 GB con recetas dinámicas por tensor e importance matrices, obtienen menor KLD media a igual BPW que las de dymoo derivadas de FP8, debido al error de doble cuantización. No obstante, la protección por sensibilidad de dymoo logra menor perplejidad (7,6311 frente a 7,6534) y menor KLD 99,9% (2,325 frente a 2,605) en SG-MXFP4 frente a UD-IQ4_XS, y menor cola de KLD (1,754 / 2,601 frente a 1,942 / 2,869) en SG-Q4_K frente a UD-Q4_K_M. El autor recomienda usar las cuantizaciones de unsloth o aplicar sus rankings de sensibilidad sobre BF16 para máxima calidad en 3–4 BPW.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB para SG-IQ3_S, 22,5 GB para SG-MXFP4 y 24,7 GB para SG-Q4_K, a los que se suma el shard PLE externo (por ejemplo, 11,52 GB para `engram-IQ4_NL`, aunque el autor indica que se puede emparejar con shards `engram-Q5_1` o `engram-Q8_0` de mayor tamaño).
- GPU recomendadas: RTX 4090 (24 GB) para SG-IQ3_S y, con margen ajustado, SG-MXFP4; A100 40 GB, H100, L40S o GPUs con 48 GB o más para SG-Q4_K junto con PLE.
- Cabe en GPU de consumo: sí, SG-IQ3_S en RTX 4090 y GPUs de 24 GB; las recetas de mayor tamaño requieren 32 GB o más si se carga el shard PLE en la misma GPU.
- Opciones de despliegue: `llama.cpp` con soporte de Qwen4 fusionado (PR #33626) y PLE externo (PR #31185), mediante `llama-server` o `llama-cli`. No se documentan otros motores en la información disponible; ExLlamaV3/EXL3 requiere el checkpoint BF16 de 113 GB y no incluye pesos EXL3 en esta publicación. Los forks ROCmFPx aún no soportan `qwen4_moe`.
- Latencia y throughput: no disponibles.
- Comando de referencia: `llama-server -m Qwen4-35B-A3B-SG-MXFP4.gguf --ple Qwen4-35B-A3B-engram-IQ4_NL.gguf_file -ngl 99 -c 32768 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (SG, esta publicacion) | 35,9B | ~3B | 32.768 en ejemplo | GGUF (3 recetas) | Apache 2.0 | Hugging Face, dymoo |
| Qwen4-35B-A3B (unsloth) | 35,9B | ~3B | no disponible | GGUF (UD-IQ3_S, UD-IQ4_XS, UD-Q4_K_M) | Apache 2.0 | Hugging Face, unsloth |
| Qwen4-35B-A3B-FP8 (base) | 35,9B | ~3B | no disponible | safetensors FP8 | Apache 2.0 | Hugging Face, Qwen |

La comparación de calidad entre las recetas de dymoo y unsloth se detalla en la sección de benchmarks. No se dispone de comparativas frente a otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Error de doble cuantización: al derivar del checkpoint FP8 y no del BF16 de 113 GB, las recetas SG presentan mayor KLD media que las de unsloth a igual BPW; el efecto es más acusado en SG-IQ3_S (KLD media 0,1473 frente a 0,0745 de UD-IQ3_S).
- Calidad en 3 bits: SG-IQ3_S muestra la mayor pérdida de coincidencia Top-1 (83,48%) y la peor cola de KLD 99,9% (3,631) de la tabla; el autor recomienda no usarla si se busca máxima fidelidad.
- Dependencia de `llama.cpp` reciente: requiere una compilación con los PR #33626 (Qwen4) y #31185 (PLE externo) fusionados; versiones anteriores no cargarán el modelo o el shard PLE.
- Shard PLE obligatorio para el rendimiento de referencia: los benchmarks se midieron con el shard `engram-IQ4_NL` (11,52 GB); sin él, el comportamiento puede diferir y no se documenta en la información disponible.
- Compatibilidad ROCmFPx y ExLlamaV3: los forks ROCmFPx aún no soportan `qwen4_moe`; ExLlamaV3 requiere el checkpoint BF16 y no incluye pesos EXL3 en esta publicación.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B-FP8` y del shard PLE de terceros (`engram`) antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria todavía.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Datos de sensibilidad por capa: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Drafter especulativo DFly2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFly2
- Cuantizaciones de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard PLE de referencia: `engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` (citado en la model card, sin URL completa en la información disponible)
- PR de soporte Qwen4 en llama.cpp: #33626 (citado en la model card, sin URL completa en la información disponible)
- PR de soporte PLE externo en llama.cpp: #31185 (citado en la model card, sin URL completa en la información disponible)
- Fork ROCmFPx: `HarshaVardhan3002/ROCmFPX@cfda7c2c` (citado en la model card, sin URL completa en la información disponible)
