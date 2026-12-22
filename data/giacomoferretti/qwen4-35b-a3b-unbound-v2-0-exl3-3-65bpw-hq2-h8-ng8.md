# giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h8-ng8

## Resumen

Qwen4-35B-A3B-Unbound v2.0 es un modelo de lenguaje multimodal de tipo mixto de expertos (MoE) desarrollado por nokeepai, con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha corresponde a la cuantizacion EXL3 de 3,65 bits por peso (bpw) realizada por giacomoferretti mediante ExLlamaV3 1.7.5, disenada para ejecutarse en GPU de 24 GB como la RTX 3090 o la RTX 4090.

El modelo base combina procesamiento de texto e imagen (pipeline image-text-to-text) y emplea un modo de razonamiento configurable mediante etiquetas think, con niveles de esfuerzo `xhigh`, `high`, `low` y `off`. La cuantizacion busca reducir el peso en disco desde los 38,91 GB del build de referencia hasta unos 14,99 GiB de VRAM en GPU, manteniendo una divergencia KL media de 0,0488 frente al BF16 original y una perdida de perplejidad del 3,01 %.

Es relevante porque demuestra que un MoE de 35B con vision y contexto de 128K puede servirse en una unica GPU de consumo con decodificacion especulativa MTP y decodificacion de n-gramas en streaming, a velocidades superiores a 170 tokens por segundo en tareas de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con vision, segun tags `qwen4_moe` y `vision` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 128K (configurado en los benchmarks del autor) |
| Tipos de cuantizacion | EXL3 a 3,65 bpw (builds H6 y H8) y 6,08 bpw (build de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B de parametros totales y 3B activos, lo que permite un coste de inferencia comparable a un modelo denso de 3B manteniendo la capacidad de un modelo de 35B. Incluye un modulo de vision (pipeline image-text-to-text) y un vocabulario de 248.000 tokens en la cabeza `lm_head`. La cuantizacion EXL3 emplea calibracion por capas y cuantiza tambien las cabezas draft de MTP (multi-token prediction) con `-hq 2`, lo que habilita decodificacion especulativa en ExLlamaV3.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. La model card indica que el proceso es solo de conversion de pesos y no un fine-tune. El modelo expone un modo de razonamiento controlable mediante etiquetas think y un parametro `reasoning_effort` con cuatro niveles. Los embeddings de n-gramas (`ngram_embedding.safetensors`, 20,80 GB) se transmiten desde disco en streaming mediante `EXL3_NGRAM_STREAM=1`, lo que reduce la VRAM necesaria en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo think configurable (`xhigh`, `high`, `low`, `off`).
- Generacion y depuracion de codigo, con pruebas de hasta 37 casos en los benchmarks del autor.
- Comprension de imagenes (image-text-to-text) con `vision_offload: true`.
- Recuperacion de informacion en contexto largo: 11/11 en la prueba de multi-needle recall con 69K tokens.
- Llamada a herramientas (tool calling) en contextos profundos: probado con 52K tokens y salida `bash`.
- Decodificacion especulativa MTP con 3 tokens draft, con una tasa de aceptacion del 79 % en codigo en caliente.
- Capacidad multilingue parcial: pruebas en italiano sin caracteres CJK, UTF-8 invalido ni bucles en el build H6.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo con tool calling y modo think, integrarse en un IDE o en un pipeline de CI/CD y ejecutarse en una RTX 3090 con 128K de contexto y 170-223 tokens por segundo.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla, facturas o documentos escaneados junto con la consulta del usuario en una sola conversacion multi-turno.
- Analisis de documentos largos: con 128K de contexto y 11/11 en multi-needle recall a 69K tokens, es adecuado para resumir contratos, informes tecnicos o expedientes que no caben en modelos de contexto corto.
- Agentes autonomos con uso de herramientas: el soporte de tool calling en contextos de 52K tokens y la decodificacion MTP permiten construir agentes que encadenan llamadas a shell, API o busqueda web con latencia baja.
- Generacion de codigo en produccion con presupuesto de razonamiento: los perfiles `T2` (low, 8K) y `T3`/`T4` (xhigh con presupuesto de 6144 tokens) ofrecen tasas de exito del 54-70 % en tareas dificiles con tiempos medianos de 11-39 segundos, utiles para revisiones automaticas de parches.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 24 GB con 14,99 GiB de pesos en GPU y embeddings en streaming desde RAM, permite servir el modelo en equipos sin cluster ni GPU de datacenter.
- Evaluacion de cuantizaciones: el repo incluye scripts `qbench` y trazas de evaluacion que permiten reproducir la fidelidad KL frente a BF16 para decidir entre los builds H6, H8 y 6,08 bpw.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX 3090 (24 GB) con TabbyAPI y ExLlamaV3 1.7.5, contexto 128K, `max_batch_size: 4`, `vision_offload: true` y `draft_mode: mtp`:

| Benchmark | v1.3 H6 (1.7.1) | v2.0 H6 (1.7.5) | v2.0 H8 (1.7.5) |
|---|---|---|---|
| Codigo sin think (37 casos) | 23 → 29/37 | 33 → 33/37 | 26 → 26/37 |
| Codigo `xhigh` (tope 8K, 37 casos) | 32/37 (0 trunc) | 21/37 (3 trunc) | 28/37 (1 trunc, 6/8 perfectos) |
| Velocidad media de decodificacion `xhigh` | 163,5 T/s | 170,0 T/s | 171,6 T/s |
| Codigo en caliente (LRU, MTP-3) | no disponible | no disponible | 223,3 T/s (0,06 s TTFT, 79 % aceptacion) |
| Multi-needle recall 69K tokens | 11/11 (24,9 T/s) | 11/11 (27,2 T/s) | 11/11 (31,1 T/s) |
| Tool call profundo 52K (`xhigh`) | `bash` (151 tok) | `bash` (1.190 tok, bucle) | `bash` (127 tok, sin bucle) |
| Italiano x5 (CJK / UTF-8 invalido / bucles) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 1 |
| Rechazos (10 prompts) | 0/10 | 0/10 | 0/10 |
| VRAM en reposo / pico (de 24 GiB) | 18,70 / 19,34 GiB | 18,83 / 19,50 GiB | 18,95 / 19,61 GiB |

Fidelidad de cuantizacion frente a BF16 (PPL 1,27787) medida con `qbench` sobre una traza sintetica en ingles de 24 filas:

| Build | KL mediana | KL media | ΔPPL vs BF16 |
|---|---|---|---|
| 3.65 HQ2 H6 NG8 | 0,0004 | 0,0489 | +3,01 % |
| 3.65 HQ2 H8 NG8 | 0,0004 | 0,0488 | +3,01 % |
| 6.08 HQ2 H8 NG8 | 0,0001 | 0,0160 | +0,02 % |

Ajuste del modo think (4 tareas dificiles x 3 semillas = 63 casos, build 3.65 H8):

| Perfil | Aciertos | Perfectos | Truncados al tope | Bucles | Tokens medianos | Tiempo mediano |
|---|---|---|---|---|---|---|
| T0 · xhigh, 8K, DRY 0.4 | 22/63 (34,9 %) | 3/12 | 4/12 | 12/12 | 7.292 | 43,6 s |
| T1 · high, 8K, DRY 0.4 | 26/63 (41,3 %) | 5/12 | 4/12 | 7/12 | 5.633 | 31,3 s |
| T2 · low, 8K, DRY 0.4 | 34/63 (54,0 %) | 4/12 | 0/12 | 3/12 | 2.190 | 11,4 s |
| T3 · xhigh, 8K, budget 6144 | 35/63 (55,6 %) | 4/12 | 0/12 | 7/12 | 6.974 | 38,0 s |
| T4 · xhigh, 8K, budget 6144, DRY 0.5 | 44/63 (69,8 %) | 5/12 | 2/12 | 10/12 | 7.045 | 39,3 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos en GPU: 14,87 GiB (3.65 H6), 14,99 GiB (3.65 H8) y 24,53 GiB (6.08 H8), excluyendo embeddings y vision descargados a RAM y el `ngram_embedding` en streaming.
- VRAM total medida en RTX 3090 con contexto 128K: 18,70-18,95 GiB en reposo y 19,34-19,61 GiB en pico, dentro de los 24 GiB disponibles.
- GPU objetivo del build 3.65 bpw: 24 GB, en concreto RTX 3090 y RTX 4090.
- El build 6.08 bpw requiere 32 GB o mas, o configuraciones multi-GPU.
- Opciones de despliegue: ExLlamaV3 1.7.5 con TabbyAPI; la libreria declarada es `exllamav3`. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Throughput medido: 170,0-171,6 T/s en decodificacion `xhigh` y 223,3 T/s en codigo en caliente con MTP-3, con TTFT de 0,06 s y 79 % de aceptacion.
- Requiere `EXL3_NGRAM_STREAM=1` y `vision_offload: true` para mantenerse dentro de 24 GB con contexto 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 EXL3 3.65 H8 (este) | 35B totales / 3B activos | 128K | KL media 0,0488 vs BF16, +3,01 % PPL | Apache 2.0 | Hugging Face, 57 descargas |
| Qwen4-35B-A3B-Unbound v2.0 EXL3 3.65 H6 | 35B totales / 3B activos | 128K | KL media 0,0489 vs BF16, +3,01 % PPL | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound v2.0 EXL3 6.08 H8 | 35B totales / 3B activos | 128K | KL media 0,0160 vs BF16, +0,02 % PPL | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound v2.0 BF16 (fuente) | 35B totales / 3B activos | 128K | Referencia (PPL 1,27787) | Apache 2.0 | Hugging Face (nokeepai) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,65 bpw introduce una perdida de perplejidad del 3,01 % frente a BF16; para tareas sensibles a la precision conviene usar el build 6.08 bpw.
- En el build H8 se observo un bucle en una de las cinco pruebas en italiano, aunque sin caracteres CJK ni UTF-8 invalido.
- El perfil `xhigh` con tope de 8K produce truncamientos (3/37 en v2.0 H6) y bucles frecuentes (12/12 en el perfil T0); conviene usar presupuesto de razonamiento o el perfil `low`.
- En tool calling profundo a 52K tokens, el build H6 entro en un bucle de 1.190 tokens con `bash`, mientras que H8 lo resolvio en 127 tokens.
- Las pruebas de codigo con una sola tirada (`n=1`, `temp=1.0`) tienen una varianza de +-4 a 6 casos, por lo que no deben usarse como unica referencia de calidad.
- Los datos de fidelidad KL se midieron sobre una traza sintetica en ingles de 24 filas; no hay evaluacion multilingue ni de vision publicada.
- Los idiomas soportados no estan declarados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben conservar los avisos de atribucion correspondientes.
- El modelo requiere ExLlamaV3 1.7.5 o superior; no es compatible con otros runtimes sin reconversion.
- Los embeddings de n-gramas (20,80 GB) deben residir en disco o RAM y transmitirse en streaming, lo que anade requisitos de almacenamiento y ancho de banda de memoria.
- La model card marca `inference: false`, por lo que el repo no incluye un ejemplo de inferencia listo para usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h8-ng8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Fuente BF16 v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/1995ec9181713b29a54df791ddb2146a9c2b1c07
- Build hermano 3.65 H6: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-3.65bpw-hq2-h6-ng8
- Build hermano 6.08 H8: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8
- ExLlamaV3 (commit referenciado): https://github.com/turboderp-org/exllamav3/tree/030a1bd4e710207af7d1020d59dfc69eece2b337
- Sitio del autor del modelo base: https://nokeep.ai
