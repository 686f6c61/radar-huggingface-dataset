# mradermacher/Katha-1.5B-GGUF

## Resumen

Katha-1.5B-GGUF es la version cuantizada en formato GGUF de Katha-1.5B, un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) desarrollado originalmente por RolBolSystems y cuantizado por mradermacher. La model card lo etiqueta como un modelo conversacional orientado a hinglish (mezcla de hindi e ingles), hindi e ingles, lo que lo situa en el nicho de los modelos pequenos especializados en conversacion bilingue hindi-ingles.

El modelo esta pensado para escenarios donde se necesita un LLM ligero capaz de mantener conversaciones en hindi, ingles y hinglish, y que pueda ejecutarse en hardware modesto gracias a las cuantizaciones GGUF disponibles (desde Q2_K de 0,8 GB hasta f16 de 3,2 GB). Su relevancia inmediata radica en que cubre un hueco poco atendido: los modelos conversacionales pequenos para el mercado hindi/ hinglish, donde la mayoria de opciones disponibles son modelos grandes y multilingues de proposito general.

La ficha se centra en la version GGUF publicada por mradermacher, que incluye 12 variantes de cuantizacion estaticas generadas a partir del modelo base RolBolSystems/Katha-1.5B y es compatible con endpoints de llama.cpp, Ollama y otras herramientas que consumen GGUF. No se dispone de informacion publica sobre arquitectura interna, contexto o licencia del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | Hindi (hi), ingles (en) y hinglish (segun tags de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |
| Tamano del repo | 14,2 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K: 0,8 GB |
| Cuantizacion recomendada | Q4_K_M (1,1 GB) o Q8_0 (1,7 GB) |
| Cuantizacion maxima calidad | f16: 3,2 GB |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, uso de GQA/MQA, etc.). Los metadatos del Hub confirman un total de 1.543.714.304 parametros y que el modelo se distribuye mediante la libreria transformers en safetensors, lo que indica un transformer convencional de decoder-only, pero no hay confirmacion explicita.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de hindi, ingles y hinglish), ni sobre procesos de alineacion como RLHF, DPO o SFT. La model card del repositorio GGUF no incluye informacion sobre innovaciones tecnicas del modelo base; unicamente documenta el proceso de cuantizacion estatico realizado por mradermacher con convert_type hf y quantize_version 2, sin quants ponderados por imatrix (el autor indica que estas variantes no estan disponibles en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en hindi, ingles y hinglish, segun los tags declarados (conversational, hinglish, hindi, english).
- Conversaciones multi-turno en el dominio conversacional general, sujeto a la ventana de contexto del modelo base, que no se ha publicado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de codigo y matematicas: no documentada en la informacion disponible.
- Capacidad de vision, audio u otras modalidades: no documentada; los tags no mencionan vision ni audio.
- Capacidad de modo pensamiento (thinking): no documentada.
- Compatibilidad con endpoints de inferencia GGUF (llama.cpp, Ollama y similares), segun el tag endpoints_compatible.

## Casos de uso

- Asistentes conversacionales en hindi e ingles para mercados de India y comunidades de habla hindi: el modelo esta etiquetado explicitamente como conversacional y bilingue, y su tamano de 1,5B permite desplegarlo en servidores modestos o incluso en local para atencion al cliente de bajo coste.
- Chatbots de soporte en hinglish para aplicaciones moviles: la cuantizacion Q4_K_M (1,1 GB) permite empaquetar el modelo en entornos con poca VRAM o memoria RAM, lo que encaja con despliegues en dispositivos o edge.
- Prototipado rapido de aplicaciones conversacionales en hindi sin depender de APIs externas: al estar en GGUF, se puede cargar con llama.cpp u Ollama en una estacion de trabajo y servir respuestas locales, lo que reduce latencia y dependencia de proveedores cloud.
- Generacion de respuestas en aplicaciones de mensajeria (por ejemplo, sugerencias de respuesta en hindi/ingles): el modelo puede integrarse como componente de autocompletado conversacional ligero en backends de mensajeria.
- Investigacion academica sobre modelos pequenos en lenguas con bajos recursos: el modelo sirve como caso de estudio de cuantizacion estatica y de rendimiento de modelos de 1,5B en hindi/hinglish, con todas las variantes GGUF publicadas para comparar tamano y calidad.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes (desde Q2_K hasta f16), es util para medir la perdida de calidad en tareas conversacionales bilingues frente al peso de cada cuantizacion.
- Despliegue en entornos con restricciones de memoria (Raspberry Pi, mini-PC, contenedores sin GPU): las cuantizaciones Q2_K (0,8 GB) y Q3_K_S (0,9 GB) permiten ejecutarlo en memoria de un solo digito de GB, aunque con calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB y 2 GB para cuantizaciones Q4_K_M/Q5_K_M/Q8_0, aproximadamente 2 GB para Q6_K y alrededor de 3 GB para f16 (mas overhead de contexto KV-cache, no cuantificado en la fuente).
- GPU recomendadas: no se especifican en la fuente; por tamano, cualquier GPU consumer moderna (RTX 3060 6 GB o superior) puede ejecutar hasta la variante f16 con holgura; en GPU de datacenter (A100, H100) basta con una fraccion de calculo y no aporta ventaja frente a GPUs pequenas.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas de VRAM para Q4_K_M en adelante; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en iGPU o en CPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (endpoints_compatible es un tag del repo); el modelo base en transformers/safetensors tambien puede servirse con vLLM o TGI, aunque no se documenta en la fuente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales observables.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Katha-1.5B-GGUF (este modelo) | 1,54B | no disponible | hi, en, hinglish | no disponible | Hugging Face, 12 cuantizaciones GGUF |
| RolBolSystems/Katha-1.5B (base) | 1,54B | no disponible | hi, en, hinglish | no disponible | Hugging Face (safetensors) |
| Alternativas de 1,5B multilingues (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1,5B / 1,2B | 32K–128K segun modelo | decenas de idiomas | Apache 2.0 / Llama Community | Hugging Face, GGUF, Ollama |
| Alternativas especializadas en hindi/ hinglish | no disponible | no disponible | hi, en, hinglish | no disponible | no disponible |

Nota: los datos de modelos alternativos no provienen de la informacion proporcionada para esta ficha y se indican solo como referencia generica de categoria; deben verificarse en las fuentes oficiales correspondientes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos de dominio hindi/ingles, puede presentar sesgos propios de la distribucion del corpus, no verificables sin documentacion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas, por lo que no se recomienda su uso en tareas criticas sin validacion humana.
- Limitaciones de contexto o idioma: la longitud de contexto no se ha publicado; el modelo esta orientado a hindi, ingles y hinglish, por lo que su rendimiento en otras lenguas (incluido el castellano) es incierto y no esta documentado.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; antes de un uso comercial es imprescindible consultar la licencia del modelo base RolBolSystems/Katha-1.5B.
- Calidad de las cuantizaciones: las cuantizaciones Q2_K y Q3_K_S/M/L reducen la calidad; el autor recomienda Q4_K_S/Q4_K_M como rapidas y Q8_0 como mejor calidad. La variante Q3_K_M aparece marcada como "lower quality" en la tabla del autor.
- Ausencia de quants ponderados por imatrix: el autor indica que no estan disponibles en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones de baja precision frente a alternativas con imatrix.
- Compatibilidad: al tratarse de un derivado cuantizado, cualquier limitacion del modelo base se hereda; el repo no documenta plantilla de chat ni tokens especiales, por lo que la integracion conversacional requiere consultar la model card del modelo base.
- Caveat de produccion: no se documentan evaluaciones de seguridad, filtros de contenido ni robustez frente a prompts adversarios.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Katha-1.5B-GGUF
- Modelo base: https://huggingface.co/RolBolSystems/Katha-1.5B
- Pagina de descarga rapida del autor: https://hf.tst.eu/model#Katha-1.5B-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
