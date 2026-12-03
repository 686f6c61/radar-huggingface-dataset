# mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF

## Resumen

Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF es una cuantizacion estatica en formato GGUF del modelo Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2, publicada por mradermacher. El modelo base es una variante "uncensored" (abliterated/decensored, segun las etiquetas del autor) derivada de la familia Qwen3.5 de Alibaba, con 752.393.024 parametros totales segun los pesos en safetensors. La cuantizacion la distribuye mradermacher, conocido por publicar versiones GGUF de modelos abiertos para su uso en llama.cpp y herramientas compatibles.

El modelo se presenta como multimodal (vision-language) segun las etiquetas del repositorio, e incluye archivos mmproj (Q8_0 y f16) que actuan como suplemento para el procesamiento de imagenes en llama.cpp. Esta pensado para inferencia local en hardware modesto: los cuantizados van desde 0,5 GB (Q2_K) hasta 1,6 GB (f16), lo que lo hace desplegable en GPUs de consumo e incluso en CPU.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un modelo de menos de mil millones de parametros: soporte multimodal, una ventana de contexto propia de la familia Qwen3.5 (no confirmada en la informacion disponible para esta variante) y un proceso de "abliteration" que elimina los rechazos del modelo original. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque el autor enlaza a la licencia del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen3.5; detalles exactos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj Q8_0 y mmproj f16 para vision |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5 y su naturaleza multimodal (vision-language). Se trata de un transformer de 752 millones de parametros con un modulo de proyeccion multimodal (mmproj) que permite procesar imagenes junto con texto en llama.cpp. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de "abliteration" (etiquetas heretic, uncensored, decensored, abliterated) implica una modificacion de los pesos del modelo original para eliminar la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder a ciertas peticiones. Esta tecnica suele conllevar una perdida de calidad en tareas de razonamiento y seguridad. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2, output_tensor_quantised 1), e incluye tanto cuantizados estaticos como una variante con imatrix publicada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes (vision-language) mediante los archivos mmproj.
- Conversacion multi-turno.
- Modo "uncensored": no aplica rechazos de seguridad del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizados de 0,5-0,9 GB, el modelo se ejecuta en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Procesamiento de imagenes en el borde: los archivos mmproj permiten describir o clasificar imagenes en dispositivos con poca VRAM, util para preetiquetado de datos o filtros de contenido en entornos offline.
- Generacion de texto sin restricciones para investigacion: el proceso de abliteration lo hace adecuado para estudiar el comportamiento de modelos sin capas de rechazo, por ejemplo en analisis de sesgos o evaluacion de seguridad.
- Educacion y demostraciones: su tamano reducido permite desplegarlo en aulas o talleres donde no hay infraestructura de GPU, mostrando el funcionamiento interno de un LLM multimodal.
- Filtrado y clasificacion de contenido en ingles: tareas de etiquetado de texto o imagenes donde el modelo actua como clasificador zero-shot de bajo coste.
- Base para fine-tuning ligero: al ser Apache 2.0 y de 752 M de parametros, sirve como punto de partida para ajustes con LoRA en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB con Q4_K_M o Q5_K_M; 0,9 GB con Q8_0; 1,6 GB con f16. Sumar 0,2-0,3 GB si se usa el modulo mmproj para vision.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Los endpoints estan marcados como compatibles (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF (este) | 752 M | no disponible | si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen3.5-0.8B (original) | ~0,8 B | no disponible | si | Apache 2.0 | safetensors en HF |
| Llama 3.2 1B Instruct | ~1,2 B | 128 K | si (variante vision) | Llama 3.2 Community License | GGUF y safetensors |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8 K | no | Apache 2.0 | GGUF y safetensors |

La comparativa con Llama 3.2 1B y SmolLM2 se ofrece como referencia de categoria (modelos de menos de 2 B); no se dispone de datos de rendimiento de este modelo para comparar numericamente.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, lo que puede producir contenido danino, ofensivo o inexacto; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- La abliteration suele degradar el razonamiento y la coherencia respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo elevado de alucinacion por el tamano reducido (752 M) y por la modificacion de pesos.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, el autor enlaza a la licencia del modelo Qwen original; conviene revisar los terminos de la familia Qwen3.5 antes de un uso comercial.
- El repositorio tiene muy poca traccion (1 like, 2615 descargas) y no hay documentacion tecnica detallada del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF
- Modelo base: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2
- Cuantizados con imatrix: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Uncensored-Peymandc-V2-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF
- Licencia del modelo Qwen original: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
