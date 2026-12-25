# mradermacher/gemma-4-31b-translate-en-nl-GGUF

## Resumen

El modelo `gemma-4-31b-translate-en-nl-GGUF` es una colección de cuantizaciones GGUF del modelo `yhavinga/gemma-4-31b-translate-en-nl`, un modelo de traducción inglés-holandés afinado sobre la arquitectura Gemma 4 de Google. Lo publica el cuantizador mradermacher, que convierte los pesos originales en formato GGUF para facilitar la ejecución en entornos locales con llama.cpp, Ollama u otros motores compatibles. El modelo está pensado para traducciones del inglés al holandés dentro de la categoría de modelos de traducción.

Con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones), se trata de un modelo de gran tamaño que antes requería infraestructura de servidor o GPU de gama alta, pero que gracias a las cuantizaciones GGUF puede ejecutarse en configuraciones de consumo extremas o en servidores con memoria adecuada. El repositorio incluye 13 variantes de cuantización, desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), más dos suplementos multimodales (mmproj). La licencia declarada en los metadatos es Apache 2.0, con enlace a la licencia oficial de Gemma 4, y los idiomas soportados son inglés y holandés.

Es relevante ahora porque permite desplegar un traductor inglés-holandés de 30,7B parámetros en local con memoria asequible (a partir de 12 GB de pesos), algo imposible sin las cuantizaciones GGUF estáticas de calidad. El modelo base fue entrenado probablemente con MaxText/JAX sobre TPU y soporta etiquetas de modo dual (según los tags "dual-mode"), aunque la model card no detalla cómo activarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); detalles exactos no disponibles |
| Parámetros totales | 30.697.345.596 (≈30,7B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, nl |
| Licencia | Apache 2.0 (metadatos); enlace a Gemma 4 license |
| Formato de pesos | GGUF |

Otras especificaciones relevantes:

- Tamaño del repositorio: 213,9 GB (todos los archivos).
- Librería: transformers.
- Pipeline declarado: translation.
- Modelo base: `yhavinga/gemma-4-31b-translate-en-nl`.
- Etiquetas técnicas: `maxtext`, `jax`, `tpu`, `dual-mode`, `conversational`, `endpoints_compatible`.
- Descargas registradas: 3566; likes: 0.
- Creado: 2026-12-21; actualizado: 2026-12-22.

## Arquitectura y entrenamiento

El modelo deriva de la arquitectura Gemma 4 de Google, un transformer con aproximadamente 30,7 mil millones de parámetros totales. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismos de atención, si es denso o MoE), por lo que ese desglose no está disponible. Los tags indican que el entrenamiento o conversión del modelo base involucró MaxText sobre JAX y TPU, lo que sugiere un pipeline de entrenamiento propio del ecosistema Google y no una simple reutilización del checkpoint oficial.

El modelo fue afinado específicamente para traducción inglés-holandés. Los conjuntos de datos declarados en la ficha son una mezcla de corpus bilingües y monolingües: `yhavinga/dutch-prose-refined-bt-en-nl-gemma4` y `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4` (traducciones retro-traducidas generadas con Gemma 4), `HuggingFaceFW/fineweb-2`, `yhavinga/dutch-handelingen-modern`, `Helsinki-NLP/europarl`, `Helsinki-NLP/opus_books`, `sentence-transformers/parallel-sentences-global-voices` y `yhavinga/flan-nl`. No se informa del número total de tokens de entrenamiento ni de si hubo RLHF o DPO. El tag `dual-mode` sugiere que el modelo admite dos modos de funcionamiento, probablemente un modo generativo estándar y otro orientado a traducción, pero la model card no lo documenta; tampoco se detalla la activación de ese modo.

Las cuantizaciones son estáticas (cuantización de tensor de salida, `output_tensor_quantised: 1`) y no se ofrecen variantes con imatrix/weighted, según indica el cuantizador. La model card recomienda Q4_K_S o Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Capacidades

- Traducción directa del inglés al holandés en tareas generales y de dominio especializado (prosa, debates parlamentarios modernos, Europarl, libros).
- Generación de texto conversacional (tag `conversational`), presumiblemente orientada a tareas de traducción en flujo de chat.
- Modos de funcionamiento duales (tag `dual-mode`); no se detalla el mecanismo ni los modos concretos.
- Soporte multimodal declarado mediante los archivos mmproj-Q8_0 y mmproj-f16, aunque la ficha no describe las entradas (imagen, audio) ni tareas soportadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), pensado para despliegue con formatos estándar.
- No se documenta tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de código, matemáticas ni razonamiento general fuera del dominio de traducción.

## Casos de uso

- Traducción de documentación técnica inglés-holandés en local: el modelo de 30,7B en Q4_K_S (17,9 GB) puede ejecutarse en una máquina con 24 GB de VRAM o con descarga en RAM, y traducir READMEs, manuales y guías manteniendo la terminología; adecuado cuando no se quiere enviar contenido a servicios en la nube.
- Localización de sitios web y aplicaciones: con pipeline de traducción y el tag `conversational`, se puede integrar en un sistema que reciba segmentos en inglés y devuelva holandés para actualizar cadenas de i18n, aprovechando la especialización del modelo en prosa holandesa.
- Traducción de actas parlamentarias y textos administrativos: los datasets de entrenamiento incluyen `handelingen-tweede-kamer-bt-en-nl-gemma4` y `dutch-handelingen-modern`, por lo que el modelo está expuesto a registro formal y terminología política; útil para digitalizar colecciones de actas o archivos de gobierno.
- Traducción de libros y textos literarios: la inclusión de `Helsinki-NLP/opus_books` sugiere exposición a prosa literaria; el modelo puede usarse para traducir capítulos y revisar por humano, con tamaño Q5_K_M o Q6_K para reducir pérdida de calidad.
- Investigación en traducción automática: el modelo es un punto de partida para experimentos de ajuste fino o destilación sobre pares inglés-holandés, y las cuantizaciones GGUF permiten evaluar el efecto de la cuantización en BLEU/COMET con la misma base.
- Despliegue soberano o privado para instituciones neerlandesas: al estar bajo licencia Apache 2.0 en los metadatos y poder ejecutarse con llama.cpp, encaja en entornos con requisitos de residencia de datos, sin depender de APIs externas.
- Traducción en flujos con guías de estilo: gracias al tag `dual-mode`, se podría preparar un modo instructivo con prompts que impongan terminología o registro, aunque el mecanismo exacto debe validarse contra la model card original (no disponible en la información proporcionada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; añadir margen para KV cache y overhead):
  - Q2_K: ~12,0 GB.
  - Q3_K_S: ~13,9 GB.
  - Q3_K_M: ~15,4 GB.
  - Q3_K_L: ~16,7 GB.
  - IQ4_XS: ~17,0 GB.
  - Q4_K_S: ~17,9 GB.
  - Q4_K_M: ~18,8 GB.
  - Q5_K_S: ~21,4 GB.
  - Q5_K_M: ~21,9 GB.
  - Q6_K: ~25,3 GB.
  - Q8_0: ~32,7 GB.
  - Suplementos multimodales: mmproj-Q8_0 (~0,9 GB), mmproj-f16 (~1,3 GB).
- GPU recomendadas: para Q4_K_S/Q4_K_M, RTX 3090/4090 (24 GB) o A6000/L40S; para Q5_K_M, GPU de 24 GB con margen ajustado o 32 GB; para Q6_K y Q8_0, A100/H100 (40-80 GB) o RTX 5090/A6000 dual.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_S (17,9 GB) o Q4_K_M (18,8 GB) dejando espacio para contexto; Q5_K_M y superiores pueden no caber con contextos largos. En GPUs de 16 GB solo caben configuraciones muy limitadas o requieren descarga parcial a RAM (slow).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM (con backend GGUF), TGI si soporta GGUF. El tag `endpoints_compatible` indica compatibilidad con servidores de endpoints estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen fuertemente de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

No hay datos de benchmarks publicados que permitan comparar el rendimiento con modelos de traducción inglés-holandés. Comparativa estructural con alternativas conocidas de traducción de tamaño similar o menor:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-translate-en-nl-GGUF | ≈30,7B | no disponible | Apache 2.0 (metadatos) / Gemma 4 license | GGUF | Especializado en en→nl; cuantizado por mradermacher |
| Modelo base yhavinga/gemma-4-31b-translate-en-nl | ≈30,7B | no disponible | Apache 2.0 (metadatos) | safetensors (presumible) | Referencia sin cuantizar del mismo autor |
| NLLB-200 (variantes 3.3B / 54.5B) | 3,3B a 54,5B | 512 tokens | CC-BY-NC 4.0 (restricción comercial) | safetensors | Multilingüe, no especializado solo en en→nl |
| Opus-MT / Helsinki-NLP en-nl | decenas a cientos de millones | variable | Apache 2.0 o CC-BY (según variante) | safetensors, ONNX | Mucho menores; menor fluidez y capacidad de contexto |

La comparación de rendimiento (BLEU, COMET, chrF) con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en inglés→holandés; no es un modelo general y su uso fuera de ese par de idiomas no está validado.
- Riesgo de alucinación en traducciones de textos largos o con terminología poco frecuente; no hay benchmarks publicados que acoten la tasa de error.
- La model card no documenta la longitud de contexto soportada; imponer contextos largos puede degradar la calidad o provocar errores.
- La licencia declarada en los metadatos es Apache 2.0, pero la propia ficha enlaza a la licencia de Gemma 4; conviene verificar cuál se aplica al uso comercial.
- Las cuantizaciones Q2_K y Q3_K_S pueden producir pérdida notable de calidad; el cuantizador recomienda Q4_K_S/Q4_K_M o superiores para uso serio.
- No hay cuantizaciones imatrix/weighted por el momento; las estáticas pueden ofrecer peor relación calidad/tamaño que las ponderadas.
- No se documentan sesgos conocidos; el entrenamiento sobre Europarl, Opus Books y actas parlamentarias puede introducir sesgos de registro formal y terminología política.
- Los archivos mmproj están presentes, pero la model card no describe las capacidades multimodales; no asumir que el modelo procesa imágenes o audio sin validarlo.
- Los tags indican `dual-mode`, pero no se documenta cómo activarlo; un despliegue en producción debe validar el comportamiento real.
- No se han publicado benchmarks: cualquier afirmación de calidad debe validarse con una evaluación propia sobre el dominio de interés.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/gemma-4-31b-translate-en-nl-GGUF
- Modelo base: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Página de descargas del cuantizador: https://hf.tst.eu/model#gemma-4-31b-translate-en-nl-GGUF
- Licencia enlazada en la ficha: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento declarados:
  - https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
  - https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
  - https://huggingface.co/datasets/yhavinga/dutch-handelingen-modern
  - https://huggingface.co/datasets/Helsinki-NLP/europarl
  - https://huggingface.co/datasets/Helsinki-NLP/opus_books
  - https://huggingface.co/datasets/sentence-transformers/parallel-sentences-global-voices
  - https://huggingface.co/datasets/yhavinga/flan-nl
