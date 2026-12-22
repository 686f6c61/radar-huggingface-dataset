# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF es una recopilacion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1, una variante "abliterated" (sin rechazo) del Moonlight-16B-A3B-Instruct de MoonshotAI. El modelo original es un transformer de tipo MoE (mixture of experts) con 15.960.110.208 parametros totales almacenados en el repositorio, y esta version concreta ofrece pesos cuantizados en 11 variantes que van desde Q2_K (6,7 GB) hasta Q8_0 (17,1 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~16B parametros en hardware de consumo mediante cuantizacion GGUF, manteniendo la naturaleza sin censura del modelo abliterated. La licencia declarada en los metadatos es MIT en los tags, aunque el campo license_name indica "other" y enlaza a la licencia del modelo base Moonlight-16B-A3B-Instruct.

El repositorio ocupa 114,9 GB en total (sumando todas las variantes) y ha registrado 4.475 descargas. No se dispone de informacion detallada sobre la arquitectura interna, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun el modelo base Moonlight-16B-A3B-Instruct; detalles internos no disponibles |
| Parametros totales | 15.960.110.208 (~16B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | MIT en tags; license_name "other" enlazando a la licencia de Moonlight-16B-A3B-Instruct |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base declarado es OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1, que a su vez deriva de MoonshotAI/Moonlight-16B-A3B-Instruct. El nombre "A3B" sugiere una arquitectura MoE con aproximadamente 3B parametros activos sobre un total de ~16B, aunque este dato no se confirma explicitamente en la informacion proporcionada. La variante "OBLITERATED" es una version "abliterated", tecnica que elimina o reduce la direccion de rechazo en el espacio de activaciones para producir un modelo sin las restricciones de seguridad tipicas del modelo alineado original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion en el modelo original o en la variante abliterated. La cuantizacion GGUF realizada por mradermacher es un proceso de conversion y compresion de pesos, no de entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational" y "en").
- Razonamiento y generacion de codigo, heredadas del modelo base Moonlight-16B-A3B-Instruct, aunque no se detallan capacidades especificas en la informacion disponible.
- Comportamiento sin rechazo (abliterated): el modelo tiende a no negarse a peticiones que el modelo alineado original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; otros idiomas no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin las capas de rechazo, util para analizar sesgos, jailbreaks y mecanismos de refusal en entornos controlados de laboratorio.
- Generacion de texto creativo sin restricciones: para proyectos de escritura donde se necesita un modelo que no filtre contenido sensible, con la responsabilidad legal que ello implica.
- Evaluacion comparativa de cuantizaciones: al ofrecer 11 variantes GGUF, permite medir el impacto de la cuantizacion (Q2_K a Q8_0) en calidad y velocidad sobre el mismo modelo base.
- Despliegue local en hardware de consumo: las variantes Q4_K_S (9,8 GB) y Q4_K_M (10,6 GB) permiten ejecutar el modelo en GPUs de 12-16 GB de VRAM mediante llama.cpp u Ollama.
- Fine-tuning y experimentacion academica: al estar en formato GGUF y derivar de un modelo abliterated, sirve como base para estudios de destilacion, red-teaming o analisis de representaciones internas.
- Prototipado de chatbots en ingles: el tag "conversational" y el soporte en llama.cpp lo hacen adecuado para prototipos de chat local en ingles, siempre que el caso de uso no requiera moderacion de contenido.
- Benchmarking de cuantizacion en produccion: permite comparar perplejidad y latencia entre variantes para elegir el equilibrio calidad/tamano optimo en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K (6,7 GB): ~7-8 GB de VRAM.
  - Q3_K_S (7,7 GB): ~8-9 GB.
  - Q3_K_M (8,4 GB): ~9-10 GB.
  - Q3_K_L (8,7 GB): ~9-10 GB.
  - IQ4_XS (8,9 GB): ~9-10 GB.
  - Q4_K_S (9,8 GB): ~10-11 GB.
  - Q4_K_M (10,6 GB): ~11-12 GB.
  - Q5_K_S (11,4 GB): ~12-13 GB.
  - Q5_K_M (12,1 GB): ~13-14 GB.
  - Q6_K (14,4 GB): ~15-16 GB.
  - Q8_0 (17,1 GB): ~18-19 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0; RTX 4080/4070 Ti (16 GB) para Q4_K_M/Q5_K_M; RTX 3060 12 GB o RTX 4070 (12 GB) para Q4_K_S; GPUs de 8 GB para Q2_K/Q3_K_S. Para el modelo en BF16 completo (~32 GB) se necesitan A100 40 GB, H100 o dos GPUs de 24 GB.
- Cabe en consumer GPU: si, desde Q2_K en GPUs de 8 GB hasta Q8_0 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en BF16 puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF (este) | ~16B (MoE) | no disponible | MIT / other | GGUF | Variante abliterated, 11 cuantizaciones |
| OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1 | ~16B (MoE) | no disponible | other | BF16 | Modelo base sin cuantizar |
| MoonshotAI/Moonlight-16B-A3B-Instruct | ~16B (MoE, ~3B activos) | no disponible | MIT (segun enlace) | safetensors | Modelo original alineado |
| mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF | ~16B (MoE) | no disponible | MIT / other | GGUF (imatrix) | Variantes con cuantizacion ponderada/imatrix |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo reduce las salvaguardas de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM, puede inventar informacion.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada; no se debe asumir un valor concreto.
- Licencia: los tags indican MIT pero el campo license_name es "other" y enlaza a la licencia de Moonlight-16B-A3B-Instruct; conviene revisar los terminos exactos antes de uso comercial.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- El repositorio ocupa 114,9 GB en total; descargar todas las variantes requiere espacio considerable.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Modelo base (BF16): https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo original Moonlight-16B-A3B-Instruct: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Variantes imatrix/weighted: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
