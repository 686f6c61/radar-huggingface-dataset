# KucLab/kuclab-hertz-0.7f

## Resumen

KucLab Hertz 0.7F es un ajuste fino por destilación de Qwen/Qwen3.5-9B, desarrollado por KucLab (kuclab.org) como asistente bilingüe checo/inglés orientado a disciplinas STEM (física, química, biología, matemáticas) y programación. El modelo parte de los 8.953.803.264 parámetros del Qwen3.5-9B y se entrena mediante QLoRA (r=16, alpha=32) con datos generados por un profesor de razonamiento de 30B (Meta Muse Glimmer 30B), que posteriormente se fusionan en los pesos base en bf16 y se cuantizan.

La propuesta diferencial frente a la línea anterior de KucLab (Hertz 0.6, basada en Gemma) es el cambio de estrategia: en lugar de ampliar el dataset sobre la misma base, se emplea un profesor más potente para generar datos y un estudiante más pequeño para aprenderlos. Según la model card, esto corrige la regresión de Hertz 0.7 (70,8 % en STEM y 70,9 % en terminología) y sitúa a 0.7F en 83,3 % en MMLU-Pro STEM y 85,4 % en terminología checa.

El modelo se distribuye principalmente en GGUF q4_k_m (unos 5,3 GB) para llama.cpp y Ollama, con ventana de contexto configurada en 32.768 tokens en el Modelfile. La licencia es Apache 2.0, heredada de la base, y el repositorio incluye safetensors además del GGUF. Es relevante ahora porque demuestra un flujo de destilación reproducible con profesor de 30B sobre estudiante de 9B, con benchmarks propios y una documentación inusualmente transparente sobre fallos de exportación y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste LoRA fusionado en los pesos base; incluye cabeza MTP en el modelo original |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el Modelfile de Ollama) |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,3 GB); pesos fusionados en bf16 |
| Idiomas soportados | checo (cs), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con aproximadamente 9B parámetros. Sobre esa base se aplica un ajuste QLoRA con r=16 y alpha=32, que se fusiona en los pesos en bf16 y después se cuantiza a GGUF Q4_K_M. La model card menciona que Qwen3.5 incorpora una cabeza MTP (multi-token prediction), lo que provoca que `convert_hf_to_gguf` emita un bloque fantasma `blk.32` (block_count 33 en lugar de 32); el autor lo corrige fijando block_count a 32 y eliminando los tensores MTP huérfanos para que Ollama no espere tensores SSM inexistentes.

Los datos de entrenamiento suman 4.884 filas: 4.532 filas destiladas (matemáticas, física, química, biología, programación, lengua checa, inglés y ejercicios numéricos de opción múltiple), 309 filas de terminología científica CS↔EN con definiciones (solo split de entrenamiento; el cuarto reservado del benchmark nunca se usa para entrenar), 28 ejemplos de formato "respuesta primero" y 15 filas de identidad escritas a mano. La validación reporta 0 filas malformadas, 0 duplicados, 0 fugas de identidad y un 87,9 % de contenido en checo. El profesor se sirvió en local con temperatura 0,2–0,7 y un system prompt de respuesta primero con línea final canónica `Answer: (X)` en los ítems de opción múltiple. No se documenta una fase explícita de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en checo e inglés, con personalidad directa y sin evasivas en temas ordinarios.
- Razonamiento STEM: matemáticas, física, química y biología, con formato de respuesta primero.
- Programación: el modelo está etiquetado para tareas de código, aunque la model card no detalla benchmarks específicos de código.
- Terminología científica bilingüe CS↔EN con definiciones, incluyendo la dirección difícil EN→CS.
- Modo de razonamiento con etiquetas think: la model card mide "thinking tokens" y reporta una media de 358 frente a 679 de la base Qwen3.5-9B (−47 %).
- Identidad propia: se identifica como KucLab Hertz 0.7F (kuclab.org), sin nombrar fundadores.
- Rechazo de peticiones genuinamente dañinas.
- Sin ajuste fino de tool calling / function calling (declarado explícitamente como pendiente).
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Tutoría STEM en checo para estudiantes universitarios: el modelo responde con formato respuesta primero y mantiene el razonamiento dentro de etiquetas think, lo que permite separar la respuesta final del desarrollo y usarlo en plataformas de estudio con 32.768 tokens de contexto para problemas largos.
- Traducción de terminología científica CS↔EN: con un 88,3 % en CS→EN y un 82,5 % en EN→CS en el benchmark propio, es adecuado para glosarios, revisión de abstracts y normalización de términos en publicaciones.
- Asistencia a la redacción técnica en checo: generación y corrección de prosa científica en checo, aprovechando que el corpus destilado es un 87,9 % checo y que la mejora en EN→CS provino precisamente de prosa y no de listas de términos.
- Despliegue local en estaciones de trabajo: el GGUF Q4_K_M de ~5,3 GB cabe en GPUs de consumo y permite inferencia offline con Ollama, útil en entornos con requisitos de privacidad o sin conectividad.
- Preprocesado y resolución de ejercicios de opción múltiple: el formato `Answer: (X)` y los drills numéricos del dataset lo hacen apropiado para pipelines de evaluación automática y generación de bancos de preguntas.
- Base para experimentos de destilación: al publicarse el método, el profesor y las decisiones de datos, sirve como punto de partida reproducible para equipos que quieran replicar el flujo profesor 30B → estudiante 9B en otros dominios o idiomas.
- Chatbot de soporte técnico especializado en un dominio científico concreto: con contexto de 32K y personalidad directa, se puede adaptar mediante system prompt para atención a investigadores, aunque sin tool calling nativo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el harness propio del proyecto (240 preguntas MMLU-Pro STEM y 206 términos checos reservados), misma cuantización Q4_K_M y mismo código de corrección para todos los modelos.

| Benchmark | Base Qwen3.5-9B | Hertz 0.6 (Gemma-12B LoRA) | Hertz 0.7F |
|---|---|---|---|
| MMLU-Pro STEM — Biología | — | 91,7 % | 83,3 % |
| MMLU-Pro STEM — Química | — | 61,7 % | 78,3 % |
| MMLU-Pro STEM — Matemáticas | — | 90,0 % | 96,7 % |
| MMLU-Pro STEM — Física | — | 73,3 % | 75,0 % |
| MMLU-Pro STEM — Total | — | 79,2 % | 83,3 % |
| Terminología CS→EN | — | 82,5 % | 88,3 % |
| Terminología EN→CS | — | 65,0 % | 82,5 % |
| Terminología — Total | — | 73,8 % | 85,4 % |

| Benchmark estándar (lm-evaluation-harness, bf16, GPU L4) | Hertz 0.7F |
|---|---|
| GSM8K (strict-match, 1319 preguntas) | 87,8 % |
| GSM8K (flexible-extract) | 86,7 % |
| Thinking tokens (medidor de 20 sondas) | 358 de media (vs 679 de la base, −47 %) |

El `mmlu_pro` completo con `lm-eval` estaba en ejecución en el momento de redactar la model card; los resultados se añadirían como `results.json`.

## Requisitos de hardware

- VRAM estimada: ~5,3 GB para el GGUF Q4_K_M; el bf16 completo requiere aproximadamente 18 GB solo para pesos, más overhead de contexto.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o superior; para bf16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB (ajustado con contexto largo).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 con la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (vía `ollama create` con el Modelfile incluido, que apunta a `hf.co/KucLab/kuclab-hertz-0.7f:Q4_K_M`), llama.cpp con el GGUF, y vLLM o TGI con los pesos safetensors en bf16.
- Nota de despliegue: `ollama pull hf.co/...` por sí solo no aplica el system prompt de identidad y personalidad; es necesario usar `ollama create` con el Modelfile.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro STEM (harness propio) | Terminología checa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KucLab Hertz 0.7F | ~9B | 32.768 | 83,3 % | 85,4 % | Apache 2.0 | HF (safetensors + GGUF) |
| Hertz 0.6 (KucLab, Gemma-12B LoRA) | ~12B | no disponible | 79,2 % | 73,8 % | no disponible | HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Apache 2.0 | HF |

La comparación con la base Qwen3.5-9B solo está documentada en el conteo de thinking tokens (358 frente a 679). No se dispone de resultados de MMLU-Pro STEM ni de terminología checa para la base en la información proporcionada.

## Limitaciones y advertencias

- Biología: 83,3 % frente al 91,7 % de Hertz 0.6; el corpus destilado contenía solo unas 100 filas de biología, una debilidad reconocida por el autor.
- Sin ajuste fino de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a herramientas.
- Idiomas limitados a checo e inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 9B destilado de un profesor de 30B; los benchmarks propios usan un subconjunto curado de 240 preguntas, no el MMLU-Pro completo, por lo que la comparación con terceros no es directa.
- Los benchmarks de terminología y STEM están medidos con el harness del propio proyecto, no con evaluaciones independientes.
- El formato de respuesta primero y la personalidad directa dependen del system prompt del Modelfile; un `ollama pull` sin `ollama create` no reproduce el comportamiento esperado.
- Los pesos GGUF requieren la corrección manual del block_count (32 en lugar de 33) por la cabeza MTP; conversiones caseras pueden producir modelos que fallan en Ollama.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y sesgos de Qwen3.5-9B; conviene revisar la model card de la base.
- El autor no documenta evaluación de sesgos ni de seguridad más allá del rechazo de peticiones dañinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/kuclab-hertz-0.7f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio de KucLab: https://kuclab.org
- Modelfile: https://huggingface.co/KucLab/kuclab-hertz-0.7f/resolve/main/Modelfile
- Script de benchmark MMLU-Pro STEM: `scripts/bench_mmlu_pro.py` (referenciado en la model card)
- Script de benchmark de terminología checa: `scripts/bench_czech_terms.py` (referenciado en la model card)
