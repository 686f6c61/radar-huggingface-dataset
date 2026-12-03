# abacusai/Smaug-Humanizer-Dial-GGUF

## Resumen

Smaug-Humanizer-Dial-GGUF es la distribucion en formato GGUF del modelo Smaug-Humanizer-Dial, desarrollado por Abacus.AI. Se trata de un modelo especializado en reescritura de texto: toma texto generado por IA y lo reformula para que suene como escrito por una persona, preservando los hechos originales. El modelo base es Qwen3.5-9B, sobre el que se ha aplicado un mecanismo denominado DIAL, un conjunto reducido de niveles de activacion por unidad entrenados con el modelo congelado. La fuerza del DIAL se ha fusionado en los pesos a su valor por defecto de 1,5.

Este repositorio contiene unicamente los artefactos cuantizados para su uso con llama.cpp, Ollama y LM Studio, en siete tamanos que van desde IQ3_M hasta Q8_0, ademas del proyector de vision. La relevancia practica del modelo reside en su tarea concreta: la humanizacion de texto, util para pipelines de contenido donde se quiere evitar el estilo reconocible de los modelos generativos sin perder fidelidad factual.

El modelo cuenta con aproximadamente 8.953 millones de parametros, licencia Apache 2.0 y soporte exclusivo del idioma ingles. Los archivos fueron construidos con llama.cpp (commit 71a6a11) a partir de los pesos BF16, usando una importance matrix derivada del dataset de calibracion de bartowski.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con modulo DIAL de activaciones por unidad |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q8_0 (y otras variantes intermedias listadas en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 de origen; dial.safetensors de 1,5 MB para servir con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros. Sobre esa base se aplica DIAL, un mecanismo que introduce un conjunto pequeno de niveles de activacion por unidad entrenados manteniendo congelados los pesos del modelo base. Esto permite ajustar la intensidad de la humanizacion en tiempo de inferencia: el valor por defecto es 1,5, con 1,25 para reescrituras mas fieles a los hechos y 1,75 para resultados mas humanos. En esta distribucion GGUF el DIAL esta fusionado en los pesos a fuerza 1,5; para seleccionar la intensidad por peticion hay que servir el archivo `dial.safetensors` sobre Qwen3.5-9B con el plugin de vLLM documentado en la model card principal.

La cuantizacion se realizo con llama.cpp a partir de los pesos BF16, empleando una importance matrix (`imatrix.gguf`, incluida en el repo) generada con el texto de calibracion `calibration_datav3` de bartowski. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para la tarea de humanizacion. El modelo conserva el proyector de vision, por lo que mantiene capacidad multimodal en los archivos que lo incluyen.

## Capacidades

- Reescritura de texto generado por IA para que suene humano, preservando los hechos.
- Ajuste de intensidad de humanizacion mediante el parametro DIAL (1,25 a 1,75) en la version servida con vLLM.
- Generacion de texto general y respuesta a preguntas directas (verificado en llama-server segun la model card).
- Procesamiento de imagenes mediante el proyector de vision incluido.
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints estandar de text-generation.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles.

## Casos de uso

- Humanizacion de contenido editorial: el modelo reescribe borradores generados por IA para publicaciones de blog o marketing, manteniendo los datos y afirmaciones originales y reduciendo el estilo reconocible de los generadores.
- Limpieza de respuestas en atencion al cliente: se puede insertar como capa final en un pipeline donde un LLM genera la respuesta y Smaug-Humanizer-Dial la reformula con tono natural antes de enviarla al usuario.
- Generacion de resenas y descripciones de producto: reescritura de fichas generadas automaticamente para que resulten mas naturales en tiendas online, con cuantizaciones IQ4_XS o superiores para preservar calidad.
- Preparacion de material docente: reformulacion de apuntes o resumenes generados por IA para que su lectura resulte mas cercana, ejecutando el modelo en local con Ollama o LM Studio.
- Despliegue en equipos modestos: la cuantizacion IQ3_M (4,4 GB) permite ejecutar la humanizacion en GPUs de 6 GB, util para prototipos y entornos de desarrollo sin infraestructura dedicada.
- Procesamiento por lotes de corpus: reescritura masiva de textos sinteticos en pipelines offline con llama.cpp, donde la licencia Apache 2.0 facilita su integracion en productos comerciales.
- Analisis de imagenes con reescritura: gracias al proyector de vision, se puede describir una imagen y generar una narracion con estilo humano en un solo paso.

## Benchmarks y rendimiento

La model card del repositorio GGUF publica metricas de divergencia de cuantizacion (KLD) respecto a los pesos BF16, no benchmarks de tareas:

| Cuantizacion | Tamano | KLD medio | KLD 99% | Mismo token top-1 |
|---|---|---|---|---|
| IQ3_M | 4,4 GB | 0,0720 | 0,569 | 88,3% |
| Q3_K_M | 4,6 GB | 0,0764 | 0,621 | 88,4% |
| IQ4_XS | 5,2 GB | 0,0242 | 0,188 | 93,7% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para IQ3_M, 5-6 GB para Q3_K_M, 6-7 GB para IQ4_XS y en torno a 9-10 GB para Q8_0 (estimacion a partir del tamano de archivo mas overhead de contexto).
- GPU consumer: IQ3_M y Q3_K_M caben en GPUs de 6 GB (por ejemplo, RTX 2060, GTX 1660 Ti, RTX 3050); IQ4_XS en GPUs de 8 GB (RTX 3060 Ti, RTX 4060); Q8_0 requiere 12 GB o mas (RTX 3060 12 GB, RTX 4070).
- GPU profesionales: A100, H100 y similares soportan cualquier cuantizacion con holgura y permiten mayor contexto y lotes.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; para seleccionar la fuerza del DIAL por peticion, vLLM con el plugin indicado en la model card principal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Humanizer-Dial-GGUF | ~8,95 mil millones | No disponible | Humanizacion de texto + vision | Apache 2.0 | GGUF |
| Qwen3.5-9B (base) | ~9 mil millones | No disponible | Proposito general | No disponible en la informacion | Safetensors, GGUF |
| Alternativas especificas de humanizacion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de humanizacion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se debe esperar calidad en castellano u otros idiomas.
- La humanizacion puede introducir cambios de matiz o pequenas alteraciones estilisticas; conviene revisar la fidelidad factual en contenidos sensibles.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en reescrituras largas o con instrucciones ambiguas.
- La fuerza del DIAL esta fijada en 1,5 en estos GGUF; para otros valores es necesario usar el safetensors con vLLM.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos especificos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.
- Las cuantizaciones IQ3_M y Q3_K_M introducen divergencia medible (KLD medio en torno a 0,07); para produccion con requisitos de calidad estrictos se recomienda IQ4_XS o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Smaug-Humanizer-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Humanizer-Dial
- Pagina de Abacus.AI: https://abacus.ai
- Perfil de Hugging Face de Abacus.AI: https://huggingface.co/abacusai
