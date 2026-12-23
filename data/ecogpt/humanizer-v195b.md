# ecogpt/humanizer-v195b

## Resumen

EcoHuman-1 (`ecogpt/humanizer-v195b`) es un modelo de lenguaje denso de 122.610.069.504 parametros (122,6B), afinado por Karsten Palmer para EcoGPT a partir de `mistralai/Mistral-Large-Instruct-2411`. Su proposito concreto es actuar como "humanizador" de texto: reescribir borradores para que suenen a escritura humana natural, manteniendo intactos hechos, nombres propios, cifras, citas, URLs y estructura de parrafos. Se distribuye como checkpoint maestro en BF16 sin cuantizar (228,4 GiB, 51 shards safetensors) y como fuente recomendada para cuantizaciones propias, fine-tuning o despliegue en 4x 80 GB o 2x 180 GB.

Su relevancia practica es acotada pero clara: es una tarea de nicho (reescritura estilistica) resuelta con un modelo de escala fronteriza, y el autor publica metricas orientadas a detectores de texto generado (GPTZero 5.0b, EcoSlop-9B) en lugar de benchmarks academicos clasicos. La familia incluye variantes cuantizadas (FP8, INT8, NVFP4, W4A16, AWQ, GGUF, MLX de 8 a 3 bits) y destilaciones "Mini" de 27B, 14B y 9B para consumo. La licencia heredada del modelo base, Mistral AI Research License (MRL-0.1), restringe el uso a investigacion y prohibe el uso comercial sin licencia aparte de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411); detalles internos de capas y atencion no disponibles |
| Parametros totales | 122.610.069.504 (122,6B) |
| Parametros activos | No aplica: modelo denso (122,6B totales / 122,6B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 (maestro), FP8 (`FP8_BLOCK`), INT8, NVFP4 hibrido (NVFP4+FP8), NVFP4 puro, W4A16, AWQ, GGUF, MLX 8/6/4/3 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / MRL-0.1 (Mistral AI Research License), uso no comercial o de investigacion |
| Formato de pesos | Safetensors (51 shards, BF16); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de una sola pasada ("one-shot writing humanizer") sobre `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas para este afinado. El checkpoint base ya incorpora el post-entrenamiento de Mistral Large Instruct.

La innovacion destacable no es arquitectonica sino de evaluacion y empaquetado: el autor certifica el modelo con parametros de muestreo concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`) y un prompt de sistema fijo con delimitadores `[INST]` de Mistral. Ademas publica una matriz de cuantizaciones con metricas por variante, lo que permite elegir el compromiso entre huella de memoria y calidad de reescritura. Las metricas reportadas son de deteccion de texto generado, no de razonamiento o codigo.

## Capacidades

- Generacion de texto y reescritura estilistica controlada: transforma un borrador en texto con voz humana manteniendo el registro, el punto de vista y la estructura de parrafos.
- Preservacion de contenido sensible a errores: el prompt certificado exige conservar literalmente hechos, nombres propios, numeros, fechas, citas directas, URLs, placeholders, cabeceras y clausulas de cautela.
- Fidelidad estructural: mantiene elementos numerados o con vinetas y la longitud aproximada del original.
- Instrucciones en formato chat de Mistral (`[INST] ... [/INST]`) con parametros de decodificacion certificados.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo de razonamiento extendido, vision o audio: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no documentado; el caso de uso certificado es una reescritura en una sola pasada (`K=1`).

## Casos de uso

- Reescritura de articulos y notas de prensa: se pasa el borrador con el prompt certificado y el modelo devuelve una version con voz humana, conservando citas, cifras y nombres propios, lo que reduce el riesgo de introducir errores factuales en publicacion.
- Humanizacion de documentacion tecnica: reescribir guias y manuales manteniendo intactos comandos, URLs, placeholders y cabeceras de seccion, requisito que el prompt certificado impone explicitamente.
- Normalizacion de estilo en contenidos de marketing: unificar la voz de varios redactores o de borradores generados por IA antes de revision editorial, con control de longitud aproximada al original.
- Preparacion de textos para revision humana en flujos editoriales: reducir la senal de "texto generado" que detectan herramientas como GPTZero 5.0b, segun las metricas reportadas por el autor (79,5% en All-112 para el maestro BF16).
- Reescritura de correos y comunicaciones internas: adaptar borradores a un registro natural conservando fechas, cifras y nombres, con despliegue en vLLM con tensor parallelism 4 sobre 4x 80 GB.
- Investigacion sobre deteccion de texto generado: el modelo sirve como generador adversarial controlado para evaluar detectores, dado que el autor publica resultados conjuntos frente a GPTZero y EcoSlop-9B.
- Destilacion y experimentacion: el checkpoint BF16 se ofrece como fuente para cuantizar o afinar; las variantes Mini de 27B, 14B y 9B permiten llevar la tarea a hardware de consumo.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas del autor orientadas a deteccion de texto generado, en pasada unica (`K=1`):

| Checkpoint | Tamano | GPTZero 5.0b All-112 | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (NVFP4+FP8 hibrido) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En el conjunto `student_docs_30`, el BF16 se certifica en 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 245 GB de pesos (228,4 GiB), por lo que requiere 4x 80 GB o 2x 180 GB segun el propio autor.
- Variante FP8 (`FP8_BLOCK`): 115,0 GiB de pesos, encaja en 2x 80 GB con margen para KV cache.
- Variante NVFP4 hibrida: 79,64 GiB, apta para 1x 80 GB o 2x 48 GB segun configuracion.
- Variantes GGUF, AWQ, W4A16 y MLX (8 a 3 bits): pensadas para reducir huella, aunque el modelo de 122,6B sigue fuera del alcance de una GPU de consumo individual en cuantizaciones altas.
- GPU recomendadas: H100 80 GB, A100 80 GB o GB200/B200 de 180 GB; no cabe en RTX 4090 (24 GB) ni en consumer GPU de gama alta, salvo con cuantizaciones extremas y offload, no certificadas por el autor.
- Despliegue: vLLM con `--tensor-parallel-size 4`, `--max-model-len 4096`, `--enable-prefix-caching` y `--generation-config vllm`; existen formatos GGUF (llama.cpp/Ollama) y MLX para Apple Silicon en repos separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de consumo: las destilaciones Mini 27B, 14B y 9B estan disenadas para hardware mas modesto, aunque no se publican requisitos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 (`humanizer-v195b`) | 122,6B denso | No disponible (ejemplo a 4096) | Humanizacion de texto en una pasada | MRL-0.1, solo investigacion | HF, con familia de cuantizaciones y minis |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | No disponible en la informacion | Instrucciones generales | MRL-0.1 | HF |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Destilaciones de la misma tarea | No disponible en la informacion | HF |
| Humanizadores pequenos de la comunidad (7B-13B) | 7B-13B | No disponible | Reescritura estilistica | Variables | HF; no se dispone de comparativa certificada |

La comparativa cuantitativa frente a alternativas no esta disponible: el autor solo compara su propio maestro con sus propias cuantizaciones. Frente al modelo base, la diferencia es de especializacion (tarea unica de reescritura con prompt y parametros certificados) a cambio de perder generalidad.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial o de investigacion unicamente; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): todo uso, derivado, benchmark o publicacion permitido debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio `ecogpt/humanizer-v195b`.
- Solo ingles: los metadatos declaran `en`; el prompt menciona "same language", pero no hay soporte multilingue certificado.
- Riesgo de alucinacion y de omision: aunque el prompt exige preservar hechos y estructura, es un modelo generativo y puede alterar detalles; se recomienda revision humana en contenido factual.
- Sesgos: no documentados en la informacion disponible; al heredar el modelo base, arrastra los sesgos de Mistral Large Instruct.
- Enfoque de un solo uso: las metricas son de pasada unica (`K=1`); no hay evidencia publicada de robustez en conversaciones multi-turno ni en tareas de razonamiento o codigo.
- Las metricas de "humanizacion" son frente a detectores concretos (GPTZero 5.0b, EcoSlop-9B) en conjuntos propios del autor (All-112, student_docs_30); no son comparables con benchmarks academicos y pueden no generalizar a otros detectores.
- Longitud de contexto real no documentada; el ejemplo de servicio limita a 4096 tokens, lo que restringe borradores largos.
- Huella de memoria muy alta en BF16 (228,4 GiB): inviable fuera de infraestructura multi-GPU.
- Uso etico: la finalidad de evadir detectores de texto generado puede entrar en conflicto con politicas editoriales o academicas; conviene evaluar el contexto de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 hibrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 pura: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Licencia MRL: https://huggingface.co/ecogpt/humanizer-v195b/blob/main/LICENSE
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
