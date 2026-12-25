# ggufvault/LensVLM-9B-GGUF

## Resumen

LensVLM-9B-GGUF es la version cuantizada en formato GGUF de LensVLM-9B, un modelo vision-language desarrollado por Apple que originalmente se distribuye en precision completa en el repositorio `apple/LensVLM-9B`. Esta edicion ha sido generada por ggufvault con llama.cpp y anade el componente `mmproj` necesario para la parte visual, con el objetivo de permitir su ejecucion local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de servidor dedicada.

El modelo tiene 8.953.803.264 parametros en metadatos del Hub (la model card cita 9,41B) y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, heredada de la linea de Qwen/Qwen3.5-9B. Combina procesamiento de imagen y texto, con soporte para conversaciones multi-turno, plantilla ChatML preparada para modo thinking y llamadas a funciones mediante etiquetas `tool_call`. La model card lo etiqueta como modelo de contexto largo con compresion visual-texto.

Su relevancia radica en que se publican pesos Q4_K_M y Q5_K_M que reducen el espacio en disco y la VRAM necesaria frente al modelo base, manteniendo la modalidad multimodal. Sin embargo, la licencia `apple-amlr` condiciona seriamente el uso comercial, y la informacion publica disponible sobre benchmarks, ventana de contexto exacta y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, vision-language model) |
| Parametros totales | 8.953.803.264 segun metadatos del Hub (la model card indica 9,41B) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (la model card solo indica "long-context") |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo `ggufvault/LensVLM-9B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (incluye `mmproj` para vision); el modelo base en safetensors via `apple/LensVLM-9B` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia arquitectonica de Qwen 3.5 y se construye como `Qwen3_5ForConditionalGeneration`, un modelo generativo condicional para imagen y texto. Incorpora un codificador visual cuya salida se inyecta en la secuencia del lenguaje entre las etiquetas especiales de vision. La plantilla Jinja embebida en el GGUF distingue imagenes (`image_pad`) y videos (`video_pad`), y la model card menciona la caracteristica de "visual-text compression", aunque no se detalla el mecanismo exacto.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. Los metadatos indican soporte de modo thinking y tool calling, compatible con una plantilla tipo ChatML de Qwen. Como el modelo es una cuantizacion de terceros, el entrenamiento es responsabilidad de Apple; la model card de ggufvault solo describe la metodologia de cuantizacion, con un corpus de calibracion `bartowski_v6` que combina datos de chat multi-turno, tool calling, razonamiento matematico (GSM8K) y codigo Python, 40 fragmentos de 512 tokens (unas 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno mediante plantilla ChatML (Qwen / Thinking-Ready).
- Comprension de imagenes y entrada multimodal imagen-texto, con soporte declarado para video en la plantilla.
- Modo thinking opcional, segun la etiqueta "ChatML (Qwen / Thinking-Ready)".
- Llamadas a funciones y herramientas mediante las etiquetas `tool_call` con argumentos en formato JSON.
- Razonamiento y matematicas, apoyado en datos de calibracion procedentes de GSM8K.
- Generacion y comprension de codigo, apoyada en datos de calibracion de Python.
- Contexto largo, segun las etiquetas del autor (longitud exacta no disponible).
- Compresion visual-texto, segun la etiqueta "visual-text-compression" (mecanismo y efectos no documentados).
- Compatibilidad con endpoints, segun el tag `endpoints_compatible`.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede atender conversaciones multi-turno sobre capturas, documentos escaneados o fotos de producto, usando la plantilla ChatML y la capacidad vision integrada. Apropiado porque combina imagen y texto en un unico pipeline local.
- Analisis de documentos y facturas en un flujo de back office: se envia la imagen de un documento acompanada de preguntas estructuradas y el modelo devuelve campos extraidos. La cuantizacion Q5_K_M o Q6_K ofrece un compromiso entre calidad y VRAM util.
- Asistente local con llamadas a herramientas: gracias al formato `tool_call` y a la plantilla Jinja para `tools`, se puede integrar en un agente que consulte APIs, bases de datos o servicios internos. Es util en entornos sin acceso a la nube.
- Clasificacion y descripcion automatica de imagenes en pipelines de catalogacion: generacion de descripciones, etiquetas y metadatos a partir de fotografias. Su despliegue con llama.cpp permite ejecucion en servidores modestos o CPU.
- Educacion y tutoria: el modelo puede leer problemas en imagen (enunciados de matematicas o diagramas) y resolverlos paso a paso, aprovechando el modo thinking y los datos de calibracion de codigo y math.
- Prototipado e investigacion en vision-language: el paquete GGUF con `mmproj` facilita reproducir experimentos en portatiles o estaciones de trabajo con GPU consumer, comparando cuantizaciones sin levantar un servidor completo.
- Asistente de escritorio con LM Studio, Jan u Open WebUI: integracion directa en clientes que consumen GGUF y `mmproj`, orientada a un uso personal o de equipo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de ggufvault no reporta metricas de MMLU, HumanEval, GSM8K u otros; solo menciona el uso de GSM8K y de un conjunto de codigo como corpus de calibracion, sin puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,95B de parametros, Q4_K_M ronda aproximadamente 5-6 GB en pesos mas el `mmproj` y el KV cache; Q5_K_M, unos 6-7 GB; Q6_K, unos 7-8 GB; Q8_0, unos 9-10 GB. Son estimaciones coherentes con el tamano del repo (30,9 GB en total por incluir todas las cuantizaciones) y no cifras publicadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q6_K y Q8_0 con contexto largo; RTX 4070 Ti/4080 (12-16 GB) para Q5_K_M o Q4_K_M; A10G, L4 o L40S en entornos de servidor.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con Q4_K_M (afectando la longitud de contexto util), 12-16 GB para Q5_K_M y 24 GB para Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores que acepten GGUF con `mmproj`. La configuracion debe cargar el `mmproj` para habilitar la vision.
- Latencia y throughput: no disponible. Dependen de la cuantizacion, la GPU y el numero de imagenes procesadas.

## Comparativa con modelos similares

No se ha publicado en la informacion disponible una comparativa oficial con modelos de la misma categoria. Como referencias estructurales, la propria model card cita Qwen/Qwen3.5-9B como lineage upstream y `ggufvault/LensVLM-9B-i1-GGUF` como version de cuantizaciones iQuant (IQ4_NL, IQ4_XS, IQ3_M) del mismo modelo base. No se dispone de datos de benchmarks que permitan comparacion cuantitativa con otros VLM de ~9B.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LensVLM-9B-GGUF (este) | 8,95B (9,41B segun model card) | no disponible | apple-amlr | GGUF en Hugging Face | Cuantizaciones Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| LensVLM-9B (base) | igual | no disponible | apple-amlr | safetensors en `apple/LensVLM-9B` | Precision completa, requiere transformers |
| LensVLM-9B-i1-GGUF | igual | no disponible | apple-amlr | GGUF con iQuants | Variante IQ4_NL, IQ4_XS, IQ3_M |
| Qwen/Qwen3.5-9B | mismo rango | no disponible | no disponible | Hugging Face | Modelo de texto de referencia heredado |

## Limitaciones y advertencias

- Licencia `apple-amlr`: es una licencia propia de Apple, no revisada en detalle en la informacion disponible. Antes de uso comercial hay que verificarla; no puede asumirse como permisiva.
- Sesgos: no se documentan, pero al ser una cuantizacion de terceros sobre un modelo cerrado de Apple, no existe informacion publica sobre el dataset ni sobre sesgos potenciales.
- Riesgo de alucinacion: inherente a los modelos generativos y amplificado en descripciones visuales. No hay evaluaciones publicadas que cuantifiquen la tasa de error.
- Contexto e idiomas: la longitud exacta de contexto y los idiomas soportados no estan publicados; la model card solo declara "long-context" y el chat template esta en ingles. El rendimiento en castellano no esta verificado.
- Cuantizacion de terceros: ggufvault no es Apple; el proceso de cuantizacion puede introducir degradaciones respecto al modelo base. No hay evaluaciones publicadas del impacto de cada cuantizacion.
- Componente `mmproj`: el despliegue debe cargar explicitamente el archivo de proyeccion multimodal; omitirlo deja el modelo sin vision.
- Video: la plantilla incluye tokens de video, pero no se documenta el soporte real ni el rendimiento.
- Metadatos discrepantes: el Hub reporta 8.953.803.264 parametros frente a los 9,41B de la model card; conviene verificar antes de planificar hardware.
- Uso en produccion: no hay benchmarks ni SLA; solo recomendable tras evaluar localmente la precision en la tarea concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Variante iQuant: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Lineage Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
