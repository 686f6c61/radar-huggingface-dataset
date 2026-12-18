# mradermacher/MultiFusion-Prototype-26B-A4B-GGUF

## Resumen

MultiFusion-Prototype-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo EldritchLabs/MultiFusion-Prototype-26B-A4B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de aproximadamente 26.000 millones de parametros totales con unos 4.000 millones de parametros activos por token. Lo publica el usuario mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local. El modelo base procede de EldritchLabs y esta orientado a generacion creativa, escritura de ficcion, roleplay y narrativa de genero.

El modelo resuelve el problema de ejecutar un modelo MoE de 26B en hardware de consumo mediante cuantizacion GGUF, ofreciendo desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB). Su relevancia actual radica en que combina la eficiencia de un MoE con parametros activos reducidos (A4B) y una orientacion explicita a escritura creativa sin censura, con etiquetas que mencionan gemma y gemma4 como base arquitectonica y mergekit como tecnica de fusion. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiquetada como merge de tipo gemma/gemma4 con mergekit |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts derivado de una fusion (merge) realizada con mergekit, segun las etiquetas de la model card (merge, mergekit, mergekit-exp, moe, moe_della, dense, della). La nomenclatura sugiere una arquitectura de tipo Gemma/Gemma4 con mezcla de expertos y aproximadamente 4.000 millones de parametros activos sobre un total de unos 26.000 millones. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card no documenta innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el checkpoint Hugging Face original, con cuantizaciones estaticas y una version adicional con imatrix/weighted quants publicada en un repositorio aparte.

## Capacidades

- Generacion de texto y escritura creativa en generos muy diversos: ficcion, terror, romance, ciencia ficcion, suspense y escritura oscura.
- Roleplay y conversacion multi-turno orientada a personajes.
- Generacion de tramas, subtramas y continuacion de escenas.
- Escritura vivida y prosa detallada (etiquetas vivid writing, vivid prosing).
- Modelo sin censura (uncensored) con soporte de lenguaje soez (swearing).
- Capacidades conversacionales generales.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede generar capitulos, dialogos y descripciones detalladas en generos como terror o ciencia ficcion, aprovechando su orientacion explicita a prosa vivida y narrativa de genero.
- Roleplay conversacional: adecuado para bots de personajes y plataformas de roleplay por su entrenamiento orientado a RP, conversacion multi-turno y ausencia de censura en el contenido.
- Generacion de tramas y subtramas: util para guionistas y escritores que necesitan brainstorming estructurado de argumentos, conflictos y arcos narrativos.
- Continuacion de escenas: puede retomar un texto existente y continuarlo manteniendo tono y estilo, gracias a su enfoque en scene continue.
- Prototipado local de aplicaciones creativas: al estar en GGUF y ser un MoE con ~4B activos, permite desplegar en estaciones de trabajo sin GPU de datacenter para pruebas de generacion de historias.
- Generacion de contenido de ficcion oscura o sin filtros: para proyectos editoriales o creativos que requieren tono adulto y lenguaje explicito sin restricciones de moderacion.
- Evaluacion comparativa de tecnicas de merge MoE: como caso de estudio de fusiones mergekit en el ecosistema abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo GGUF): Q2_K ~10,9 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,7 GB; Q3_K_L ~14,2 GB; IQ4_XS ~14,6 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,3 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,7 GB; Q6_K ~23,3 GB; Q8_0 ~27,7 GB. A estos tamanos hay que sumar el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M (~17,3 GB) se necesita al menos una GPU de 24 GB (RTX 3090, RTX 4090) o reparto entre varias; Q8_0 (~27,7 GB) requiere A100 40GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K/Q3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y otros motores compatibles con GGUF. El modelo base en transformers puede servirse con vLLM o TGI si se dispone del checkpoint original.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, se espera un rendimiento por token mas cercano a un modelo de 4B que a uno denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MultiFusion-Prototype-26B-A4B-GGUF | ~26B totales, ~4B activos (MoE) | no disponible | Apache-2.0 | GGUF | Orientado a ficcion y roleplay sin censura |
| Modelos MoE tipo Mixtral 8x7B | ~47B totales, ~13B activos | 32K (segun version) | Apache-2.0 | GGUF/safetensors | Referencia MoE abierta, proposito general |
| Modelos densos de ~27B (p. ej. familia Gemma 2 27B) | ~27B densos | 8K | Licencia propia de Gemma | GGUF/safetensors | Proposito general, mas coste por token |

No se dispone de datos de rendimiento comparativo publicados para este modelo concreto, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo etiquetado como uncensored y con soporte de lenguaje soez: puede generar contenido adulto, violento o sensible sin filtros, lo que exige moderacion en aplicaciones publicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Soporte de idiomas limitado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Es un prototipo (Prototype en el nombre) y una fusion experimental con mergekit: la estabilidad y coherencia en tareas no creativas no estan verificadas.
- Aunque la licencia es Apache-2.0, el modelo base deriva de arquitectura Gemma; conviene revisar las condiciones de la licencia original de Gemma antes de uso comercial.
- Las cuantizaciones de baja precision (Q2_K, Q3) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MultiFusion-Prototype-26B-A4B-GGUF
- Modelo base: https://huggingface.co/EldritchLabs/MultiFusion-Prototype-26B-A4B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/MultiFusion-Prototype-26B-A4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MultiFusion-Prototype-26B-A4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
