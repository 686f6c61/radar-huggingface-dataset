# Lazyshu/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de arquitectura híbrida desarrollado por Lazyshu (publicado también bajo la colección EmotionMachine) con 2.974.952 parámetros, lo que lo sitúa en la categoría de small language model (SLM) por debajo de los 3 millones de parámetros. Su diseño combina capas de atención lineal Gated DeltaNet-2 con capas de atención GQA clásica en un único pasaje de 8 capas, con FFN de tipo ReLU² de tamaño decreciente y mecanismos de mezcla local (Token Smear, Canon A/C) y Full Attention Residuals. Emplea un tokenizador BPE a nivel de byte con vocabulario de 4.096 tokens y una longitud de contexto nativa de 1.024 tokens.

El modelo está pensado como banco de pruebas de investigación para arquitecturas híbridas eficientes en contextos de recursos extremadamente limitados. Su relevancia actual radica en que demuestra que es posible combinar mecanismos de atención lineal con atención cuadrática en modelos de menos de 3M de parámetros y obtener resultados competitivos en leaderboards de SLM: figura en tercera posición de 49 modelos por debajo de 3M en Open SLM (índice II de 7,54) y tercero en BETU (Overall 14,59), con un ArithMark-4 del 26,71 %, el más alto del top 3.

La licencia es MIT tanto para pesos como para código, y los pesos se distribuyen en formato safetensors con código personalizado (`custom_code`), lo que exige confiar en la implementación del autor al cargarlo con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal de 8 capas en un solo pasaje: 3 capas Gated DeltaNet-2 + 5 capas GQA |
| Parametros totales | 2.974.952 (655.360 de embeddings atados + 2.319.592 de backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos |
| Tipos de cuantizacion | No disponible (el repo pesa 0.0 GB y no se listan variantes GGUF/quantizadas) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors, con código personalizado (`PyraLM3Mv3ForCausalLM`) |
| Hidden size | 160 |
| Tokenizador | BPE a nivel de byte, vocabulario 4.096, dígitos individuales, sin BOS, PAD=0, EOS=1 |
| Codificación posicional | Partial RoPE, fracción 0,5 |
| FFN | ReLU² con dimensiones [656, 624, 592, 560, 528, 496, 464, 448] |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido de 8 capas organizado en dos etapas dentro de un único pasaje. Las tres primeras capas usan Gated DeltaNet-2 con 4 cabezas de 40 dimensiones y convolución local de kernel 4, un mecanismo de atención lineal con estado recurrente que reduce el coste frente a la atención completa. Las cinco capas restantes usan GQA con 4 cabezas de consulta y 2 de clave/valor, head_dim de 40, QK-Norm, puerta de salida y Value Residual entre capas. Las FFN emplean activación ReLU² con dimensiones que decrecen progresivamente desde 656 hasta 448, lo que reduce parámetros en las capas profundas.

Sobre esa base se añaden mecanismos de mezcla local y de profundidad: Full Attention Residuals, Token Smear y Canon A/C con k=4. La codificación posicional es Partial RoPE con fracción 0,5. El tokenizador es un BPE a nivel de byte de 4.096 entradas con dígitos individuales, sin token BOS y con PAD=0 y EOS=1. No se han publicado en la información disponible detalles sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron fases de RLHF, DPO o instrucción.

## Capacidades

- Generación de texto causal en inglés, con contexto nativo de 1.024 tokens.
- Razonamiento básico de sentido común y comprensión lectora a escala de 3M de parámetros (resultados en ARC-E, ARC-C, PIQA, HellaSwag).
- Aritmética elemental: ArithMark-4 de 26,71 %, la puntuación más alta del top 3 en Open SLM por debajo de 3M.
- Teoría de la mente (ToM 32,60) y evaluación tipo BMB (41,71) según el leaderboard BETU.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como referencia reproducible para estudiar el equilibrio entre capas de atención lineal (Gated DeltaNet-2) y capas de atención cuadrática (GQA) en modelos de menos de 3M de parámetros, con código y pesos abiertos bajo MIT.
- Benchmarking de SLM: útil como línea base en evaluaciones comparativas de modelos por debajo de 3M en leaderboards como Open SLM y BETU, donde ya está registrado con resultados oficiales.
- Experimentos de destilación y poda: su tamaño reducido y su tokenizador de 4.096 entradas lo hacen adecuado como alumno en pipelines de destilación desde modelos mayores o como punto de partida para estudios de pruning y cuantización.
- Prototipado educativo: permite ejecutar inferencia en CPU o en GPU de gama baja para demostrar conceptos de atención lineal, RoPE parcial y FFN con ReLU² sin requerir infraestructura.
- Evaluación de tokenizadores a nivel de byte: el diseño con dígitos individuales y vocabulario pequeño de 4.096 entradas permite estudiar el impacto del tokenizador en tareas aritméticas y de razonamiento simbólico.
- Pruebas de despliegue con `custom_code`: sirve para validar flujos de carga con `trust_remote_code=True` en transformers y para medir latencia de modelos híbridos en entornos de producción simulados.

## Benchmarks y rendimiento

Resultados oficiales en Open SLM (protocolo FP32, TF32 off, sin BOS, contexto 512; precisión en porcentaje):

| Modelo | Params | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 7,54 | 27,72 | 37,58 | 22,01 | 58,27 | 26,71 | 34,90 |
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45 | 37,75 | 23,12 | 61,43 | 24,30 | 35,50 |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25 | 38,09 | 22,61 | 59,19 | 24,53 | 37,60 |
| Nexus-v1-3M | 2,99M | 6,92 | 27,04 | 37,08 | 21,84 | 58,38 | 25,54 | 36,00 |
| TinyBrainBot-3M-v2-Base | 2,94M | 6,73 | 27,38 | 37,21 | 25,00 | 56,58 | 25,76 | 44,60 |

Resultados oficiales en BETU SLM (misma categoría 1M ≤ parámetros < 3M):

| Modelo | Params | Overall | Quality | HS | ARC-E | PIQA | AM3 | ToM | BMB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 14,59 | 13,58 | 27,72 | 37,58 | 58,27 | 34,90 | 32,60 | 41,71 |
| LX6-V0.2-3M | 2,99M | 21,97 | 19,49 | 27,53 | 32,66 | 54,03 | 81,40 | 31,75 | 36,86 |
| LX6-3M | 2,99M | 16,57 | 15,16 | 27,53 | 32,15 | 53,54 | 63,20 | 31,65 | 35,71 |
| GPT-S3-3M | 2,97M | 13,54 | 12,74 | 27,68 | 34,76 | 57,02 | 38,90 | 33,65 | 38,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 2,97M de parámetros; en FP32 ocupa aproximadamente 12 MB de pesos, en FP16 unos 6 MB y en cuantización de 8 bits unos 3 MB, más el estado de KV cache y las activaciones, que son despreciables para contexto 1.024.
- GPU recomendadas: cualquier GPU moderna o incluso CPU; no requiere A100, H100 ni RTX 4090. Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores, y también en Apple Silicon y CPU con AVX2.
- Cabe en consumer GPU: sí, en todas las gamas, con un uso de memoria mínimo.
- Opciones de despliegue: transformers con `trust_remote_code=True` (clase `PyraLM3Mv3ForCausalLM`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de variantes GGUF en el repo sugiere que no hay soporte directo en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | II (AM4) | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | MIT | Hugging Face y ModelScope |
| GPT-S3.2-3M | 2,97M | No disponible | 9,07 | No disponible | No disponible | Hugging Face |
| LX6-V0.2-3M | 2,99M | No disponible | No disponible | 21,97 | No disponible | Hugging Face |
| Nexus-v1-3M | 2,99M | No disponible | 6,92 | No disponible | No disponible | Hugging Face |

Frente a GPT-S3.2-3M, PyraLM-3M obtiene mejor ArithMark-4 (26,71 frente a 24,30) pero peor índice II (7,54 frente a 9,07) y peor PIQA (58,27 frente a 61,43). Frente a LX6-V0.2-3M, PyraLM-3M queda por debajo en BETU Overall (14,59 frente a 21,97), aunque supera a LX6-V0.2-3M en ARC-E (37,58 frente a 32,66) y BMB (41,71 frente a 36,86). No se dispone de datos de contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (2,97M de parámetros): la calidad del texto generado es muy limitada y no es apta para producción en tareas de generación abierta; los benchmarks reflejan un rendimiento propio de un modelo de investigación.
- Contexto nativo de solo 1.024 tokens: insuficiente para conversaciones multi-turno largas, documentos extensos o tareas de recuperación.
- Entrenamiento y datos no documentados: no se especifica el corpus, el número de tokens ni si hubo fases de alineación (RLHF/DPO), lo que impide evaluar sesgos y riesgos de alucinación con rigor.
- Idioma: solo inglés según la etiqueta; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación: alto por la escala del modelo; no debe usarse en aplicaciones donde la veracidad factual sea crítica.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero el código personalizado (`custom_code`) exige `trust_remote_code=True`, lo que implica ejecutar código del autor y revisar su contenido antes de desplegarlo.
- Tokenizador con vocabulario de 4.096 entradas: puede penalizar la eficiencia en tareas con vocabulario amplio y no está optimizado para idiomas distintos del inglés.
- Sin variantes cuantizadas publicadas: no hay GGUF ni otros formatos listos para llama.cpp u Ollama, por lo que el despliegue fuera de transformers requiere trabajo adicional.
- Repo de tamaño 0.0 GB: los pesos son muy pequeños, pero conviene verificar la integridad de los archivos safetensors antes de usarlos en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-3M
- Modelo en Hugging Face (colección EmotionMachine): https://huggingface.co/EmotionMachine/PyraLM-3M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Colección PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- Repositorio de la model card en inglés: https://huggingface.co/Lazyshu/PyraLM-3M/blob/main/README.md
- Versión en chino simplificado: https://huggingface.co/Lazyshu/PyraLM-3M/blob/main/README_zh.md
- Fuente fijada del leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/e065a026a352782f5360e4e203d38cb616b6d873
- Modelo comparable GPT-S3.2-3M: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Modelo comparable LX6-V0.2-3M: https://huggingface.co/lix543/LX6-V0.2-3M
- Modelo comparable Nexus-v1-3M: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
