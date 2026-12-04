# FujiwaraAyumu/qwen3.5-0.8b-llm2026-reader-f2-v1

## Resumen

qwen3.5-0.8b-llm2026-reader-f2-v1 es un ajuste fino supervisado del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario FujiwaraAyumu. Se trata de un "reader" especializado en responder preguntas sobre un unico articulo de Wikipedia japonesa a partir de fragmentos de contexto proporcionados, con la particularidad de que el modelo debe citar el fragmento concreto que respalda su respuesta. Forma parte de una linea de trabajo orientada a una competicion de RAG (generacion aumentada por recuperacion) sobre Wikipedia en japones.

El modelo parte de un checkpoint intermedio de la misma familia (qwen3.5-0.8b-llm2026-sft-v4) y aplica una actualizacion supervisada adicional (F2) centrada en preguntas humanas de un solo articulo. Con 873.438.784 parametros reales y un tamano de repositorio de 1,8 GB en safetensors, es un modelo pequeno pensado para despliegue ligero. Su relevancia radica en su enfoque muy concreto: la generacion de respuestas con citas verificables en japones, una tarea donde la trazabilidad de la evidencia es tan importante como la respuesta.

La informacion publicada es limitada: no se detallan benchmarks, no hay pipeline declarado y el numero de descargas es muy bajo (7). El autor lo describe explicitamente como un candidato de desarrollo, sin que se haya establecido la transferencia a preguntas multi-salto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), capas de decoder y norma final actualizadas respecto al base; sin LoRA |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, configuracion, tokenizer y plantilla de chat del Qwen/Qwen3.5-0.8B original. El ajuste se aplica sobre las capas del decoder y la norma final, siguiendo el mismo esquema que la version v4 de la que parte, y sin utilizar LoRA. Se trata, por tanto, de un fine-tuning completo (o al menos de actualizacion de pesos del decoder) sobre un modelo base de menos de mil millones de parametros.

El entrenamiento combina 1536 filas nuevas con 1536 filas de replay de la distribucion de entrenamiento v4 (una fila por pregunta original, proporcional por fuente, tipo y parte). Las filas nuevas provienen de preguntas humanas de JSQuAD (JGLUE v1.3 train) y JaQuAD (train) con sus respuestas originales, no usadas por modelos anteriores de la linea. La seleccion se hizo mecanicamente: la frase de respuesta del parrafo original debe estar contenida en un fragmento proporcionado del mismo articulo, y ese fragmento debe estar en el top 10 de la recuperacion (BM25 y Ruri con RRF, con reranker Ruri sobre el top 30 fusionado); se cita el fragmento mas alto que cumple la condicion. La funcion de perdida es entropia cruzada sobre el JSON de salida completo, con LR 5e-06, batch 16 y una epoca; se selecciono la actualizacion 192 de 192. El checkpoint se eligio con una validacion de QA humano retenido (otros parrafos) exigiendo que la respuesta conjunta con cita y el EM superen al base, junto con guardas de capacidad antigua y formato.

## Capacidades

- Respuesta a preguntas sobre un unico articulo de Wikipedia japonesa usando fragmentos de contexto proporcionados.
- Generacion de respuestas con cita del fragmento de evidencia (respuesta y cita conjuntas en formato JSON).
- Manejo de preguntas humanas de tipo extractivo y de comparacion de anos entre dos articulos (estas ultimas presentes en la distribucion de entrenamiento via derivaciones mecanicas).
- Preguntas multi-salto presentes en el entrenamiento mediante combinacion mecanica de pares de preguntas, aunque el autor advierte que la transferencia a multi-salto no esta establecida.
- Salida estructurada en JSON compatible con pipelines de RAG.
- Capacidades multilingues limitadas al japones segun la model card.
- No se documentan tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- RAG sobre Wikipedia japonesa: el modelo recibe fragmentos recuperados de un articulo y devuelve una respuesta junto con la cita del fragmento que la respalda, lo que permite verificar la evidencia en sistemas de busqueda documental.
- Atencion al cliente con base documental en japones: integrado en un pipeline que recupere pasajes de manuales o FAQ, el modelo puede responder citando el pasaje exacto, lo que facilita la auditoria de respuestas.
- Extraccion de respuestas verificables en entornos de compliance: al exigir cita del fragmento, encaja en flujos donde cada afirmacion debe estar trazada a una fuente concreta.
- Preguntas comparativas sobre entidades japonesas: el entrenamiento incluye preguntas de comparacion de anos entre dos articulos, util para tareas de comparacion simple en dominios enciclopedicos.
- Prototipado y experimentacion en competiciones de QA: al ser un modelo de 0,87B con licencia Apache-2.0, sirve como baseline ligero para experimentar con tecnicas de recuperacion y citacion.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en una sola GPU de consumo, lo que lo hace adecuado para demos, pruebas de concepto y servicios de baja latencia con vocabulario japones.
- Filtrado y anotacion de corpus japoneses: puede usarse para generar pares pregunta-respuesta-cita a partir de articulos, siempre con revision humana dada la advertencia de candidato de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona criterios de seleccion del checkpoint (QA humano retenido con respuesta y cita conjuntas y EM por encima del base, con guardas de capacidad y formato), pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7-2 GB solo para pesos, mas memoria para KV cache y overhead del runtime.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits: alrededor de 0,5 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, siendo estas ultimas sobredimensionadas para el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: al publicarse solo en safetensors, el despliegue natural es con transformers, vLLM o TGI; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-reader-f2-v1 | 873.438.784 | no disponible | ja | Apache-2.0 | Fine-tune especializado en QA con cita sobre Wikipedia japonesa |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Modelo base generalista del que deriva |
| FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4 | no disponible en la informacion | no disponible | ja (presumible) | no disponible | Checkpoint intermedio de la misma linea, base directo de este modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo describe como candidato de desarrollo; la transferencia a preguntas multi-salto no esta establecida.
- El modelo esta especializado en un unico articulo con contexto proporcionado; su comportamiento fuera de ese regimen (preguntas abiertas, multiples articulos, dominios ajenos a Wikipedia) no esta documentado.
- Idioma limitado al japones segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque el entrenamiento exige citar fragmentos, no se documentan mecanismos de verificacion en tiempo de inferencia ni metricas de fidelidad publicadas.
- Los datos de entrenamiento incluyen corpus con licencias CC BY-SA (auto-wiki-qa, JaQuAD, JEMHopQA, JSQuAD/JGLUE, NIILC QA) y fragmentos de Wikipedia japonesa CC BY-SA 4.0; aunque los pesos se publican bajo Apache-2.0, conviene revisar las obligaciones de atribucion derivadas de los datos.
- Numero de descargas muy bajo (7) y ausencia de likes, lo que sugiere escasa validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenar sobre Wikipedia japonesa puede heredar los sesgos de cobertura y sesgo de esa fuente.
- No hay informacion sobre cuantizaciones oficiales ni sobre latencia en produccion; cualquier estimacion de rendimiento debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-reader-f2-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo de la linea (sft-v4): https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0 Unported: https://creativecommons.org/licenses/by-sa/3.0/
