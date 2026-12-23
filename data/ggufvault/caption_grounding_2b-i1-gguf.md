# ggufvault/caption_grounding_2B-i1-GGUF

## Resumen

`ggufvault/caption_grounding_2B-i1-GGUF` es la version cuantizada en formato GGUF (perfil `IQ4_XS` con iMatrix) de `ostris/caption_grounding_2B`, un modelo multimodal de 2,27 mil millones de parametros orientado a generacion de descripciones (captioning) y localizacion de objetos (grounding) sobre imagenes, con salida en texto conversacional. Lo publica el usuario `ggufvault`, que no es el autor original del modelo base, sino el responsable de la cuantizacion para su ejecucion local con llama.cpp, Ollama, LM Studio y entornos compatibles.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, heredera de la familia Qwen3.5, y el modelo base se describe como multimodal (`image-text-to-text`), con plantilla de chat ChatML preparada para razonamiento y llamadas a herramientas. La relevancia practica es que permite llevar un modelo de vision-lenguaje de ~2B a hardware de consumo mediante cuantizacion no lineal, manteniendo tensores de embedding y salida en `Q8_0`.

El repositorio ocupa 1,4 GB y acumula 1.011 descargas en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 2,27B (1.942.653.248 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix) en este repo; Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano `ggufvault/caption_grounding_2B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 adaptado por `ostris` para tareas de captioning y grounding. La plantilla Jinja2 incrustada en el GGUF incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma el procesamiento de contenido visual junto a texto. La plantilla de chat es ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite bloque de herramientas (`<tools>`) y formato `<tool_call>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO en el modelo base. Si se documenta el proceso de cuantizacion: se aplico un perfil iMatrix (`kaggle_27b_q8`) con proteccion de tensores de embedding y salida en `Q8_0`, calibrado sobre el corpus `bartowski_v6` (mezcla de chat multiturno, tool calling, razonamiento matematico con GSM8K y codigo Python de Alpaca). Este corpus de calibracion pertenece al proceso de cuantizacion, no al entrenamiento del modelo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML.
- Descripcion de imagenes (captioning) y localizacion de objetos (grounding), segun los tags del repositorio y la plantilla de vision.
- Soporte de entrada de video a nivel de plantilla (`<|video_pad|>`), aunque no se detalla el soporte efectivo en el modelo.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y bloque `<tools>`.
- Plantilla "thinking-ready", compatible con modo de razonamiento (etiquetas think).
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Compatible con endpoints y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Etiquetado automatico de imagenes en pipelines de datos: el modelo genera descripciones y localiza objetos, util para enriquecer datasets de vision con metadatos textuales antes de entrenar otros modelos.
- Moderacion y auditoria de contenido visual: al poder describir y localizar objetos, puede integrarse en flujos que revisan imagenes subidas por usuarios y generan informes textuales.
- Accesibilidad: generacion de descripciones alternativas (alt text) para imagenes en CMS, tiendas online o aplicaciones, ejecutandose en local sin enviar datos a la nube.
- Asistentes de escritorio con vision: al caber en hardware de consumo y ejecutarse con Ollama o LM Studio, permite prototipos de asistente que responde preguntas sobre capturas de pantalla.
- Automatizacion con tool calling: la plantilla soporta `<tool_call>`, de modo que puede encadenarse con funciones externas (por ejemplo, guardar bounding boxes o consultar una base de datos) en agentes de un solo paso.
- Clasificacion y enrutado de imagenes en backends: combinado con reglas o un modelo mayor, sirve como primer filtro para decidir si una imagen requiere analisis mas profundo.
- Prototipado de investigacion en grounding: util para experimentar con localizacion de objetos en entornos sin GPU de datacenter, gracias a la cuantizacion IQ4_XS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (`bartowski_v6`) y el perfil de cuantizacion, sin metricas de evaluacion del modelo ni del GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,4 GB en IQ4_XS; con overhead de contexto y tensores de vision, se estima un rango aproximado de 2 a 3 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la informacion; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM; no se confirma oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo se declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-i1-GGUF | 2,27B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantizacion iMatrix del base `ostris/caption_grounding_2B` |
| ostris/caption_grounding_2B | 2,27B | no disponible | apache-2.0 | safetensors (original) | Modelo base sin cuantizar; requiere transformers |
| ggufvault/caption_grounding_2B-GGUF | 2,27B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma familia, cuantizacion K-quant estandar |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible | no disponible | Linea upstream declarada; no es multimodal de grounding |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar conversaciones largas con seguridad.
- Riesgo de alucinacion en descripciones y bounding boxes no evaluado: no hay benchmarks publicados.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo original en safetensors; para tareas de grounding fino puede degradar la localizacion.
- El soporte de video solo aparece a nivel de plantilla; no se confirma que el modelo procese video real.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `ostris/caption_grounding_2B` y de la linea Qwen3.5 upstream.
- El repositorio tiene 0 likes y fue creado y actualizado en diciembre de 2026; es una cuantizacion de terceros, no oficial del autor original.
- No se proporcionan instrucciones de ejecucion detalladas ni ejemplos de prompts con imagen en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
