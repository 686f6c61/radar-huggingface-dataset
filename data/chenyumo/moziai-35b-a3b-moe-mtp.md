# chenyumo/moziAI-35B-A3B-MOE-MTP

## Resumen

MoziAier-35B V4.0 es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B, un Mixture of Experts de Alibaba Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, distribuidos en 256 expertos. La publica el usuario chenyumo bajo la marca MoziAier y su aportacion principal es doble: una cuantizacion hibrida por capas (guiada por calibracion imatrix) que reduce el modelo a un unico fichero GGUF de 24,68 GiB, y una capa de protocolo insertada en la plantilla de chat que anade razonamiento en siete dimensiones, descomposicion de tareas, recuperacion activa y autocorreccion en bucle.

El modelo resuelve el problema de desplegar un MoE de clase 35B en una sola GPU de consumo. Segun la model card, el fichero carga con unos 16,5 GiB de VRAM y deja el resto de pesos en memoria del sistema, de modo que una GPU de 20 GB puede operar con contexto de 500K a plena velocidad. El modelo base soporta de forma nativa 1M de tokens, con 256K configurados por defecto y 512K medidos en pruebas del autor.

La relevancia actual esta en la combinacion de tres factores poco habituales en un mismo artefacto: ventana de contexto muy larga, capacidades multimodales (incluye proyector de vision) y un protocolo de razonamiento listo para usar sin necesidad de flags de plantilla. La licencia declarada es "other", pero el autor afirma que tanto el modelo base (Apache-2.0) como esta build son libres para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 256 expertos; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors); la model card declara 35B totales, discrepancia no aclarada por el autor |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | 1M nativo en el base; 256K por defecto; 512K medido; 500K-1M con 32 GB combinados de VRAM y RAM |
| Tipos de cuantizacion | Cuantizacion hibrida por capas (MoziSmartBit) guiada por imatrix; KV cache en q4_0; fichero GGUF unico de 24,68 GiB |
| Idiomas soportados | Ingles y chino (segun tags y model card); cobertura multilingue adicional heredada del base, no evaluada por el autor |
| Licencia | other (el autor declara uso comercial libre, con atribucion y conservacion de la model card) |
| Formato de pesos | GGUF (libreria llama-cpp); el base esta en safetensors |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts construido sobre Qwen4-35B-A3B: 256 expertos con 3B de parametros activos por token, lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. Incluye un proyector de vision que habilita entrada image-text-to-text, y soporte de MTP (Multi-Token Prediction), que el autor integra en el GGUF principal como decodificacion especulativa activada por defecto.

El autor no entrena pesos: los pesos son PTQ (post-training quantization) puros. La innovacion propia esta en dos capas. La primera es la cuantizacion hibrida por capas, que asigna distinta precision a tensores segun su sensibilidad, calibrada con imatrix, y que es lo que permite meter el modelo en un solo fichero de 24,68 GiB. La segunda es el protocolo de tres niveles escrito en la plantilla de chat: clasificacion de la pregunta por complejidad (una dimension para preguntas simples, 3-5 para analiticas, las siete completas para tareas complejas), descomposicion de tareas multi-etapa, declaracion de intencion de recuperacion para preguntas sensibles al tiempo y bucle de autocorreccion ejecutar-evaluar-ajustar-verificar. El autor es explicito en que este comportamiento proviene de la plantilla y no de entrenamiento sobre los pesos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el base.

## Capacidades

- Generacion de texto y razonamiento con protocolo de tres niveles embebido en la plantilla de chat.
- Razonamiento en siete dimensiones para tareas complejas: comprender intencion, recuperar informacion, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, y verificacion cruzada.
- Descomposicion de tareas multi-etapa y multi-sistema en pasos ejecutables.
- Recuperacion activa: ante preguntas que requieren datos actuales, el modelo declara intencion de busqueda y formula una consulta en lugar de responder desde el entrenamiento.
- Autocorreccion en bucle con marcador de finalizacion por ronda.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector de vision incluido.
- Decodificacion especulativa MTP integrada y activa por defecto en el GGUF principal.
- Contexto largo operativo: 256K por defecto, 512K medido, hasta 1M nativo.
- Soporte de ingles y chino; cobertura multilingue adicional no evaluada por el autor.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni uso como agente autonomo mas alla del bucle de autocorreccion descrito.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 256K-512K de contexto cabe un arbol de codigo o un corpus documental completo en una sola pasada, util para auditorias, resumenes tecnicos y busqueda semantica dentro del propio contexto.
- Asistencia sobre normativa y contratos largos: la ventana de contexto permite cargar reglamentos o pliegos completos y hacer preguntas cruzadas sin trocear el documento, con el protocolo de siete dimensiones aportando estructura en el analisis de riesgo.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 20 GB de VRAM con derrame a RAM del sistema, es viable en un equipo de desarrollo con una RTX 4090 o similar, sin cluster ni servicios en la nube.
- Procesamiento de documentos escaneados y capturas: el proyector de vision permite extraer y razonar sobre contenido de imagenes combinado con texto, por ejemplo en digitalizacion de formularios o revision de diagramas.
- Investigacion y prototipado de agentes con recuperacion: la capacidad de declarar intencion de recuperacion y formular consultas encaja en pipelines RAG donde el modelo decide cuando necesita informacion externa.
- Tareas de sintesis larga con autocorreccion: generacion de informes o planes por etapas donde el bucle ejecutar-evaluar-ajustar-verificar reduce la necesidad de revision manual intermedia.
- Escenarios con requisitos de soberania del dato: al ejecutarse en local con licencia declarada libre para uso comercial, permite tratar informacion sensible sin enviarla a APIs externas.

## Benchmarks y rendimiento

La model card reporta un 92% de acierto en un conjunto propio de 120 preguntas disenado para evaluar el protocolo de tres niveles. No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, por lo que no se pueden presentar comparaciones numericas fiables.

| Metrica | Resultado | Contexto |
|---|---|---|
| Protocolo de tres niveles (set propio de 120 preguntas) | 92% | Evaluacion interna del autor, no reproducible externamente con los datos dados |
| Contexto medido | 512K tokens (`n_ctx_slot = 524288`) | Asignacion completa sin OOM, segun el autor |
| VRAM a 256K | 16,49-16,64 GiB | Medicion del autor |
| VRAM a 512K | 17,99 GiB instantaneos | Demanda total estimada ~30 GiB (modelo + KV cache) |
| MMLU, HumanEval, GSM8K y otros | No disponible | No publicados en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB con contexto de 256K; 17,99 GiB instantaneos con 512K (demanda total ~30 GiB contando modelo y KV cache, con derrame a RAM del sistema).
- GPU recomendadas: una GPU de 20 GB es el minimo practico segun el autor; 32 GB o mas da margen pero no es requisito. Por clase de memoria, encajan RTX 4090 (24 GB), RTX 5090 si esta disponible, A100 40/80 GB, H100 y L40S.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB o mas con derrame controlado a memoria del sistema; el autor cita explicitamente 20 GB como objetivo de diseno.
- Opciones de despliegue: llama.cpp (libreria declarada), y por extension los runners compatibles con GGUF como Ollama o LM Studio; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible. El autor afirma velocidad plena con 500K de contexto en 20 GB de VRAM, pero sin numeros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MoziAier-35B V4.0 (esta ficha) | 35B (56,4B en safetensors) | 3B | 256K por defecto, 512K medido, 1M nativo | other (uso comercial declarado) | GGUF | Protocolo de razonamiento embebido, vision, MTP |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | safetensors | Sin cuantizacion ni protocolo; requiere conversion para uso local |
| MoE de clase 30-40B con cuantizacion GGUF generica | variable | variable | variable | segun base | GGUF | Cuantizacion uniforme habitual; sin capa de protocolo ni MTP integrado |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; los datos de rendimiento del base Qwen4-35B-A3B frente a otros MoE no se incluyen en la model card.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 35B totales, mientras que el dato de safetensors del repositorio indica 56.376.690.560 parametros. El autor no explica la diferencia; conviene verificar antes de dimensionar infraestructura.
- El protocolo de razonamiento no esta entrenado en los pesos: depende por completo de la plantilla de chat. Si se usa una plantilla distinta o se trunca, el comportamiento documentado desaparece.
- El 92% de acierto del protocolo proviene de un conjunto de evaluacion propio del autor, no de un benchmark publico ni reproducible de forma independiente.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones de fidelidad; el modo de recuperacion activa mitiga preguntas sensibles al tiempo solo si el entorno ejecuta la busqueda declarada.
- Cobertura de idiomas limitada a ingles y chino segun los tags; el rendimiento en castellano no ha sido evaluado por el autor.
- Licencia "other": aunque el autor afirma uso comercial libre y atribucion al base Apache-2.0, los terminos exactos no son una licencia estandar verificable; conviene revisar el texto completo antes de integrar en producto.
- El contexto de 1M es el techo nativo del base y no ha sido probado por el autor; 512K es el maximo medido.
- El rendimiento depende del derrame a RAM del sistema: en equipos con poca memoria o ancho de banda limitado, la velocidad caera respecto a las cifras del autor.
- No se documentan evaluaciones de sesgo, seguridad ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model card en espanol referenciada por el autor: V4.0/README.es.md (dentro del repositorio de Hugging Face)
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales.
