# jonpojonpo/Llandudno-9B

## Resumen

Llandudno-9B es un ajuste fino (fine-tune) del modelo base Qwen3.5-9B desarrollado por el usuario independiente jonpojonpo, orientado a mejorar el rendimiento en galés (cymraeg) y otras lenguas celtas y minoritarias de las islas británicas: irlandés, gaélico escocés y scots. El modelo conserva las capacidades modernas del Qwen3.5 original (modo thinking, tool calling nativo, contexto largo de 64K o superior, visión con OCR y cabeza de predicción multi-token para decodificación especulativa) y añade un mejor manejo del galés en razonamiento, traducción y registro formal e informal, además de cierta conciencia de los dialectos del norte (Gog) y del sur (Hwntw).

Con 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones), el modelo se entrenó en un único RTX 4090 de 24 GB mediante LoRA en precisión bf16 con rango 64, en un proceso de preentrenamiento continuado (CPT) de unas 8,1 horas para la variante de 9B. El autor reporta una mejora de +2,9 puntos sobre el Qwen3.5-9B original en el benchmark CymraegBench (58,07 frente a 55,20), con avances notables en citación de fuentes, XNLI, registro formal/informal y traducción legal.

Es relevante ahora porque demuestra que un solo desarrollador con hardware de consumo puede adaptar un modelo base moderno a una lengua de bajos recursos y superar a modelos más grandes especializados en galés, manteniendo además las capacidades generales del modelo original. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y Gated-DeltaNet (según referencias del proceso de entrenamiento), con cabeza MTP para decodificación especulativa |
| Parámetros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 64K o superior (el modelo base soporta 64K+; evaluado con ventana de 4.096 tokens en CymraegBench y needle test hasta 64K) |
| Tipos de cuantización | BF16 (pesos originales), Q8_0 (GGUF, evaluado por el autor); otras cuantizaciones no disponibles |
| Idiomas soportados | Galés (cy), inglés (en), irlandés (ga), gaélico escocés (gd), scots (sco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB), GGUF Q8_0 disponible para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base y se somete a un preentrenamiento continuado (CPT) mediante un adaptador LoRA en bf16 con rango 64, aplicado a las proyecciones de atención completa, a las proyecciones de Gated-DeltaNet y a las MLP. La torre de visión y la cabeza MTP quedan intactas. El entrenamiento se ejecutó con learning rate 1e-4, scheduler coseno, secuencias de 2.048 tokens y 1.043 pasos, lo que equivale a 68,4 millones de tokens procesados en 8,1 horas para la variante de 9B (5,4 horas para la de 4B) en un único RTX 4090.

El corpus de entrenamiento, denominado "q1", combina texto web, PDF y habla filtrado por calidad en galés, irlandés, gaélico y scots (104,8 millones de caracteres, mezcla Grasmere v2), texto paralelo cy↔en del Senedd y del Gobierno de Gales (60,0 millones de caracteres) y texto británico adicional (la información proporcionada se interrumpe en este punto). No se menciona el uso de RLHF o DPO en la información disponible. La innovación técnica destacable es la conservación de la cabeza MTP para decodificación especulativa, con una tasa de aceptación de borradores de 0,47 en el modelo de 9B, lo que acelera la inferencia.

## Capacidades

- Generación de texto y razonamiento en galés e inglés, con modo thinking activable y desactivable.
- Traducción cy↔en, incluyendo traducción de textos legislativos (mejora de +12 BLEU sobre el modelo base).
- Tool calling / function calling nativo, con puntuación de 1,00 tanto con thinking activado como desactivado en la evaluación del autor.
- Razonamiento multi-paso y soporte para agentes, gracias al modo thinking y al contexto largo.
- Capacidades multilingües en galés, inglés, irlandés, gaélico escocés y scots (estos tres últimos entrenados pero no evaluados por separado).
- Visión con OCR, con una tasa de error de caracteres de 0,01 en la evaluación del autor.
- Conciencia de registro formal e informal en galés (mejora de 50 a 71 en la evaluación del autor).
- Cierta identificación de los dialectos Gog (norte) y Hwntw (sur), aunque no replica el dialecto del usuario en las respuestas.
- Contexto largo con recuperación de información tipo needle al 100% en 8K, 32K y 64K.
- Decodificación especulativa mediante cabeza MTP (tasa de aceptación de 0,47).

## Casos de uso

- Atención al cliente en galés: el modelo puede gestionar conversaciones multi-turno con contexto largo (64K tokens) y distinguir registro formal e informal, adecuado para administraciones públicas y empresas que operan en Gales.
- Traducción jurídica y administrativa cy↔en: la mejora de +12 BLEU en traducción legislativa lo hace útil para traducir documentos del Senedd o del Gobierno de Gales, con revisión humana posterior.
- Generación de código en producción: soporta tool calling con puntuación de 1,00 y puede integrarse en pipelines de CI/CD para tareas de revisión, generación de tests o documentación técnica.
- Agentes autónomos multi-paso: el modo thinking y el contexto largo permiten encadenar razonamientos y llamadas a herramientas en flujos de automatización.
- Digitalización de documentos con OCR: la torre de visión con tasa de error de 0,01 permite extraer texto de imágenes y PDF escaneados, incluyendo documentos en galés.
- Educación y preservación lingüística: generación de material didáctico, ejercicios y explicaciones en galés, irlandés, gaélico escocés y scots, contribuyendo a la vitalidad de lenguas minoritarias.
- Investigación en lenguas celtas: evaluación y experimentación con modelos ajustados a lenguas de bajos recursos, con licencia Apache 2.0 que facilita la reproducibilidad.
- Asistentes de escritura en galés: corrección gramatical (mejora de +5 en la evaluación del autor) y adaptación de registro para comunicaciones oficiales o informales.

## Benchmarks y rendimiento

CymraegBench (AIsteddfod leaderboard harness), BF16 en vLLM, ventana de 4.096 tokens, 4 peticiones concurrentes, thinking off, temperatura 0, semilla 1, hasta 100 casos por suite:

| Modelo | Overall | Reasoning | Practical Welsh | Translation BLEU |
|---|---|---|---|---|
| Llandudno-9B | 58,07 | 63,91 | 52,22 | 49,72 |
| Llandudno-4B | 55,36 | 53,72 | 57,00 | 47,71 |
| Qwen3.5-9B stock (rerun del autor) | 55,20 | 58,29 | 52,11 | 37,04 |
| Qwen3.5-9B stock (leaderboard oficial) | 55,10 | 57,98 | 52,22 | 37,06 |
| EryriLabs Gemma 4 12B Cymraeg v6 | 52,70 | no disponible | no disponible | no disponible |
| Qwen3.5-4B stock (Q8_0, media de 3 semillas) | 52,39 | 48,32 | 56,45 | 28,10 |
| EryriLabs Gemma 4 E4B Cymraeg v4 | 49,70 | no disponible | no disponible | no disponible |
| Qwen2.5-7B-Instruct (Q8_0) | 41,26 | 32,19 | 50,33 | 14,54 |

Evaluación de características modernas (features_eval del autor, Q8_0):

| Métrica | Qwen3.5-4B stock | Llandudno-4B | Qwen3.5-9B stock | Llandudno-9B |
|---|---|---|---|---|
| Needle contexto largo (8K/32K/64K) | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 |
| Tool calls, thinking off/on | 0,88 / 1,00 | 0,88 / 0,94 | 0,75 / 1,00 | 1,00 / 1,00 |
| Thinking answers / cierra etiquetas think | 0,88 / 1,00 | 0,62 / 0,62 | 0,50 / 0,62 | 0,88 / 0,88 |
| Vision OCR character error rate | 0,01 | 0,01 | 0,01 | 0,01 |
| MTP draft acceptance | 0,50 | 0,50 | 0,40 | 0,47 |

Espejo de dialecto (dialect_eval del autor, 40 aperturas informales Gog/Hwntw):

| Modelo | Replica dialecto del usuario | Gog | Hwntw |
|---|---|---|---|
| Claude Opus 5 / Sonnet 5.5 / Gemini 3.8 Flash | 52% | 10–12/20 | 9–11/20 |
| GLM-5.3 | 40% | 7/20 | 9/20 |
| EryriLabs E4B v4 | 22% | 7/20 | 2/20 |
| Qwen3.5-4B / -9B stock | 5–8% | no disponible | no disponible |
| Llandudno-4B | 8% | 1/20 | 2/20 |
| Llandudno-9B | 12% | 1/20 | 4/20 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en Q8_0 (GGUF): aproximadamente 10–11 GB, apto para GPUs de consumo con 12–16 GB.
- GPU recomendadas: RTX 4090 (24 GB) para BF16 con contexto limitado; A100 40/80 GB o H100 para BF16 con contexto largo y concurrencia; RTX 3090/4080 para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 (con contexto reducido) y en GPUs de 12–16 GB en Q8_0.
- Opciones de despliegue: vLLM (usado por el autor en BF16), llama.cpp (usado en Q8_0), Ollama (previa conversión a GGUF), TGI (no confirmado en la información disponible).
- Latencia y throughput: no disponibles de forma explícita; la cabeza MTP con aceptación de 0,47 sugiere aceleración en decodificación especulativa, pero no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall CymraegBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llandudno-9B | 9,65B | 64K+ | 58,07 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B stock | 9B (aproximado) | 64K+ | 55,20 | no disponible en la información | Hugging Face (Qwen) |
| EryriLabs Gemma 4 12B Cymraeg v6 | 12B | no disponible | 52,70 | no disponible | Hugging Face (EryriLabs) |
| Llandudno-4B | 4B (aproximado) | 64K+ | 55,36 | Apache 2.0 | Hugging Face |
| EryriLabs Gemma 4 E4B Cymraeg v4 | 4B (aproximado) | no disponible | 49,70 | no disponible | Hugging Face (EryriLabs) |

Llandudno-9B supera al Qwen3.5-9B original en +2,9 puntos en CymraegBench y al modelo EryriLabs de 12B en +5,37 puntos, con la mitad de parámetros que este último. La licencia Apache 2.0 es más permisiva que la de los modelos Gemma, sujetos a términos propios.

## Limitaciones y advertencias

- Detección de palabras malsonantes en galés (9B): en la suite de obscenidades de CymraegBench, Llandudno-9B obtiene 15 frente a 33 del Qwen3.5-9B original; ante formas desconocidas o mutadas tiende a responder "N". No debe usarse como filtro de profanidad.
- Modo thinking en la variante 4B: cierra sus etiquetas think correctamente solo el 62% de las veces, frente al 100% del modelo base de 4B; para producción se recomienda desactivar thinking o limitar el presupuesto de razonamiento. La variante 9B alcanza el 88%.
- Irlandés, gaélico escocés y scots: entrenados pero no evaluados por separado en esta ronda, por lo que su rendimiento es incierto.
- Dialecto: las respuestas son mayoritariamente en galés estándar incluso cuando el usuario escribe en Gog o Hwntw, y ocasionalmente se mezclan formas del norte y del sur.
- MGSM (matemáticas en galés): la puntuación es baja porque el modelo obedece la instrucción de la suite de responder solo con el número final; con thinking activado razona antes de dar la cifra.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible; como todo modelo generativo, puede inventar datos, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con texto web y administrativo, puede heredar sesgos de esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propios términos que conviene verificar.
- Corpus de entrenamiento: la descripción se interrumpe en la información proporcionada, por lo que la composición completa del dataset no está disponible.
- Uso en producción: se recomienda validar el modelo en la tarea concreta, especialmente en tool calling con thinking desactivado y en contextos multilingües distintos del galés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpojonpo/Llandudno-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de EryriLabs (referencia comparativa): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo o espacio de inferencia: no disponible en la información proporcionada
