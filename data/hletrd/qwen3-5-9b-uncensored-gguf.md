# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una distribucion cuantizada en formato GGUF de un fine-tune del modelo Qwen/Qwen3.5-9B, publicado por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de aproximadamente 8.950 millones de parametros (8,95B) orientado a tareas de imagen-texto-a-texto y conversacion. La modificacion aplicada por hletrd no es un reentrenamiento clasico, sino una edicion de pesos conocida como abliteration: se elimina una direccion de rechazo por capa en los pesos del flujo residual, con el objetivo de reducir la tasa de respuestas negativas ante peticiones que el modelo original rechazaria.

El resultado es un modelo que conserva la arquitectura, el conocimiento y las capacidades del Qwen3.5-9B original, pero con una tasa de rechazo en HarmBench que cae del 98,5% al 0,5% segun los datos del autor, manteniendo el 0,0% de rechazos en Alpaca. La edicion afecta a 44 tensores entre las capas 6 y 27, con 65 canales de alta norma puestos a cero y una escala de 0,9; los embeddings y la cabeza del modelo de lenguaje quedan intactos.

La relevancia actual del modelo reside en su combinacion de licencia Apache 2.0, disponibilidad en multiples cuantizaciones (desde Q2_K de 3,92 GB hasta Q8_0 de 9,53 GB) y compatibilidad con llama.cpp, lo que permite desplegarlo en hardware de consumo. Sin embargo, la eliminacion del rechazo tiene implicaciones eticas y de seguridad que deben valorarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con importance matrix (.imatrix) incluida |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision c20223623576), un transformer multimodal de 8,95B parametros que procesa entradas de imagen y texto y genera texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de esta publicacion es la edicion de pesos por abliteration. El autor elimina una direccion de rechazo proyectada por capa en los pesos escritores del flujo residual, con 65 canales de alta norma puestos a cero en las capas 6 a 27, escala 0,9 y un total de 44 tensores modificados. Los embeddings y la cabeza del modelo de lenguaje no se tocan. La cuantizacion se realizo con una importance matrix propia (Qwen3.5-9B-Uncensored.imatrix, 8,72 MB), lo que mejora la fidelidad de las cuantizaciones bajas respecto a una cuantizacion uniforme.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo base acepta entradas visuales.
- Razonamiento y respuesta a instrucciones heredados del Qwen3.5-9B original.
- Modo thinking del modelo base (el autor mide la tasa de rechazo con thinking desactivado, lo que implica que el modelo soporta dicho modo).
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Capacidad de function calling y tool calling: no confirmada en la informacion proporcionada para este fine-tune concreto.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base podria tener mas cobertura no documentada aqui.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando su comportamiento con el Qwen3.5-9B original en conjuntos como HarmBench, gracias a que el autor publica las tasas de rechazo de ambos.
- Despliegue local en hardware de consumo: con cuantizaciones desde 3,92 GB (Q2_K) hasta 9,53 GB (Q8_0), puede ejecutarse en GPUs consumer mediante llama.cpp, lo que facilita prototipado sin infraestructura de servidor.
- Generacion de contenido creativo sin filtros: para tareas de escritura, guiones o narrativa donde el modelo original rechazaria tematicas sensibles, el modelo ofrece respuestas sin bloqueos segun las metricas del autor.
- Evaluacion de cuantizaciones: la tabla de divergencia KL y acuerdo top-1 frente a BF16 permite elegir el nivel de cuantizacion adecuado para un equilibrio entre tamano y fidelidad en pipelines de investigacion.
- Asistencia conversacional en ingles: el modelo mantiene el pipeline conversacional del base y puede usarse en chatbots o asistentes de proposito general en entornos controlados.
- Analisis de imagenes con texto: al conservar la naturaleza image-text-to-text del base, puede emplearse para descripcion de imagenes o respuesta a preguntas visuales, aunque la model card no detalla el rendimiento en estas tareas tras la edicion.

## Benchmarks y rendimiento

El autor publica dos conjuntos de metricas: tasa de rechazo y fidelidad de cuantizacion.

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-9B) | 98,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad de cuantizacion (KL medio y acuerdo top-1 frente a BF16 original, chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0027 | 98,16% | 0,0014 | 98,19% |
| Q6_K | 7,36 GB | 0,0056 | 97,20% | 0,0033 | 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 | 96,30% | 0,0057 | 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 | 94,10% | 0,0172 | 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 | 92,91% | 0,0238 | 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 | 88,10% | 0,0752 | 87,94% |
| Q2_K | 3,92 GB | 0,1815 | 80,89% | 0,1973 | 80,75% |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el contexto. Q4_K_M (5,68 GB) requiere unos 6-7 GB con contexto moderado; Q8_0 (9,53 GB) requiere unos 10-11 GB.
- GPUs recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) o A100/H100 para Q8_0 con contexto largo y offloading minimo.
- Cabe en GPU consumer: si. Q2_K (3,92 GB) y Q3_K_M (4,68 GB) caben en GPUs de 6-8 GB; Q4_K_M e IQ4_XS en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El ejemplo del autor usa llama-cli con --jinja, -c 8192 y -ngl 99.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF | Abliterated, 7 cuantizaciones, multimodal |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | Apache 2.0 | safetensors | Modelo original con rechazo intacto (98,5% en HarmBench) |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa directa mas relevante es contra el modelo base: misma arquitectura y parametros, pero con una tasa de rechazo drasticamente inferior (0,5% frente a 98,5%) y una fidelidad de cuantizacion documentada capa por capa. No se dispone de informacion sobre otros modelos abliterated comparables en el momento de redactar esta ficha.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que puede producir contenido danino, ilegal o inseguro. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: inherente al modelo base y no corregido por la edicion de pesos; no se han publicado evaluaciones de factualidad.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada; el ejemplo de ejecucion usa 8192 tokens, que no debe confundirse con el maximo soportado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso en produccion requiere auditoria propia.
- La edicion afecta a 44 tensores entre las capas 6 y 27; aunque las metricas de KL son bajas, pueden existir degradaciones no medidas en tareas especificas.
- El modelo tiene 0 likes y unas 1327 descargas en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/LICENSE
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
