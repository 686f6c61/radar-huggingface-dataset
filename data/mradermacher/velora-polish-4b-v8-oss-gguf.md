# mradermacher/Velora-Polish-4B-v8-OSS-GGUF

## Resumen

Velora-Polish-4B-v8-OSS-GGUF es la version cuantizada en formato GGUF del modelo Velora-Polish-4B-v8-OSS, publicado por el usuario 0x5446 y convertido a GGUF por mradermacher. Se trata de un modelo de 4.022 millones de parametros orientado a la limpieza y formateo de texto dictado (voice-dictation, dictation-cleanup, asr-post-processing), es decir, recibe transcripciones de voz potencialmente sucias y las convierte en texto bien puntuado y formateado.

El modelo esta construido sobre la arquitectura Qwen3, segun las etiquetas de la model card, y soporta conversaciones en cuatro idiomas: ingles, chino, japones y coreano. Su relevancia practica radica en que permite desplegar localmente un post-procesador de ASR (reconocimiento automatico del habla) en un tamano de 4B parametros, con cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que lo hace viable en GPUs de consumo.

Esta ficha describe la version GGUF; el modelo original en formato transformers se encuentra en el repositorio 0x5446/Velora-Polish-4B-v8-OSS. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (segun etiquetas de la model card) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estaticos, generados por mradermacher); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura mas alla de la etiqueta "qwen3", que indica que el modelo base pertenece a la familia Qwen3 de Alibaba. Con 4.022 millones de parametros, se trata de un transformer denso de aproximadamente 4B parametros. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado especificas, aunque las etiquetas sugieren un ajuste fino orientado a tareas de limpieza de dictado y post-procesamiento de ASR.

El repositorio GGUF es una conversion estatica del modelo original realizada por mradermacher. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que podrian solicitarse mediante una discusion comunitaria. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Limpieza y formateo de texto dictado: correccion de puntuacion, mayusculas, espaciado y estructura de parrafos a partir de transcripciones ASR.
- Post-procesamiento de reconocimiento automatico del habla (asr-post-processing) y "speech-polishing".
- Generacion de texto conversacional (etiqueta "conversational").
- Soporte multilingue en ingles, chino, japones y coreano.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Limpieza de transcripciones de reuniones: el modelo recibe el texto bruto generado por un sistema ASR y devuelve una version con puntuacion, mayusculas y parrafos correctos, lista para actas o correos.
- Post-procesamiento en pipelines de dictado por voz: integrado tras un motor de speech-to-text, mejora la legibilidad de notas dictadas en movil o escritorio antes de guardarlas.
- Normalizacion de subtitulos y transcripciones de video: convierte transcripciones automaticas en texto formateado para subtitulos o articulos.
- Asistentes de voz en ingles, chino, japones o coreano: el modelo actua como capa final de pulido de la respuesta o del texto dictado por el usuario.
- Procesamiento local en equipos de consumo: al disponer de cuantizaciones de 2-3 GB (Q4_K_M, Q5_K_M), puede ejecutarse en portatiles con GPU modesta o incluso en CPU mediante llama.cpp.
- Servicio de API compatible con endpoints: puede desplegarse como endpoint de inferencia para aplicaciones que necesiten limpiar texto dictado de forma centralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,0 GB con Q4_K_M (2,6 GB de archivo) y 3,0-3,5 GB con Q5_K_M; hasta 8,2 GB con f16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM usando Q4_K_S o Q4_K_M (marcadas como "fast, recommended" por el autor de la cuantizacion).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en transformers), TGI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Velora-Polish-4B-v8-OSS-GGUF | 4B | no disponible | Apache 2.0 | GGUF | Especializado en limpieza de dictado y post-ASR; 4 idiomas |
| Modelo base 0x5446/Velora-Polish-4B-v8-OSS | 4B | no disponible | Apache 2.0 | transformers | Version original sin cuantizar |
| Qwen3-4B (familia base) | 4B | no disponible | no disponible | safetensors/GGUF | Arquitectura de referencia; no especializado en limpieza de dictado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Velora-Polish frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles, chino, japones y coreano; no se documenta soporte de castellano.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de limpieza de dictado no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos generativos: al reescribir texto dictado podria introducir contenido no presente en la transcripcion original.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad; el autor recomienda Q4_K_S/Q4_K_M o superiores.
- No se documenta la longitud de contexto, lo que dificulta planificar el procesamiento de transcripciones largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base 0x5446/Velora-Polish-4B-v8-OSS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Velora-Polish-4B-v8-OSS-GGUF
- Modelo base: https://huggingface.co/0x5446/Velora-Polish-4B-v8-OSS
- Lista de descargas del cuantizador: https://hf.tst.eu/model#Velora-Polish-4B-v8-OSS-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
