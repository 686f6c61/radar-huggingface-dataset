# mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM

## Resumen

Mistral 5 Nano Preview es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, publicado en este repositorio por el usuario mdavidson83 como port compatible con Intel XPU y vLLM. Se basa en el checkpoint de 95,2B parametros totales con 6,7B activos por token (NemoChonk-Nano-95B-A7B-Preview), orientado a tareas de image-text-to-text con ventanas de contexto muy largas: 1.048.576 posiciones en el checkpoint y 524.288 tokens por peticion en el perfil probado.

El repositorio no modifica los pesos (son byte-identicos a la release de Mistral) y aporta un launcher y una imagen de contenedor de vLLM con parches para ejecutar el modelo en cuatro GPU Intel Arc Pro B60 de 24 GB. El objetivo es ofrecer una via de despliegue en hardware Intel con API compatible con OpenAI, streaming, entrada de imagen, tool calling, salida estructurada y multi-token prediction.

Su relevancia actual radica en que demuestra inferencias de un modelo MoE de 95B en 96 GB de VRAM agregada de clase prosumer, con metricas de rendimiento publicadas (64,23 tokens/s de decodificacion en cuatro B60) y una correccion de MTP que eleva la aceptacion de borradores del 35,61% al 39,72%. La licencia es la Mistral 5 Ecosystem Open Weight License, no apache/mit, por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal; 512 expertos enrutados, top 10 por token |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1.048.576 posiciones en checkpoint; 524.288 tokens por peticion en este perfil (556.441 KV compartidos en graph mode, dos slots) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en proyecciones, BF16 en computo, estado recurrente FP32, KV cache FP8 disperso |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (tag `license: other`) |
| Formato de pesos | safetensors (4 shards, 63,3 GB) + `consolidated.safetensors.index.json`, `params.json`, `tekken.json` |
| Entrada / salida | Texto y hasta una imagen por peticion / texto o tool calls |
| Hardware probado | 4 x Intel Arc Pro B60 de 24 GB, 96 GB VRAM nominales, un host Linux |
| Tamanio del repositorio | 63,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 95,2B parametros totales y 6,7B activos por token, 512 expertos enrutados con top-10 por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF, DPO u otra fase de alineamiento; esa informacion no esta disponible en el repositorio.

Si se documentan innovaciones operativas relevantes para la inferencia: precision mixta por capa (MXFP4 en los expertos enrutados, MXFP8 en las proyecciones, BF16 en el computo, FP32 en el estado recurrente), KV cache FP8 con atencion dispersa, decodificacion especulativa con multi-token prediction (MTP) de tres tokens y decodificacion nativa de Gated DeltaProduct (GDP). El port anade parches de compatibilidad en vLLM XPU, fijando la imagen de contenedor, un selector disperso en decodificacion, prefix caching y la correccion del atajo MTP (B60-09A) que sube la aceptacion de borradores del 35,61% al 39,72% y reduce las rondas de verificacion de 3.336 a 3.154 para 6.885 tokens cronometrados.

## Capacidades

- Generacion de texto y razonamiento con ventanas de hasta 524.288 tokens por peticion en el perfil desplegado.
- Entrada multimodal: acepta hasta una imagen por peticion junto con texto (pipeline `image-text-to-text`).
- Tool calling y function calling, con salida de texto o de llamadas a herramientas.
- Salida estructurada (structured output) en el perfil servido.
- Streaming de respuestas sobre una API compatible con OpenAI.
- Multi-token prediction (MTP) para decodificacion especulativa.
- Soporte de contexto largo con prefix caching y KV cache FP8 disperso.
- Gestion de dos slots de peticion simultaneos con un presupuesto de KV compartido.
- Modo de razonamiento (reasoning tokens) donde los tokens de razonamiento se incluyen en las tasas de decodificacion publicadas.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con contexto de 524.288 tokens por peticion, lo que permite incorporar historial largo, manuales y politicas internas sin truncar. La API OpenAI-compatible permite integrarlo detras de un frontend existente.
- Analisis de documentos e imagenes: acepta una imagen y texto por peticion, ideal para clasificar capturas, tablas o diagramas junto con preguntas textuales en un flujo de revision documental.
- Generacion de codigo con llamadas a herramientas: en un pipeline de asistencia de codigo donde el modelo emite function calls hacia un ejecutor o un sandbox, con salida estructurada validada por esquema.
- Agentes multi-paso: el soporte de tool calling y structured output permite construir agentes que encadenen consultas a APIs y bases de datos sobre un contexto muy largo (por ejemplo, un repositorio o un informe completo).
- Resumen y extraccion sobre corpus extensos: las ventanas de 524.288 tokens permiten procesar libros tecnicos, boletines o expedientes completos en una peticion, evitando chunking agresivo.
- Despliegue en infraestructura Intel con vLLM: el launcher y la imagen de contenedor permiten servir el modelo en un host con cuatro Intel Arc Pro B60 sin recompilar pesos, util en entornos donde no hay NVIDIA H100/A100 disponibles.
- Prototipado de inferencia multimodal y contexto largo en un unico servidor Linux de 96 GB de VRAM agregada, con dos slots para peticiones concurrentes o una cercana al limite mas una corta.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido en 4 x Intel Arc Pro B60 (24 GB cada una), paridad tensorial en cuatro vias, MTP de tres tokens, prefill eager, tres ejecuciones de nueve prompts, sin impactos de prefix cache, incluyendo tokens de razonamiento y excluyendo el tiempo hasta el primer token:

| Tokens de entrada | B60-08 tok/s | B60-09A tok/s | Cambio | Aceptacion de borradores | Mediana primer token |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 62,87 | 67,51 | +7,38% | 35,61% → 41,01% | 372 → 381 ms |
| 8.192 | 59,84 | 62,54 | +4,50% | 35,09% → 38,57% | 4,597 → 4,594 s |
| 32.768 | 59,86 | 62,87 | +5,04% | 36,14% → 39,62% | 20,094 → 20,087 s |
| **Conjunto** | **60,82** | **64,23** | **+5,60%** | **35,61% → 39,72%** | **4,597 → 4,594 s** |

Comparativa B60-01 (control) frente a B60-07 (prefix caching, GDP nativo, activacion fusionada MXFP4, argmax local, mayor presupuesto de batch):

| Tokens de entrada | B60-01 tok/s | B60-07 tok/s | Mediana primer token (control) | Mediana primer token (B60-07) |
| ---: | ---: | ---: | ---: | ---: |
| 512 | 47,76 | 54,09 | 0,263 s | 0,376 s |
| 8.192 | 52,14 | 59,24 | 4,775 s | 4,587 s |
| 32.768 | 50,69 | 58,12 | 21,100 s | 20,085 s |
| **Conjunto** | **50,13** | **57,06** | **4,775 s** | **4,587 s** |

Otros datos de rendimiento publicados: comparativa B60-07 frente a B60-08 con selector disperso, con 60,84 tokens/s y mejora del 8,85%; la verificacion baja de 36,485 a 33,932 ms por ronda. El mejor resultado individual registrado es 77,30 tokens/s en un prompt de analisis de 32.768 tokens (run 3). En una ejecucion de despliegue independiente se midieron 64,86 tokens/s. Incluyendo tiempo hasta el primer token, la respuesta media para completions de 256 tokens fue de 12,33 s (frente a 12,55 s, −1,77%). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 63,3 GB de pesos; el perfil probado requiere 96 GB agregados (4 x 24 GB) para servir 524.288 tokens de contexto con 556.441 KV tokens compartidos reportados por vLLM.
- GPU recomendadas para este perfil: cuatro Intel Arc Pro B60 de 24 GB en un unico host Linux. No se documentan otras configuraciones.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; el checkpoint de 63,3 GB con MXFP4/MXFP8/BF16 no cabe en una sola GPU de consumo de 24 GB sin cuantizacion adicional y no se documenta cuantizacion GGUF/INT4 para ella.
- Opciones de despliegue documentadas: vLLM sobre XPU (imagen de contenedor fijada) mediante el launcher y los parches del repo, con API OpenAI-compatible. Otras opciones como llama.cpp, Ollama o TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: mediana hasta el primer token de 0,38 s en 512 tokens, 4,59 s en 8.192 y 20,09 s en 32.768; decodificacion de 64,23 tokens/s de media y pico de 77,30 tokens/s.
- Capacidad concurrente: dos slots; una peticion cercana a 524.288 tokens puede convivir con una corta, pero dos peticiones simultaneas de 524.288 tokens superan la capacidad medida de cache compartida.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (este repo, 4 x B60) | 95,2B / 6,7B | 1.048.576 checkpoint; 524.288 por peticion | 64,23 tok/s en 4 x B60 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk Nano 95B A7B Preview (base) | 95,2B / 6,7B | igual al checkpoint | no disponible | no disponible | Hugging Face |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de 95B MoE en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no estandar: se publica bajo `mistral-5-ecosystem-open-weight-license` con tag `license: other`. Es imprescindible revisar `LICENSE.md` antes de uso comercial o redistribucion.
- El modelo es un preview; no hay garantia de estabilidad de API ni de pesos frente a versiones posteriores.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; en contextos de 524.288 tokens el riesgo de degradacion por posiciones lejanas no esta cuantificado.
- Idiomas soportados no documentados; no asumir multilingue amplio sin evaluar.
- Capacidad multimodal limitada: como maximo una imagen por peticion.
- Ventana practica reducida por concurrencia: dos peticiones simultaneas cercanas al limite de contexto superan la cache medida.
- El port esta vinculado a una imagen concreta de vLLM XPU y a parches de runtime; actualizar vLLM puede romper el despliegue y no hay versionado de parches fuera del repositorio.
- Las tasas de decodificacion se miden con MTP de tres tokens y sin prefix cache en los prompts cronometrados; cargas reales con distintas longitudes o concurrencia daran numeros diferentes.
- Las mediciones se realizaron en un unico host Linux con numero de version de drivers/software no detallado; no son extrapolables sin revalidacion.
- No se ha publicado informacion sobre sesgos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CSV de benchmark MTP (control): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_mtp_control.csv
- CSV de benchmark MTP (corregido): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_mtp.csv
- CSV de benchmark sparse: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_sparse.csv
- CSV de benchmark sparse (control): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_sparse_control.csv
- CSV de benchmark combinado: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_combined.csv
- CSV de benchmark control: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_control.csv
- CSV de benchmark de despliegue: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_results.csv
