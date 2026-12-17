# agbalu/Jugurtha-4B

## Resumen

Jugurtha-4B es un modelo generativo de 4.200 millones de parámetros (torre de texto) desarrollado por el usuario agbalu, especializado en cabilio (taqbaylit, código `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento en ese idioma. Se presenta como el primer modelo generativo de propósito general capaz de producir cabilio verificado y ortográficamente correcto en conversación, traducción y razonamiento multi-paso. La arquitectura se apoya en el espacio de nombres `qwen3_5` de transformers y admite entrada de imagen y texto según los metadatos del Hub, aunque la model card se centra en las capacidades textuales.

El modelo resuelve un problema concreto de los idiomas de bajos recursos: los modelos generalistas de su clase no generan cabilio de forma fiable (puntuaciones de 10-14 chrF++ en `eng→kab` por copia de tokens en inglés o bucles repetitivos). Jugurtha-4B eleva esa traducción a 28,77 chrF++ y la clasificación temática en cabilio del 20 % al 73,74 % en SIB-200, manteniendo una media de 73,96 puntos en siete benchmarks generales en inglés y francés.

Es relevante ahora porque combina dos modos de razonamiento conmutables por petición (`enable_thinking`), una ventana de contexto de 32.768 tokens con recuperación perfecta en Needle-in-a-Haystack, licencia Apache 2.0 y carga estándar con `transformers` sin `trust_remote_code`, lo que facilita su despliegue en entornos de producción y su uso como base para soberanía lingüística en comunidades bereberes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (espacio de nombres `qwen3_5` en transformers), con torre de texto y torre de imagen según metadatos `image-text-to-text` |
| Parametros totales | 4.659.865.088 (según metadatos del Hub); 4.539.265.536 totales / 4.205.751.296 en la torre de texto según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (evaluado con RULER NIAH Single a 32k) |
| Tipos de cuantizacion | no disponible (la model card indica BF16 como precisión de referencia) |
| Idiomas soportados | cabilio (`kab`, latino), inglés (`en`), francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 9,3 GB) |

## Arquitectura y entrenamiento

La model card describe un modelo causal de 4.200 millones de parámetros en la torre de texto (4.539 millones totales), cargable con `transformers` estándar en BF16 y `device_map="auto"`, sin necesidad de `trust_remote_code`. Los metadatos del Hub lo etiquetan como `qwen3_5` y `image-text-to-text`, lo que sugiere una arquitectura multimodal derivada de la familia Qwen 3.5, aunque la documentación disponible no detalla la composición de la torre de visión ni el esquema de atención.

El entrenamiento incluye ajuste por instrucciones y un modo de razonamiento con etiquetas think conmutables mediante el parámetro `enable_thinking`. La model card menciona un normalizador ortográfico versionado (AƔBALU) usado para verificar, no para corregir, la salida del modelo: las puntuaciones en bruto y normalizadas coinciden (28,7714 frente a 28,7714 en `eng→kab`), lo que indica que el modelo escribe de forma nativa el alfabeto latino canónico del cabilio (ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en cabilio, inglés y francés.
- Razonamiento en cadena de pensamiento nativo en cabilio, activable por petición con `enable_thinking` (etiquetas think).
- Traducción bidireccional cabilio ↔ inglés (y presumiblemente con francés, aunque solo se reportan métricas con inglés).
- Recuperación en contexto largo: 100 % de acierto en Needle-in-a-Haystack a 32.768 tokens en las tres variantes de RULER.
- Razonamiento matemático (GSM8K) y conocimiento multidisciplinar (MMLU-Pro).
- Seguimiento de instrucciones (IFEval).
- Clasificación temática y comprensión lectora en cabilio (SIB-200, Belebele).
- Explicaciones culturales y resúmenes según los usos previstos declarados.
- Capacidad multimodal de imagen y texto según los metadatos del Hub (`image-text-to-text`), sin detalles en la model card.
- Soporte de tool calling y de agentes multi-paso: no disponible en la documentación.

## Casos de uso

- Asistente conversacional en cabilio: atención multi-turno con 32.768 tokens de contexto para preguntas frecuentes, soporte comunitario y educación, aprovechando la generación nativa con ortografía canónica.
- Traducción cabilio-inglés en producción: 46,17 chrF++ en `kab→eng` y 28,77 en `eng→kab` (5-shot), adecuado para subtitulado, documentación administrativa y contenido cultural, con revisión humana en la dirección inglés→cabilio por el BLEU de 6,73.
- Razonamiento matemático asistido: 80,89 % en GSM8K permite resolver problemas aritméticos de varios pasos en inglés o cabilio, útil en tutoría educativa.
- Recuperación documental en contexto largo: el 100 % en NIAH a 32k permite resumir contratos, actas o corpus legislativos extensos sin trocear en exceso.
- Clasificación y etiquetado de corpus en cabilio: 73,74 % en SIB-200 (7-shot) frente al 14,29 % de azar, aplicable a moderación de contenido, archivística y análisis de redes sociales en taqbaylit.
- Preservación y normalización ortográfica: el modelo escribe de forma nativa el alfabeto latino cabilio con grafemas como ɣ, ɛ, ḥ, ḍ, ṣ, ṭ, ẓ, ṛ, č, ǧ, ţ, útil para digitalización de textos y corrección ortográfica.
- Modelo base para ajuste fino en lenguas bereberes relacionadas: licencia Apache 2.0 y carga estándar en transformers facilitan el fine-tuning para tamazight, tachelhit u otras variantes.
- Despliegue soberano en infraestructura local: 4,2 B de parámetros en BF16 caben en una GPU de 24 GB, lo que permite alojar el modelo en instalaciones comunitarias o educativas sin dependencia de API externas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), evaluados con `lm-eval` v0.4.13; traducción a 5-shot contra la referencia FLORES+ `kab_Latn` corregida ortográficamente (agbalu/KabBench).

| Benchmark / Tarea | Metrica | Resultado |
|---|---|---:|
| Needle-in-a-Haystack (32k, RULER NIAH Single) | Accuracy | 100,00 % |
| GSM8K (chat) | Exact match | 80,89 % |
| MMLU-Pro (chat) | Exact match | 62,86 % |
| IFEval | Prompt-level strict | 54,16 % |
| SIB-200 (`kab_Latn`, 7-shot) | Accuracy (azar: 14,29 %) | 73,74 % |
| FLORES+ `kab → eng` | chrF++ / BLEU (5-shot) | 46,17 / 23,79 |
| FLORES+ `eng → kab` | chrF++ / BLEU (5-shot) | 28,77 / 6,73 |
| FLORES+ brecha ortográfica | chrF++ (normalizado − bruto) | 0,00 |
| Cabilio held-out | Bits per character (2.000 docs) | 1,578 |
| Retención multilingüe (media de 7 tareas) | Media | 73,96 |
| MMLU (inglés) | Accuracy | 74,28 % |
| ARC-Challenge | Accuracy | 57,85 % |

La model card señala que los modelos generalistas de la misma clase obtienen 10-14 chrF++ en `eng→kab` 5-shot y etiquetan 13 de 16 muestras de SIB-200 como `politics`; el BPC en cabilio held-out baja de 4,26 a 1,578.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB de pesos (4,54 B de parámetros × 2 bytes) más la caché KV para 32.768 tokens; con overhead de activaciones, alrededor de 12-14 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5 GB de pesos; en 4 bits, aproximadamente 3 GB (cuantizaciones GGUF/AWQ no publicadas por el autor, pero convertibles desde safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para producción con contexto completo; RTX 4090 (24 GB) suficiente para BF16 con contexto largo.
- GPU de consumo: cabe en RTX 4090, RTX 4080 (16 GB) y, en cuantización de 4 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: `transformers` con `device_map="auto"` (soporte nativo y sin `trust_remote_code`), vLLM o TGI para servidores; llama.cpp/Ollama requieren conversión previa a GGUF, no disponible de forma oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jugurtha-4B | 4,2 B (texto) / 4,54 B total | 32.768 | GSM8K 80,89 %; MMLU-Pro 62,86 %; SIB-200 kab 73,74 %; FLORES kab→eng 46,17 chrF++ | Apache 2.0 | Hugging Face (agbalu/Jugurtha-4B) |
| Qwen3-4B (referencia de familia) | ~4 B | 32.768 o superior | No evaluado en cabilio en la documentación; capacidades generales comparables | Apache 2.0 | Hugging Face |
| Gemma 3 4B | ~4 B | 128.000 | Sin métricas publicadas en cabilio; rendimiento general alto | Gemma Terms | Hugging Face |
| Llama 3.2 3B | 3,2 B | 128.000 | Sin métricas publicadas en cabilio | Llama Community License | Hugging Face |

Los datos de los modelos alternativos en tareas de cabilio no están disponibles en la información proporcionada; la model card afirma que los modelos generalistas de esta clase obtienen 10-14 chrF++ en `eng→kab`.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- IFEval de 54,16 % (prompt-level strict) indica un seguimiento de instrucciones estricto moderado; conviene validar prompts complejos antes de producción.
- La traducción `eng→kab` tiene BLEU de 6,73, bajo en términos absolutos; requiere revisión humana en contenido sensible.
- La model card solo reporta métricas de traducción con inglés; el rendimiento cabilio ↔ francés no está cuantificado.
- Sesgos conocidos: no disponibles en la documentación; al ser un modelo entrenado para una comunidad lingüística concreta, puede reflejar sesgos de los corpus utilizados.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual en modelos de 4 B en conocimiento factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- El modo de razonamiento con etiquetas think consume más tokens de salida; en producción conviene desactivarlo para tareas simples.
- La capacidad multimodal (`image-text-to-text` en metadatos) no está documentada en la model card; no asumir calidad de visión sin evaluación propia.
- El normalizador ortográfico AƔBALU se menciona como verificación; si se usa en pipelines, conviene fijar su versión.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/agbalu/Jugurtha-4B
- Dataset KabBench citado en la model card: https://huggingface.co/datasets/agbalu/KabBench
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
