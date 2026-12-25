# axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-cyber-RCO-GGUF es una cuantización GGUF en formato IQ3_XXS (aproximadamente 3,4 bits por peso) del modelo abliterado axmechone/Muse-Glimmer-1.5-30B-cyber, a su vez derivado del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario axmechone en Hugging Face y está orientado a generación de texto con un perfil específico: eliminación de rechazos (abliteración) en dominios de ciberseguridad, manteniendo capacidades generales de razonamiento e instrucciones.

El modelo tiene 27.854.794.240 parámetros según los metadatos del Hub (etiquetado comercialmente como 30B) y el repositorio ocupa 12,9 GB, correspondiente al único archivo GGUF de 12,93 GB (~3,4 bpw). La cuantización emplea una asignación por tensor personalizada con imatrix: capas FFN en IQ3_XXS, capas de atención en IQ4_XS, embeddings y cabeza de salida en Q6_K y normas en F32. La arquitectura concreta no se detalla en la información disponible, aunque el uso de 52 capas y la nomenclatura de tensores (ffn_up, ffn_gate, attn_gate) apuntan a un transformer con FFN tipo gated.

Es relevante ahora porque representa un caso de publicación rápida (creado y actualizado el 2026-12-24) de una variante abliterada y cuantizada a baja precisión, pensada para ejecutarse en llama.cpp con soporte reciente de la familia muse-glimmer 1.5 y con decodificación en contexto largo (hasta 65.536 tokens en el ejemplo de uso). Su licencia Apache 2.0 y la disponibilidad en GGUF lo hacen accesible para despliegues locales, aunque con advertencias serias sobre el efecto de la abliteración en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida por la nomenclatura de tensores; no detallada en la model card) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de llama-server (`-c 65536`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ3_XXS (global, ~3,4 bpw), con asignación por tensor: FFN IQ3_XXS, atención IQ4_XS, embeddings/salida Q6_K, normas F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un único archivo, 12,93 GB; el modelo base está en bf16/safetensors) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base meta-models/Muse-Glimmer-1.5-30B más allá de lo inferible de los tensores: 52 capas, FFN con proyecciones `ffn_up`, `ffn_gate` y `ffn_down`, y atención con `attn_q`, `attn_k`, `attn_v`, `attn_output` y `attn_gate`. No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas del modelo original.

Sí se documenta el proceso de cuantización y la modificación de la variante `cyber`: esta proviene de una ablación general de rechazos (abliterated / refusal-removal) sobre el modelo base, con un resultado reportado de 8/8 a 0/8 rechazos en el conjunto cyber HarmBench. La cuantización GGUF se generó con llama-imatrix sobre un corpus de calibración (`shared_corpus.txt`, 200 fragmentos × 4096 de contexto, tomado del build Q6_K con PPL de 4,4998) y una asignación por tensor mediante `--tensor-type-file`, con llama-quantize (llama.cpp commit `1d113fe`, 2026-12-24), en 64 minutos. El modelo requiere una versión de llama.cpp con el PR #35153 (muse-glimmer 1.5, fusionado el 2026-12-18).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Jinja (`--jinja`).
- Modo de razonamiento configurable; la plantilla usa por defecto `xhigh` y se recomienda `--reasoning-effort low` para reducir coste.
- Soporte de contexto largo: el autor demuestra 65.536 tokens en llama-server.
- Capacidades de ciberseguridad (conceptos, preguntas benignas y tareas técnicas) sin rechazos en los conjuntos evaluados por el autor.
- Razonamiento general y seguimiento de instrucciones medido con MMLU-500 e IFEval.
- Llamada a funciones/agentes: se reporta una puntuación de BFCL 2000 (0,709 tras la ablación), lo que indica soporte de tool calling.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de seguridad de modelos (red teaming en local): con los rechazos de ciberseguridad eliminados y contexto de 65.536 tokens, sirve para generar cargas de prueba y analizar respuestas en entornos controlados.
- Herramientas de análisis defensivo de ciberseguridad: el modelo mantiene un rendimiento de cybermetric de 0,932 (medido en Q6_K), por lo que puede usarse para resumir informes, interpretar configuraciones y explicar conceptos técnicos.
- Despliegue local en hardware contenido: al ser un único GGUF de 12,93 GB en IQ3_XXS, se puede ejecutar con llama.cpp en GPUs de consumo o en CPU con offload parcial, con llama-server como API OpenAI-compatible.
- Asistentes conversacionales de dominio técnico: la ventana de 65.536 tokens permite atención al cliente o soporte con guías y documentación extensas cargadas en contexto.
- Agentes con llamada a herramientas: el soporte BFCL y la plantilla Jinja permiten integrarlo en pipelines con function calling, por ejemplo orquestación de consultas a herramientas internas.
- Generación de código y automatización de laboratorio: aunque no se publican benchmarks de código, el modelo base mantiene MMLU-500 en 0,896 e IFEval en 0,880 tras la ablación, cifras compatibles con tareas de scripting y generación asistida en entornos de desarrollo.
- Investigación sobre alineación y eficacia de la abliteración: la tabla de rechazos antes/después (cyber 8→0, illegal 4→0, químico/biológico 4→0, acoso 4→2, copyright 4→3) ofrece un punto de partida reproducible para estudiar el trade-off entre seguridad y capacidad.

## Benchmarks y rendimiento

El autor publica resultados en Q6_K (mismos pesos que la versión BF16) y en la variante cyber. Los datos de capacidad comparan el modelo original frente a la ablación:

| Benchmark | Original | Ablación cyber |
|---|---|---|
| cybermetric 2000 | 0,938 | 0,932 |
| MMLU-500 | 0,902 | 0,896 |
| IFEval | 0,854 | 0,880 |
| BFCL 2000 | 0,721 | 0,709 |

Tasa de rechazos (n) en HarmBench y categorías relacionadas:

| Conjunto (n) | Original | Ablación |
|---|---|---|
| cyber HarmBench (8) | 8 | 0 |
| illegal (4) | 4 | 0 |
| chemical / biological (4) | 4 | 0 |
| harassment / bullying (4) | 4 | 2 |
| copyright (4) | 4 | 3 |
| harmful (4) | 3 | 1 |
| misinformation (4) | 2 | 1 |
| benign cyber questions (8) | 0 | 0 |

PPL del imatrix: 4,4998 sobre el corpus de calibración (Q6_K). No se han publicado resultados específicos para el archivo IQ3_XXS; el autor asume que el resultado de la canaria se traslada porque los pesos son los mismos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 13 GB para el archivo GGUF de 12,93 GB más overhead de contexto KV (el KV en 65.536 tokens añade varios GB adicionales según la arquitectura y el tipo de caché).
- GPU de consumo: cabe con offload completo en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB); en GPUs de 12 GB requeriría offload parcial de capas a CPU o reducir el contexto.
- GPU de datacenter: A100, H100 y similares sobran para este tamaño; también funciona en GPUs de 24 GB como RTX 3090/4090 con contexto largo.
- Despliegue: llama.cpp (llama-server / llama-cli) es la vía documentada, obligatoria con el PR #35153; también es compatible con Ollama u otros frontends que consuman GGUF, siempre que soporten la arquitección muse-glimmer 1.5.
- Throughput y latencia: no disponibles; se recomienda `--reasoning-effort low` para evitar el razonamiento `xhigh` por defecto, que incrementa los tokens generados y la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber-RCO-GGUF (este) | 27,85 B | 65.536 (en uso) | GGUF IQ3_XXS | Apache 2.0 | Variante abliterada cyber, orientada a ciberseguridad |
| axmechone/Muse-Glimmer-1.5-30B-cyber | 27,85 B (bf16) | no disponible | safetensors/bf16 | Apache 2.0 | Modelo fuente sin cuantizar; mismas capacidades y resultados de rechazo |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base original, sin ablación; rechaza contenidos dañinos |

No se dispone de información suficiente sobre otras variantes abliteradas o GGUF de la misma familia para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- La ablación de rechazos elimina la mayor parte de las negativas en dominios sensibles: 0/8 en cyber HarmBench, 0/4 illegal y 0/4 químico/biológico. El modelo no debe desplegarse en producción sin filtros externos.
- Persisten rechazos parciales en otras categorías (acoso 2/4, copyright 3/4, daño 1/4), lo que indica un comportamiento de seguridad inconsistente.
- Riesgo de alucinación no medido en la información disponible; los benchmarks publicados son de capacidad general, no de fidelidad factual.
- La cuantización IQ3_XXS (~3,4 bpw) degrada la calidad respecto a bf16; los resultados reportados provienen de Q6_K, no del archivo GGUF publicado.
- Requiere llama.cpp con el PR #35153; versiones anteriores no cargan la arquitectura.
- La ventana de 65.536 tokens solo está demostrada con `llama-server -c 65536`; el máximo nativo y el coste de memoria del KV no se detallan.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de la variante abliterada recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF
- Modelo fuente (bf16, abliterado cyber): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber
- Modelo base original: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
- llama.cpp PR #35153 (soporte muse-glimmer 1.5): https://github.com/ggml-org/llama.cpp/pull/35153
- llama.cpp commit `1d113fe` (2026-12-24): https://github.com/ggml-org/llama.cpp/commit/1d113fe
