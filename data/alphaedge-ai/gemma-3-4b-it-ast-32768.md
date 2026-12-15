# alphaedge-ai/gemma-3-4b-it-ast-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-ast-32768` es una version recortada (trimming) del modelo multimodal `google/gemma-3-4b-it` de Google, optimizada especificamente para el idioma asturiano (`ast`). El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 262.144 a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero total de parametros un 13,66%, de 4.300.079.472 a 3.712.713.072.

El modelo conserva la arquitectura original de Gemma 3 (transformer decoder-only con soporte de imagen y texto) y la naturaleza instruct (`-it`), pero con una huella de memoria notablemente menor, lo que facilita su despliegue en hardware mas modesto o en entornos de inferencia con restricciones de VRAM. La contrapartida es que el vocabulario resultante esta sesgado al asturiano, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.

Es relevante ahora porque el asturiano es un idioma de bajos recursos con escasa representacion en modelos generalistas, y este tipo de recortes de vocabulario permite adaptar modelos grandes a idiomas concretos sin reentrenar desde cero, manteniendo el conocimiento del modelo base con un coste de almacenamiento y computo menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), derivada de `google/gemma-3-4b-it` |
| Parametros totales | 3.712.713.072 (original: 4.300.079.472) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo del nombre indica 32.768, pero no se detalla en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | asturiano (`ast`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 con capacidad de procesamiento de imagen y texto (`image-text-to-text`). No se ha reentrenado el modelo: la adaptacion consiste en una reduccion del vocabulario del tokenizador a 32.768 tokens, aplicada mediante la tecnica de trimming documentada por Hugging Face.

El conjunto de textos empleado para minar los tokens relevantes del asturiano fue de 63.347 textos, extraidos del dataset `lbourdois/fineweb-2-trimming`. Tras el recorte, el modelo mantiene los pesos del modelo base para los tokens conservados y descarta las filas de embeddings y de proyeccion de salida asociadas a los tokens eliminados, lo que explica la reduccion del 13,66% en parametros. No se documenta ningun proceso adicional de fine-tuning, RLHF o DPO especifico para este modelo.

## Capacidades

- Generacion de texto conversacional en asturiano, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal heredada de Gemma 3 (entrada de imagen y texto), aunque la model card no detalla el rendimiento tras el recorte.
- Razonamiento y generacion de codigo heredados del modelo base, potencialmente degradados para idiomas distintos del asturiano.
- Soporte de tool calling / function calling heredado de la familia Gemma 3 (no verificado tras el trimming).
- Capacidades multilingues limitadas al asturiano por el recorte de vocabulario.
- Compatibilidad con Text Generation Inference y endpoints compatibles (`text-generation-inference`, `endpoints_compatible` en los tags).

## Casos de uso

- Generacion de texto y resenas en asturiano: el modelo puede redactar contenido en asturiano con un vocabulario especificamente optimizado para ese idioma, reduciendo la fragmentacion de tokens frente a modelos generalistas.
- Atencion al ciudadano en asturiano: integrable en asistentes conversacionales para administraciones o medios regionales que necesiten respuestas en asturiano con un modelo ligero desplegable en infraestructura propia.
- Traduccion asistida castellano-asturiano: util como componente en pipelines de traduccion o post-edicion, aprovechando la ventaja de vocabulario del modelo en asturiano.
- Educacion y materiales didacticos: generacion de ejercicios, resumenes o explicaciones en asturiano para entornos escolares o universitarios con recursos limitados.
- Prototipado en entornos con VRAM reducida: al ser un 13,66% mas pequeno que el original, permite experimentar con Gemma 3 en GPUs de gama media o consumer.
- Generacion de contenido para medios regionales: redaccion de borradores, titulares o resumenes en asturiano con un modelo desplegable en local.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en bf16.
- Cabe en GPU consumer: si, en GPUs con 12 GB o mas en bf16, y en GPUs de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (documentado en la model card), Text Generation Inference (tag `text-generation-inference`), y en principio llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-ast-32768` | 3.712.713.072 | no disponible (sufijo 32768) | ast | gemma | Hugging Face (7 descargas, 0 likes) |
| `google/gemma-3-4b-it` | 4.300.079.472 | 128K (segun Gemma 3) | multilingue | gemma | Hugging Face (oficial) |
| Gemma 3 1B IT | ~1B | 32K | multilingue | gemma | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | ~3B | 32K | multilingue | Apache 2.0 | Hugging Face |

La ventaja principal del modelo recortado frente al Gemma 3 4B original es el menor tamano (13,66% menos parametros) y el vocabulario optimizado para asturiano; la desventaja es la perdida de cobertura multilingue. Frente a Gemma 3 1B IT, el modelo recortado conserva mas capacidad de conocimiento del 4B original a costa de un mayor tamano. Frente a Qwen2.5-3B-Instruct, la licencia Gemma es mas restrictiva que Apache 2.0 y el soporte de asturiano es especifico en este modelo.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en asturiano, por lo que el rendimiento en otros idiomas (castellano, ingles, etc.) puede degradarse notablemente.
- No se han publicado benchmarks que verifiquen que el rendimiento en asturiano se mantiene respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de 4B, no evaluado tras el trimming.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar los terminos; el modelo no esta afiliado ni respaldado por Google.
- El modelo tiene un numero muy bajo de descargas (7) y 0 likes, lo que indica que no ha sido ampliamente validado por la comunidad.
- La model card no documenta la longitud de contexto efectiva tras el recorte ni el comportamiento de la torre de vision.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de baja VRAM sin conversion manual.
- El pipeline declarado es `text-generation`, aunque el modelo base es `image-text-to-text`; puede haber inconsistencias en el soporte multimodal tras el recorte.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-ast-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
