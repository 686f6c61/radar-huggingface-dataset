# mradermacher/basal-cortex-1.0-expert-edge-GGUF

## Resumen

`mradermacher/basal-cortex-1.0-expert-edge-GGUF` es la version cuantizada en formato GGUF del modelo `Remek/basal-cortex-1.0-expert-edge`, una publicacion de la comunidad orientada a toma de decisiones tipada ("typed-decisions") y despliegue en el borde (edge AI). El modelo base emplea una arquitectura de transformer recurrente en profundidad ("looped-transformer" con "recurrent-depth") combinada con mezcla de expertos (MoE), y esta etiquetado como derivado de la familia Gemma 4, con soporte declarado de prediccion conformal.

El repositorio lo mantiene mradermacher, conocido por generar cuantizaciones GGUF estaticas de modelos publicados por terceros. El modelo completo tiene 25.233.142.046 parametros segun los metadatos del Hub, lo que lo situa en la categoria de ~25B, con un tamano de repositorio de 182,9 GB que incluye todas las variantes de cuantizacion (desde Q2_K de 10,7 GB hasta Q8_0 de 27,0 GB).

Su relevancia radica en dos aspectos: por un lado, propone un diseno arquitectonico poco comun (recurrencia en profundidad + MoE) aplicado a decisiones estructuradas; por otro, la disponibilidad de cuantizaciones GGUF permite ejecutarlo en hardware de consumo o en dispositivos de borde, coherente con la etiqueta "edge-ai". La licencia Apache 2.0 facilita su adopcion comercial, aunque la informacion publicada sobre entrenamiento, benchmarks y capacidades concretas es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad ("looped-transformer", "recurrent-depth") con mezcla de expertos (MoE); etiquetado como derivado de Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; sin imatrix/weighted disponibles) |
| Idiomas soportados | en, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe en detalle el entrenamiento; solo expone etiquetas y metadatos. Las etiquetas indican una arquitectura de transformer con recurrencia en profundidad ("looped-transformer", "recurrent-depth"): en lugar de apilar capas distintas, el modelo reutiliza un bloque compartido iterandolo varias veces, lo que reduce el numero de parametros unicos frente a un transformer equivalente en profundidad efectiva. Sobre esa base se anade mezcla de expertos (MoE), lo que implica que solo una fraccion de los parametros se activa por token, aunque el numero de parametros activos no se ha publicado.

El modelo esta etiquetado como "gemma4", lo que sugiere que parte de una arquitectura o inicializacion de la familia Gemma 4, y tambien como "conformal-prediction" y "typed-decisions", lo que apunta a un entrenamiento o post-procesado orientado a producir decisiones con intervalos de confianza calibrados (prediccion conformal) y salidas tipadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco hay datos sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Toma de decisiones tipada ("typed-decisions"): el modelo esta disenado para emitir decisiones estructuradas y tipadas, no solo texto libre.
- Prediccion con incertidumbre calibrada mediante prediccion conformal ("conformal-prediction"), segun las etiquetas del modelo.
- Razonamiento iterativo implícito derivado de la recurrencia en profundidad ("recurrent-depth"), que permite reutilizar computo en varias pasadas sobre el mismo bloque.
- Soporte multilingue limitado a ingles y polaco (en, pl).
- Orientado a despliegue en el borde ("edge-ai"), con cuantizaciones GGUF para entornos con recursos restringidos.
- No hay informacion publicada sobre soporte de tool calling, function calling, agentes, modo thinking, vision, audio, codigo o matematicas.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en produccion: el modelo puede recibir una entrada estructurada y devolver una decision tipada con nivel de confianza, gracias a su orientacion a "typed-decisions" y prediccion conformal; es adecuado cuando se necesita una salida con incertidumbre calibrada (por ejemplo, enrutar tickets, aprobar o rechazar solicitudes).
- Despliegue en dispositivos de borde: las cuantizaciones Q4_K_S (15,6 GB) y Q3_K_S (12,3 GB) permiten ejecutar un modelo de ~25B en estaciones de trabajo o servidores pequenos con GPU de 16-24 GB, coherente con la etiqueta "edge-ai".
- Asistentes conversacionales en ingles y polaco: la etiqueta "conversational" y el soporte de ambos idiomas permiten usarlo en atencion al cliente o asistentes internos para mercados angloparlante y polaco.
- Sistemas de decision con requisitos de calibracion: en entornos donde una decision erronea tiene coste alto, la prediccion conformal permite fijar umbrales de confianza y derivar casos dudosos a revision humana.
- Investigacion sobre arquitecturas recurrentes: al ser un "looped-transformer" con MoE, sirve como banco de pruebas para estudiar el equilibrio entre profundidad efectiva, coste de inferencia y calidad, comparandolo con transformers apilados de tamano similar.
- Evaluacion de cuantizacion en modelos MoE: las 11 variantes GGUF publicadas permiten medir el impacto de la cuantizacion (de Q2_K a Q8_0) en un modelo MoE recurrente, algo util para decidir el compromiso calidad/memoria en despliegues reales.
- Prototipado rapido con llama.cpp u Ollama: al estar en GGUF, se puede integrar en pipelines locales sin infraestructura de servidor, util para pruebas de concepto de decision automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF y overhead de contexto/KV cache):
  - Q2_K (10,7 GB): ~11-12 GB de VRAM.
  - Q3_K_S (12,3 GB): ~13-14 GB.
  - Q4_K_S (15,6 GB) / Q4_K_M (16,9 GB): ~17-18 GB.
  - Q5_K_M (19,2 GB): ~20-21 GB.
  - Q6_K (22,7 GB): ~23-24 GB.
  - Q8_0 (27,0 GB): ~28 GB.
- GPU recomendadas: para Q8_0 o Q6_K, una A100 40GB, H100 o RTX 4090 (24 GB, justo para Q6_K); para Q4_K_M, una RTX 4090, RTX 3090 o A6000 (24-48 GB); para Q3_K_S o Q2_K, GPU de 16 GB como RTX 4080 o A4000.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones hasta Q6_K; en GPUs de 16 GB con Q3_K_S o Q2_K; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (safetensors) es compatible con transformers y, presumiblemente, con vLLM/TGI si la arquitectura esta soportada (no confirmado).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de tamano similar (~20-30B) con licencia permisiva y disponibilidad en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| basal-cortex-1.0-expert-edge | ~25,2B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Si (11 variantes) | Looped-transformer + MoE, typed-decisions, conformal |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Si | Transformer denso, referencia de la familia |
| Mistral Small 24B | 24B | 32K-128K segun version | Apache 2.0 | Si | Transformer denso, ampliamente soportado |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 (segun variante) | Si | Transformer denso, multilingue amplio |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos de tamano similar, lo que impide recomendarlo en produccion sin evaluacion propia.
- Informacion de entrenamiento no disponible: se desconocen datos, tokens, tecnicas de alineacion (RLHF/DPO) y posibles sesgos heredados.
- Idiomas limitados a ingles y polaco; no hay soporte declarado de castellano.
- Longitud de contexto no publicada: no se puede planificar su uso en tareas de contexto largo.
- Numero de parametros activos no disponible pese a ser MoE, lo que impide estimar con precision el coste real de inferencia.
- Las cuantizaciones son estaticas; no hay versiones imatrix/weighted de mradermacher, que suelen ofrecer mejor calidad a igual tamano.
- Q3_K_M esta marcada por el autor como "lower quality"; Q2_K y Q3_K_S implican perdida notable de calidad.
- Riesgo de alucinacion no evaluado; en tareas de decision con prediccion conformal, la calibracion declarada no esta verificada por terceros.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base podria heredar restricciones si deriva de Gemma 4 (etiqueta "gemma4"); conviene revisar los terminos del modelo base antes de uso comercial.
- Repositorio con 0 likes y creado/actualizado el mismo dia (13-12-2026): modelo muy reciente y sin validacion de la comunidad.
- Tamano del repo (182,9 GB) obliga a descargar variantes individuales, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basal-cortex-1.0-expert-edge-GGUF
- Modelo base: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#basal-cortex-1.0-expert-edge-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
