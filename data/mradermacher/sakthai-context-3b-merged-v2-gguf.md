# mradermacher/sakthai-context-3b-merged-v2-GGUF

## Resumen

sakthai-context-3b-merged-v2-GGUF es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v2, publicada por mradermacher. Se trata de un modelo de 3.000 millones de parametros derivado de Qwen2.5-3B-Instruct, afinado mediante QLoRA y fusionado, orientado explicitamente a tool calling, function calling y uso como agente ("agent", "zero-leak", "merged", "qlora" en sus etiquetas). El repositorio lo mantiene mradermacher, conocido por convertir a GGUF modelos de terceros para su uso en llama.cpp y entornos compatibles.

El modelo base procede de la familia Qwen2.5, lo que le aporta la arquitectura transformer decoder-only estandar de Qwen2.5-3B-Instruct y su tokenizador. La version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o censores compatibles, con cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB). Es relevante ahora porque ofrece a desarrolladores una alternativa ligera y portable para agentes con llamadas a herramientas, sin necesidad de GPU de datacenter.

El unico idioma declarado en la model card es el ingles ("en"). La licencia es "other" con nombre "qwen-research", vinculada a la licencia de Qwen2.5-3B-Instruct. Existe ya disponibilidad comercial restringida, por lo que debe revisarse su adecuacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), segun la taxonomia del modelo base |
| Parametros totales | 3.000 millones (nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | qwen-research (etiqueta: other) |
| Formato de pesos | GGUF (convertido desde Hugging Face safetensors mediante llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Nanthasit/sakthai-context-3b-merged-v2, un modelo de 3B de la familia Qwen2.5 (arquitectura transformer decoder-only) afinado mediante QLoRA y posteriormente fusionado, segun indican las etiquetas del repositorio ("merged", "qlora"). La model card de este repositorio no detalla composicion del dataset de entrenamiento ni volumen de tokens, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO.

La version en GGUF ha sido generada por mradermacher como cuantizacion estatica ("static quants", "output_tensor_quantised: 1") del modelo base. No hay cuantizaciones ponderadas/imatrices disponibles segun la propia model card; si se requieren, pueden solicitarse en la comunidad. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto en ingles, orientada a conversacion multiturno (etiqueta "conversational").
- Tool calling y function calling, con etiquetas explicitas "tool-calling", "function-calling".
- Uso en agentes: soporte de flujos con llamadas a herramientas y razonamiento multiturno (segun las etiquetas del autor del modelo base).
- "Zero-leak" como etiqueta declarada, relacionada con el control de fuga de informacion en prompts o llamadas a herramientas.
- Capacidades de codigo, matematicas y vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicitado con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes con llamadas a herramientas en local: el modelo esta afinado para function calling y puede ejecutarse en GPU de consumo via Ollama o llama.cpp, lo que permite desplegar asistentes que invocan APIs internas sin depender de la nube.
- Automatizacion de tareas de backoffice: al soportar tool calling, puede orquestar consultas a bases de datos, envio de correos o creacion de tickets en flujos multietapa.
- Prototipado rapido de agentes en entornos de desarrollo: su tamano (1,4 a 6,3 GB segun cuantizacion) permite iterar en un portatil con GPU moderada, acelerando ciclos de prueba con prompts de herramientas.
- Generacion de codigo asistida con llamadas a funciones: aunque no hay benchmarks publicados que lo confirmen, su base Qwen2.5-3B-Instruct esta capacitada para generacion de codigo; integrable en editores o pipelines CI/CD que invoquen herramientas.
- Asistentes de atencion al cliente de dominio acotado en ingles: con contexto multiconversacional y function calling para consultar CRM o catalogo, con latencia baja por el tamano reducido.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: la disponibilidad en GGUF y su tamano permiten ejecucion air-gapped en equipos con 4-8 GB de VRAM o incluso CPU.
- Evaluacion y filtrado de agentes: util como modelo de referencia ligero para validar logicas de function calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion GGUF: entre aproximadamente 1,4 GB (Q2_K) y 6,3 GB (f16) solo de pesos; suma margen para el contexto KV (no disponible la longitud de contexto, por lo que el margen debe dimensionarse empiricamente).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4_K_S/Q4_K_M (recomendadas "fast, recommended" en la model card) es suficiente en principio; Q8_0 requiere entorno a 4 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060, RTX 4070, RTX 4090 y similares; tambien en Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints (etiqueta "endpoints_compatible"). No se documenta despliegue en vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/sakthai-context-3b-merged-v2-GGUF (este) | 3B | no disponible | qwen-research (other) | GGUF | Afinado QLoRA para tool calling, en ingles |
| Qwen2.5-3B-Instruct | 3B | no disponible | qwen-research | safetensors (y GGUF en otros repos) | Modelo base oficial de Qwen |
| Sistema con parametros comparables | no disponible | no disponible | no disponible | no disponible | no hay alternativas concretas documentadas en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5, hereda los sesgos del modelo base, pero no hay informacion especifica.
- Riesgo de alucinacion: no cuantificado; en un modelo de 3B afinado por QLoRA, es esperable en tareas abiertas y en la seleccion de herramientas, aunque no hay medicion publicada.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Licencia "qwen-research": restringe uso comercial; debe revisarse la licencia de Qwen2.5-3B-Instruct antes de produccion.
- Cuantizaciones: la model card indica que las cuantizaciones ponderadas/imatrices no estan disponibles y que Q3_K_M es de "lower quality"; para maxima calidad se recomienda Q8_0 o f16.
- El recuento de parametros se indica como no verificado en los metadatos de Hugging Face; no debe inferirse tamano de pesos ni VRAM de el.
- No hay datos de benchmarks, ni de longitud de contexto efectiva, por lo que no puede compararse objetivamente con otras alternativas sin evaluacion propia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#sakthai-context-3b-merged-v2-GGUF
- Licencia referenciada (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
