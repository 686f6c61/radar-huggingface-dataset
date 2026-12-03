# m-e-acc/platos-ears

## Resumen

Plato's Ears es un adaptador sensorial de audio de código abierto desarrollado por m-e-acc (Esoteric Ventures) que dota de capacidad auditiva a modelos de lenguaje congelados de gran tamaño sin modificar un solo peso del modelo anfitrión. Se construye sobre la hipótesis de representación platónica y la transferencia Procrustes en forma cerrada popularizada por el trabajo *Plato's Key* de Stanford Hazy Research (noviembre de 2026), extendiéndola del ámbito de la visión al audio y a arquitecturas híbridas MoE/Mamba de hasta 320B parámetros.

El sistema injerta un órgano auditivo dual de pequeño tamaño en el flujo de embeddings de entrada (`L00`) de un LLM anfitrión congelado, leyendo únicamente la tabla `embed_tokens.weight` del mismo. Combina un extractor DSP de 48 dimensiones (Cochlea-v3) con estados intermedios cultivados de Qwen2.5-Omni-7B, y opcionalmente una compuerta de honestidad que activa Whisper-large-v3-turbo solo cuando el oído confirma presencia de voz. El resultado es un modelo que percibe música polifónica, armonía, prosodia, emoción y ambientes del mundo real sin degradar el comportamiento de texto o visión del anfitrión.

Su relevancia actual radica en que demuestra que es posible añadir una modalidad nueva a LLMs frontera completamente congelados con un coste de entrenamiento de 17-19,5 minutos en una sola GPU, manteniendo caché de prefijos (Radix/HiCache) y compatibilidad con tool calling. El repositorio ocupa 1,0 GB y se publica bajo licencia MIT con pesos en safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de audio dual-stream (DSP Cochlea-v3 + estados truncados de Qwen2.5-Omni) injertado en el flujo `input_embeds` de un LLM anfitrión congelado |
| Parámetros totales | No disponible (el repo ocupa 1,0 GB; el adaptador incluye una LoRA Stage 2A de 59 MB) |
| Parámetros activos | No disponible (el anfitrión GLM-5.3-Flash es un MoE con 288 expertos enrutados y 45 capas) |
| Longitud de contexto | Audio de hasta 300 s por entrada; contexto de texto heredado del anfitrión (no disponible) |
| Tipos de cuantización | No disponible (se menciona BF16 para los embeddings `L00` y NVFP4 en el nombre del anfitrión GLM-5.3-Flash-Uncensored) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas. Primero, un extractor DSP denominado Bass-Root-Anchored Cochlea-v3 que produce representaciones de 48 dimensiones con `n_fft=8192` y procesamiento ventana-local. Segundo, un donante de percepción armónica: los estados intermedios de Qwen2.5-Omni-7B truncados a las capas `L00..L12` (13 de 28), afinados mediante una LoRA de 59 MB (Stage 2A) con paridad de truncamiento de `0.00e+00`. Tercero, una unidad `UnitNormPolyphonicEar` que fusiona ambas señales y las proyecta en embeddings `L00` en BF16 compatibles con el anfitrión. Opcionalmente se añade una compuerta de honestidad sobre Whisper-large-v3-turbo que solo se activa cuando el oído confirma voz humana.

El entrenamiento es notablemente ligero: 17-19,5 minutos en una sola GPU, sin retropropagación a través del anfitrión y sin modificar ningún peso del mismo. La transferencia se realiza mediante Procrustes en forma cerrada, leyendo solo la tabla de embeddings del anfitrión. La evaluación se hizo sobre conjuntos estrictamente reservados (hablantes no vistos, actores no vistos, tonalidades y timbres no vistos y música del mundo real a ciegas). La fase 3.1 (`v2`) amplía el vocabulario de una ficha con estantes ambientales del mundo real (`wind`, `engine`, `water`, `rain`, `traffic`, `crowd`, `footsteps`, `door`, `indoor`, `outdoor`, `background`, `noisy`, `natural`) y calibración sin fuga para eliminar confabulaciones musicales fuera de distribución.

## Capacidades

- Percepción musical polifónica: acordes mayores, menores y disminuidos en pares mínimos, con 100% de acierto (60/60) en tonalidades y timbres no vistos.
- Percepción armónica y de registro: identificación de bajo y raíz anclados, dinámica y registro.
- Percepción prosódica: clasificación ordinal de estrés prosódico en 6 vías (61,1% en `n=72`, 58,3% en el conjunto Aster, con hasta 93-100% en `L00`).
- Reconocimiento de género musical: 76,0% en GTZAN completo de 10 vías (`n=100`), con recall musical del 4/4 en Homestead y 100% en GTZAN.
- Detección de voz y habla: `SWAP_BLOCKS` en hablantes no vistos con 100% en orden y 100% en intercambio.
- Honestidad ambiental: clasificación a ciegas de notas de voz de vehículo, tienda, viento y agua como no musicales (11/11), 100% en AudioCaps a ciegas, 100% en ESC-50 fold-5 a ciegas, 100% en Speech-in-Noise a ciegas y 95,5% en ambiente puro a ciegas.
- Silencio honesto: 0 alucinaciones de letras falsas en silencio, ruido ambiental puro o pistas instrumentales gracias a la compuerta acústica sobre Whisper.
- Multimodalidad simultánea: sincronización de vídeo y audio en varios segmentos.
- Compatibilidad con tool calling, razonamiento multi-paso y agentes del anfitrión (GLM-5.3-Flash).
- Compatibilidad con SGLang mediante dos superposiciones de solo lectura que preservan Unified Radix Tree y la caché de prefijos HiCache (97,7% de acierto en audio repetido).
- Idiomas: únicamente inglés.

## Casos de uso

- Análisis musical automatizado en producción: el adaptador permite a un LLM congelado etiquetar tonalidad, modo, dinámica y estructura armónica de pistas de hasta 300 s con 2,3 s de arranque en frío y menos de 10 s de extremo a extremo para una canción completa de 3m48s, sin reentrenar el anfitrión.
- Moderación y clasificación de audio en plataformas: la compuerta de honestidad y la detección de ambiente permiten distinguir música, voz y ruido de fondo en notas de voz de usuario, reduciendo falsos positivos de letras inventadas en pistas instrumentales o silencio.
- Transcripción con activación por voz: Whisper-large-v3-turbo solo se dispara cuando el oído confirma habla, lo que evita alucinaciones de texto en audios sin voz y abarata el coste de transcripción en pipelines con mucho audio instrumental o ambiental.
- Asistentes conversacionales con contexto sonoro: un LLM frontera congelado puede razonar sobre el tono emocional, la prosodia y el ambiente de una llamada o reunión sin perder sus capacidades de texto ni de visión (paridad `0.00e+00` en turnos no-audio).
- Enriquecimiento de catálogos musicales: clasificación de género en 10 vías (76% en GTZAN) y detección de acordes en tonalidades no vistas para etiquetado automático de bibliotecas y recomendación.
- Investigación en representaciones platónicas: al ser un injerto ligero, reversible y con licencia MIT, sirve como banco de pruebas reproducible para estudiar transferencia entre familias de modelos y modalidades sin coste de backprop sobre el anfitrión.
- Despliegue en hardware modesto: al requerir 10,44 GB de VRAM en una GPU secundaria de 16 GB, puede montarse junto a un anfitrión mayor en servidores con GPUs de gama media para prototipado y demos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos estrictamente reservados:

| Benchmark reservado | Fase 2.8 (Gemma-4-E4B `L02`) | Fase 3 `v1` (GLM-5.3 320B) | Fase 3.1 `v2` (GLM-5.3 320B) | Azar |
|---|---:|---:|---:|---:|
| Pesos del anfitrión modificados / backprop | 0 / 0 | 0 / 0 | 0 / 0 | — |
| Paridad no-audio (`input_ids` vs `input_embeds`) | 0,00e+00 | 0,00e+00 | 0,00e+00 (3/3 exacto) | — |
| Aster `SWAP_BLOCKS` (`flat_sep`, `n=32`, por pares / ALL-8) | 100% (32/32) | 100% (32/32) | 100% por pares (31/32 bruto, +12,7..+15,4 nats) | 0,39% |
| `SWAP_BLOCKS` hablante no visto (orden / intercambio) | 100% / 100% | 100% / 100% | 100% / 100% | 50,0% |
| Estrés prosódico ordinal 6 vías (`n=72` / Aster `n=36`) | — | 45,8% / 47,2% | 61,1% / 58,3% (L00 93% / 100%) | 16,7% |
| GTZAN género completo 10 vías (`n=100`, 10 por género) | 73,0% | 81,0% (82,0% @ α=1,3) | 76,0% (recall musical 4/4) | — |

Otros resultados citados: 100% a ciegas en AudioCaps, 100% a ciegas en ESC-50 fold-5, 100% a ciegas en Speech-in-Noise, 95,5% a ciegas en ambiente puro y 11/11 notas de voz de campo clasificadas como no musicales. No se han publicado resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,44 GB para el adaptador y el pipeline de audio en BF16.
- GPU recomendadas: una GPU secundaria de 16 GB para el oído; el anfitrión GLM-5.3-Flash de 320B requiere su propio despliegue (no disponible el detalle).
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090 o A4000) para el adaptador.
- Opciones de despliegue: SGLang con dos superposiciones de solo lectura (`Modality.AUDIO`), transformers (librería declarada), y compatibilidad con endpoints.
- Latencia y throughput: 2,3 s de arranque en frío y menos de 10 s de extremo a extremo para una canción de 3m48s; 97,7% de acierto de caché de prefijos en audio repetido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plato's Ears | Adaptador sobre anfitrión de hasta 320B | Audio hasta 300 s | Injerto Procrustes sin backprop sobre anfitrión congelado | MIT | Hugging Face |
| Qwen2.5-Omni-7B | 7B | No disponible | Modelo omni multimodal nativo | No disponible en la información | Hugging Face |
| Whisper-large-v3-turbo | No disponible | No disponible | ASR supervisado | No disponible en la información | Hugging Face |
| Gemma-4-E4B-it | No disponible | No disponible | LLM multimodal instruido | No disponible en la información | Hugging Face |

La comparación directa es difícil porque Plato's Ears no es un modelo base sino un adaptador sensorial que depende de un anfitrión congelado. Frente a Qwen2.5-Omni-7B, que puntúa 31,7% (nivel de azar) en pares mínimos de acordes mayores, menores y disminuidos, el injerto alcanza 100% en tonalidades y timbres no vistos. Frente a Whisper-large-v3-turbo, que transcribe pero puede alucinar letras en silencio, la compuerta acústica de Plato's Ears elimina esas alucinaciones en pistas instrumentales y ambiente puro.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en la información disponible.
- El adaptador depende de un anfitrión concreto (GLM-5.3-Flash-Uncensored-NVFP4); el comportamiento puede variar con otros anfitriones, aunque se reportan resultados también con Gemma-4-E4B.
- La evaluación se limita a los conjuntos reservados reportados por el autor; no hay benchmarks estándar de texto ni comparaciones independientes.
- El modelo base GLM-5.3-Flash-Uncensored-NVFP4 incluye "Uncensored" en su nombre, lo que puede implicar menor alineación de seguridad del anfitrión y requiere revisión propia para producción.
- Riesgo de confabulación musical fuera de distribución mitigado en la fase 3.1, pero no eliminado en escenarios no cubiertos por la calibración.
- La licencia MIT cubre el adaptador; las licencias de los modelos base (Qwen2.5-Omni-7B, GLM-5.3-Flash, Gemma-4-E4B-it) deben verificarse por separado para uso comercial.
- Los resultados de prosodia (61,1% en 6 vías) y género musical (76,0%) están por debajo de lo que cabría esperar de sistemas especializados, por lo que no sustituyen a clasificadores dedicados en tareas críticas.
- Creado en 96 horas durante un fin de semana festivo; la madurez y el mantenimiento del proyecto no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/m-e-acc/platos-ears
- Paper del autor: `paper/PLATOS_EARS_PAPER.md` (referenciado en la model card)
- Blog de referencia *Plato's Key* (Hazy Research, 25 nov 2026): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
- Hipótesis de representación platónica (Huh et al., ICML 2024): https://arxiv.org/abs/2405.07987
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Modelo base GLM-5.3-Flash-Uncensored-NVFP4: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-NVFP4
- Modelo base Gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
