# mradermacher/basal-cortex-1.0-ultra-edge-GGUF

## Resumen

`mradermacher/basal-cortex-1.0-ultra-edge-GGUF` es la version cuantizada en formato GGUF del modelo `Remek/basal-cortex-1.0-ultra-edge`, un modelo de aproximadamente 30.700 millones de parametros orientado a la toma de decisiones tipificada ("typed decisions") y al razonamiento iterativo en entornos edge. Lo publica el usuario mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso con llama.cpp y derivados.

El modelo base se describe con etiquetas que apuntan a una arquitectura de transformer recurrente en profundidad ("looped-transformer", "recurrent-depth"), con soporte declarado para prediccion conformal y una referencia a la familia Gemma 4 ("gemma4"). Esta orientado a aplicaciones de decision-making y despliegue en dispositivos con recursos limitados, y declara soporte para ingles y polaco.

Su relevancia practica radica en que ofrece una via de despliegue local en formato GGUF con 12 cuantizaciones distintas (desde Q2_K de 12,0 GB hasta Q8_0 de 32,7 GB), lo que permite ejecutar un modelo de ~30,7B en hardware de consumo o servidores modestos. No obstante, la informacion publicada es escasa: no hay datos de contexto, benchmarks ni detalles de entrenamiento en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer con profundidad recurrente (segun etiquetas del autor); detalles no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

Segun las etiquetas de la model card, el modelo base emplea una arquitectura de "looped-transformer" con "recurrent-depth", es decir, un transformer en el que las capas se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Tambien se etiqueta como "gemma4", lo que sugiere que deriva o se inspira en la arquitectura de la familia Gemma 4 de Google, aunque no se aportan detalles tecnicos que lo confirmen.

El modelo se presenta como especializado en "typed decisions" (decisiones tipificadas) y "decision-making", con mencion a "conformal-prediction" (prediccion conformal), una tecnica estadistica para cuantificar incertidumbre en las predicciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco hay datos sobre innovaciones especificas de inferencia (decodificacion especulativa, atencion lineal, etc.) mas alla del bucle recurrente.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Toma de decisiones estructurada o tipificada ("typed-decisions").
- Razonamiento iterativo mediante profundidad recurrente ("recurrent-depth").
- Estimacion de incertidumbre mediante prediccion conformal (segun etiquetas).
- Soporte multilingue limitado a ingles y polaco.
- Orientado a despliegue en edge ("edge-ai").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; la profundidad recurrente podria favorecerlo, pero no hay documentacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en sistemas edge: el modelo puede integrarse en dispositivos locales para tomar decisiones tipificadas (por ejemplo, categorizar solicitudes o asignar prioridades) sin depender de la nube, gracias a su formato GGUF y a las cuantizaciones de 12-18 GB.
- Sistemas de soporte a la decision con incertidumbre cuantificada: la etiqueta de prediccion conformal sugiere que el modelo puede acompanar sus decisiones con intervalos de confianza, util en entornos donde el coste de un error es alto (triage, evaluacion de riesgo).
- Atencion al cliente en ingles y polaco: el modelo es conversacional y soporta ambos idiomas, por lo que puede gestionar dialogos multi-turno en esos mercados; no obstante, la longitud de contexto no esta documentada y debe validarse.
- Prototipado local en portatiles o workstations: las cuantizaciones Q4_K_S (17,9 GB) y Q4_K_M (18,8 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta (24 GB de VRAM) mediante llama.cpp u Ollama, adecuado para pruebas de concepto sin infraestructura cloud.
- Investigacion en arquitecturas recurrentes: al ser un looped-transformer, es un objeto de estudio para investigadores que analizan el impacto de la profundidad recurrente en el razonamiento, ejecutable localmente con las cuantizaciones disponibles.
- Despliegue en servidores con VRAM limitada: la cuantizacion Q2_K (12,0 GB) permite servir el modelo en GPUs de 16 GB, aunque con perdida de calidad; util para entornos de baja latencia con presupuesto de memoria restringido.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el impacto de la cuantizacion en tareas de decision-making, un caso de uso metodologico para equipos de ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~12 GB (Q2_K) hasta ~33 GB (Q8_0); las cuantizaciones recomendadas Q4_K_S y Q4_K_M requieren ~18-19 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 24 GB o mas (RTX 4090, RTX 3090, A5000, L40S); para Q8_0, A100 40 GB, H100 o dos GPUs de 24 GB.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) puede servirse con vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| basal-cortex-1.0-ultra-edge (GGUF) | ~30,7B | no disponible | Apache 2.0 | GGUF | Looped-transformer, decision-making, en/pl |
| Gemma 2 27B (referencia de tamano similar) | 27B | 8K | Gemma Terms | safetensors, GGUF | Transformer estandar, multilingue amplio |
| Qwen2.5 32B (referencia de tamano similar) | 32,5B | 128K | Apache 2.0 | safetensors, GGUF | Transformer estandar, multilingue amplio |

La comparativa se ofrece como referencia de modelos de tamano cercano; no hay datos de rendimiento del modelo basal-cortex que permitan una comparacion cuantitativa. La principal diferencia es su arquitectura recurrente y su enfoque en decision-making tipificada, frente a los transformers estandar de proposito general.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se documentan contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Soporte idiomatico limitado a ingles y polaco; no hay evidencia de buen rendimiento en castellano.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- No se dispone de cuantizaciones con imatrix/weighted, que suelen ofrecer mejor relacion calidad-tamano.
- Riesgo de alucinacion no evaluado; al ser un modelo orientado a decisiones, conviene validar sus salidas en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en la model card; conviene revisar el repositorio original.
- La etiqueta "gemma4" sugiere herencia de una familia con terminos propios; verificar compatibilidad de licencias antes de uso comercial.
- El tamano del repositorio (211,9 GB) implica costes de almacenamiento y descarga elevados si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basal-cortex-1.0-ultra-edge-GGUF
- Modelo base: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#basal-cortex-1.0-ultra-edge-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
