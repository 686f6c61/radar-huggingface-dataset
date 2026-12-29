# ggufvault/clef-flash-GGUF

## Resumen

clef-flash-GGUF es la version cuantizada en formato GGUF del modelo multimodal Cloudflare/clef-flash, publicada por el usuario ggufvault. Se trata de un modelo de tipo "decision-model" orientado a la seleccion de acciones en flujos de trabajo automatizados (procesamiento de facturas, atencion al cliente, gestion de incidentes de seguridad y observabilidad de trazas de agentes), segun los benchmarks recogidos en la model card.

El modelo base deriva de la linea upstream Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con un total declarado de 9,41B parametros (9.075.566.084 segun los metadatos del Hub). La cuantizacion estatica K-Quant via llama.cpp facilita su despliegue local en runtimes como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, con licencia Apache 2.0.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar un modelo especializado en decisiones de acciones con capacidad de vision (pipeline image-text-to-text, con proyector mmproj) en hardware de consumo, manteniendo el formato de chat ChatML de Qwen con soporte de tool calling y etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (9.075.566.084 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado ggufvault/clef-flash-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); proyector multimodal mmproj incluido |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash parte de Qwen/Qwen3.5-9B y se ha sometido a una fase de post-entrenamiento (etiqueta post-train) para especializarlo como modelo de decision: su tarea principal es elegir la accion correcta en flujos operativos concretos. La arquitectura incluye vision (imagenes y videos, segun la plantilla Jinja embebida con tokens vision_start, image_pad y video_pad) y un proyector multimodal mmproj para el despliegue GGUF.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Lo que si se documenta es el corpus de calibracion usado para la cuantizacion: bartowski_v6 (mezcla GGUFVault v6 Hybrid de chat, tool calling, codigo y chain-of-thought), compuesto por bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML de Qwen, lista para razonamiento con etiquetas think y para tool calling mediante bloques tool_call.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento estructurado con etiquetas think (thinking-ready) para cadenas de pensamiento.
- Seleccion de acciones de decision en flujos operativos: facturas, atencion al cliente, incidentes de seguridad y observabilidad de agentes.
- Vision: procesamiento de imagenes (y videos segun la plantilla) junto a texto, con tokens vision_start/image_pad/video_pad.
- Tool calling / function calling: soporte de bloque tools en el prompt de sistema y respuestas tool_call con nombre y argumentos JSON.
- Razonamiento matematico y de codigo reforzado por el corpus de calibracion CoT (GSM8K, instrucciones de Python), aunque no se garantiza como fin principal del post-entrenamiento.
- Multilingue: no disponible (no se especifican idiomas soportados).
- NO disponibles: audio, vision multimodal videollamada en tiempo real, embeddings o reranking.

## Casos de uso

- Procesamiento de facturas: el modelo recibe descripciones o imagenes de facturas y decide la accion exacta y primaria a ejecutar (benchmark 57,1 exact actions y 73,3 primary action en la model card). Apropiado porque su post-entrenamiento esta especificamente orientado a esta tarea.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno en ChatML, con 77,0 exact actions en el benchmark del workflow de customer service, mediante integracion con herramientas de CRM o sistemas de tickets.
- Triaje de incidentes de seguridad: seleccion de acciones exactas sobre alertas entrantes (61,7 exact actions en el benchmark de security incidents), usando tool calling para invocar playbooks.
- Observabilidad de trazas de agentes: clasificacion y seleccion de la accion primaria a partir de trazas (69,8 primary action en agent trace observability), util para pipelines de evaluacion o enrutamiento.
- Asistente local con vision en escritorio: despliegue con Ollama o LM Studio para describir imagenes y responder preguntas sobre capturas o documentos escaneados, gracias al proyector mmproj y la cuantizacion Q4_K_M.
- Enrutador de agentes en pipelines CI/CD: uso del tool calling para decidir que herramienta invocar en cada paso de un flujo automatizado, con la ventaja de que el modelo cabe en hardware de consumo.
- Preprocesado documental con OCR asistido: extraccion de datos de documentos en imagen (facturas, justificantes) combinando vision y decision de accion, ejecutable sin dependencia de la nube.

## Benchmarks y rendimiento

Los datos disponibles en la model card son cifras del modelo base pre-cuantizacion, copiadas de Cloudflare/clef-flash, que comparan tres variantes (Clef, Clef-flash, Jev):

| Workflow | Metrica | Clef | Clef-flash | Jev |
|---|---|---|---|---|
| Procesamiento de facturas | Exact actions | 64.7 | 57.1 | 61.8 |
| Procesamiento de facturas | Primary action | 86.2 | 73.3 | 83.1 |
| Atencion al cliente | Exact actions | 76.3 | 77.0 | 76.0 |
| Incidentes de seguridad | Exact actions | 62.9 | 61.7 | 61.7 |
| Observabilidad de trazas de agentes | Primary action | 68.5 | 69.8 | 71.6 |

No se han publicado resultados de benchmarks en la informacion disponible sobre el impacto de la cuantizacion GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) ni sobre tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos de ~9,41B en GGUF: aproximadamente 10-11 GB en Q8_0, 8-9 GB en Q6_K, 7-8 GB en Q5_K_M y 6-7 GB en Q4_K_M, mas overhead de contexto y del proyector mmproj (estimaciones, no publicadas por el autor).
- GPU de datacenter recomendadas: A100, H100 o L40S para maxima velocidad y contexto largo.
- GPU consumer: posible en RTX 4090 (24 GB, comoda en todas las cuantizaciones), RTX 4080/4070 Ti (12-16 GB, Q4_K_M a Q6_K) y RTX 3060/4060 de 8-12 GB con Q4_K_M y contexto moderado; en 8 GB solo Q4_K_M con contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: no disponible (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks de decision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-GGUF (esta ficha) | 9,41B | no disponible | Facturas 57.1 exact / 73.3 primary; CS 77.0; Seguridad 61.7; Trazas 69.8 | Apache 2.0 | GGUF en ggufvault |
| Cloudflare/clef-flash (base) | no disponible | no disponible | mismos datos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (upstream) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Clef (referencia en benchmarks) | no disponible | no disponible | Facturas 64.7 exact / 86.2 primary; CS 76.3; Seguridad 62.9; Trazas 68.5 | no disponible | no disponible |
| Jev (referencia en benchmarks) | no disponible | no disponible | Facturas 61.8 / 83.1; CS 76.0; Seguridad 61.7; Trazas 71.6 | no disponible | no disponible |

## Limitaciones y advertencias

- No se indica la longitud de contexto soportada; debe verificarse antes de desplegar en escenarios multi-turno largos.
- No se especifican los idiomas soportados; el uso en castellano no esta garantizado por la documentacion.
- Los benchmarks publicados son del modelo base sin cuantizar; la degradacion introducida por Q6_K, Q5_K_M o Q4_K_M no esta medida.
- El modelo esta especializado en seleccion de acciones de decision; su rendimiento en generacion abierta o tareas generales puede ser inferior al de su modelo upstream.
- Riesgo de alucinacion no evaluado en la informacion disponible; en workflows de seguridad e incidentes conviene validar acciones con reglas deterministicas.
- No se documenta el dataset de entrenamiento, por lo que no pueden evaluarse sesgos conocidos ni composicion del post-entrenamiento.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero conviene revisar las condiciones del modelo base Cloudflare/clef-flash y del upstream Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad; las etiquetas IQ (repo separado) y el archivo mmproj deben comprobarse antes de usar en produccion.
- La model card se corta en mitad de la plantilla Jinja; la informacion completa de la plantilla debe obtenerse del repositorio base Cloudflare/clef-flash.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/clef-flash-GGUF
- Repositorio de cuantizaciones i-quant: https://huggingface.co/ggufvault/clef-flash-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
