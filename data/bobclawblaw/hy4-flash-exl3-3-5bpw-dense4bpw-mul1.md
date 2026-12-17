# BobClawblaw/Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1

## Resumen

Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1 es una cuantización EXL3 personalizada del modelo tencent/Hy4-flash, un transformer MoE de 224.000 millones de parámetros totales con 12.000 millones activos por token, publicado por el usuario BobClawblaw. El checkpoint emplea un esquema de bits mixto (`mul1`, 3,62 bpw de media) que mantiene los expertos MoE enrutados a 3,5 bpw y reduce las capas densas a 4,0 bpw, y está optimizado para ejecutarse en Apple M5 Ultra con 256 GB de memoria unificada mediante el motor TensorFold con Metal 4 NAX.

El modelo base incluye un sidecar Engram de n-gramas de 64B y un drafter especulativo DFly2 de 5 capas integrado. La cuantización busca un equilibrio entre huella de memoria y velocidad de decodificación: al activarse solo 12B de los 224B parámetros por token, alrededor del 70% de los bytes leídos en cada token decodificado provienen de capas densas, por lo que rebajarlas a 4,0 bpw reduce el ancho de banda sin pérdida medida en MMLU, GSM8K, lógica, salida estructurada ni herramientas.

Es relevante porque demuestra que un MoE de gran escala puede servirse en hardware de consumo de gama alta (Apple Silicon) con decodificación especulativa, alcanzando 105,9 tok/s con drafting y 60,2 tok/s sin él, con un peso cableado de 137,2 GiB y contexto de 128K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con sidecar Engram de n-gramas y drafter especulativo DFly2 de 5 capas |
| Parámetros totales | 224B (modelo base); 35.514.648.430 parámetros en los pesos del checkpoint cuantizado |
| Parámetros activos | 12B |
| Longitud de contexto | 128K (131.072 tokens verificados) |
| Tipos de cuantización | EXL3 `mul1` mixto: MoE enrutado 3,5 bpw, capas densas 4,0 bpw, proyecciones sensibles 5,0 bpw, embeddings 6,0 bpw, sidecar Engram 8-bit, BF16/FP32 sin cuantizar en `kv_b_proj`, gates y norms |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (etiqueta `other`) |
| Formato de pesos | Safetensors (repo de 135,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 41 capas y 512 expertos por capa, del que se activan 12B parámetros por token. Incluye un sidecar Engram de n-gramas de 64B (`ngram_embedding.safetensors`, 60,24 GiB) que puede residir en GPU con `TF_HY4_ENGRAM=gpu`, y un drafter especulativo DFly2 de 5 capas con `mtp_fusion` y `hidden_correction` para decodificación especulativa. La cuantización EXL3 se aplicó con calibración de 384 x 4096 y codebook `mul1`; los expertos MoE enrutados provienen de turboderp/Hy4-flash-exl3 (`sc_3.50bpw`) y las capas densas, drafter y proyecciones sensibles se recuantizaron con EXL3.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación destacable del checkpoint es la asignación de bits diferenciada por componente: `q_a_proj`, `kv_a_proj_with_mqa`, `compressed_indexer.query_projection` y `lm_head` se preservan a 5,0 bpw para precisión de atención y logits, mientras `kv_b_proj` se empaqueta a Q8 NAX al cargar y las proyecciones Engram se ejecutan en BF16 NAX exacto.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento activable (etiquetas think) verificado en 10/10 preguntas de lógica con Thinking On.
- Resolución de problemas matemáticos: 50/50 en GSM8K-50.
- Salida estructurada y tool calling: 18/18 en pruebas de structured output y 5/5 en herramientas.
- Razonamiento agéntico multi-turno: PASS en Hermes Multi-Turn Agentic con prompt pico de 21,6K tokens, 8 respuestas y 0 repeticiones.
- Decodificación especulativa integrada con DFly2, con paridad exacta 4/4 en modo greedy.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada en esta release (`capabilities.vision = false` en el backend Metal).

## Casos de uso

- Asistente de razonamiento en local para Apple Silicon: el modelo cabe en 137,2 GiB de memoria unificada de un M5 Ultra de 256 GB y ofrece 10/10 en el gate de lógica con Thinking On, adecuado para tareas analíticas sin conexión a la nube.
- Generación de código en estación de trabajo: con 124,8 tok/s en modo drafted para código y soporte de tool calling, puede integrarse en editores o pipelines locales de revisión y generación.
- Automatización de agentes multi-turno: el PASS en Hermes Multi-Turn Agentic con prompts de 21,6K tokens y caché caliente del 91% lo hace apto para flujos agénticos con varias llamadas a herramientas.
- Salida estructurada y extracción de datos: 18/18 en structured output con validación de regex y rechazo de regex inválidas (400), útil para pipelines de parsing JSON o formularios.
- Atención al cliente con contexto largo: la ventana de 128K y la caché de prompt de 4 GiB permiten conversaciones extensas con historial y documentos adjuntos.
- Razonamiento matemático y tutoría: 100% en GSM8K-50 con 122,6 tok/s, aplicable a resolución paso a paso de problemas aritméticos.
- Servidor local de inferencia privada: despliegue con TensorFold en macOS vía `serve` con dashboard, puerto 8888 y keep-warm de 86400 s, sin dependencia de servicios externos.
- Evaluación de cuantizaciones: el dossier de verificación en vivo (recipes.c21r.com) permite reproducir y comparar recetas de bits (2,5/3,5/4,0 bpw) sobre el mismo harness.

## Benchmarks y rendimiento

Resultados verificados en Apple M5 Ultra 256 GB con TensorFold (`fe09d7063f`), contexto 128K, caché de prompt de 4 GiB y `TF_HY4_ENGRAM=gpu`:

| Benchmark | Resultado | Velocidad |
|---|---|---|
| GSM8K-50 | 50/50 (100,0%) | 122,6 tok/s |
| MMLU-57 | 48/57 (84,2%) | 76,8 tok/s |
| Logic Gate (Thinking Off) | 9/10 | 124,7 tok/s (pico 157,1) |
| Logic Gate (Thinking On) | 10/10 | 105,3 tok/s |
| Structured Output | 18/18 | 12/12 drafted == plain |
| Tools | 5/5 | — |
| Hermes Multi-Turn Agentic | PASS | 473,7 tok/s turno 1 |

Comparativa de recetas del propio autor en el mismo hardware:

| Receta | Memoria cableada | Drafted tok/s | Plain tok/s | MMLU | Logic Off | Logic On |
|---|---:|---:|---:|---:|---:|---:|
| 2.5bpw-dense4bpw | 119,9 GiB | 108,9 | 60,4 | 47/57 | 9/10 | 10/10 |
| 3.5bpw-dense4bpw (este repo) | 137,2 GiB | 105,9 | 60,2 | 48/57 | 9/10 | 10/10 |
| 4.0bpw-dense4bpw | 145,8 GiB | 101,3 | 58,7 | 48/57 | 8/10 | 10/10 |

Decodificación especulativa: 105,9 tok/s de media (1,76x de aceleración, 2,48 tok/round, 41% de aceptación, 23,4 ms/round); por tipo: prosa 84,7, código 124,8, estructurado 126,9, listas 87,1 tok/s. Prefill en frío (chunks de 1.024 tokens): 4,7K a 1.977,3 tok/s (2,38 s), 18,6K a 2.039,3 tok/s (9,11 s), 37,1K a 1.330,0 tok/s (27,92 s).

## Requisitos de hardware

- VRAM/memoria estimada: 137,2 GiB cableados en la configuración verificada con sidecar Engram en GPU; el repo completo ocupa 135,8 GB.
- Hardware objetivo: Apple M5 Ultra con 256 GB de memoria unificada; no se han verificado otros backends.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090 de 24 GB, etc.); requiere memoria unificada de gama alta o múltiples aceleradores.
- Despliegue: motor TensorFold nativo con Metal 4 NAX (rama `feat/hy4-exl3-metal`, commit `fe09d7063f4c4b6c1dff0cbbbda438ef786cbe21`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,2 tok/s sin drafting (16,8-17,0 ms de ancho 1) y 105,9 tok/s con DFly2; prefill de 1.977-2.039 tok/s hasta 18,6K tokens.
- Variables de entorno relevantes: `TF_HY4_ENGRAM=gpu` y `DYLD_LIBRARY_PATH` apuntando a las librerías nativas de TensorFold.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1 | 224B totales / 12B activos | 128K | MMLU 48/57, GSM8K 50/50, 105,9 tok/s drafted en M5 Ultra | Tencent Hy License 1.0 | Hugging Face (BobClawblaw) |
| turboderp/Hy4-flash-exl3 (`sc_3.50bpw`) | 224B / 12B | No disponible | No disponible | Tencent Hy License 1.0 | Hugging Face (turboderp) |
| tencent/Hy4-flash (base) | 224B / 12B | No disponible | No disponible | Tencent Hy License 1.0 | Hugging Face (tencent) |
| Hy4-flash-EXL3-2.5bpw-dense4bpw | 224B / 12B | 128K (verificado en harness) | MMLU 47/57, 108,9 tok/s drafted, 119,9 GiB | Tencent Hy License 1.0 | Receta del mismo autor |
| Hy4-flash-EXL3-4.0bpw-dense4bpw | 224B / 12B | 128K (verificado en harness) | MMLU 48/57, 101,3 tok/s drafted, 145,8 GiB | Tencent Hy License 1.0 | Receta del mismo autor |

No se dispone de datos de benchmarks de los checkpoints base ni de turboderp en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; MMLU 84,2% y GSM8K 100% no garantizan fiabilidad factual en producción.
- Visión deshabilitada en esta release (`capabilities.vision = false` en el backend Metal); solo texto verificado.
- Idiomas soportados no declarados; no se ha verificado comportamiento multilingüe.
- Licencia Tencent Hy License 1.0: es necesario revisar `LICENSE` para restricciones de uso comercial y condiciones de redistribución antes de desplegar en producción.
- Verificación limitada a Apple M5 Ultra con TensorFold; no hay datos de rendimiento en CUDA, vLLM ni llama.cpp.
- El sidecar Engram añade 60,24 GiB y requiere `TF_HY4_ENGRAM=gpu` para residir en GPU; sin esa variable el comportamiento y la memoria cambian.
- La decodificación especulativa depende de un `lm_head` draft Q3 residente en SLC; la verificación greedy es exacta (4/4), pero el 41% de aceptación implica que el rendimiento varía por tipo de contenido (prosa 84,7 vs. estructurado 126,9 tok/s).
- Repo con 0 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros, no oficial de Tencent.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Hy4-flash-EXL3-3.5bpw-dense4bpw-mul1
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización upstream: https://huggingface.co/turboderp/Hy4-flash-exl3
- Recetas y scripts de servicio: https://github.com/BobClawblaw/hy4-flash-exl3-m5-ultra
- Motor TensorFold (rama `feat/hy4-exl3-metal`): https://github.com/BobClawblaw/TensorFold/tree/feat/hy4-exl3-metal
- Dossier de verificación en vivo: https://recipes.c21r.com/target/hy4-flash-exl3-3p5bpw-dense4bpw-m5/20261216-124845-logic/
- Trazas de lógica (10 preguntas): https://recipes.c21r.com/logic/hy4-flash-exl3-3p5bpw-dense4bpw-m5/
