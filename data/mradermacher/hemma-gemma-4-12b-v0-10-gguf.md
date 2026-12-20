# mradermacher/hemma-gemma-4-12b-v0.10-GGUF

## Resumen

`mradermacher/hemma-gemma-4-12b-v0.10-GGUF` es la version cuantizada en formato GGUF del modelo `naiss-se/hemma-gemma-4-12b-v0.10`, un modelo de lenguaje de aproximadamente 11.900 millones de parametros derivado de la familia Gemma 4 y ajustado por la organizacion sueca NAISS con tecnicas de RL (GRPO y RLVR) para mejorar el lenguaje claro en sueco ("klarsprak"). El modelo esta orientado a tareas conversacionales y de generacion de texto en sueco e ingles.

La relevancia de esta ficha radica en que el autor (mradermacher) publica una bateria completa de cuantizaciones estaticas GGUF (desde Q2_K hasta Q8_0, mas cuantizaciones IQ y el suplemento multimodal mmproj), lo que permite ejecutar un modelo de casi 12.000 millones de parametros en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 83,7 GB en total por incluir todas las variantes, pero cada archivo individual pesa entre 4,9 GB (Q2_K) y 12,8 GB (Q8_0).

Al tratarse de una cuantizacion, la arquitectura y el entrenamiento subyacentes corresponden al modelo base `naiss-se/hemma-gemma-4-12b-v0.10`; esta ficha documenta lo que se puede verificar a partir de los metadatos y la model card disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4; detalles de la arquitectura base no especificados en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-f16 y mmproj-Q8_0 (multimodal); versiones i1 (imatrix) en repo separado |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |
| Tamano del repo | 83,7 GB (todas las variantes) |
| Tamano por archivo | 4,9 GB (Q2_K) a 12,8 GB (Q8_0) |
| Libreria | transformers (metadatos), GGUF para inferencia |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `naiss-se/hemma-gemma-4-12b-v0.10`. Los metadatos indican que pertenece a la familia Gemma 4 (tag `gemma4`), con aproximadamente 11,9 B de parametros totales, y que ha sido ajustado por NAISS (organizacion sueca de infraestructura de IA) mediante tecnicas de aprendizaje por refuerzo: GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), segun los tags `grpo` y `rlvr`. El objetivo declarado del ajuste es el lenguaje claro en sueco (`klarsprak`).

La cuantizacion GGUF la realiza mradermacher con `convert_type: hf` y `quantize_version: 2`, generando cuantizaciones estaticas (no imatrix en este repo; las imatrix/i1 estan en `mradermacher/hemma-gemma-4-12b-v0.10-i1-GGUF`). Se incluye un suplemento multimodal `mmproj` (f16 y Q8_0), lo que sugiere que el modelo base tiene capacidad de vision, aunque la model card de esta cuantizacion no lo detalla. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en sueco e ingles (tag `conversational`).
- Ajuste especifico para lenguaje claro en sueco (`klarsprak`), orientado a redaccion accesible.
- Capacidad multimodal potencial: el repo incluye archivos `mmproj` (f16 y Q8_0), lo que indica soporte de entrada de imagenes en el modelo base, aunque no se documenta en detalle.
- Razonamiento y ajuste por refuerzo verificable (GRPO/RLVR) segun los tags del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Redaccion de textos administrativos en sueco con lenguaje claro: el ajuste con GRPO/RLVR orientado a `klarsprak` lo hace adecuado para generar comunicaciones publicas o documentos institucionales que cumplan las guias de lenguaje claro suecas.
- Atencion al cliente en sueco: modelo conversacional bilingue (sv/en) desplegable en local via GGUF, util para entornos con requisitos de privacidad o soberania de datos (contexto NAISS sueco).
- Traduccion y adaptacion sv-en: al soportar ambos idiomas, puede emplearse para tareas de traduccion o reformulacion entre sueco e ingles.
- Inferencia en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) y Q4_K_S (7,1 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, ideal para prototipado y entornos sin GPU de datacenter.
- Procesamiento de documentos con imagenes (si se confirma la capacidad multimodal): usando los archivos `mmproj`, el modelo podria procesar capturas o escaneos junto con texto, aunque esta capacidad no esta documentada en detalle en la model card.
- Evaluacion e investigacion en RLVR: al estar ajustado con tecnicas de refuerzo verificable, puede servir como referencia en estudios sobre alineacion y calidad linguistica en lenguas de menor recursos como el sueco.
- Despliegue en entornos con restricciones de red: al ser un modelo local en GGUF, encaja en escenarios on-premise donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,8 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_S ~8,4 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. A esto se suma el suplemento multimodal mmproj (0,2-0,3 GB) si se usa vision, y el overhead de contexto KV cache.
- GPU recomendadas: no se especifican en la informacion; por tamano, cuantizaciones Q4-Q5 caben en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080/4090) y en GPUs de datacenter (A100, H100) para Q8_0 o contextos largos.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB; Q8_0 requiere ~13 GB, fuera de GPUs de 12 GB salvo con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers/safetensors para despliegue con vLLM/TGI (no confirmado para esta cuantizacion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hemma-gemma-4-12b-v0.10-GGUF (este) | ~11,9 B | no disponible | gemma | Ajuste sueco (klarsprak), GRPO/RLVR, GGUF |
| Gemma 4 12B (base, no disponible en la informacion) | ~12 B | no disponible | gemma | Modelo base de la familia; sin ajuste sueco |
| Modelos suecos tipo GPT-SW3 (AI Sweden) | variable | no disponible | no disponible | Alternativa sueca; datos no disponibles en esta busqueda |
| Llama 3.x 8B/12B (referencia general) | 8-12 B | no disponible | Llama | Multilingue general; sin ajuste especifico a klarsprak |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y orientacion.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion; al estar ajustado para sueco, su comportamiento en otros idiomas (fuera de sv/en) puede degradarse.
- Riesgo de alucinacion: no evaluado en la informacion; como modelo de ~12 B, cabe esperar alucinaciones en tareas factuales sin verificacion.
- Limitaciones de contexto: la longitud de contexto no esta especificada; no asumir ventanas largas sin verificar en el modelo base.
- Restricciones de licencia: licencia `gemma` (Gemma Terms of Use); el uso comercial esta sujeto a los terminos de Google para Gemma, que incluyen condiciones de uso aceptable y requisitos de atribucion.
- Caveat de produccion: es una cuantizacion GGUF de terceros (mradermacher), no el modelo oficial; la calidad puede variar segun la cuantizacion (Q2/Q3 degradan notablemente). El soporte multimodal depende de usar los archivos `mmproj` y de que el runtime lo soporte.
- El repositorio ocupa 83,7 GB por incluir todas las variantes; descargar solo el archivo necesario.
- No se documenta soporte de tool calling ni agentes; no asumir estas capacidades sin validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.10-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.10
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.10-i1-GGUF
- Pagina de vista general del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.10-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor: https://www.nethype.de/
