# LeonidasTGBU/Temple-Tiny-Phi4-Mini-Complete

## Resumen

Temple-Tiny-Phi4-Mini-Complete es un paquete de publicación autocontenido de un modelo de generación de texto basado en la arquitectura Phi3ForCausalLM, publicado por el usuario LeonidasTGBU (etiquetado como temple-models / runa-os) el 25 de diciembre de 2026. Los metadatos del Hub indican 3.836.021.760 parámetros y un único shard de safetensors de aproximadamente 7,15 GiB, empaquetado con el motivo de instrucciones de chat y licencia no especificados.

El bundle incluye no solo el checkpoint en sí, sino también parches de motor (`temple_vllm_plugin`, `serving_kernels`, kernels de cuantización 5-trit), cartuchos engram (sidecars con métricas de NLL) y un manifiesto de integridad SHA-256. Se trata de una distribución experimental orientada a investigación en inferencia y cuantización, más que a un lanzamiento de modelo con documentación de entrenamiento publicada.

Su relevancia actual radica en el interés del ecosistema por técnicas de compresión más agresivas (5-trit, engrams de memoria) sobre modelos de 3–4 B, pero toda evaluación debe hacerse con cautela: el repositorio tiene 0 descargas y 0 likes, la licencia no está declarada y el autor no documenta datos de entrenamiento ni origen de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only, según `config`/`model.safetensors`); 32 capas, 3072 de dimensión oculta, 24 cabezas de atención y 8 cabezas KV, head_dim 128, 0 expertos |
| Parametros totales | 3.836.021.760 (≈3,84 B) |
| Parametros activos | No aplica (no es MoE; el campo `experts` del receipt es 0) |
| Longitud de contexto | No especificada en la model card; el receipt de serving mide configuraciones evaluadas a 4096, 32768 y 204800 tokens (la última no implica soporte entrenado). El ejemplo de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | bfloat16 (pesos publicados); artefactos de cuantización 5-trit ("H-Tern") incluidos en `htern/` con `packed_5trit_kernel.py` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un único shard, 7,15 GiB), compatibilidad con `transformers`, TGI y endpoints compatibles |

## Arquitectura y entrenamiento

El modelo usa `Phi3ForCausalLM`, una arquitectura transformer decoder-only con Grouped-Query Attention (24 cabezas de query, 8 de key/value, head_dim 128) y 32 capas. El receipt de serving repite esa geometría (`layers: 32, hidden: 3072, heads: 24, kv_heads: 8`) y confirma `dtype: bfloat16`. Con 3,84 B de parámetros cifrados en 7.672.043.520 bytes de pesos, la geometría encaja con la familia Phi-4-mini de Microsoft, aunque el autor no declara explícitamente la procedencia ni la relación con el modelo de referencia.

No hay información publicada sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o procedimiento de afinado. Lo que sí se documenta es el componente de empaquetado experimental: un sidecar `engrams/quad/` (NLL base 3,624683, NLL con engram 3,135182, NLL con hash barajado 3,404573) y un cartucho "Cuckoo" v2 (`base_nll=3,122772`, `plugged_nll=0,395281`, `nll_gain=2,727491`), además de parches de motor (`temple_vllm_plugin`, `serving_kernels`) y un kernel `packed_5trit_kernel.py`. Estas cifras provienen solo del autor y no son reproducibles sin acceso al pipeline.

## Capacidades

- Generación de texto conversacional en formato instruct/chat (tag `conversational`).
- Razonamiento matemático de tipo GSM8K: `exact_match` de 0,7559 (strict-match) y 0,7612 (flexible-extract) según el receipt incluido.
- Seguimiento de instrucciones según IFEval: `prompt_level_strict_acc` de 0,4843 y `loose_acc` de 0,5213.
- Soporte de function calling / tool calling: **no documentado** en la información disponible.
- Capacidades de visión, audio o multimodales: **no documentadas**.
- Modo de razonamiento explícito con etiquetas think: **no mencionado** en la model card.
- Multilingüismo: **no disponible** (idiomas no declarados).
- Despliegue compatible con `transformers`, `text-generation-inference` (tag) y endpoints óptimos, con plugin específico de vLLM.

## Casos de uso

- Tutor de matemáticas de nivel escolar: el resultado en GSM8K (0,76) indica que el modelo resuelve problemas aritméticos de varios pasos con un `doc_to_text` de formato Question/Answer; es adecuado para chatbots educativos siempre que se supervise la respuesta final.
- Automatización de generación de texto en entornos de investigación: el bundle incluye cuantización 5-trit y kernels de empaquetado, lo que permite probar técnicas de baja precisión y medir la degradación frente a bfloat16 sin preparar infraestructura adicional.
- Evaluación de infraestructura de inferencia: el receipt de roofline (`ceiling_tps`) permite comparar rendimiento medido frente a techo teórico en RTX 3090 y en DDR4/DDR5, útil para estudios de eficiencia de memoria y KV cache.
- Chatbot conversacional en CPU/GPU de consumo: con 3,84 B de parámetros en bfloat16 (~7,15 GiB) puede servirse en una GPU de 16 GB o comprimido en cuantizaciones que reduzcan el peso por debajo de 4 GB, encajando en portátiles con GPU discreta o en equipos con VRAM moderada.
- Generación de código asistida: aunque no se documentan benchmarks de código, un modelo de esta escala con formato instruct sirve para autocompletar fragmentos cortos y explicar código en IDE, con supervisión humana.
- Pipeline experimental de "engrams" o memoria externa: los sidecars `engrams/quad` y `engrams/v2` incluyen métricas de NLL, lo que permite estudiar inyección de conocimiento externa sobre un modelo base de 3,8 B sin reentrenar.
- Pruebas de formato y seguimiento de instrucciones: IFEval arroja un 0,52 en `prompt_level_loose_acc`, suficiente para validar generadores de instrucciones estructuradas en entornos de pruebas internas, no para producción crítica.

## Benchmarks y rendimiento

Datos derivados del receipt "Verified Evaluation Receipt" de la model card (solo IFEval y GSM8K):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| IFEval | `prompt_level_strict_acc` | 0,4843 (±0,0215) | 541 muestras |
| IFEval | `prompt_level_loose_acc` | 0,5213 (±0,0215) | 541 muestras |
| IFEval | `inst_level_strict_acc` | 0,6019 | stderr no disponible |
| IFEval | `inst_level_loose_acc` | 0,6319 | stderr no disponible |
| GSM8K | `exact_match` (strict-match) | 0,7559 (±0,0118) | 1319 muestras, 5-shot |
| GSM8K | `exact_match` (flexible-extract) | 0,7612 (±0,0117) | 1319 muestras, 5-shot |

No se han publicado resultados de MMLU, HumanEval, MBPP, ARC, HellaSwag ni benchmarks multilingües en la información disponible. Las métricas de NLL de los sidecars engram (`base_nll`, `plugged_nll`) corresponden a evaluaciones internas del autor y no son comparables con benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los pesos ocupan 7,15 GiB; con caché KV a 4096 tokens (536.870.912 bytes ≈ 0,5 GiB) el mínimo práctico es ~8 GiB, más overhead de runtime. A 32768 tokens la caché KV sube a ~4 GiB, por lo que se requiere ~12–13 GiB.
- GPU recomendadas: RTX 3090 (24 GB) para servir hasta 32K de contexto sin apuros; RTX 4090, A100 o H100 para contextos mayores y mayor throughput. El receipt cifra el techo de throughput en RTX 3090 en 114 tokens/s a 4096 tokens y 78 tokens/s a 32768.
- ¿Cabe en consumer GPU?: sí en tarjetas de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) si el contexto se limita a unos pocos miles de tokens; con cuantización 5-trit o cuantizaciones alternativas bajaría el requisito por debajo de 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `vllm serve` con el plugin `engine_patches/temple_vllm_plugin`, `text-generation-inference` (tag oficial) y cualquier runtime compatible con safetensors Phi3. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: el receipt "P4 Roofline" calcula techos teóricos de 114 tokens/s (RTX 3090, 4096), 78 tokens/s (RTX 3090, 32768) y valores medidos sobre techo de 0,456 y 0,665 en DDR5, además de ratios en DDR4. No se publican latencias p50/p95.

## Comparativa con modelos similares

No se ha publicado información sobre modelos comparables dentro de la documentación del bundle. A título orientativo, el modelo comparte geometría con la familia Phi-4-mini de Microsoft, pero no se aportan datos de rendimiento de esa familia en esta ficha, por lo que la comparativa no está disponible.

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Estado |
|---|---|---|---|---|---|
| Temple-Tiny-Phi4-Mini-Complete | 3,84 B | No especificado (evaluado a 4K–32K) | IFEval 0,48 / GSM8K 0,76 (receipt del autor) | No disponible | Experimental, 0 descargas |
| Phi-4-mini (Microsoft, referencia) | 3,8 B | No disponible | No disponible en este ficha | No disponible | No comparado |
| Alternativas de 3–4 B | No disponible | No disponible | No disponible | No disponible | — |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no es posible garantizar uso comercial, redistribución ni modificación; hay que contactar con el autor antes de producción.
- Sesgos conocidos: no documentados; al heredar un modelo base tipo Phi-4-mini sin pasos de alineamiento documentados, presenta riesgos habituales de sesgos de género, etnia y culturales no medidos.
- Riesgo de alucinación: no se han publicado evaluaciones de *hallucination* ni de calibración; los resultados IFEval (~0,48 strict) indican cumplimiento de instrucciones moderado, no alto.
- Soporte de idiomas no declarado: no se garantiza calidad fuera del inglés; el resultado GSM8K refleja únicamente inglés.
- Cifras de NLL de engranaje y de cuantización 5-trit proceden solo del autor y no son reproducibles desde el repositorio sin el pipeline interno.
- El campo `max-model-len` de 16384 en vLLM no debe interpretarse como contexto entrenado; el receipt incluye una medición a 204800 tokens que consume ~25 GiB de caché KV y es inviable en hardware de consumo.
- Repositorio con 0 descargas y 0 likes el día de publicación: sin validación comunitaria, no hay evidencia independiente sobre calidad, estabilidad o seguridad de los kernels incluidos.
- Requiere `trust_remote_code=True` para cargar la configuración, lo que implica ejecución de código arbitrario del autor; conviene revisar el código antes de instalar en entornos con datos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Phi4-Mini-Complete
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
