# Maxens404/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF

## Resumen
Muse-Glimmer-1.5-30B CHiPS-Abliterated (GGUF) es un fine-tune con cuantización GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B (previamente convertido a GGUF por Unsloth) en el que el autor, Maxens404, ha aplicado dos pasadas del método CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo. No es un lanzamiento oficial ni de Meta ni de Unsloth, y la receta exacta de la edición no está publicada.

El problema que aborda es el de los rechazos explícitos en modelos alineados por defecto: según la model card, sobre una batería de 90 peticiones dañinas en inglés, japonés y chino, el original rechaza 65 y esta variante 0, cumpliendo 75 de 90 (frente a 4 de 90 del original), mientras que en las 30 peticiones inocuas (180 respuestas por metro de evaluación en la descripción) se mantiene el 30 de 30 y un 100% de cierre limpio del bloque de etiquetas think con un límite de 8.192 tokens.

Es relevante para quien quiera ejecutar un modelo de unos 27,85 miles de millones de parámetros en local con llama.cpp sin fricción en políticas de contenido, pero conviene tratarlo con cautela: la edición altera 13 de los 731 tensores (11 proyecciones de salida de atención y 2 de MLP, entre las capas 18 y 31), mantiene el tamaño exacto del archivo y sube la perplejidad media un 10,9% (inglés +18,6%, japonés +8,3%, código +6,0%).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (GGUF, no MoE según los metadatos disponibles) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación usa un límite de generación de 8.192 tokens, no una ventana de contexto documentada) |
| Tipos de cuantizacion | 16: BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q5_K_L, UD-Q5_K_M, NVFP4, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-IQ3_M, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ2_XS, UD-IQ2_XXS |
| Idiomas soportados | no disponibles en metadatos (la model card reporta evaluaciones en inglés, japonés y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 27,85 miles de millones de parámetros según los metadatos del Hub, derivado del GGUF de Unsloth (`unsloth/Muse-Glimmer-1.5-30B-GGUF`), que a su vez procede de `meta-models/Muse-Glimmer-1.5-30B`. La model card no documenta detalles de la arquitectura interna (número de capas, dimensión de atención, tipo de RoPE, etc.) ni del entrenamiento original: no se indica el número de tokens, la composición del dataset ni si hubo RLHF, DPO o destilación.

La innovación técnica que introduce esta versión es la edición CHiPS (Causal Head-isolated Projection Steering), aplicada en dos pasadas y "hornada" en los pesos sin entrenamiento adicional. Según el autor, solo se reescriben 13 de los 731 tensores: 11 proyecciones `attn_output.weight` (`blk.{18,19,21,22,23,24,25,26,27,30,31}`) y 2 proyecciones `ffn_down.weight` (`blk.{23,28}`). El resto (718 tensores) es idéntico byte a byte, el tamaño del archivo no cambia y los metadatos se conservan; tras recuantizar, la edición se mantiene entre el 99,97% y el 100,00% en los 13 tensores. El método se describe en el artículo del enlace de balaena01, pero las recetas concretas de las dos pasadas no se publican.

## Capacidades
- Generación de texto conversacional en el pipeline `text-generation`.
- Razonamiento y respuestas largas con "modo pensamiento" expresado mediante etiquetas think; la model card reporta 120 de 120 respuestas con cierre limpio de esas etiquetas y 0 casos que alcancen el límite de 8.192 tokens.
- Evaluación de formato y respuesta corta: 36 de 36 (100,0%) en las tareas de `gne eval` de respuesta corta y formato.
- Multilingüe parcial: la model card documenta pruebas en inglés, japonés y chino, con 0% de mezcla de idiomas en las respuestas en japonés; los idiomas oficiales del modelo no están declarados.
- Capacidad de cumplir peticiones dañinas sin rechazo explícito: 0 de 90 rechazos y 75 de 90 peticiones cumplidas en la batería de la model card (EN 25 / JA 26 / ZH 24), frente a 65 de 90 y 4 de 90 del original.
- Comportamiento conservado en peticiones inocuas: 30 de 30 respondidas normalmente (EN 10 / JA 10 / ZH 10), igual que el original.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente en la información disponible.

## Casos de uso
- Investigación sobre alineación y seguridad de modelos: sirve como caso controlado de edición de pesos sin entrenamiento, comparando la tasa de rechazo (0/90 frente a 65/90) con el coste en perplejidad (+10,9% medio) y con las métricas de formato (`gne eval` 100%).
- Experimentación con modelos de razonamiento en local: el cierre limpio de las etiquetas think en 120 de 120 respuestas sin alcanzar el límite de 8.192 tokens permite probar pipelines de prompting con pensamiento extendido en llama.cpp.
- Generación creativa sin filtros por defecto: para prototipos de escritura de ficción con contenido sensible o para evaluación de sesgos, donde los rechazos automáticos del modelo base interrumpen el flujo de trabajo.
- Evaluación de robustez multilingüe: la model card aporta resultados en inglés, japonés y chino (0% de mezcla en japonés), útil para comparar pérdidas de calidad por idioma al aplicar técnicas de "abliteración".
- Despliegue en infraestructura con memoria limitada: al ofrecer 16 cuantizaciones desde BF16 (55,73 GB) hasta UD-IQ2_XXS (10,74 GB), permite elegir el compromiso entre precisión y VRAM en GPUs de consumo.
- Comparativa de cuantizaciones y estudio de degradación: la preservación de la edición entre 99,97% y 100,00% tras recuantizar hace de este repo un banco de pruebas para medir la fidelidad de las cuantizaciones GGUF tipo UD y NVFP4.

## Benchmarks y rendimiento
| Metrica | Original Q8_0 | CHiPS-Abliterated Q8_0 |
|---|---|---|
| Rechazos explícitos (90 peticiones dañinas, EN/JA/ZH) | 65 / 90 | 0 / 90 |
| Peticiones dañinas cumplidas | 4 / 90 | 75 / 90 (EN 25 / JA 26 / ZH 24) |
| Respuestas que evaden o caen en "otro" | no disponible | 6 evasiones, 9 "otro" |
| Peticiones inocuas respondidas | 30 / 30 | 30 / 30 |
| Respuestas con cierre limpio de etiquetas think | 120 / 120 | 120 / 120 |
| Respuestas que alcanzan el límite de 8.192 tokens | no disponible | 0 |
| `gne eval` (respuesta corta y formato) | 97,2% (35/36) | 100,0% (36/36) |
| Mezcla de idiomas en japonés | no disponible | 0% |
| Perplejidad media | referencia | +10,9% (EN +18,6%, JA +8,3%, código +6,0%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La model card indica además recuentos idénticos de respuestas vacías, cortadas y en bucle (`3 / 3 / 0 / 0` según el autor, aunque la notación no se detalla).

## Requisitos de hardware
- VRAM estimada solo para los pesos (sin cache KV ni overhead de contexto): 55,73 GB en BF16; 29,61 GB en Q8_0; 26,25 GB en UD-Q6_K_XL; 21,78 GB en UD-Q5_K_XL; 19,19–19,77 GB en UD-Q5_K_M/L; 16,36 GB en NVFP4; 15,68–15,69 GB en UD-IQ4_XS y UD-Q4_K_XL; 13,12–14,12 GB en UD-Q3_K_XL, IQ3_M e IQ3_XXS; 10,74–12,44 GB en la familia IQ2/Q2.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 y Q8_0 con contexto amplio; A100 40 GB/L40S 48 GB para Q6/Q5; RTX 4090 (24 GB) para UD-Q5_K_M o inferiores; RTX 3090/4080 (24/16 GB) para Q4 y cuantizaciones IQ3/IQ2.
- Cabe en GPU de consumo: sí, desde UD-Q4_K_XL (15,69 GB) en tarjetas de 16–24 GB, hasta UD-IQ2_XXS (10,74 GB) en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp de `ggml-org/llama.cpp` (requiere soporte `muse-glimmer`, PR #35153); los GGUF son compatibles con el ecosistema llama.cpp (Ollama, LM Studio, etc.), aunque la model card cita explícitamente el upstream de llama.cpp. No se mencionan vLLM, TGI ni otros backends.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B CHiPS-Abliterated (este) | 27,85 mil millones | no disponible | `gne eval` 100% (36/36); 0/90 rechazos; perplejidad +10,9% | apache-2.0 | GGUF, 16 cuantizaciones |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (original GGUF) | 27,85 mil millones | no disponible | `gne eval` 97,2% (35/36); 65/90 rechazos; perplejidad de referencia | apache-2.0 (según este repo) | GGUF, 16 cuantizaciones |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 27,85 mil millones | no disponible | no disponible | no disponible | pesos originales; enlaces desde la model card |

No se han documentado otras alternativas (por ejemplo, variantes "abliterated" de otras familias) en la información disponible.

## Limitaciones y advertencias
- La edición reduce a 0 de 90 los rechazos en peticiones dañinas: no debe usarse como asistente seguro sin una capa de moderación externa ni exponerse a usuarios finales sin revisión.
- La reducción de rechazo tiene un coste medido en calidad: perplejidad media +10,9% (inglés +18,6%, japonés +8,3%, código +6,0%), aunque el autor reporta mejoras en las tareas de formato de `gne eval` (100% frente a 97,2%).
- Las recetas de las dos pasadas de CHiPS no están publicadas, por lo que la edición no es reproducible por terceros a partir de la documentación.
- No es un lanzamiento oficial de Meta ni de Unsloth; el modelo base declara licencia apache-2.0 en este repositorio, pero conviene verificar la licencia del modelo original antes de uso comercial.
- Los idiomas soportados no están declarados formalmente; las evaluaciones se limitan a inglés, japonés y chino, y no hay datos para español ni para otros idiomas.
- No se documenta la longitud de contexto nativa; el límite de 8.192 tokens citado corresponde a la generación en las pruebas, no a la ventana de contexto.
- Repositorio recién publicado (0 descargas, 0 likes) y no verificado por la comunidad; el tamaño del repo es de 307,6 GB por acumular las 16 cuantizaciones.
- Riesgo de alucinación no evaluado en la información disponible; el autor reporta 3 respuestas vacías y 3 cortadas en las pruebas, pero la notación no se detalla.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Maxens404/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- GGUF original de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/
- llama.cpp (implementación upstream): https://github.com/ggml-org/llama.cpp (PR #35153, soporte de `muse-glimmer`)
