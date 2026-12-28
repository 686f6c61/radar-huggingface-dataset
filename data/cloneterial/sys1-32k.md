# CloneTerial/sys1-32k

## Resumen

`sys1-32k` es un modelo encoder bidireccional de 138,5 millones de parámetros desarrollado por CloneTerial como fino-ajuste de `Alibaba-NLP/gte-multilingual-base`. Su vocabulario se podó de 250.048 a 32.768 tokens y se entrenó como "reflejo local de System 1": una capa rápida y no autoregresiva que decide si una petición se ejecuta localmente, se busca en web o se escala a un LLM mayor (System 2). No es un generador de texto: es un modelo de extracción de características orientado a enrutado semántico y extracción de spans.

La propuesta técnica es inusual porque combina el enrutado (clasificación a tres vías) y la extracción verbatim de argumentos en una misma pasada compartida, devolviendo llamadas de herramienta ejecutables (`tool + args`) mediante offsets de caracteres sobre el prompt. Eso evita la alucinación a nivel de carácter típica de los LLM autoregresivos en JSON y, a la vez, va más allá de los routers de clasificación puros, que solo devuelven una etiqueta y requieren otro modelo para parsear parámetros.

Es relevante para despliegues de agentes locales en hardware de consumo: según el autor, ejecuta el bucle completo `retrieve -> route -> argument extraction` en 52–86 ms sobre una GTX 1660 Super (6 GB de VRAM, 576,7 MB de consumo) y usa un gate conformal selectivo para abstenerse y escalar cuando la confianza es insuficiente. Es un prototipo con 58 descargas y sin verificación independiente de sus métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (base GTE, 12 capas, D = 768, RoPE) con cabezas múltiples: Pass-1 MRL-128, Pass-2A cross-encoder rerank, router evidencial (K = 3) y span-pointer biaffine universal |
| Parametros totales | 138.497.280 (138,5 M; podado desde 305,37 M eliminando 166,87 M de parámetros de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.000 tokens (nombre del modelo); el modelo base declara 8K de contexto nativo |
| Tipos de cuantizacion | No disponible de forma explícita; se menciona representación MRL-128 en INT8 |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con librería transformers y PyTorch (arquitectura GTE) |

## Arquitectura y entrenamiento

El modelo parte de `Alibaba-NLP/gte-multilingual-base`, un encoder bidireccional de 12 capas con dimensión oculta de 768, embeddings rotatorios (RoPE) y ~305 millones de parámetros, de los cuales la mayor parte correspondía al vocabulario multilingüe de 250.048 tokens. CloneTerial podó el vocabulario a 32.768 tokens mediante un `tokenizer.json` Unigram canónico, con lo que la matriz de embeddings se reduce drásticamente y el resultado queda en 138,5 M de parámetros. Sobre esa base se añadieron varias cabezas de inferencia que comparten backbone: una pasada 1 de embeddings Matryoshka (MRL-128), una pasada 2A de reordenamiento cross-encoder, un router evidencial con tres clases (probablemente LOCAL_EXEC, WEB_SEARCH_FIRST y ESCALATE_SYS2, según los ejemplos de la model card) basado en aprendizaje profundo evidencial con distribución de Dirichlet, y un cabezal de extracción de spans tipo span-pointer biaffine que devuelve offsets de carácter exactos para construir los argumentos.

El entrenamiento combinó datos de Wikipedia (wikimedia/wikipedia), llamadas a funciones (Salesforce/xlam-function-calling-60k), trazas de agentes (AmazonScience/massive-agents), preguntas y respuestas web (PaDaS-Lab/webfaq-v2) y etiquetado de entidades (unimelb-nlp/wikiann). La model card no detalla el número total de tokens ni la composición exacta de mezclas, ni si se aplicó RLHF o DPO; al tratarse de un encoder no autoregresivo, esas técnicas no encajan con el paradigma de entrenamiento. Las innovaciones destacadas son el MRL-128 en INT8, la pasada compartida de extracción evidencial, un gate conformal selectivo de tipo split para abstenerse con garantía estadística, y el span-pointer biaffine universal que permite dar de alta herramientas nuevas en tiempo de inferencia (`engine.add_tool(...)`) sin reentrenar.

## Capacidades

- Enrutado semántico a tres vías de peticiones hacia ejecución local, búsqueda web previa o escalado a un LLM de mayor tamaño.
- Extracción verbatim de argumentos de herramientas mediante offsets exactos sobre el prompt, preservando rutas con barras mixtas `\` y `/`, URLs, direcciones IP, números y flags de CLI sin errores de carácter.
- Generación de llamadas de herramienta ejecutables (`tool + args`) en una sola pasada compartida, en lugar de solo etiquetas de sí/no o selección de herramienta.
- Incorporación de herramientas o workflows MCP nuevos en cero-shot pasando descripciones en texto plano (`engine.add_tool`), sin reentrenamiento ni índices de clase fijos.
- Rechazo y escalado controlados mediante gate conformal selectivo (split conformal) para consultas inciertas, peticiones generativas o trampas adversariales basadas en palabras clave.
- Clasificación de la incertidumbre con cabezal evidencial (Dirichlet, K = 3).
- Multilingüismo limitado a indonesio e inglés, incluidos los casos con mezcla de ambos.
- No tiene generación de texto libre, visión, audio ni modo de razonamiento extendido: es un modelo `feature-extraction`.

## Casos de uso

- Enrutado de peticiones de usuario en un agente local: el modelo decide si la orden debe ejecutarse con una herramienta local, si conviene hacer búsqueda web previa o si hay que delegar en un LLM grande; así se evita cargar el LLM para órdenes simples y se reduce la latencia de extremo a extremo.
- Ejecución segura de comandos del sistema con argumentos verbatim: peticiones como mover archivos locales o lanzar `ping` a una IP se convierten directamente en una llamada `tool + args` con offsets exactos, sin la alucinación JSON típica de un generador autoregresivo.
- Asistente de escritorio orientado a privacidad: dado que cabe en 576,7 MB de VRAM y vuelve a reposo en ~17 W en 3 segundos, puede mantener un servicio de reflejo local en una máquina de consumo donde el modelo System 2 solo se invoca ocasionalmente.
- Incorporación rápida de herramientas MCP sin reentrenar: cualquier tool nueva descrita en texto plano queda disponible de inmediato para enrutado y extracción, útil en entornos de plugins o workflows cambiantes.
- Automatización de scripting en CLI o administración de servidores: el modelo puede traducir instrucciones en lenguaje natural a comandos con parámetros extraídos literalmente (flags, rutas, IPs), reduciendo errores por reescritura de cadenas.
- Filtrado previo y guardarraíl de seguridad: gracias al gate conformal selectivo, las peticiones ambiguas o trampas adversariales con palabras clave se rechazan y se envían a un camino seguro, lo que sirve como primera barrera antes de ejecutar comandos.
- Atención en indonesio e inglés en interfaces mixtas: las interacciones mixtas id/en, habituales en entornos urbanos sudasiáticos y en soporte técnico regional, quedan dentro de los idiomas declarados del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false` en el model-index):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Enrutado semantico de herramientas a 3 vias | sys1-32k Multi-Task Dev Split (`dev`) | Routing Accuracy | 99,71 |
| Enrutado semantico de herramientas a 3 vias | sys1-32k Multi-Task Dev Split (`dev`) | False LOCAL_EXEC Rate | 0,0 |
| Extraccion de spans biaffine zero-shot | sys1-32k Expanded Spans (Seen + Unseen), split `eval_spans` | Span F1 (All) | 93,07 |
| Extraccion de spans biaffine zero-shot | sys1-32k Expanded Spans (Seen + Unseen), split `eval_spans` | Span F1 (Unseen Zero-Shot Tools) | 91,69 |
| Conjunto golden aislado de 48 semillas (gated) | sys1-32k Golden Set (ID/ID-EN), split `test` | Gated Routing Accuracy | 91,67 |

No se ofrecen resultados frente a terceros (MMLU, HumanEval, GSM8K y similares no aparecen); el modelo no es generativo y solo se publican métricas propias en ficheros JSON del repositorio (`eval/fase1_eval_report.json`).

## Requisitos de hardware

- VRAM en inferencia según el autor: 576,7 MB en GTX 1660 Super (6 GB) para el flujo completo.
- Cabe en GPUs de consumo modestas: el autor cita GTX 1660 Super (TU116), y los 138,5 M de parámetros hacen que entre holgadamente en RTX 3050, RTX 3060, RTX 4060 y similares, e incluso en GPUs de 4 GB.
- Latencia: 52–86 ms por petición en GTX 1660 Super, con retorno a estado P8 (~17 W) en menos de 3 segundos.
- Throughput estimado: no disponible; la model card no incluye números de peticiones por segundo.
- Opciones de despliegue: el modelo se sirve con `transformers` (carga safetensors + PyTorch); las cabezas adicionales y el motor de enrutado se describen como parte del propio código del repositorio (`engine.add_tool(...)`, JSON de evaluación). No se menciona soporte oficial en vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder no autoregresivo con cabezales personalizados, esos runtimes habituales no aplican directamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Idiomas | Licencia |
|---|---|---|---|---|---|
| CloneTerial/sys1-32k | 138,5 M | 32k | Ruteo + extraccion de argumentos | id, en | Apache-2.0 |
| Alibaba-NLP/gte-multilingual-base | 305,37 M | 8k | Embedding multilingue | Multilingue | Apache-2.0 (segun su model card) |
| Routers de clasificacion basados en BERT (p. ej. modelos de tool routing de tipo encoder) | 100–300 M | 512–4k | Solo etiqueta de herramienta | Depende del modelo | Variable |

La model card no compara con alternativas concretas y no publica tablas frente a terceros; por tanto, la unica referencia publicada es el modelo base `gte-multilingual-base` del que procede. No hay otros modelos del mismo autor ni comparativas verificadas en la informacion disponible.

## Limitaciones y advertencias

- Es un prototipo en fase 1 (`fase1_eval_report.json`), con 58 descargas, 0 likes y métricas sin verificación independiente; conviene tratar los números declarados con cautela.
- Modelo no generativo: no responde preguntas abiertas ni genera texto libre; solo clasifica y extrae spans. Usarlo en tareas fuera de su dominio produce salidas sin sentido.
- Cobertura de idiomas limitada a indonesio e inglés; fuera de esos idiomas la extraccion de spans y el ruteo no tienen garantias.
- Confianza calibrada (gate conformal selectivo): la precisión cae al 91,67% en el conjunto golden aislado, y el modelo puede abstenerse con frecuencia en consultas ambiguas, lo que traslada la carga al modelo System 2.
- Riesgos de sesgo derivados de los datasets de entrenamiento (Wikipedia, XLAM, WebFAQ, WikiANN) y de la poda de vocabulario, que elimina cobertura de idiomas y caracteres poco frecuentes.
- El cero-shot con herramientas nuevas solo es fiable para comandos de un único intento y cuando los argumentos aparecen literalmente en el prompt; el propio autor acota esta capacidad.
- Licencia Apache-2.0: permite uso comercial con atribuciones y sin garantías; conviene revisar los términos de los datasets de entrenamiento (Salesforce/xlam, AmazonScience/massive-agents, PaDaS-Lab/webfaq-v2) si se redistribuye el modelo.
- Al ser un modelo de `feature-extraction` con cabezales personalizados, su compatibilidad con pipelines estándar de `transformers` puede ser parcial y requerir código del repositorio.
- No se publican restricciones de seguridad adicionales; las advertencias sobre trampas adversariales provienen de pruebas propias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/CloneTerial/sys1-32k
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Informe de evaluacion citado: https://huggingface.co/CloneTerial/sys1-32k/blob/main/eval/fase1_eval_report.json
- Nota tecnica referenciada en la model card: `docs/TECHNICAL_NOTE.md` (dentro del repositorio de Hugging Face)
- README en indonesio referenciado: `./README.id.md` (dentro del repositorio de Hugging Face)
- Repositorio de codigo del autor, papers o demos adicionales: no disponibles en la informacion proporcionada.
