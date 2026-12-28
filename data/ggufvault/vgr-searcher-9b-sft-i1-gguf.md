# ggufvault/VGR-Searcher-9B-SFT-i1-GGUF

## Resumen

VGR-Searcher-9B-SFT-i1-GGUF es una cuantizacion en formato GGUF del modelo VGR-Searcher-9B-SFT, publicado por el usuario ggufvault a partir del checkpoint original de meituan-longcat. El modelo subyacente deriva de la linea Qwen3.5-9B y se distribuye con la arquitectura `Qwen3_5ForConditionalGeneration`, un modelo multimodal capaz de procesar texto e imagenes y de generar texto, con plantilla de chat tipo ChatML (Qwen) preparada para razonamiento y llamadas a herramientas.

La relevancia de esta ficha radica en que ofrece una version cuantizada con iMatrix (perfil no lineal `IQ4_XS`) lista para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo de 9,41B de parametros en hardware de consumo. El repositorio ocupa 6,1 GB y acumula 1.400 descargas desde su creacion el 21 de diciembre de 2026.

La ficha documenta tanto las caracteristicas de la cuantizacion como las del modelo base, indicando de forma explicita los datos no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 9,41B (metadatos del Hub: 8.953.803.264) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/VGR-Searcher-9B-SFT-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5, y soporta entradas de texto, imagen y video, segun se desprende de la plantilla Jinja2 incluida en el GGUF (que maneja `image_pad` y `video_pad`). La plantilla de chat es ChatML de Qwen, con soporte para modo de razonamiento y para definicion de herramientas en formato JSON, con tokens de parada `<|im_end|>` y `<|im_start|>`.

La cuantizacion se realizo con llama.cpp mediante cuantizacion no lineal compacta `IQ*` con proteccion de tensores de salida y embeddings en `Q8_0`. El perfil de cuantizacion es `kaggle_27b_q8` con referencia al corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, llamadas a funciones, razonamiento matematico y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y tokens de parada especificos.
- Procesamiento de imagenes y video como entrada (etiquetas de vision en la plantilla Jinja2), aunque la cuantizacion GGUF se orienta a pipelines de texto.
- Soporte de tool calling y function calling mediante bloques `# Tools` en el prompt y salida estructurada `<tool_call>`.
- Modo de razonamiento (thinking) preparado en la plantilla de chat, con etiquetas think.
- Capacidad multimodal texto-imagen segun los tags `image-text-to-text`.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con ecosistemas de inferencia local.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede integrar herramientas externas para consultar bases de conocimiento o sistemas de tickets.
- Busqueda aumentada (RAG) con imagenes: al soportar entradas de imagen y texto, permite responder consultas sobre capturas, documentos escaneados o graficos dentro de un pipeline de recuperacion.
- Asistentes de codigo en local: la calibracion incluye instrucciones de codigo Python y ejemplos de razonamiento, lo que lo hace util como copiloto en entornos sin conexion con llama.cpp o Ollama.
- Automatizacion de agentes: el soporte de tool calling y salida `<tool_call>` permite encadenar llamadas a APIs y razonamiento multi-paso en flujos de trabajo automatizados.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de diagramas o tablas escaneadas combinada con resumen en texto.
- Despliegue en estaciones de trabajo con LM Studio o Jan: por su tamano (6,1 GB en IQ4_XS) es adecuado para uso personal en GPU de consumo sin depender de la nube.
- Evaluacion de cuantizaciones: el perfil iMatrix y la documentacion del corpus de calibracion permiten comparar la perdida de calidad frente a las cuantizaciones K estandar del repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia las cifras de Qwen/Qwen3.5-9B como referencia previa a la cuantizacion, pero no incluye valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 6-7 GB, considerando el tamano del repositorio (6,1 GB) mas el contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para IQ4_XS; para cuantizaciones mayores (Q8_0) se requieren alrededor de 10-12 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags y la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VGR-Searcher-9B-SFT-i1-GGUF (este) | 9,41B | No disponible | Apache 2.0 | GGUF en HF (iq4_xs) |
| ggufvault/VGR-Searcher-9B-SFT-GGUF | 9,41B | No disponible | Apache 2.0 | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| meituan-longcat/VGR-Searcher-9B-SFT | 9,41B | No disponible | Apache 2.0 | Checkpoint original en HF (safetensors) |
| Qwen/Qwen3.5-9B | 9B (linea base) | No disponible | Apache 2.0 | Modelo base en HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision frente al checkpoint original; no se han publicado evaluaciones cuantitativas del impacto en esta ficha.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion del modelo base.
- La longitud de contexto no esta indicada, por lo que no puede garantizarse el rendimiento en conversaciones largas.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Aunque la plantilla soporta vision, el uso practico de imagenes con GGUF puede requerir proyectores multimodales adicionales no incluidos en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de meituan-longcat y de Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Cuantizaciones K estandar: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linea Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
