# 0xSero/GLM-5.4-EXL3-3.0bpw

## Resumen

`0xSero/GLM-5.4-EXL3-3.0bpw` es una cuantización EXL3 (ExLlamaV3, codebook MUL1) del modelo base `zai-org/GLM-5.4`, un transformer tipo loop de 744.000 millones de parámetros con arquitectura MoE de 256 expertos por capa. La cuantización aplica un esquema uniforme de 3,00 bits por peso (K=3) a todos los expertos enrutados de las 75 capas MoE, manteniendo en 8,00 bits las capas densas, la atención MLA, los indexadores DSA, los expertos compartidos y el `lm_head`, y en 4,08 bits la capa de borrador MTP (`L78`).

El objetivo declarado es reducir la huella de los expertos enrutados a unos 280 GiB totales para que el modelo quepa en 4 GPU de 96 GB (4× RTX PRO 6000 Blackwell) con más de 1.000.000 de tokens de caché KV en NVFP4 y decodificación especulativa MTP nativa activada. Es relevante porque permite servir un modelo de 744B en hardware de workstation de gama alta en lugar de exigir clústeres de mayor tamaño, con métricas de fidelidad frente al profesor MXFP8 publicadas por el autor.

La model card no documenta el proceso de entrenamiento del modelo base, el contexto máximo oficial ni los idiomas soportados; toda la información disponible se centra en la receta de cuantización y en la verificación de calidad frente al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo loop con MoE: 78 capas físicas / 106 efectivas, bucle de 2 pasadas en `L26..L53`, atención MLA con doble banco SWA-128 + DSA TopK-2048, 256 expertos por capa |
| Parametros totales | 744B (según la model card: "744B Loop Transformer") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona SWA-128 y DSA TopK-2048 como mecanismos de atención, no un contexto máximo declarado) |
| Tipos de cuantizacion | EXL3 MUL1: 3,00 bpw en expertos enrutados (`K=3`), 8,00 bpw en MLP denso, MLA, indexadores DSA, expertos compartidos y `lm_head`, 4,08 bpw en la capa MTP `L78` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-5.4` es un transformer con arquitectura de bucle: 78 capas físicas que, mediante dos pasadas sobre el bloque `L26..L53`, producen 106 capas efectivas. La atención combina MLA (Multi-head Latent Attention) con dos bancos: ventana deslizante de 128 tokens (SWA-128) y DSA con selección TopK de 2048 entradas, más 21 indexadores DSA distribuidos en `L0..L77`. Cada capa MoE contiene 256 expertos enrutados más expertos compartidos, y el modelo incluye una capa de borrador MTP (`L78`) pensada para decodificación especulativa nativa.

La cuantización se calibró con un corpus `cal_v2` de 866 secuencias × 4096 tokens (3,55M tokens) de dominios disjuntos (ciberseguridad, sistemas ML, filosofía, uso de navegador y ordenador, formato de hilos largos, matemáticas, código, multilingüe y prosa general). La acumulación de Hessian se hizo en FP32 estricto, con captura conjunta de dos pasadas para el bucle `L26..L53` y `out_scales=auto` con `-mae` desactivado. Los expertos enrutados usan un `K=3` uniforme en las 75 capas MoE. No se documenta en la información disponible el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y de dominio general (pipeline `text-generation`).
- Razonamiento y análisis técnico: la suite de coherencia del autor incluye comparativas MLA frente a GQA, controles de ciberseguridad en JSON estricto y discusión filosófica (Popper frente a Kuhn).
- Generación de código: se verifica Python (`merge_intervals`) en la suite de coherencia.
- Formato estructurado: tablas Markdown ordenadas, JSON estricto y bloques XML `<tool_call>`.
- Tool calling: la model card referencia bloques `<tool_call>` en XML como parte de la verificación de formato.
- Modo de razonamiento: la model card menciona etiquetas think en los prompts de verificación.
- Decodificación especulativa nativa mediante MTP (`L78`), con `num_speculative_tokens` configurable (3 en la configuración de ejemplo para vLLM).
- Capacidades multilingües: no disponibles como dato explícito; el corpus de calibración incluye datos multilingües.
- Visión y audio: no disponibles.

## Casos de uso

- Servicio de inferencia de un modelo de 744B en hardware de workstation: con 4× RTX PRO 6000 (96 GB cada una) y la cuantización de 3,00 bpw en expertos, el despliegue cabe con margen para caché KV NVFP4 de más de 1.000.000 de tokens, lo que permite atender peticiones concurrentes de contexto largo sin recurrir a clústeres de 8 GPU.
- Agentes con uso de herramientas en formato XML: la verificación de bloques `<tool_call>` y JSON estricto respalda pipelines de function calling donde el parser del cliente espera salida estructurada.
- Automatización de navegador y uso de ordenador: la model card reporta KLD de 0,1343 nats y Top-1 del 92,89% en el dominio de browser use y KLD de 0,0831 nats en computer use, lo que indica que la cuantización conserva el comportamiento en tareas de interacción con interfaces.
- Generación de informes con formato largo y tablas Markdown: en hilos largos de ~1.900 tokens con tablas y JSON, el modelo obtiene KLD de 0,0303 nats y Top-1 del 98,04% frente al profesor, adecuado para asistentes que producen documentación estructurada.
- Asistencia en ciberseguridad con salida JSON: la suite de coherencia incluye un prompt de controles de ciberseguridad en JSON estricto, útil para generar políticas o configuraciones parseables por sistemas downstream.
- Razonamiento técnico y comparativas de arquitecturas: los prompts de análisis MLA frente a GQA y filosofía de la ciencia muestran coherencia en respuestas largas; aplicable a asistentes de investigación que comparan alternativas técnicas.
- Generación de código en pipelines de desarrollo: la verificación de Python (`merge_intervals`) y el soporte de tool calling permiten integrarlo en flujos de revisión o generación de parches, siempre que el entorno tenga el hardware descrito.
- Evaluación de cuantizaciones: el propio repositorio sirve como referencia reproducible para estudiar el impacto de EXL3 a 3,00 bpw en modelos MoE de bucle, con telemetría de SQNR por capa y KLD en WikiText-2.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantización EXL3 3,00 bpw frente al profesor MXFP8 `zai-org/GLM-5.4` en WikiText-2 no visto (6 secuencias × 2048 tokens, 2.976 posiciones puntuadas):

| Métrica | Valor |
|---|---|
| KLD medio (nats) | 0,0949 |
| Top-1 | 91,03% |
| Top-3 | 98,82% |
| Top-5 | 99,60% |
| PPL profesor | 2,4687 |
| PPL EXL3 3,00 bpw | 2,6054 |
| Incremento de PPL | +5,54% |

Telemetría de reconstrucción por capas:

| Componente | SQNR | Error coseno |
|---|---|---|
| Decoder `L00–L77` (media) | 33,61 dB (mín. 29,61 dB en `L70`; `L77` = 32,79 dB) | 0,000444 |
| Bucle conjunto 2 pasadas (`L26–L53`) | `L53` = 31,43 dB, sin amplificación de error | no disponible |
| `lm_head` (8,00 bpw) | 50,70 dB | 0,000010 |

Verificación por dominio (held-out):

| Dominio | Tokens puntuados | KLD (nats) | Top-1 | Top-3 | Top-5 | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|
| Formato de hilos largos | 5.448 | 0,0303 | 98,04% | 99,62% | 99,71% | -0,68% |
| Computer use | 2.242 | 0,0831 | 94,11% | 99,02% | 99,60% | +0,62% |
| Browser use | 830 | 0,1343 | 92,89% | 97,59% | 98,80% | -1,96% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella total estimada: ~280 GiB para los pesos cuantizados, según la model card.
- Configuración de referencia del autor: 4× RTX PRO 6000 Blackwell de 96 GB (4× 96 GB = 384 GB) con tensor parallelism TP=4.
- Caché KV: más de 1.000.000 de tokens en NVFP4 con la configuración descrita (`--kv-cache-dtype nvfp4_ds_mla`, `indexer_kv_dtype: mxfp4`).
- GPU consumer: no cabe en GPU de consumo (RTX 4090 de 24 GB u similares) por el tamaño de ~280 GiB; se requiere un conjunto multi-GPU de gama profesional o datacenter.
- Despliegue con ExLlamaV3: carga directa mediante `GlmLoopForConditionalGeneration` (librería `exllamav3`).
- Despliegue con vLLM: soporte SM120 Blackwell con TP=4, combinando los pesos EXL3 de expertos con los pesos MXFP8 no-expertos del base `GLM-5.4`; decodificación especulativa MTP con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`.
- Latencia y throughput: no disponibles.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles para este formato EXL3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| `0xSero/GLM-5.4-EXL3-3.0bpw` | 744B (MoE, 256 expertos/capa) | no disponible | EXL3 MUL1, 3,00 bpw en expertos | MIT | Cuantización de `zai-org/GLM-5.4`, ~280 GiB, MTP nativo |
| `zai-org/GLM-5.4` (base) | 744B | no disponible | MXFP8 | no disponible | Modelo original sin cuantizar; profesor de referencia |
| Otras cuantizaciones EXL3 de GLM-5.4 | 744B | no disponible | EXL3 a otros bpw | MIT (heredada) | No disponibles en la información proporcionada |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparativa se limita al modelo base y a variantes de cuantización del mismo.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: incremento medio de perplejidad del +5,54% en WikiText-2 y KLD de 0,0949 nats frente al profesor MXFP8; en dominios específicos como browser use el KLD sube a 0,1343 nats.
- El SQNR mínimo por capa es de 29,61 dB en `L70`, por debajo de la media de 33,61 dB; las capas profundas son las más afectadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente de las métricas publicadas.
- La model card no documenta el contexto máximo, los idiomas soportados ni el entrenamiento del modelo base, lo que impide evaluar riesgos de sesgo o límites de idioma.
- El despliegue con vLLM requiere combinar los pesos EXL3 de expertos con los pesos MXFP8 no-expertos del base y hardware Blackwell SM120; no es un checkpoint autocontenido para todos los motores de inferencia.
- La licencia MIT del repositorio de cuantización no necesariamente cubre las condiciones de uso del modelo base `zai-org/GLM-5.4`, cuya licencia no aparece en la información disponible; conviene verificarla antes de uso comercial.
- Riesgo de alucinación: no disponible como dato específico; aplican las advertencias habituales de modelos generativos de este tamaño.
- El formato EXL3 está ligado a ExLlamaV3 y a vLLM en Blackwell; no hay soporte documentado para llama.cpp, Ollama o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xSero/GLM-5.4-EXL3-3.0bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Motor de cuantización ExLlamaV3: https://github.com/turboderp-org/exllamav3
