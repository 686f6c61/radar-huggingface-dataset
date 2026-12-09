# higa2515/Qwen3.8-27B-QSA-DFly2

## Resumen

Qwen3.8-27B-QSA-DFly2 es un checkpoint de tipo *sidecar drafter* (borrador especulativo) publicado por el usuario higa2515, pensado para acelerar la decodificación del modelo base higa2515/Qwen3.8-27B-QSA-BF16, una variante con atención dispersa QSA derivada de Qwen/Qwen3.8-27B. No es un modelo autónomo: contiene únicamente los pesos del borrador (2,15B parámetros, 76 tensores, BF16), que se acoplan al modelo objetivo para proponer tokens que este verifica en cada ronda de decodificación especulativa. Implementa la arquitectura DFly2 descrita en arXiv:2611.34776, con corrección intrabloque y cabeza de confianza condicional.

La relevancia de esta publicación es fundamentalmente reproducible y de investigación: ofrece pesos BF16 abiertos que permiten verificar de extremo a extremo tres propiedades del diseño DFly2, a saber, caché KV del borrador nula, prefill del borrador nulo y compartición de la caché KV del objetivo y de los índices Top-K de QSA. El autor reporta en una V100 de 32 GB con llama.cpp una aceleración de 1,46x-1,52x sobre la línea base QSA con n_max=3, y una variante híbrida opcional DMTP (arXiv:2611.37561) que alcanza 57,96 t/s de media a 8k.

El checkpoint corresponde al paso 3100 del entrenamiento `dfly2-p6c-angelspec-v2` y se distribuye bajo licencia Apache 2.0 junto con sidecars GGUF preconvertidos en un repositorio hermano. Está etiquetado como *Research Preview* y no como un modelo listo para producción: la cabeza MTP integrada de Qwen3.8-27B sigue siendo más rápida (1,68x-1,76x) sin pesos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque DFly2 de 5 capas en paralelo (drafter especulativo) + IntraBlockCorrection + cabeza de confianza condicional; gamma=6 |
| Parametros totales | 2,15B en el drafter (52.434.944 en el fichero safetensors principal); modelo objetivo Qwen3.8-27B de 27B con 64 capas de backbone (0..63) mas cabeza MTP blk.64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; hereda la ventana del objetivo Qwen3.8-27B (probado hasta 27,4k tokens en las mediciones del autor) |
| Tipos de cuantizacion | BF16 nativo; sidecars GGUF en Q4_K_M, Q8_0 y BF16, mas `qsa-indexer-v2-q8_0.gguf` |
| Idiomas soportados | Ingles y japones (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (sidecars preconvertidos) |

## Arquitectura y entrenamiento

El drafter es un bloque DFly2 de 5 capas que opera en paralelo y lee directamente la caché KV del modelo objetivo en las capas [47, 51, 55, 59, 63], rotada con Hadamard, sin duplicar caché KV propia (0 MiB) ni ejecutar prefill propio (0 ms). Comparte además los índices de bloque Top-K seleccionados por el mecanismo QSA del objetivo (`t_qsa_sel`), lo que reduce el coste de atención del borrador. Incorpora un vocabulario de borrador (`d2t`) de 48.128 identificadores mapeados al vocabulario objetivo de 248.320 tokens, y una cabeza de confianza condicional que decide cuándo proponer borradores.

El entrenamiento corresponde al checkpoint `dfly2-p6c-angelspec-v2`, paso 3100, en BF16. El autor reporta una validación offline con profesor en la que tau (tokens generados por ronda de verificación) alcanza 3,993 con gamma=6, mientras que la decodificación greedy extremo a extremo en llama.cpp sobre V100 baja a tau aproximada de 2,51-2,53 con n_max=3 y 2,74 con n_max=6. La variante DMTP combina la cabeza MTP integrada del objetivo (blk.64) para predecir la primera ranura del borrador y DFly2 para las ranuras 2..N, activable con `LLAMA_DFLY2_DMTP=1`. No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Decodificación especulativa: propone tokens que el modelo objetivo verifica, acelerando la generación sin alterar la distribución del objetivo.
- Compartición de caché KV e índices QSA con el objetivo, lo que evita duplicar memoria y prefill.
- Cabeza de confianza condicional para modular la propuesta de borradores.
- Modo híbrido DMTP opcional que combina la cabeza MTP del objetivo con el drafter.
- Soporte de inferencia en llama.cpp mediante la serie de parches `0001`-`0020` del repositorio kuraneko1/llama.cpp-qsa-sidecar.
- Capacidades lingüísticas heredadas del objetivo: inglés y japonés.
- No es un modelo generativo autónomo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo; esas capacidades dependen del modelo objetivo Qwen3.8-27B.

## Casos de uso

- Aceleración de inferencia en servidores con GPU única: desplegar el drafter junto al objetivo QSA en llama.cpp permite obtener 1,46x-1,52x sobre la línea base QSA en una V100 de 32 GB, útil para reducir latencia en servicios de generación de texto.
- Investigación en decodificación especulativa: los pesos BF16 reproducibles permiten verificar las propiedades de caché KV nula y prefill nulo del diseño DFly2 en entornos controlados.
- Comparación de métodos de borrador: el repositorio del parche incluye una comparación de seis métodos de drafter, lo que facilita evaluar DFly2 frente a alternativas en el mismo pipeline.
- Experimentación con DMTP: activar `LLAMA_DFLY2_DMTP=1` permite medir la ganancia del híbrido MTP+DFly2 en distintos regímenes de longitud de contexto (8k frente a 27,4k).
- Despliegue con cuantización GGUF: usar los sidecars Q4_K_M o Q8_0 del repositorio hermano para reducir huella de memoria en GPUs con menos VRAM.
- Análisis de atención dispersa QSA: los índices Top-K compartidos permiten estudiar el comportamiento de la atención dispersa y su impacto en la aceptación de borradores.
- Reproducibilidad de publicaciones: servir como referencia abierta para replicar los resultados de arXiv:2611.34776 y arXiv:2611.37561.

## Benchmarks y rendimiento

Datos reportados por el autor en una V100 de 32 GB con llama.cpp y operaciones ggml universales:

| Configuracion | Throughput (8k media) | Throughput (27,4k) | Aceleracion vs QSA |
|---|---|---|---|
| QSA baseline | No disponible | No disponible | 1,00x |
| DFly2, n_max=3 | 57,49 t/s | 48,60 t/s | 1,46x-1,52x |
| DFly2 + DMTP hibrido | 57,96 t/s | No disponible | No disponible |
| MTP integrado (blk.64) | No disponible | No disponible | 1,68x-1,76x |

Tau offline con profesor a gamma=6: 3,993. Tau en decodificacion greedy: 2,51-2,53 con n_max=3 y 2,74 con n_max=6. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 4,3 GB en BF16 (fichero `best.safetensors`), mas la memoria del modelo objetivo Qwen3.8-27B.
- VRAM para el objetivo: no disponible con precision; el autor valida en una V100 de 32 GB con el objetivo en formato GGUF.
- GPU recomendadas: V100 32 GB (validada por el autor); previsiblemente A100, H100 y RTX 4090 con cuantizacion adecuada del objetivo, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, con el objetivo en cuantizacion GGUF Q4_K_M y el drafter en Q4_K_M o Q8_0, siempre que la VRAM total lo permita; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp con la serie de parches `0001`-`0020` (Patch `0020`) del repositorio kuraneko1/llama.cpp-qsa-sidecar; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 57,49 t/s de media a 8k y 48,60 t/s a 27,4k con n_max=3 en V100; 57,96 t/s a 8k con DMTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-DFly2 (este) | 2,15B drafter + 27B objetivo | No disponible | 1,46x-1,52x sobre QSA (n_max=3) | Apache 2.0 | Hugging Face, GGUF sidecar |
| Qwen3.8-27B-QSA-BF16 (linea base) | 27B | No disponible | 1,00x (referencia) | No disponible | Hugging Face |
| MTP integrado de Qwen3.8-27B (blk.64) | 0 MB extra | No disponible | 1,68x-1,76x | No disponible | Incluido en Qwen/Qwen3.8-27B |
| DFly2 + DMTP hibrido | 2,15B drafter + MTP | No disponible | 57,96 t/s a 8k | Apache 2.0 | Hugging Face, GGUF sidecar |

No se dispone de comparativas con otros drafters especulativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo higa2515/Qwen3.8-27B-QSA-BF16 y no funciona como `AutoModelForCausalLM`.
- Estado de investigación: etiquetado como *Research Preview*, sin garantías de estabilidad ni de soporte en producción.
- La cabeza MTP integrada del objetivo sigue siendo más rápida (1,68x-1,76x) que DFly2 (1,46x-1,52x), por lo que la ganancia práctica es limitada frente a la alternativa sin pesos extra.
- Dependencia de un fork específico de llama.cpp (serie de parches `0001`-`0020`); no se garantiza compatibilidad con versiones upstream.
- Idiomas limitados a inglés y japonés según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo Qwen3.8-27B, no evaluados de forma independiente en esta ficha.
- La licencia Apache 2.0 cubre el drafter; el uso comercial del objetivo Qwen3.8-27B queda sujeto a su propia licencia, no detallada aquí.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan descartar degradación en la distribución de salida.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- Modelo base QSA BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Sidecars GGUF: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2-GGUF
- GGUFs QSA fusionados: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Objetivo denso sin fusionar: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp con parches sidecar: https://github.com/kuraneko1/llama.cpp-qsa-sidecar
- Informe de verificación: https://github.com/kuraneko1/llama.cpp-qsa-sidecar/blob/main/VERIFICATION.md
- Entrenamiento y diagnósticos DFly2: https://github.com/kuraneko1/qsa-dfly2
- Evaluación y ablaciones: https://github.com/kuraneko1/qsa-dfly2/blob/main/docs/EVALUATION.md
- Créditos: https://github.com/kuraneko1/qsa-dfly2/blob/main/CREDITS.md
- Destilación del indexador QSA: https://github.com/kuraneko1/qsa-indexer-forge
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Paper QSA: https://arxiv.org/abs/2608.30320
- Paper DMTP: https://arxiv.org/abs/2611.37561
