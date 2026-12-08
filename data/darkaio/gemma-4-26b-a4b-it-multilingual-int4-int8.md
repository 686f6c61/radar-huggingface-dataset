# darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8

## Resumen

Gemma 4 26B-A4B-it multilingual INT4/INT8 es una cuantización de precisión mixta del modelo google/gemma-4-26B-A4B-it, publicada por el usuario darkaIO. El objetivo es ofrecer una versión servible de forma nativa en vLLM mediante el formato compressed-tensors, calibrada específicamente sobre texto multilingüe para preservar la calidad en idiomas europeos de menor recursos (letón, lituano, estonio, húngaro) donde las cuantizaciones INT4 convencionales pierden varios puntos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 26 mil millones de parámetros totales y unos 4 mil millones activos por token, según indica el nombre del checkpoint. Esta versión cuantizada ocupa 20,7 GB en disco (19,2 GiB) y, con las entradas multimodales desactivadas, vLLM carga 17,3 GiB de pesos en memoria de GPU, lo que permite ejecutarlo en tarjetas de 24 GB como la RTX 3090.

La relevancia actual reside en que combina una ventana de contexto amplia (hasta 32k tokens configurables en la práctica con KV cache suficiente), capacidades multimodales de imagen-texto y audio, y un rendimiento en traducción prácticamente idéntico al modelo sin cuantizar (COMET-22 de 89,13 frente a 89,19), con un coste de memoria notablemente menor. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (texto, imagen, audio) |
| Parametros totales | 26B nominales (6.475.767.754 parametros en safetensors del checkpoint cuantizado) |
| Parametros activos | Aproximadamente 4B por token (segun nomenclatura A4B) |
| Longitud de contexto | 32.768 tokens configurable en vLLM (hasta 65.536 con KV cache suficiente; 131.072 no cabe en 24 GB) |
| Tipos de cuantizacion | INT4 e INT8 mixtos (GPTQ), pesos W4A16/W8A16, formato compressed-tensors |
| Idiomas soportados | 38 idiomas: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, ms, nb, nl, pl, pt, ro, ru, sk, sl, sr, th, tl, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención y MLP denso, codificadores de imagen y audio, y aproximadamente 26B parámetros totales con unos 4B activos por token. La cuantización se realizó con llm-compressor 0.15 mediante `oneshot` y `GPTQModifier` (dampening 0,01, longitud máxima de secuencia 2048) con `moe_calibrate_all_experts=True`, de modo que cada experto ve todos los tokens de calibración, tras desempaquetar los expertos fusionados con `load_quantizable_moe`. El esquema asigna INT4 simétrico con grupo 32 a los expertos MoE de las capas 3 a 26, INT8 simétrico con grupo 704 a los expertos de las capas 0 a 2 y 27 a 29, e INT8 simétrico por canal a la atención (q/k/v/o) y al MLP denso de todas las capas. El router, los embeddings, la cabeza LM y los codificadores de visión y audio permanecen en BF16 sin cuantizar.

La calibración se realizó sobre texto multilingüe, lo que explica la mejora relativa frente a cuantizaciones AWQ INT4 en idiomas de bajos recursos. No se dispone de información sobre el volumen total de tokens de entrenamiento del modelo base ni sobre si se aplicaron fases de RLHF o DPO en esta versión cuantizada, ya que el proceso descrito se limita a la compresión de pesos.

## Capacidades

- Generación de texto conversacional y con formato instructivo (variante -it).
- Razonamiento y conocimiento general, con resultados sólidos en MMLU-Pro (81,1 con thinking desactivado).
- Traducción multilingüe en 38 idiomas, con calidad casi idéntica al modelo sin cuantizar según FLORES+.
- Seguimiento de instrucciones complejas (IFEval 88,4 a nivel de prompt con thinking desactivado).
- Procesamiento de imagen-texto (pipeline image-text-to-text) mediante codificador de visión sin cuantizar.
- Procesamiento de audio mediante codificador sin cuantizar (no evaluado por el autor).
- Modo thinking configurable (los benchmarks reportados se obtuvieron con thinking desactivado).
- Capacidad de ejecución en vLLM con soporte nativo de compressed-tensors y limitación de entradas multimodales por prompt.

## Casos de uso

- Traducción automática multilingüe en producción: el modelo mantiene COMET-22 de 89,13 en FLORES+ (38 idiomas, 76 direcciones) y pierde solo 0,37 puntos en idiomas de bajos recursos como letón, lituano, estonio o húngaro, frente a los 2,33 que pierde una build AWQ INT4. Adecuado para pipelines de localización con requisitos de calidad en lenguas europeas minoritarias.
- Atención al cliente multilingüe: con 32k tokens de contexto y capacidad conversacional multi-turno, puede gestionar historiales largos de soporte en cualquiera de los 38 idiomas soportados, con un rendimiento medido de 37 traducciones/s a 16 peticiones paralelas en A100.
- Procesamiento de documentos con imagen y texto: al conservar los codificadores de visión sin cuantizar, puede extraer información de capturas, formularios o documentos escaneados combinándolos con texto en la misma conversación.
- Asistentes de voz o transcripción enriquecida: el codificador de audio sin cuantizar permite integrar entrada de audio, aunque el autor no ha evaluado esta ruta y conviene validarla antes de producción.
- Despliegue en infraestructura de gama media: con 17,3 GiB de pesos en GPU y cabida en una RTX 3090 de 24 GB, es viable para equipos con presupuesto limitado que necesiten un modelo multimodal multilingüe, algo que alternativas densas de 22B en BF16 no permiten.
- Generación de código y tareas de razonamiento con instrucciones estrictas: el resultado de IFEval (88,4) y MMLU-Pro (81,1) lo hace apto para asistentes de desarrollo que requieran seguir formatos y restricciones de salida con precisión.
- Sistemas de traducción con latencia baja en single-request: 0,17 s p50 en A100 80 GB y 0,20 s en RTX 3090 para prompts de unos 270 tokens, útil en interfaces interactivas de traducción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Este modelo | Referencia |
|---|---|---|---|
| FLORES+ devtest (38 idiomas, 76 direcciones) | COMET-22 x100 (media) | 89,13 | 89,19 sin cuantizar; 88,78 AWQ INT4 |
| FLORES+ hacia lv/lt/et/hu/fi/sl/hr/sk | COMET-22 x100 | 87,82 | pierde 0,37 frente a sin cuantizar; AWQ pierde 2,33 |
| FLORES+ | chrF++ (media por frase) | 60,2 | no disponible para comparativas |
| MMLU-Pro (test, 5-shot CoT, thinking off) | accuracy | 81,1 | 81,3 sin cuantizar; 78,3 AWQ INT4 |
| IFEval (prompt-level strict, thinking off) | accuracy | 88,4 | no disponible para comparativas |
| Prueba de chat de soporte (juez LLM ciego) | traducciones malas / 1.900 | 63 | 88 AWQ INT4; 65 BF16 sin cuantizar; 61 GGUF 5-bit |

Rendimiento medido en A100 80 GB (vLLM 0.35.0rc1, contexto 8k, 380 traducciones de ~270 tokens, temperatura 0):

| Modelo | Pesos en GPU | 1 peticion (p50) | 8 paralelas | 16 paralelas |
|---|---|---|---|---|
| Este modelo | 17,3 GiB | 0,17 s | 26 trad./s (p50 0,28 s) | 37/s (p50 0,40 s) |
| AWQ INT4 (cyankiwi QAT) | 15,6 GiB | 0,16 s | 34/s (p50 0,22 s) | 48/s (p50 0,30 s) |
| EuroLLM-22B-Instruct-2512 (BF16) | 42,2 GiB | 0,82 s | 6,7/s (p50 0,91 s) | 8,6/s (p50 1,07 s) |
| EuroLLM-9B-Instruct-2512 (BF16) | 17,1 GiB | 0,38 s | 18/s (p50 0,38 s) | 22/s (p50 0,44 s) |

En RTX 3090 (vLLM nightly, `--gpu-memory-utilization 0.95`, multimodales desactivados): 0,20 s por traducción en solitario, 13 traducciones/s a 8 peticiones paralelas (p50 0,55 s) y 17/s a 16 (p50 0,84 s).

## Requisitos de hardware

- VRAM estimada: 17,3 GiB de pesos con entradas multimodales desactivadas; el repo completo ocupa 20,7 GB en disco.
- GPU recomendadas: H100 (donde se construyó y probó inicialmente), A100 80 GB (mediciones de velocidad) y RTX 3090 de 24 GB (validado).
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con `--gpu-memory-utilization 0.95`; el KV cache aloja unos 63k tokens a `--max-model-len 32768` y 91k a 65536; 131072 no cabe.
- Opciones de despliegue: vLLM 0.35.0rc1 (nightly, 2026-12) con soporte nativo de compressed-tensors; no se mencionan otras rutas de despliegue para este checkpoint.
- Latencia y throughput: 0,17 s p50 por petición en A100 80 GB y 0,20 s en RTX 3090; 37 traducciones/s a 16 peticiones paralelas en A100 y 17/s en RTX 3090.
- Limitaciones de hardware: el KV cache en fp8 no está disponible en GPUs de la clase 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (FLORES+ COMET-22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (INT4/INT8 mixto) | 26B totales, ~4B activos | 32k configurable | 89,13 | Apache 2.0 | Hugging Face, vLLM |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales, ~4B activos | 32k configurable | 89,19 | Apache 2.0 | Hugging Face |
| AWQ INT4 (cyankiwi QAT) | 26B totales, ~4B activos | no disponible | 88,78 | Apache 2.0 | Hugging Face |
| EuroLLM-22B-Instruct-2512 (BF16) | 22B densos | no disponible | no disponible | no disponible | Hugging Face |
| EuroLLM-9B-Instruct-2512 (BF16) | 9B densos | no disponible | no disponible | no disponible | Hugging Face |

Frente a la build AWQ INT4, este checkpoint es más preciso en idiomas de bajos recursos y en MMLU-Pro, pero aproximadamente un 25-30% más lento bajo carga alta (37 frente a 48 traducciones/s a 16 peticiones paralelas en A100). Frente a EuroLLM-22B en BF16, es unas 5 veces más rápido por petición y cabe en 24 GB, mientras que EuroLLM-22B requiere 42,2 GiB.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Las comparativas de la prueba de chat de soporte solo son válidas dentro de una misma ejecución del juez, no entre ejecuciones distintas.
- Los codificadores de imagen y audio no fueron evaluados; su comportamiento en producción con entradas multimodales es incierto pese a estar sin cuantizar.
- Solo se probó con vLLM 0.35.0rc1 (nightly); otras versiones o backends pueden no soportar el formato compressed-tensors de este checkpoint.
- El KV cache en fp8 no está disponible en GPUs de clase 3090, lo que limita la longitud de contexto efectiva en ese hardware.
- Bajo carga alta es entre un 25 y un 30% más lento que una build AWQ INT4 pura, por el mayor tamaño de pesos (6 bits medios frente a 4).
- No se dispone de información sobre sesgos del modelo base ni sobre riesgos específicos de alucinación en esta cuantización.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base google/gemma-4-26B-A4B-it para uso comercial.
- El contexto máximo práctico depende de la VRAM disponible: 131.072 tokens no caben en 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- llm-compressor: https://github.com/vllm-project/llm-compressor
- EuroLLM-22B-Instruct-2512: https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512
- EuroLLM-9B-Instruct-2512: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
