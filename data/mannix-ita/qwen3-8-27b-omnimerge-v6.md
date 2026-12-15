# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6

## Resumen

Qwen3.8-27B-Omnimerge-v6 es un modelo multimodal de tipo image-text-to-text publicado por el usuario ManniX-ITA en Hugging Face. No es un entrenamiento desde cero ni un fine-tune: se trata de una fusión en el espacio de pesos (task-arithmetic merge con el método `omnimerge_v2`) de tres fine-tunes de Qwen3.6-27B aplicados sobre la base Qwen3.8-27B. La arquitectura declarada es Qwen3.5, con 27.781.427.952 parámetros totales y pesos en formato safetensors.

El modelo combina capacidades de razonamiento, generación de código y visión, heredando el tower visual y la plantilla de chat de la base Qwen3.8-27B. Su relevancia radica en que demuestra una técnica reproducible de transplante de deltas entre generaciones de una misma familia (aplicando deltas calculados contra Qwen3.6 sobre Qwen3.8), con verificación explícita de vocabulario, tower visual y cabeza MTP. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en 19 niveles (repo propio con cabeza MTP y proyector visual F16); Q2_K a Q8_0 estáticos e i1-Q2_K a i1-Q6_K con imatrix de mradermacher; Q6_K usado en los benchmarks |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB); GGUF en repos derivados |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5, un transformer multimodal con tower visual (`model.visual.*`, 333 tensores) y cabeza MTP (multi-token prediction, 15 tensores `mtp.*`). El modelo no se ha entrenado: es una fusión en espacio de pesos con el método `omnimerge_v2`, que combina DARE-TIES como base, OBIM-lite, DAREx q y selección EMR, con densidad 0,53, DAREx q 0,75 y semilla 42. Las capas `mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj` y `mtp.` se pasan directamente desde la base.

Las fuentes de la fusión son tres fine-tunes de Qwen3.6-27B con pesos 0,40, 0,35 y 0,25 respectivamente (Claude-Opus-Reasoning-Distilled de rico03, Esper3.1 de ValiantLabs y Opus4.6-reasoning de kai-os). El detalle técnico clave es que los deltas se calculan contra Qwen3.6-27B (task base) y se aplican a Qwen3.8-27B; el autor documenta que omitir el task base embebe la inversa del salto generacional 3.6→3.8 y corrompe las 7 filas de embedding añadidas. La verificación incluida muestra `||out − Qwen3.8|| = 1.09` frente a `||out − Qwen3.6|| = 67.78` en una `q_proj` muestreada. El vocabulario es idéntico salvo 7 tokens añadidos de forma aditiva (ids 248070–248076, audio/TTS), y los 333 tensores visuales son bit-idénticos a la base. La cabeza MTP no se fusiona por defecto para no degradar la tasa de aceptación de draft.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo de razonamiento configurables (`medium` por defecto desde 2026-12-12, `xhigh` opcional).
- Generación de código, con resultados destacados en LiveCodeBench y MultiPL-E.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el tower visual de Qwen3.8-27B.
- Razonamiento matemático y de múltiples pasos (el autor reporta GPQA y benches de razonamiento).
- Capacidad de seguir instrucciones (IFEval evaluado).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de audio, pese a que el vocabulario base incluye 7 tokens de audio/TTS.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Generación de código en producción: el modelo obtiene 0,883 en LiveCodeBench (68/77) y 0,893 en MultiPL-E en el cohorte muestreado, por lo que es adecuado para autocompletado y síntesis de funciones en pipelines de desarrollo, siempre que se valide el output en CI.
- Asistente de razonamiento con imágenes: al ser image-text-to-text, puede analizar capturas de pantalla, diagramas o documentación escaneada y responder preguntas sobre ellas usando el tower visual heredado de Qwen3.8-27B.
- Evaluación de instrucciones y agentes conversacionales: el 0,940 en IFEval (100) lo hace utilizable en sistemas que requieren seguimiento estricto de formato y restricciones, con la salvedad de que no se documenta tool calling.
- Razonamiento técnico con esfuerzo configurable: el nivel `medium` por defecto reduce el coste de pensamiento, mientras que `xhigh` permite activar razonamiento extendido para problemas de matemáticas o diagnóstico de fallos.
- Despliegue local con cuantización GGUF: los 19 niveles publicados (incluidos Q4_K_M y Q5_K_M) permiten ejecutarlo en llama.cpp u Ollama en equipos con VRAM limitada, conservando la cabeza MTP para decodificación especulativa.
- Investigación en fusión de modelos: el modelo sirve como caso de estudio reproducible de transplante de deltas entre generaciones (3.6→3.8) con verificación de vocabulario y tower visual, útil para quienes desarrollan técnicas de merge.
- Generación de documentación técnica en inglés: con contexto no disponible y licencia Apache 2.0, puede integrarse en herramientas internas de resumen y redacción técnica en inglés.

## Benchmarks y rendimiento

Cohorte muestreado (`recommended`: temperatura 0,6 / top-p 0,95 / top-k 20, `do_sample=true`), Q6_K, llama.cpp, mismo sampler en todas las celdas. Los resultados son comparables solo entre sí y no deben mezclarse con tablas de decodificación greedy de otras fichas.

| Benchmark | imatrix anterior | AtomicChat imatrix | Δ |
|---|---|---|---|
| HumanEval (thinking) | 0,982 | 0,976 | -0,60 pp |
| IFEval (100) | 0,960 | 0,940 | -2,00 pp |
| LiveCodeBench (v6, 77q) | 0,883 | 0,883 | ±0,00 |
| MultiPL-E (100) | 0,887 | 0,893 | +0,60 pp |
| Media (4) | 0,928 | 0,923 | -0,50 pp |

Comparación declarada frente a v4 en el mismo binario y sampler: LiveCodeBench 0,883 frente a 0,818 (+6,5 pp, 68/77 frente a 63/77); el resto empata o queda dentro del ruido, y GPQA es 2 pp inferior. El autor indica que v6 piensa sustancialmente más tiempo para obtener esa mejora. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27,78 B de parámetros, en FP16/BF16 requiere del orden de 55 GB de pesos (el repo ocupa 55,6 GB), por lo que no cabe en GPU de consumo sin cuantizar.
- Cuantizaciones GGUF disponibles desde Q2_K hasta Q8_0 (estáticas) y i1-Q2_K hasta i1-Q6_K (imatrix), además de 19 niveles propios con cabeza MTP y proyector visual F16; las variantes Q4_K_M y Q5_K_M son las candidatas razonables para VRAM media.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajan A100 80 GB y H100 para precisión completa, y GPUs de consumo de 24 GB o más solo con cuantización agresiva (Q4 o inferior).
- Opciones de despliegue: llama.cpp / llama-server (usado en los benchmarks), Ollama (el autor menciona un tag de Ollama), transformers, y repos GGUF de mradermacher para llama.cpp.
- Latencia y throughput: no disponibles; el autor señala que la cabeza MTP afecta a la tasa de aceptación de draft y al coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6 | 27,78 B | no disponible | Apache 2.0 | Merge de 3 fine-tunes de Qwen3.6 sobre base Qwen3.8; visión y razonamiento |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible en la información | Base oficial; el merge hereda de ella vocabulario, tower visual, plantilla y cabeza MTP |
| ManniX-ITA/Qwen3.6-27B-Omnimerge-v4 | no disponible | no disponible | no disponible en la información | Generación anterior del mismo autor; LiveCodeBench 0,818 frente a 0,883 de v6 |
| Qwen/Qwen3.6-27B | 27 B (aprox.) | no disponible | no disponible en la información | Task base sobre la que se calculan los deltas de la fusión |

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano u otros idiomas no está evaluado.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso directo en agentes que dependen de llamadas a herramientas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de código, instrucciones y razonamiento, no de factualidad.
- Los resultados de benchmarks provienen de un cohorte muestreado con sampler concreto y no son comparables con tablas greedy de otras fichas; el propio autor advierte de no mezclarlos.
- La cabeza MTP se conserva de la base 3.8 sin fusionar; si se activa `MERGE_MTP=1` se aplica un delta entrenado en 3.6 y puede degradar la tasa de aceptación de draft de forma silenciosa.
- El cambio de esfuerzo de razonamiento por defecto a `medium` (desde 2026-12-12) altera el comportamiento respecto a la base Qwen3.8, que usa `xhigh`; hay que configurarlo explícitamente si se requiere razonamiento extendido.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de la fusión tienen sus propias condiciones que conviene revisar antes de redistribuir.
- El modelo es una fusión experimental de terceros, no un lanzamiento oficial de Qwen; la reproducibilidad depende del script y parámetros documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- GGUF propios con MTP: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- GGUF estáticos de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-Omnimerge-v6-GGUF
- GGUF imatrix de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-Omnimerge-v6-i1-GGUF
- Generación anterior v4: https://huggingface.co/ManniX-ITA/Qwen3.6-27B-Omnimerge-v4
- Base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Task base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Fuente rico03: https://huggingface.co/rico03/Qwen3.6-27B-Claude-Opus-Reasoning-Distilled
- Fuente ValiantLabs: https://huggingface.co/ValiantLabs/Qwen3.6-27B-Esper3.1
- Fuente kai-os: https://huggingface.co/kai-os/Qwen3.6-27b-Opus4.6-reasoning
