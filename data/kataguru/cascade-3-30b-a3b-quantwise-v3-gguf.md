# kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF

## Resumen

Cascade-3-30B-A3B-QuantWise-v3-GGUF es una familia de cuantizaciones GGUF de precisión mixta publicada por el usuario kataguru sobre el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer híbrido con mezcla de expertos (MoE) de 31,58 mil millones de parámetros totales y aproximadamente 3,5 mil millones activos. El objetivo del proyecto es reducir el peso del modelo hasta niveles compatibles con GPU de consumo (16-32 GiB de VRAM) sin recurrir a poda de expertos ni de neuronas, manteniendo la compatibilidad con `llama.cpp` estándar y LM Studio.

La relevancia inmediata de esta publicación es técnica: introduce el método "QuantWise v3", que corrige tres problemas específicos de cuantizar modelos con activaciones squared-ReLU y dimensiones no divisibles por el tamaño de bloque estándar de `llama.cpp` (QK_K = 256). El resultado es una familia de tres ficheros GGUF (19,47 GiB, 14,06 GiB y 13,63 GiB) que, según las mediciones del autor, acercan el rendimiento de un modelo de 31,58B en BF16 a GPUs de 16 GiB.

El modelo soporta generación de texto multilingüe (inglés, finés y otros idiomas europeos), razonamiento y código, y se distribuye bajo licencia NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-2 + atención con MoE squared-ReLU (23 expertos de 128 neuronas por capa en capas MoE) |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | ~3,5B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: `IQ4_NL`, `Q5_0`, `Q2_0`, `MXFP4`; embeddings `BF16` en CPU; método GPTQ con compensación ridge squared-ReLU y polaridades `±d` |
| Idiomas soportados | Inglés (en), finés (fi), multilingüe (etiqueta `multilingual`); evaluación propia en 6 idiomas europeos |
| Licencia | `nvidia-open-model-license` (etiqueta Hub: `license:other`) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` es un transformer híbrido que combina capas Mamba-2 con capas de atención y una mezcla de expertos con activación squared-ReLU, es decir, `max(0, x·W_up)^2`, en lugar del SwiGLU convencional. La configuración MoE usa 23 expertos de 128 neuronas por capa, lo que da los aproximadamente 3,5B de parámetros activos sobre 31,58B totales. Las dimensiones internas (2688 y 1856) no son divisibles por QK_K = 256, lo que afecta directamente a la cuantización estándar.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La contribución del repositorio QuantWise v3 no es de entrenamiento sino de cuantización: aplica Cholesky GPTQ con alineación de bloques sobre `W_up`, resuelve de forma cerrada el objetivo de compensación ridge para `W_down` sobre activaciones `relu2` cuantizadas, y empaqueta en formatos nativos de bloque ≤ 64 (`Q2_0`, `MXFP4`, `IQ4_NL`, `Q5_0`) con búsqueda de polaridades `+d` y `-d` bajo una puerta de aceptación estricta sobre validación retenida. Los embeddings `token_embd.weight` se mantienen en BF16 y residen en CPU para liberar VRAM. El autor declara 0 % de poda de expertos y 0 % de poda de neuronas en todos los ficheros.

## Capacidades

- Generación de texto conversacional y multilingüe, con énfasis particular en inglés y finés.
- Razonamiento mediante modo de pensamiento (etiquetas think), desactivable para tareas de ejecución directa de código.
- Generación de código, evaluada en HumanEval y HumanEval+ con ejecución en sandbox (164 problemas).
- Razonamiento científico de nivel avanzado, evaluado en GPQA-Diamond (198 preguntas, con límite de 4096 tokens).
- Soporte de conversación multi-turno mediante plantilla Jinja (`--jinja` en `llama-server`).
- Compatibilidad con tool calling y function calling heredada del modelo base (no se detalla su cobertura específica en la información disponible).
- Inferencia compatible con `llama.cpp` estándar sin modificaciones (build ≥ b13709), LM Studio y cualquier runtime que consuma GGUF.
- Aceptación de `enable_thinking` y `max_tokens` como parámetros de control de razonamiento.

## Casos de uso

- Generación de código en producción sobre GPU de 16 GiB: el fichero `14.1GiB-IQ4NL-Q2_0` alcanza 81,71 % en HumanEval+, estadísticamente equivalente al BF16 en HumanEval (85,37 % frente a 85,98 %, p = 1,000), lo que permite desplegar un modelo de 31,58B en una RTX 5060 Ti o 4080 con un consumo de VRAM ajustado.
- Asistente de desarrollo integrado en CI/CD: el modelo puede ejecutarse en un servidor con una RTX 5090 a 396,8 tok/s en el fichero de 14,1 GiB, integrándose en pipelines de revisión de código y generación de parches sin requerir GPUs de centro de datos.
- Atención al cliente multilingüe en Europa: la evaluación Euro-120 del autor no muestra contaminación de scripts CJK y cirílico (0/120), lo que lo hace adecuado para soporte en inglés, finés y otras seis lenguas europeas.
- Investigación en entornos con recursos limitados: la cuantización de 13,63 GiB (MXFP4 + Q2_0) permite trabajar con un modelo de 31,58B en GPUs de 16 GiB con margen para KV cache, útil para grupos de investigación sin acceso a A100/H100.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica scripts y resultados de KLD frente al BF16 exacto, lo que sirve como material de referencia para estudiar la asimetría de polaridad en arquitecturas squared-ReLU.
- Despliegue en portátiles Apple Silicon de 32 GB o más: el fichero `19.5GiB-RCO` cabe en Mac de 32 GB, permitiendo ejecutar un MoE de 31,58B en hardware de consumo.
- Razonamiento científico con modo think activado: los 58,08 % en GPQA-198 @ 4k del fichero RCO lo hacen viable para asistencia en preguntas técnicas avanzadas sobre GPU de 24-32 GiB.

## Benchmarks y rendimiento

Mediciones del autor con `llama-server b13709 --jinja`, T = 0,0, top_p = 1,0, repeat_penalty = 1,0, `-ngl 99 -fa 1` en RTX 5090 y RTX 5060 Ti.

| Fichero / variante | Tamaño (GiB) | EN KLD | Code KLD | FI KLD | Avg KLD | HumanEval | HumanEval+ | GPQA-198 @ 4k | Euro-120 bleed | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base oficial BF16 | 58,84 | referencia | referencia | referencia | referencia | 85,98 % | 80,49 % | 54,55 % | 0/120 | no disponible |
| QuantWise v3 RCO | 19,47 | no disponible | no disponible | no disponible | 0,0377 | no disponible | 83,54 % | 58,08 % | 0/120 | 375,3 (RTX 5090) |
| QuantWise v3 IQ4_NL-Q2_0 | 14,06 | no disponible | no disponible | no disponible | 0,2105 | 85,37 % | 81,71 % | 36,87 % | 0/120 | 127,0 (5060 Ti 16G); 396,8 (5090) |
| QuantWise v3 MXFP4-Q2_0 | 13,63 | no disponible | no disponible | no disponible | 0,2365 | no disponible | no disponible | no disponible | no disponible | ~130+ (5060 Ti 16G) |
| Stock `llama-quantize` (referencia del autor) | ~18 | no disponible | no disponible | no disponible | no disponible | no disponible | 19,51 % | 9,09 % | no disponible | no disponible |

Notas de las mediciones: EvalPlus HumanEval/HumanEval+ con N = 164, `enable_thinking = False`, `max_tokens = 1024`; GPQA-Diamond con N = 198, `enable_thinking = True`, `max_tokens = 4096`; KLD con `llama-perplexity --kl-divergence` sobre 12×512 tokens retenidos por dominio (EN, código, FI) frente a logits BF16 exactos. El autor reporta que la variante IQ4_NL-Q2_0 reduce el KLD retenido 5,69× frente a la cuantización stock, con un 76,39 % menos de MSE no visto, y que la variante RCO logra paridad estadística en HumanEval, HumanEval+, GPQA-Diamond y Euro-120 a 3,02× menos tamaño.

## Requisitos de hardware

- VRAM estimada: 13,63 GiB (variante MXFP4-Q2_0), 14,06 GiB (variante IQ4_NL-Q2_0) y 19,47 GiB (variante RCO), más KV cache y overhead del runtime. Los embeddings `token_embd.weight` residen en CPU en BF16 y no consumen VRAM.
- GPUs recomendadas: RTX 3090, RTX 4090 o RTX 5090 para la variante RCO; RTX 5060 Ti 16G, RTX 4080 o RTX 5080 para la variante de 14,06 GiB; GPU de 16 GiB con margen extra para la de 13,63 GiB.
- Cabe en GPU de consumo: sí, incluidas RTX 5060 Ti 16G y RTX 4080/5080 en las variantes de 14 GiB, y Apple Silicon de 32 GB o más para la variante RCO.
- Opciones de despliegue: `llama.cpp` (build ≥ b13709, `llama-server` con `--jinja` y `-fa 1`), LM Studio, y cualquier runtime compatible con GGUF (no se documenta vLLM, TGI ni Ollama en la información proporcionada).
- Latencia y throughput: 375,3 tok/s (tg128, RCO, RTX 5090), 396,8 tok/s (tg128, IQ4_NL-Q2_0, RTX 5090), 127,0 tok/s (tg128, IQ4_NL-Q2_0, RTX 5060 Ti 16G), ~130+ tok/s (tg128, MXFP4-Q2_0, RTX 5060 Ti 16G). Latencia por token no publicada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Tamaño desplegable | Rendimiento reportado |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B QuantWise v3 (RCO) | 31,58B / ~3,5B | no disponible | NVIDIA Open Model License | 19,47 GiB | HumanEval+ 83,54 %, GPQA-198 58,08 % |
| Cascade-3-30B-A3B QuantWise v3 (IQ4_NL-Q2_0) | 31,58B / ~3,5B | no disponible | NVIDIA Open Model License | 14,06 GiB | HumanEval+ 81,71 %, GPQA-198 36,87 % |
| Cascade-3-30B-A3B BM16 oficial | 31,58B / ~3,5B | no disponible | NVIDIA Open Model License | 58,84 GiB | HumanEval+ 80,49 %, GPQA-198 54,55 % |
| Cuantización stock `llama-quantize` | 31,58B / ~3,5B | no disponible | NVIDIA Open Model License | ~18 GiB | HumanEval+ 19,51 %, GPQA-198 9,09 % |

No se dispone de datos comparativos con modelos alternativos de otros autores (misma categoría MoE de ~30B con activación squared-ReLU); los únicos puntos de comparación publicados son el BF16 oficial y la cuantización stock de `llama.cpp`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el modelo base y los datos de entrenamiento podrían introducir sesgos lingüísticos o culturales no evaluados.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o hallucination rate; como modelo de lenguaje, persiste el riesgo habitual, especialmente en modo de razonamiento sin verificación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la ficha. La evaluación GPQA del fichero IQ4_NL-Q2_0 está limitada a 4k tokens y muestra una brecha de −17,68 pp frente al BF16 (36,87 % frente a 54,55 %, p = 1,1×10⁻⁵), lo que indica degradación notable en razonamiento científico profundo con cuantización agresiva.
- Restricciones de licencia: la NVIDIA Open Model License condiciona el uso comercial; es necesario revisar los términos del acuerdo antes de desplegar en producción.
- Caveats para producción: el repositorio lleva 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación independiente de la comunidad; los resultados son autoinformados por el autor. La compatibilidad requiere `llama.cpp` ≥ b13709 y `--jinja`. Los embeddings en CPU suponen un cuello de botella adicional en máquinas con poca RAM. El fichero de 13,63 GiB no tiene evaluación de benchmarks más allá de KLD.
- No se documenta el soporte de tool calling, agentes ni multi-step reasoning de forma explícita; solo se hereda del modelo base sin cuantificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Preprint Zenodo (DOI): https://doi.org/10.5281/zenodo.25645040
- Registro Zenodo: https://zenodo.org/record/25645040
- Repositorio de código: https://github.com/kataguru/LLM_train
- Script de cuantización (en el repo del modelo): `cascade3_gptq_q20_engine.py`
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
