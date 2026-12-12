# AndrPixel/Jan-nano-128k-GGUF-mirror

## Resumen

Jan-nano-128k es un modelo de lenguaje de tipo transformer denso, con aproximadamente 4.022 millones de parametros, desarrollado por Menlo Research. Este repositorio concreto, publicado por el usuario AndrPixel, es un espejo no oficial (mirror) del fichero `jan-nano-128k-Q4_K_M.gguf` del repositorio original Menlo/Jan-nano-128k-gguf, copiado byte a byte sin modificaciones y con el SHA-256 verificado. No aporta pesos nuevos ni una publicacion oficial: es una copia de conveniencia destinada a pruebas de aplicaciones de servidores de IA locales.

El modelo base Jan-nano-128k esta disenado para conversacion y tareas de razonamiento con una ventana de contexto nominal de 128.000 tokens, segun indica su nombre. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. Su tamano de 4.000 millones de parametros lo situa en la categoria de modelos pequenos, aptos para inferencia en hardware de consumo.

La relevancia de este repositorio es limitada: al tratarse de un mirror de un unico fichero cuantizado en Q4_K_M, su utilidad practica depende del repositorio original. Para evaluar el modelo conviene consultar la model card oficial de Menlo, ya que este mirror no anade documentacion tecnica, benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no disponible el detalle exacto) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (segun nombre del modelo; no verificado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el mirror) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El repositorio es un mirror de un fichero GGUF cuantizado en Q4_K_M, por lo que no incluye pesos en precision completa ni documentacion del entrenamiento. El nombre del modelo sugiere una ventana de contexto de 128.000 tokens, pero no se detalla la tecnica empleada para extenderla (RoPE scaling, attention lineal u otras).

El mirror no aporta innovaciones tecnicas propias. Cualquier detalle sobre arquitectura, composicion del dataset o tecnicas de decodificacion debe consultarse en la model card del repositorio original Menlo/Jan-nano-128k-gguf.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y contexto largo: el nombre del modelo sugiere capacidad para manejar ventanas de hasta 128.000 tokens, util para documentos extensos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante APIs compatibles con el formato de endpoints habitual.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Pruebas de aplicaciones de servidor local de IA: el propio autor indica que el mirror sirve para testear la aplicacion "Moi server s IA"; es su uso declarado y el mas directo.
- Despliegue en hardware de consumo: con 4.000 millones de parametros en Q4_K_M, puede ejecutarse en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipos en portatiles con GPU dedicada.
- Procesamiento de documentos largos: si se confirma la ventana de 128.000 tokens, permitiria resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Asistentes conversacionales ligeros: su tamano reducido y licencia Apache 2.0 lo hacen apto para chatbots internos con requisitos de latencia bajos.
- Evaluacion comparativa de cuantizaciones: al ser un fichero Q4_K_M verificado por SHA-256, sirve como referencia reproducible en experimentos de calidad frente a otras cuantizaciones.
- Integracion en pipelines de CI para pruebas de inferencia: el formato GGUF y su reducido tamano facilitan incluirlo en entornos de test automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el fichero Q4_K_M (el repositorio ocupa 2,5 GB), mas overhead de contexto; con ventanas de 128.000 tokens la cache KV puede elevar el consumo de forma significativa.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; para contexto completo de 128k se recomienda al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 8 GB o mas para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (tag `endpoints_compatible`); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Jan-nano-128k (este mirror) | 4.022 M | 128k (segun nombre) | Apache 2.0 | GGUF Q4_K_M |
| Qwen2.5-3B | 3.090 M | 32k | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3.210 M | 128k | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini | 3.820 M | 128k | MIT | safetensors, GGUF |

Los datos de los modelos alternativos corresponden a sus fichas publicas habituales; el rendimiento comparativo en benchmarks no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un mirror no oficial: no lo publica el desarrollador del modelo y no debe citarse como fuente primaria.
- Solo incluye una cuantizacion (Q4_K_M); no hay pesos en FP16/BF16 ni otras variantes en este repositorio.
- No se documentan idiomas soportados, sesgos ni riesgos de alucinacion en la informacion disponible; deben verificarse en la model card original.
- La ventana de 128.000 tokens se deduce del nombre del modelo y no esta confirmada por documentacion tecnica en esta ficha.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero LICENSE del repositorio original en la revision indicada antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce su valor como referencia de calidad.
- Para produccion se recomienda usar el repositorio oficial Menlo/Jan-nano-128k-gguf en lugar de este mirror.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/AndrPixel/Jan-nano-128k-GGUF-mirror
- Repositorio original: https://huggingface.co/Menlo/Jan-nano-128k-gguf
- Revision referenciada: `128a8feab200a0426abb8bd64da1a861683815fe`
- SHA-256 del fichero: `78204c1789849875b2382fe10c73bc36e95ecffa6c45e5edc49548be9a79f367`
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
