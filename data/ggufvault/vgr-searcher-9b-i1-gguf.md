# ggufvault/VGR-Searcher-9B-i1-GGUF

## Resumen

VGR-Searcher-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B, publicada por el usuario ggufvault bajo el perfil de cuantizacion i1 (iMatrix) con el nivel IQ4_XS. El modelo base pertenece a la familia LongCat de Meituan y esta orientado a tareas de busqueda visual y razonamiento sobre imagenes y texto, con arquitectura Qwen3_5ForConditionalGeneration y 8.953.803.264 parametros de pesos completos (9,41B segun la model card).

La relevancia de esta publicacion radica en que ofrece una version compacta (6,1 GB en el repositorio) ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo multimodal de ~9B en hardware de consumo. La cuantizacion emplea una mezcla de calibracion multiesfera (chat multi-turno, tool calling, matematicas CoT y codigo) y proteccion de tensores de embedding y salida en Q8_0.

La licencia Apache 2.0 facilita el uso comercial y la integracion en productos, aunque la informacion disponible sobre el modelo base es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 8.953.803.264 (9,41B segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, iMatrix); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en el repo ggufvault/VGR-Searcher-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen 3.5 que gestiona entradas de texto, imagen y video. La plantilla de chat embebida en el GGUF incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`) y soporte para tool calling en formato ChatML, con etiquetas think para el modo de razonamiento.

La cuantizacion IQ4_XS se ha generado con llama.cpp aplicando iMatrix (perfil `kaggle_27b_q8`) y proteccion de tensores de embedding y salida en Q8_0. El corpus de calibracion es el "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar calidad en conversacion multiturno, llamadas a funciones, razonamiento matematico y generacion de codigo. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO o innovaciones tecnicas).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML compatible con Qwen.
- Procesamiento de imagen y video como entrada (pipeline image-text-to-text en los tags).
- Tool calling / function calling mediante el formato `<tool_call>` con parametros estructurados.
- Modo de razonamiento con etiquetas think (ChatML "Thinking-Ready").
- Razonamiento matematico y generacion de codigo, segun la composicion del corpus de calibracion.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multiturno gracias a la plantilla ChatML y su soporte de vision.
- Busqueda visual asistida: integrado en un pipeline de recuperacion de informacion, el modelo puede describir imagenes, extraer texto visible y formular consultas de busqueda a partir de contenido visual.
- Agentes con tool calling: su formato nativo de `<tool_call>` permite conectar el modelo a APIs externas (calendario, buscadores, bases de datos) en flujos de agentes multi-paso.
- Generacion de codigo en produccion: con calibracion sobre instrucciones de codigo Python, puede asistir en tareas de autocompletado y explicacion de fragmentos dentro de editores o pipelines de CI/CD.
- Razonamiento matematico asistido: el modo think y la calibracion con GSM8K lo hacen adecuado para tutoria o resolucion paso a paso de problemas.
- Despliegue local en estaciones de trabajo: al ocupar 6,1 GB en IQ4_XS, puede ejecutarse en portatiles con GPU consumer para prototipado, demos internas o entornos con requisitos de privacidad.
- Analisis de documentos escaneados: combinando vision y texto, puede transcribir y resumir facturas, formularios o recibos en flujos de automatizacion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 6-7 GB, incluyendo overhead de contexto y KV cache.
- GPU recomendadas para produccion: A100 40GB, H100 o L40S si se necesita contexto largo o lotes grandes; para uso individual, RTX 4090 o RTX 3090 con 24 GB ofrecen margen amplio.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090). En 8 GB puede requerir reducir la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es posible servir con llama-server para exponer una API compatible con OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-i1-GGUF (este) | 8,95B (9,41B card) | no disponible | Si (imagen/video) | Apache 2.0 | GGUF en HF |
| meituan-longcat/VGR-Searcher-9B | 9,41B | no disponible | Si | Apache 2.0 | Pesos originales en HF |
| ggufvault/VGR-Searcher-9B-GGUF | 9,41B | no disponible | Si | Apache 2.0 | GGUF K-quants en HF |
| Qwen3.5 multimodal de ~9B (familia base) | ~9B | no disponible | Si | Apache 2.0 (segun familia) | HF |

La comparativa con otros modelos multimodales de tamano similar (por ejemplo, variantes GGUF de Qwen2.5-VL 7B o Llama 3.2 Vision 11B) no se ha incluido por falta de datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision frente a los pesos originales; puede degradar tareas sensibles como matematicas complejas o vision de detalle fino.
- No hay datos publicados de benchmarks del modelo base ni de la version cuantizada, por lo que el rendimiento real no esta verificado.
- Riesgo de alucinacion inherente a modelos de ~9B, especialmente en tareas de busqueda y descripcion visual sin contexto adicional.
- La longitud de contexto no esta documentada en la informacion disponible; conviene validarla antes de desplegar en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera del ingles y el chino.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de calibracion (OpenHermes, GSM8K, Alpaca) por si imponen restricciones adicionales.
- El autor de la cuantizacion es un usuario de la comunidad (ggufvault), no el desarrollador original; no hay garantia de soporte ni de actualizaciones.
- La plantilla de chat usa etiquetas think; algunos runtimes pueden requerir `--jinja` para interpretarla correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Repositorio de K-quants: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Modelo SFT upstream: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
