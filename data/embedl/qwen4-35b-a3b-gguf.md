# embedl/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba), distribuido en su version original bajo licencia Apache 2.0. La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantizacion GGUF realizada por Embedl, un tercero especializado en optimizacion de modelos para despliegue en dispositivos. Embedl publica dos ficheros, uno en 4 bits y otro en 5 bits, junto con un proyector de vision en BF16, todos ejecutables en llama.cpp estandar.

El modelo sigue una arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales segun los pesos en safetensors del modelo base, de los cuales solo una fraccion se activa por token (el sufijo A3B sugiere aproximadamente 3 mil millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible). Esta combinacion de muchos parametros totales y pocos activos permite un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia mucho menor.

La relevancia de esta publicacion concreta reside en la calidad de la cuantizacion: Embedl afirma que sus ficheros son mas pequenos que el GGUF mas descargado del mismo ancho de bits y, a la vez, mas cercanos al modelo BF16 en 20 dominios evaluados. Ademas preserva la prediccion multi-token (MTP) y el proyector de vision, lo que permite ejecutar el modelo multimodal completo en hardware de consumo y en GPUs profesionales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (inferido del sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | 4 bits (Q4) y 5 bits (Q5) en GGUF; proyector de vision en BF16 |
| Idiomas soportados | no disponible en la model card; los benchmarks cubren ingles, frances, japones y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con atencion transformer y capacidad multimodal (entrada de imagen y texto). El sufijo A3B indica que, pese a sus 56,38 mil millones de parametros totales, solo se activan aproximadamente 3 mil millones por token, lo que reduce drasticamente el coste computacional de la inferencia frente a un modelo denso del mismo tamano. Incluye un proyector de vision que se distribuye por separado en el repositorio GGUF (mmproj-BF16.gguf, 0,90 GB).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Embedl no reentrena el modelo: su aportacion es la cuantizacion. Mantiene la prediccion multi-token (MTP) en los ficheros GGUF, lo que permite decodificacion especulativa con borradores MTP (opciones --spec-type draft-mtp y --spec-draft-n-max en llama-server). La evaluacion de calidad se hizo comparando logits contra BF16 en fragmentos de 2048 tokens de 20 dominios (codigo, matematicas, chat, tool calls, texto web, wiki en ingles, frances, japones y chino, y conjuntos held-out), con tests pareados por fragmento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Razonamiento y matematicas, con datos de evaluacion que cubren dominios de math y code.
- Generacion de codigo y soporte de tool calling / function calling (dominio explicito en la evaluacion de calidad).
- Capacidades multimodales de vision: el repositorio incluye el proyector de vision en BF16 y el ejemplo de llama-server lo carga con --mmproj.
- Prediccion multi-token (MTP) para decodificacion especulativa acelerada.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la API de llama.cpp.
- Capacidades multilingues parciales: la evaluacion cubre ingles, frances, japones y chino; el conjunto completo de idiomas no esta disponible.
- No se mencionan capacidades de audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno en llama-server con contexto configurable; el ejemplo oficial arranca con -c 8192, adecuado para chat con historial moderado en una sola GPU.
- Generacion de codigo en pipelines de desarrollo: el dominio de codigo esta entre los 20 evaluados y el modelo soporta tool calling, por lo que puede integrarse en flujos de autocompletado, revision o generacion de parches mediante la API compatible de llama-server.
- Automatizacion de agentes con herramientas: la combinacion de tool calling, MTP para reducir latencia de decodificacion y compatibilidad con endpoints permite montar agentes multi-paso en infraestructura propia.
- Procesamiento de documentos con imagenes: al incluir proyector de vision, puede recibir capturas, diagramas o formularios escaneados junto con texto, util para extraccion de datos o resumen de documentos mixtos.
- Despliegue en el borde y dispositivos: Embedl publica demos en Intel Core Ultra X9 388H, NVIDIA Jetson AGX Thor, RTX PRO 4000/4500 y AMD Ryzen AI Max+ 395, lo que indica viabilidad en equipos de consumo y estaciones compactas con el fichero de 4 bits (36,17 GB).
- Servicio de inferencia en GPU profesional: con 103,5 tokens/s en A40 y 186,5 tokens/s en H200 en decodificacion (4 bits), es adecuado para servir cargas moderadas en una sola GPU sin cluster.
- Razonamiento matematico asistido: el modelo se evaluo en dominios de matematicas y puede usarse para resolver problemas paso a paso en entornos educativos o de analisis, siempre con verificacion humana.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son de calidad de cuantizacion y velocidad.

| Metrica | Q4 (36,17 GB) | Q5 (41,95 GB) |
|---|---|---|
| KLD medio frente a BF16 | 0,0262 (-11,3% frente a referencia) | 0,0202 (-12,4% frente a referencia) |
| Acuerdo top-1 con BF16 | 94,72% (+0,32 pp) | 95,41% (+0,27 pp) |

| GPU | Decodificacion 4 bits (tokens/s, Embedl / referencia) | Decodificacion 5 bits (tokens/s, Embedl / referencia) |
|---|---|---|
| A40 | 103,5 / 102,3 | 102,8 / 102,2 |
| H200 | 186,5 / 184,2 | 186,2 / 184,9 |

Mejora de decodificacion MTP frente al fichero de referencia en la misma build: +1,4% (4 bits, 1 token borrador) y +0,8% (4 bits, 2 tokens) en A40; +1,6% y +2,7% (5 bits) en A40; +0,3% y +0,5% (4 bits) en H200; +0,7% y +2,2% (5 bits) en H200. En H200 se aplico un parche al kernel CUDA de llama.cpp para capas MoE con 2 a 8 tokens (PR 34218, en revision upstream), que acelera pasos de 2 tokens entre un 3,5% y un 6%.

## Requisitos de hardware

- VRAM estimada: el fichero Q4 ocupa 36,17 GB y el Q5 41,95 GB; a ello se suma el proyector de vision (0,90 GB) y el contexto KV cache. Para Q4 con contexto moderado se recomienda al menos 40-44 GB de VRAM; para Q5, 46-50 GB.
- GPU profesionales recomendadas: A40 (48 GB), H200 (141 GB), RTX PRO 4000 y 4500; el modelo cabe en una sola A40 con Q4 y con Q5.
- GPU de consumo: el Q4 no cabe en GPUs de 24 GB (RTX 4090, 3090) sin descarga parcial a CPU o memoria unificada; si es viable en equipos con memoria unificada grande como AMD Ryzen AI Max+ 395 o Intel Core Ultra X9 388H, segun las demos de Embedl.
- Despliegue: llama.cpp (llama-server) es el soporte oficial del repositorio; tambien Ollama y otros frontends basados en llama.cpp pueden cargar el GGUF. No se menciona soporte de vLLM o TGI para estos ficheros.
- Rendimiento medido: 103,5 tokens/s en A40 y 186,5 tokens/s en H200 (Q4, decodificacion); el prefill tambien es mas rapido que la referencia en ambas GPUs.
- Opciones de ejecucion recomendadas por el autor: -ngl 999 -fa on --jinja -c 8192 -ot per_layer_token_embd=CPU --spec-type draft-mtp --spec-draft-n-max 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| embedl/Qwen4-35B-A3B-GGUF (Q4/Q5) | 56,38 mil millones totales, ~3 mil millones activos | no disponible | Apache 2.0 | GGUF | Cuantizacion optimizada con MTP y vision; KLD 0,0262 (Q4) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,38 mil millones totales | no disponible | Apache 2.0 | safetensors | Modelo base de referencia; mayor calidad, mayor VRAM |
| GGUF de referencia del mismo ancho de bits | 56,38 mil millones totales | no disponible | Apache 2.0 | GGUF | 36,24 GB (Q4) y 42,38 GB (Q5); peor KLD y top-1 que la version de Embedl segun el autor |

No se dispone de datos de benchmarks academicos que permitan comparar con alternativas de otros fabricantes de la misma categoria; esa comparacion no esta disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una cuantizacion de un modelo general, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion especifica de factualidad en la informacion disponible.
- La cuantizacion introduce perdida: acuerdo top-1 del 94,72% (Q4) y 95,41% (Q5) con BF16, por lo que no es equivalente al modelo original en todas las respuestas.
- El contexto maximo no esta documentado; el ejemplo usa 8192 tokens, y no se debe asumir una ventana mayor sin verificar el modelo base.
- Cobertura de idiomas no confirmada; la evaluacion solo cubre ingles, frances, japones y chino.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales.
- El fichero Q4 no cabe en GPUs de consumo de 24 GB sin offload; el rendimiento en esos equipos dependera de la memoria unificada y del ancho de banda.
- La mejora de velocidad en H200 depende de un parche de kernel aun en revision upstream; sin el, las cifras de MTP en H200 pueden variar.
- Los likes del repositorio son 0 pese a las 57.929 descargas, lo que sugiere que la popularidad no esta correlacionada con la validacion de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/embedl/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de Embedl para ejecucion local: https://embedl.com/Qwen/Qwen4-35B-A3B
- Demo en Intel Core Ultra X9 388H: https://embedl.com/Qwen/Qwen4-35B-A3B/core-ultra-x9-388h
- Demo en NVIDIA Jetson AGX Thor: https://embedl.com/Qwen/Qwen4-35B-A3B/thor
- Demo en NVIDIA RTX PRO 4000: https://embedl.com/Qwen/Qwen4-35B-A3B/rtx-pro-4000
- Demo en NVIDIA RTX PRO 4500: https://embedl.com/Qwen/Qwen4-35B-A3B/rtx-pro-4500
- Demo en AMD Ryzen AI Max+ 395: https://embedl.com/Qwen/Qwen4-35B-A3B/ryzen-ai-max-395
- Pull request de llama.cpp con la mejora del kernel MoE: https://github.com/ggml-org/llama.cpp/pull/34218
