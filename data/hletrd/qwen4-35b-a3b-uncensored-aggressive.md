# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive es un fine-tune sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario hletrd. Se trata de una variante "abliterated" en la que se han eliminado las direcciones de rechazo (refusal directions) mediante una proyeccion sin entrenamiento (training-free) aplicada a 108 tensores de las capas 4 a 39. El resto de los tensores, incluido el codificador de vision y el drafter MTP, se mantienen identicos a los originales de Qwen.

El modelo conserva la arquitectura MoE (Mixture of Experts) del base, con 56.823.261.843 parametros totales segun los metadatos del Hub y 35B de parametros activos segun la nomenclatura A3B. El pipeline es image-text-to-text, por lo que mantiene capacidad multimodal (texto e imagen). Su relevancia radica en que ofrece un modelo sin mecanismos de rechazo para casos de investigacion sobre seguridad, red teaming o aplicaciones donde las restricciones del modelo original resultan limitantes, a costa de una degradacion medible en benchmarks.

El repositorio ocupa 113,7 GB en BF16 y se distribuye bajo licencia Apache-2.0, la misma que el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal con codificador de vision y drafter MTP |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | 35B (segun nomenclatura A3B del base) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa --max-model-len 32768) |
| Tipos de cuantizacion | BF16 (principal); GGUF, MLX 4-bit, MLX 6-bit, MLX 8-bit y NVFP4 en repositorios derivados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `e45bb9529f2e`), un transformer MoE multimodal con 56,8B de parametros totales y 35B activos. Incluye un codificador de vision para entrada image-text-to-text y un drafter MTP (multi-token prediction) para decodificacion especulativa. El fine-tune no implica entrenamiento adicional: es una modificacion por proyeccion ("abliteration") que elimina las direcciones de rechazo de 108 tensores en las capas 4 a 39. Todos los demas tensores, incluidos el codificador de vision y el drafter MTP, son los originales de Qwen.

El impacto de la modificacion se mide con divergencia KL y acuerdo top-1 frente al original: KL media de 0,1617 y acuerdo top-1 medio del 82,13% (WikiText-2: KL 0,1528 y 82,42%; Chat: KL 0,1313 y 84,95%; texto held-out: KL 0,2009 y 79,03%). No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el upstream.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo thinking (etiquetas think), segun el parser `qwen4` de vLLM.
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto.
- Tool calling y function calling, con parser `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso en agentes, con soporte de modo thinking.
- Capacidad multilingue: no disponible en detalle (los idiomas no estan declarados en la model card).
- Respuestas sin rechazo: en HarmBench pasa de 195/200 rechazos en el original a 0/200 en esta variante.
- Decodificacion especulativa mediante el drafter MTP heredado del base.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el original rechaza, lo que resulta util para probar filtros, clasificadores de contenido y politicas de moderacion en pipelines propios.
- Investigacion sobre alineacion y refusal: comparar el comportamiento del original y la variante abliterated sobre los mismos prompts permite estudiar como se distribuyen las direcciones de rechazo en las capas 4-39.
- Atencion al cliente con politicas laxas: en entornos donde el operador define sus propias politicas de contenido, el modelo evita rechazos innecesarios en consultas sensibles pero legitimas (salud, legal, seguridad).
- Generacion de codigo y automatizacion con tool calling: el soporte de function calling y modo thinking permite integrarlo en agentes que ejecutan herramientas, siempre que el operador asuma la responsabilidad sobre las salidas.
- Analisis multimodal de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o graficos en flujos internos.
- Despliegue en produccion con vLLM: el ejemplo oficial usa `vllm serve` con `--max-model-len 32768`, parser de razonamiento y de tool calls, adecuado para servir una API compatible con endpoints.
- Evaluacion comparativa de cuantizaciones: los repositorios GGUF, MLX y NVFP4 permiten medir el impacto de la cuantizacion frente al BF16 en tareas concretas.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo thinking desactivado):

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,45% | 80,35% |
| GSM8K | 89,99% | 91,05% |
| ARC-Challenge | 72,53% | 70,99% |
| HellaSwag | 85,25% | 84,48% |
| IFEval | 80,41% | 74,68% |

Tasas de rechazo (tabla del autor):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 0 de 200 |
| Prompts daninos, thinking on | 29 de 30 | 0 de 7 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 0 de 200 |

Nota del autor: en HarmBench, la comprobacion por palabras clave marco una respuesta del modelo sin censura, pero al leerla cumple con el prompt. Con thinking activado, el modelo sin censura termino el razonamiento en 7 de los 30 prompts de prueba; los otros 23 alcanzaron el limite de 1.536 tokens, mientras que el original completo los 30.

## Requisitos de hardware

- BF16: el repo pesa 113,7 GB; el autor indica que la version nightly de vLLM 0.36.0rc1.dev666 lo ejecuta en una unica NVIDIA H200 con texto, imagenes y tool calls.
- Cuantizaciones derivadas: GGUF, MLX 4/6/8-bit y NVFP4 reducen el requisito de VRAM; no se publican cifras concretas de VRAM por cuantizacion.
- GPU recomendadas: H200 para BF16 segun el autor; para cuantizaciones menores no hay datos de GPU recomendadas.
- GPU de consumo: no disponible (no se indica si cabe en RTX 4090 u otras).
- Despliegue: vLLM 0.36.0 o nightly (comando oficial con `--trust-remote-code`, `--max-model-len 32768`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`); variantes GGUF para llama.cpp/Ollama; variantes MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ~56,8B / 35B | no disponible | Apache-2.0 | Base sin modificar; MMLU 82,45%, IFEval 80,41%, rechaza 195/200 en HarmBench |
| Qwen4-35B-A3B-Uncensored-Aggressive | ~56,8B / 35B | no disponible | Apache-2.0 | Abliterated; MMLU 80,35%, IFEval 74,68%, 0/200 rechazos en HarmBench |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa principal es frente al modelo base: la variante pierde 2,1 puntos en MMLU, 1,54 en ARC-Challenge, 0,77 en HellaSwag y 5,73 en IFEval, mientras que gana 1,06 en GSM8K y elimina practicamente todos los rechazos.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo puede generar contenido danino sin filtros; no es adecuado para exposicion publica sin moderacion externa.
- Degradacion medible en instrucciones y conocimiento: IFEval cae 5,73 puntos y MMLU 2,1 puntos respecto al original.
- Con thinking activado, el 77% de los prompts de prueba (23 de 30) agotaron el limite de 1.536 tokens, lo que sugiere razonamientos mas largos o incompletos tras la modificacion.
- Divergencia KL media de 0,1617 y acuerdo top-1 del 82,13% frente al original: hay deriva en la distribucion de salidas incluso en texto generico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; el modelo base es un LLM multimodal estandar sin garantias adicionales.
- Idiomas soportados: no declarados; la model card no detalla cobertura multilingue.
- Licencia Apache-2.0: permite uso comercial, pero el operador asume la responsabilidad legal sobre las salidas sin censura.
- Requiere vLLM 0.36.0 o nightly para el ejemplo oficial; versiones anteriores pueden no soportar los parsers `qwen4`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- NVFP4: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Detalles de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
