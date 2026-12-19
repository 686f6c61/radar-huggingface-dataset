# lzrpw/translategemma-4b-toki-pona-lora

## Resumen

`lzrpw/translategemma-4b-toki-pona-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/translategemma-4b-it`, un modelo de traducción de 4B parámetros construido sobre Gemma 3 y publicado por Google en enero de 2026. El adaptador añade el idioma toki pona (`tok`), una lengua construida con un vocabulario muy reducido, y permite traducir entre toki pona y siete idiomas de trabajo: inglés, francés, alemán, español, portugués, ruso y chino. La dirección hacia toki pona es la más sólida.

El adaptador fue entrenado por el usuario `lzrpw` con LoRA de rango 64 y alfa 64 aplicado a las capas de atención y MLP del modelo de lenguaje, dejando intacta la torre de visión del modelo base. El repo pesa 0,5 GB y se distribuye en formato safetensors con la librería `peft`. La licencia es la Gemma Terms of Use, con las restricciones de uso de la sección 3.2 y la Gemma Prohibited Use Policy.

Su relevancia es doble: por un lado, demuestra que un modelo de traducción de 4B puede adaptarse con recursos modestos a una lengua de bajos recursos; por otro, publica evaluaciones chrF++ y una comparación con fine-tunes de mBART-50 y NLLB-200 1.3B que sitúan al adaptador por encima en fidelidad de traducción según un juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con torre de visión; adaptador LoRA sobre capas de atención y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | tok, en, fr, de, es, pt, ru, zh |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/translategemma-4b-it`, un modelo de la familia TranslateGemma de Google construida sobre Gemma 3 en tamaños de 4B, 12B y 27B. El modelo base es multimodal (la clase de carga es `AutoModelForImageTextToText`), con una torre de visión que el adaptador no modifica. El LoRA tiene rango 64 y alfa 64, aplicado a las capas de atención y MLP del modelo de lenguaje.

El entrenamiento consistió en 1.200 pasos de aproximadamente 23.000 tokens, con AdamW, learning rate 2e-4 con decaimiento coseno y precisión bf16. La composición del dataset fue un 70 % de pares de traducción (525.000 pares dirigidos) y un 30 % de texto ordinario sin tarea de traducción. Los pares de traducción provienen de Tatoeba, cursos y listas de vocabulario de toki pona, la localización de A Dark Room, textos y traducciones de libros escritos por Claude, TinyStories y Simple Wikipedia traducidos automáticamente (solo toki pona a inglés) y News Commentary para el resto de idiomas. El 30 % de texto ordinario incluye toki pona escrito por humanos (poki Lapo, Wikipedia, Tatoeba, foros, lecciones), toki pona generado por LLM y textos mixtos toki pona-inglés; una parte muy pequeña es escritura propia no publicada del autor, y en una comprobación con decodificación greedy el modelo reprodujo como máximo 15 tokens seguidos de ese material.

## Capacidades

- Traducción entre toki pona e inglés, francés, alemán, español, portugués, ruso y chino.
- La dirección hacia toki pona es la más fuerte; la dirección desde toki pona es más débil.
- Traducción de párrafos y textos largos, no solo frases sueltas.
- El modelo base es multimodal (torre de visión), aunque el adaptador no la modifica y no se documenta su uso con imágenes.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento ni etiquetas think.
- El chat template del modelo base no conoce toki pona, por lo que hay que construir el prompt manualmente con las etiquetas de turno.

## Casos de uso

- Traducción de material didáctico de toki pona a inglés y a las otras seis lenguas de trabajo: el adaptador traduce frases de cursos y lecciones con chrF++ de 74,8 hacia toki pona y 31,0 desde toki pona, lo que lo hace adecuado para generar borradores de ejercicios y glosarios que luego se revisan a mano.
- Localización de ficción interactiva y videojuegos de texto: el entrenamiento incluyó la localización de A Dark Room, así que el modelo es adecuado para traducir narrativa ramificada y diálogos cortos hacia toki pona, con revisión humana para nombres y números.
- Traducción de artículos de Wikipedia y textos divulgativos: el modelo se entrenó con Simple Wikipedia y textos científicos; con muestreo a temperatura 0,7 y top-p 0,9, un juez LLM ciego calificó el 67 % de las traducciones de 30 párrafos como totalmente fieles.
- Generación de corpus paralelos para investigación en lenguas de bajos recursos: el autor usó el modelo para producir filas marcadas `translategemma` en varios datasets publicados (mt-apache, mt-mit, mt-cc-by, mt-cc-by-sa, mt-cdla-sharing, mt-noncommercial), un flujo replicable para ampliar datos de entrenamiento.
- Normalización y expansión de vocabulario en proyectos de toki pona: el 30 % de texto ordinario sin tarea de traducción hace que el modelo también continúe texto en toki pona tal como lo escriben personas, útil para completar glosarios o revisar consistencia de estilo.
- Traducción multilingüe con un solo modelo en lugar de una tubería de dos saltos: al cubrir directamente toki pona con francés, alemán, español, portugués, ruso y chino (chrF++ medio de 69,8 hacia toki pona en Tatoeba), evita pasar por inglés como pivote.
- Evaluación comparativa de adaptadores LoRA en lenguas construidas: el repo sirve como referencia reproducible de un fine-tune de 1.200 pasos sobre un modelo de 4B con métricas chrF++ publicadas.

## Benchmarks y rendimiento

chrF++ sobre frases reservadas, decodificación greedy:

| Conjunto | Hacia toki pona | Desde toki pona |
|---|---|---|
| Tatoeba, inglés | 67,7 | 46,8 |
| 80 preguntas cortas, inglés | 61,8 | 45,5 |
| Frases de cursos y lecciones, inglés | 74,8 | 31,0 |
| Tatoeba, media de fr, de, es, pt, ru, zh | 69,8 | 40,2 |

Evaluación con juez LLM ciego sobre 30 párrafos en inglés (Simple Wikipedia y textos científicos) con muestreo: el 67 % de las traducciones se calificaron como totalmente fieles, frente al 40 % de un fine-tune de mBART-50 sobre datos similares y el 33 % de un fine-tune de NLLB-200 1.3B. El autor advierte de que con 30 elementos estas cifras son aproximadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 4B parámetros; el adaptador pesa 0,5 GB en safetensors.
- El ejemplo de la model card carga el modelo base en `bfloat16` con `device_map={"": 0}`, es decir, en una sola GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- El modelo base está disponible en Ollama como `translategemma:4b`, lo que sugiere que puede ejecutarse en hardware de consumo, aunque no se detallan requisitos concretos.
- Opciones de despliegue: PEFT + Transformers (según el ejemplo de la model card) y Ollama para el modelo base. No se documentan vLLM, llama.cpp ni TGI para el adaptador.
- Latencia y throughput: no disponible.
- Existe una demo WebGPU en Hugging Face Spaces del modelo base (TranslateGemma-WebGPU), que ejecuta el modelo en el navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad, juez LLM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translategemma-4b-toki-pona-lora | 4B (base) + LoRA r64 | No disponible | 67 % totalmente fieles (30 párrafos) | Gemma Terms of Use | Hugging Face (adaptador PEFT) |
| mBART-50 fine-tune en datos similares | No disponible | No disponible | 40 % totalmente fieles | No disponible | No disponible |
| NLLB-200 1.3B fine-tune | 1,3B | No disponible | 33 % totalmente fieles | No disponible | No disponible |
| TranslateGemma 4B (base, sin adaptador) | 4B | No disponible | No disponible para toki pona | Gemma Terms of Use | Hugging Face, Ollama, WebGPU Space |

## Limitaciones y advertencias

- Toki pona tiene muy pocas palabras, así que las traducciones hacia toki pona pierden detalle y los términos técnicos suelen colapsarse entre sí.
- Los números y los nombres son poco fiables; algunos nombres extranjeros se dejan tal cual.
- La traducción desde toki pona a menudo tiene que adivinar tiempo verbal, número y género.
- La dirección desde toki pona es claramente más débil que hacia toki pona (chrF++ de 31,0 frente a 74,8 en frases de cursos).
- El chat template del modelo base no conoce toki pona; hay que construir el prompt manualmente con las etiquetas de turno o las traducciones fallarán.
- La licencia Gemma Terms of Use impone restricciones de uso (sección 3.2) y la Gemma Prohibited Use Policy; si se redistribuye el adaptador o un modelo fusionado, las mismas condiciones deben acompañarlo.
- Los textos de entrenamiento conservan sus propias licencias, que pueden restringir el uso comercial de los datos derivados.
- El autor advierte de que la evaluación con juez LLM se hizo sobre solo 30 elementos y es aproximada.
- El modelo base es gated en Hugging Face: hay que aceptar los términos de Google antes de descargarlo.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/lzrpw/translategemma-4b-toki-pona-lora
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Blog de Google sobre TranslateGemma: https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/
- TranslateGemma en Ollama: https://ollama.com/library/translategemma:4b
- Ficha de TranslateGemma 4B en LLMLearner: https://llmlearner.com/models/translategemma-4b
- Demo WebGPU en Hugging Face Spaces: https://huggingface.co/spaces/webml-community/TranslateGemma-WebGPU
- Sitio de TranslateGemma: https://translategemma.org/
- Dataset toki-pona-philosophy: https://huggingface.co/datasets/lzrpw/toki-pona-philosophy
- Dataset toki-pona-synthetic: https://huggingface.co/datasets/lzrpw/toki-pona-synthetic
- Dataset toki-pona-books: https://huggingface.co/datasets/lzrpw/toki-pona-books
- Dataset toki-pona-mt-cc-by-sa: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by-sa
- Dataset toki-pona-mt-apache: https://huggingface.co/datasets/lzrpw/toki-pona-mt-apache
- Dataset toki-pona-mt-mit: https://huggingface.co/datasets/lzrpw/toki-pona-mt-mit
- Dataset toki-pona-mt-cc-by: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by
- Dataset toki-pona-mt-cdla-sharing: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cdla-sharing
- Dataset toki-pona-mt-noncommercial: https://huggingface.co/datasets/lzrpw/toki-pona-mt-noncommercial
- Gemma Terms of Use: https://gemma.ai/resources/terms
