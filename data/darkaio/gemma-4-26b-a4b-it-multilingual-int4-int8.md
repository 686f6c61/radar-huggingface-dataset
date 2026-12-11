# darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8

## Resumen

Gemma 4 26B-A4B-it multilingual INT4/INT8 es una cuantización de precisión mixta del modelo google/gemma-4-26B-A4B-it, publicada por el usuario darkaIO. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, desarrollado por Google. Esta versión cuantizada resuelve el problema del despliegue eficiente en GPUs de consumo y de gama media sin sacrificar calidad en tareas multilingües, un punto donde las cuantizaciones INT4 convencionales suelen degradar el rendimiento en idiomas europeos de menor recursos.

La relevancia de esta ficha radica en que combina dos técnicas: cuantización GPTQ con precisión mixta (INT4 para la mayoría de expertos MoE, INT8 para atención y capas densas) y calibración específica sobre texto multilingüe. El resultado es un modelo que ocupa 17,3 GiB en memoria de GPU en modo solo texto, cabe en una RTX 3090 de 24 GB y mantiene una calidad prácticamente idéntica al modelo sin cuantizar en traducción (diferencia de 0,06 puntos COMET-22) y en razonamiento (diferencia de 0,2 puntos en MMLU-Pro).

El modelo soporta 38 idiomas declarados oficialmente y, según el autor, mantiene calidad usable en hasta 126 idiomas en pruebas con FLORES+. Está pensado para servir con vLLM mediante el formato compressed-tensors, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text) |
| Parametros totales | 6.475.767.754 (según safetensors del repo cuantizado); modelo base declarado como 26B-A4B |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | 32.768 tokens recomendado en vLLM; el modelo base soporta hasta 131.072 según pruebas del autor (no cabe en 24 GB a esa longitud) |
| Tipos de cuantizacion | INT4 simétrico grupo 32 (GPTQ) en expertos MoE capas 3-26; INT8 simétrico grupo 704 (GPTQ) en expertos MoE capas 0-2 y 27-29; INT8 por canal (GPTQ) en atención y MLP denso; BF16 sin cuantizar en router, embeddings, LM head y encoders de visión y audio. Pesos W4A16 / W8A16 (activaciones en 16 bits) |
| Idiomas soportados | 38 idiomas declarados: af, am, ar, az, bg, bn, bs, ca, cs, da, de, el, en, eo, es, et, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, it, ja, jv, ka, kk, km, kn, ko, ky, lb, lo, lt, lv, mk, ml, mn, ms, mt, my, nb, ne, nl, nn, oc, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, sw, ta, te, tg, th, tk, tl, tr, uk, ur, uz, vi, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y aproximadamente 4B activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 4B pese a tener una capacidad de conocimiento mucho mayor. Incluye capacidades multimodales (entrada de imagen y audio) mediante encoders dedicados que en esta cuantización permanecen en BF16 sin cuantizar. No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

La cuantización se realizó con llm-compressor 0.15 mediante el modificador GPTQModifier en modo oneshot, con dampening 0.01 y calibración sobre texto multilingüe. La estrategia de precisión mixta asigna 8 bits a las partes donde la cuantización causa más degradación (atención, MLP denso y las capas MoE de los extremos) y 4 bits al resto de expertos MoE. El autor justifica esta elección porque vLLM no dispone de formato entero de 5 bits, de modo que la mezcla 4/8 bits ocupa en promedio unos 6 bits por peso, incluyendo escalas y partes sin cuantizar. Los pesos se sirven en formato compressed-tensors, nativo de vLLM.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens en la configuración recomendada.
- Traducción automática multilingüe de alta calidad en 38 idiomas declarados, con resultados medidos en FLORES+ en ambas direcciones respecto al inglés.
- Razonamiento y conocimiento general: MMLU-Pro con chain of thought de 5 ejemplos y modo thinking desactivado.
- Seguimiento de instrucciones verificable: IFEval con precisión estricta a nivel de prompt.
- Entrada multimodal de imagen y audio mediante encoders sin cuantizar (no evaluados por el autor en esta versión).
- Capacidad de modo thinking (etiquetas think) heredada del modelo base instruct, desactivable para respuestas directas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente en la información proporcionada.
- Cobertura lingüística extendida: el autor reporta 56 idiomas calificados como Good y 20 como Usable en una prueba de 126 idiomas con FLORES+, aunque solo 38 están oficialmente soportados y calibrados.

## Casos de uso

- Traducción automática en producción: el modelo traduce entre 38 idiomas y el inglés con una calidad COMET-22 de 89,13, prácticamente idéntica al modelo sin cuantizar (89,19). Es adecuado para pipelines de localización donde el coste por traducción importa y se necesita servir en GPUs de 24 GB, con un rendimiento de 37 traducciones por segundo en A100 a 16 peticiones paralelas.

- Atención al cliente multilingüe: con 32.768 tokens de contexto y soporte para 38 idiomas, puede gestionar conversaciones multi-turno con historial largo en centros de soporte que atienden mercados europeos, incluyendo idiomas de menor recursos como letón, lituano o estonio, donde las cuantizaciones INT4 habituales pierden calidad.

- Servicio de traducción especializado en lenguas bálticas y ugrofinesas: el autor reporta que en traducciones hacia letón, lituano, estonio, húngaro, finés, esloveno, croata y eslovaco pierde solo 0,37 puntos COMET frente a los 2,33 que pierde una cuantización AWQ INT4 popular. Es adecuado para administraciones públicas y medios de comunicación en esos mercados.

- Despliegue en infraestructura con GPUs de consumo: cabe en una RTX 3090 de 24 GB con 17,3 GiB de pesos y caché KV para unos 63.000 tokens a contexto de 32.768. Permite a equipos pequeños y proyectos de investigación ejecutar un modelo de 26B MoE en hardware asequible.

- Generación de contenido y asistentes conversacionales con requisitos de instrucciones estrictas: la puntuación IFEval de 88,4 en precisión estricta a nivel de prompt lo hace apto para asistentes que deben respetar formatos y restricciones de salida de forma fiable.

- Procesamiento de documentos con entrada de imagen: al conservar los encoders de visión en BF16, puede emplearse en tareas de image-text-to-text como descripción de imágenes o extracción de información de documentos escaneados, aunque el autor no ha evaluado esta capacidad en la versión cuantizada.

- Evaluación comparativa de cuantizaciones: sirve como referencia para investigadores que estudian el impacto de la precisión mixta en modelos MoE multilingües, dado que el autor publica comparativas detalladas frente a AWQ INT4, BF16 y GGUF de 5 bits.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Este modelo | Modelo sin cuantizar (BF16) | AWQ INT4 (referencia) |
|---|---|---|---|---|
| FLORES+ devtest (38 idiomas ↔ inglés) | COMET-22 x100, media de 76 direcciones | 89,13 | 89,19 | 88,78 |
| FLORES+ devtest (hacia lv/lt/et/hu/fi/sl/hr/sk) | COMET-22 x100 | 87,82 | no disponible | 85,49 (pérdida de 2,33 puntos) |
| FLORES+ devtest (38 idiomas ↔ inglés) | chrF++ media por frase | 60,2 | no disponible | no disponible |
| MMLU-Pro (test) | Accuracy, 5-shot CoT, thinking off | 81,1 | 81,3 | 78,3 |
| IFEval (train) | Prompt-level strict accuracy, thinking off | 88,4 | no disponible | no disponible |

Prueba de chat de soporte con juez LLM ciego: 63 traducciones malas de 1.900 frente a 88 de una cuantización AWQ INT4 popular, 65 del modelo BF16 sin cuantizar y 61 de un GGUF de 5 bits en llama.cpp.

Rendimiento en A100 80 GB (vLLM 0.35.0rc1 nightly, contexto 8k, 380 traducciones de ~270 tokens, temperatura 0):

| Modelo | Pesos en GPU | 1 petición (p50) | 8 en paralelo | 16 en paralelo |
|---|---|---|---|---|
| Este modelo | 17,3 GiB | 0,17 s | 26 traducciones/s (p50 0,28 s) | 37/s (p50 0,40 s) |
| AWQ INT4 (cyankiwi QAT) | 15,6 GiB | 0,16 s | 34/s (p50 0,22 s) | 48/s (p50 0,30 s) |
| EuroLLM-22B-Instruct-2512 (BF16) | 42,2 GiB | 0,82 s | 6,7/s (p50 0,91 s) | 8,6/s (p50 1,07 s) |
| EuroLLM-9B-Instruct-2512 (BF16) | 17,1 GiB | 0,38 s | 18/s (p50 0,38 s) | 22/s (p50 0,44 s) |

En RTX 3090 (24 GB, vLLM nightly, gpu-memory-utilization 0,95, multimodal desactivado): 0,20 s por traducción en solitario, 13 traducciones/s a 8 peticiones paralelas (p50 0,55 s) y 17/s a 16 (p50 0,84 s).

## Requisitos de hardware

- VRAM estimada: 17,3 GiB de pesos en GPU en modo solo texto. Con caché KV, en una RTX 3090 de 24 GB caben unos 63.000 tokens a contexto de 32.768 y unos 91.000 a 65.536; a 131.072 no cabe.
- GPU recomendadas: A100 80 GB (medido), H100 (empleada para construir y probar el modelo), RTX 3090 de 24 GB (medido). Cualquier GPU con al menos 20 GB de VRAM libre en modo texto.
- GPU de consumo: sí, cabe en RTX 3090 y en tarjetas de 24 GB en general. La caché KV en fp8 no está disponible en GPUs de la clase 3090.
- Opciones de despliegue: vLLM (formato nativo compressed-tensors, probado con vLLM 0.35.0rc1 nightly de diciembre de 2026). El autor no menciona soporte en llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: en A100 80 GB, 0,17 s por petición individual y 37 traducciones/s a 16 peticiones paralelas. En RTX 3090, 0,20 s individual y 17 traducciones/s a 16 paralelas. Bajo carga pesada, una cuantización AWQ INT4 sirve entre un 25 % y un 30 % más de peticiones por segundo.
- Comando de despliegue (solo texto): `vllm serve darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8 --max-model-len 32768 --limit-mm-per-prompt '{"image":0,"video":0,"audio":0}'`. Para habilitar imagen, eliminar la última línea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Calidad relativa |
|---|---|---|---|---|---|
| Este modelo (darkaIO gemma-4-26B-A4B-it int4/int8) | 26B totales, ~4B activos (MoE) | 32.768 recomendado | Apache 2.0 | safetensors compressed-tensors, vLLM | COMET-22 89,13; MMLU-Pro 81,1; IFEval 88,4 |
| Gemma 4 26B-A4B-it BF16 (modelo base) | 26B totales, ~4B activos (MoE) | hasta 131.072 | Apache 2.0 | safetensors, vLLM | COMET-22 89,19; MMLU-Pro 81,3 |
| Cuantización AWQ INT4 (cyankiwi QAT) | 26B totales, ~4B activos (MoE) | no disponible | no disponible | AWQ, vLLM | COMET-22 88,78; MMLU-Pro 78,3; 88 traducciones malas en test de soporte |
| EuroLLM-22B-Instruct-2512 | 22B densos | no disponible | no disponible | BF16, 42,2 GiB en GPU | 0,82 s por petición en A100; no cabe en 24 GB |
| EuroLLM-9B-Instruct-2512 | 9B densos | no disponible | no disponible | BF16, 17,1 GiB en GPU | 0,38 s por petición en A100; 22 traducciones/s a 16 paralelas |

Frente a las alternativas, este modelo destaca por combinar la capacidad de un MoE de 26B con un coste de inferencia de ~4B activos, ser unas 5 veces más rápido por petición que el EuroLLM 22B denso y caber en una GPU de 24 GB, algo que el EuroLLM 22B no consigue.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor del modelo y marcados como no verificados; no han sido validados de forma independiente.
- Solo se han evaluado entradas de texto. Las capacidades de imagen y audio pasan por encoders sin cuantizar pero no fueron evaluadas, por lo que su calidad en esta versión es desconocida.
- El modelo se probó con vLLM 0.35.0rc1 nightly (diciembre de 2026), una versión no estable; pueden aparecer incompatibilidades con versiones estables de vLLM.
- El formato compressed-tensors es específico de vLLM; no se menciona soporte en llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue.
- Bajo carga pesada (16 peticiones paralelas), una cuantización AWQ INT4 sirve entre un 25 % y un 30 % más de peticiones por segundo, a costa de perder unos 3 puntos en MMLU-Pro y calidad en idiomas de menor recursos.
- La cobertura de 126 idiomas es una prueba interna del autor con criterios de calidad subjetivos (Good / Usable); solo 38 idiomas están oficialmente soportados y calibrados.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- El contexto máximo práctico depende de la VRAM: a 131.072 tokens no cabe en una GPU de 24 GB, y la caché KV en fp8 no está disponible en GPUs de la clase RTX 3090.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google por si imponen condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- llm-compressor (herramienta de cuantización): https://github.com/vllm-project/llm-compressor
- EuroLLM-22B-Instruct-2512 (comparativa): https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512
- EuroLLM-9B-Instruct-2512 (comparativa): https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
