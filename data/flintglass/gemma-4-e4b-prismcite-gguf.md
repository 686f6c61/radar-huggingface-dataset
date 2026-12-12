# flintglass/Gemma-4-E4B-PrismCite-GGUF

## Resumen

Flintglass Gemma-4-E4B-PrismCite-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismCite, un ajuste fino de google/gemma-4-e4b-it orientado especificamente a generacion aumentada por recuperacion (RAG) con citacion verificable, deteccion de conflictos entre fuentes y abstención controlada. Lo desarrolla Flintglass Labs y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio contiene tres cuantizaciones verificadas para llama.cpp: Q4_K_M, Q5_K_M y Q8_0.

El modelo resuelve un problema concreto en pipelines RAG: los LLM generalistas tienden a citar fuentes inexistentes (phantom citations), a ignorar contradicciones entre documentos recuperados y a responder cuando deberian abstenerse por falta de evidencia. PrismCite se entrena sobre el corpus sintetico flintglass/PrismCite-Hard-Corpus para corregir estos comportamientos, con un enfasis explicito en la salida JSON valida y en la fidelidad de las citas.

El modelo base del que deriva declara 7.463.013.674 parametros en safetensors, aunque la nomenclatura E4B de la familia Gemma sugiere una arquitectura con parametros efectivos reducidos respecto al total. La longitud de contexto, el numero de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible. El repositorio GGUF ocupa 19,0 GB en total, sumando las tres cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-4-e4b-it (detalles internos no disponibles) |
| Parametros totales | 7.463.013.674 (safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del repositorio | 19,0 GB |
| Modelo base | flintglass/Gemma-4-E4B-PrismCite (a su vez ajuste de google/gemma-4-e4b-it) |
| Dataset de entrenamiento | flintglass/PrismCite-Hard-Corpus |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-12 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en google/gemma-4-e4b-it y de la nomenclatura E4B de la familia Gemma. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora innovaciones como decodificacion especulativa o atencion lineal. Tampoco se indica el volumen de tokens de entrenamiento ni la composicion del dataset mas alla de su identificador.

El ajuste fino se realizo sobre flintglass/PrismCite-Hard-Corpus, un corpus sintetico estructurado en cinco dominios disjuntos con 600 escenarios de evaluacion en su split hard_test. El objetivo de entrenamiento esta orientado a tres tareas acopladas: emitir citas correctas a los pasajes recuperados, detectar y senalar conflictos entre fuentes contradictorias, y abstenerse cuando la evidencia no permite responder. La evaluacion publicada se realizo sobre el modelo BF16 fusionado antes de la cuantizacion, con decodificacion greedy identica (do_sample=False, max_new_tokens=768) para el modelo base y el ajustado.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de formato JSON estructurado.
- Citacion verificable: asocia cada afirmacion a los pasajes de contexto recuperados y reduce las citas fantasma.
- Deteccion de conflictos: identifica contradicciones entre documentos de entrada y las reporta de forma explicita.
- Abstención controlada: declina responder cuando la evidencia recuperada es insuficiente.
- Razonamiento multi-paso sobre contexto documental en escenarios RAG.
- Salida JSON valida en el 100% de los casos evaluados del corpus PrismCite-Hard.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistentes de documentacion tecnica con trazabilidad: el modelo responde preguntas sobre manuales internos citando el pasaje exacto de origen, lo que permite auditar cada afirmacion en entornos de compliance.
- Verificacion de hechos en agregadores de noticias: al recibir varios articulos sobre un mismo evento, detecta contradicciones entre fuentes y las marca en la salida JSON para revision editorial.
- Busqueda empresarial sobre bases de conocimiento: integrado en un pipeline RAG, se abstiene cuando ningun documento recuperado cubre la consulta, evitando respuestas inventadas en atencion interna.
- Analisis de contratos y documentacion legal: compara clausulas de multiples versiones de un documento y senala discrepancias, con citas al articulo concreto.
- Soporte al cliente con base de conocimiento acotada: el modelo solo responde con base en articulos recuperados y escala al humano cuando la evidencia es insuficiente, reduciendo alucinaciones en produccion.
- Evaluacion automatizada de sistemas RAG: sirve como juez que verifica si una respuesta generada por otro modelo esta respaldada por el contexto recuperado y detecta citas invalidas.
- Investigacion academica asistida: resume literatura recuperada indicando que afirmaciones provienen de que paper y donde hay desacuerdos entre estudios.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo BF16 fusionado (antes de cuantizar), con decodificacion greedy identica y n = 600 escenarios del split hard_test de flintglass/PrismCite-Hard-Corpus.

| Modelo | Modo de evaluacion | Composite | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | Greedy identico (max=768) | 65,98% | 82,93% | 90,52% | 6,45% | 16,00% | 88,00% | 90,33% | 180,2 |
| flintglass/Gemma-4-E4B-PrismCite | Greedy identico (max=768) | 96,12% | 98,68% | 100,00% | 89,13% | 3,33% | 99,83% | 100,00% | 132,6 |
| Delta vs base | — | +30,14 pts | +15,75 pts | +9,48 pts | +82,68 pts | -12,67 pts | +11,83 pts | +9,67 pts | -47,6 (-26,4%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 4,5-5 GB para los pesos, mas overhead de contexto KV; con contexto moderado cabe en GPUs de 8 GB.
- VRAM estimada para Q5_K_M: aproximadamente 5,5-6 GB de pesos; recomendable GPU de 8-12 GB.
- VRAM estimada para Q8_0: en torno a 8 GB de pesos; requiere GPU de 12 GB o superior para contexto amplio.
- BF16 del modelo base: aproximadamente 15 GB de pesos; requiere A100 40 GB, H100 o RTX 4090 24 GB con cuantizacion parcial.
- GPUs consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con las cuantizaciones Q4_K_M y Q5_K_M.
- Despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base BF16 admite vLLM y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismCite-GGUF | 7.463.013.674 | no disponible | RAG con citacion, deteccion de conflictos y abstención | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it | mismo tamano base | no disponible | LLM generalista conversacional | licencia Gemma (no disponible en detalle) | pesos oficiales |
| Modelos RAG especializados de tamano 7-8B | 7-8B tipico | variable | RAG generico sin modulo de conflicto | variable | variable |

La comparativa con alternativas especializadas en citacion y abstención no esta disponible en la informacion proporcionada; el unico contraste documentado es frente al modelo base google/gemma-4-e4b-it, donde PrismCite mejora el composite en 30,14 puntos y el Conflict F1 en 82,68 puntos.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano u otros idiomas no esta validado.
- El entrenamiento se realizo sobre un corpus sintetico de cinco dominios; el comportamiento en dominios reales fuera de esa distribucion puede degradarse.
- Los benchmarks publicados corresponden al modelo BF16 fusionado, no a las cuantizaciones GGUF; el rendimiento tras cuantizar puede diferir, especialmente en Q4_K_M.
- La deteccion de conflictos se evalua con un F1 del 89,13%, lo que implica falsos negativos y positivos en produccion; conviene revisar las salidas en escenarios criticos.
- Riesgo de alucinacion residual: aunque las citas fantasma bajan al 3,33%, no desaparecen.
- No se documenta soporte de tool calling ni de agentes multi-paso con herramientas externas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de la familia Gemma; conviene verificar las condiciones de la licencia original de google/gemma-4-e4b-it antes de desplegar en produccion.
- No se especifica la longitud de contexto soportada, lo que impide planificar pipelines con documentos largos sin pruebas previas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCite-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCite
- Dataset de entrenamiento y evaluacion: flintglass/PrismCite-Hard-Corpus (referenciado en la model card; URL no proporcionada)
- Modelo original google/gemma-4-e4b-it (referenciado; URL no proporcionada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
