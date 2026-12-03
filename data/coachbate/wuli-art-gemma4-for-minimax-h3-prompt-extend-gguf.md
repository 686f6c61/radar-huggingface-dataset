# CoachBate/Wuli-art-Gemma4-for-MiniMax-H3-Prompt-Extend-GGUF

## Resumen

Wuli-art Gemma4 for MiniMax-H3 Prompt Extend es un ajuste fino de Gemma 4 12B orientado a la mejora y expansion de prompts (prompt enhancement) para los flujos de trabajo de MiniMax-H3, un modelo de generacion de video. El ajuste original lo desarrolla Wuli-art; esta ficha describe la conversion a GGUF publicada por CoachBate, que repaqueta los pesos bf16 en formato Q8_0 para poder ejecutarse en Ollama y llama.cpp en lugar de la ruta de text-encoder de ComfyUI.

El modelo parte de la arquitectura Gemma 4 de Google, con 11.907.350.576 parametros (aproximadamente 12B), y conserva el proyector de vision para entrada de imagenes. Su funcion practica es reescribir peticiones del usuario en el formato de prompt que esperan los workflows de MiniMax-H3 (FL2VA y Ref2VA), activando el modo de razonamiento (thinking) de Gemma.

Es relevante para desarrolladores que quieran integrar la mejora de prompts en pipelines propios sin depender de ComfyUI, ya que el repositorio incluye un Modelfile listo para Ollama y el proyector en F32. La licencia declarada del ajuste es Apache-2.0, pero los pesos base de Google estan sujetos a los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con proyector de vision multimodal |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje); F32 (proyector de vision) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (ajuste); pesos base bajo Gemma Terms of Use |
| Formato de pesos | GGUF (gemma4-h3-pe-Q8_0.gguf, gemma4-h3-pe-mmproj-F32.gguf) y Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 12B (google/gemma-4-12B-it) sobre la arquitectura transformer decoder-only de Google, con un proyector de vision que permite entrada de imagenes. El ajuste esta especializado en la reescritura y expansion de prompts para MiniMax-H3, y el autor original documenta en su model card los formatos de turno de Gemma y los prompts de sistema de los workflows FL2VA y Ref2VA.

La conversion a GGUF se realizo renombrando los tensores empaquetados por ComfyUI al layout de Hugging Face de Gemma 4, extrayendo el tokenizer embebido y aplicando convert_hf_to_gguf.py de llama.cpp para generar Q8_0 y el proyector en F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

## Capacidades

- Generacion de texto y reescritura de prompts: transforma peticiones del usuario en prompts estructurados para los workflows de MiniMax-H3.
- Modo de razonamiento (thinking): el autor recomienda activarlo mediante la API de chat de Ollama con think: true.
- Entrada multimodal de imagenes a traves del proyector de vision (obligatorio usar la version F32; la F16 produjo tokens corruptos).
- Soporte de conversacion multi-turno segun los tags del repositorio (conversational).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Mejora de prompts para generacion de video: el modelo reescribe la peticion del usuario en el formato que esperan los workflows FL2VA y Ref2VA de MiniMax-H3, lo que permite automatizar la fase de redaccion de prompts en pipelines de produccion de video.
- Integracion en Ollama sin ComfyUI: gracias al Modelfile incluido, se puede desplegar con ollama create y consumir via /api/chat, sustituyendo la ruta de text-encoder de ComfyUI por una API local.
- Herramienta de escritorio para creadores: un front-end que envie la peticion del usuario al modelo y devuelva el prompt expandido, usando el proyector F32 para admitir imagenes de referencia.
- Preprocesado en pipelines de generacion visual: el modelo actua como etapa previa que normaliza y enriquece prompts antes de pasarlos a un modelo de video, reduciendo la variabilidad manual.
- Prototipado rapido de flujos de prompt engineering: al ser un GGUF Q8_0 de 11,8 GB, permite iterar sobre prompts de sistema y formatos de turno en maquinas con GPU de consumo.
- Evaluacion comparativa de formatos de prompt: permite probar los prompts de sistema FL2VA y Ref2VA de Wuli-art en un entorno controlado con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 11,8 GB y el proyector F32 0,2 GB; se necesita aproximadamente 12-14 GB de VRAM para cargar ambos en memoria con margen para el contexto.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para ejecucion holgada; RTX 3090 (24 GB) tambien es viable.
- GPU de consumo: cabe en tarjetas con 16 GB o mas (RTX 4080, RTX 4060 Ti 16 GB) con contexto reducido; en tarjetas de 12 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: Ollama (via Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wuli-art Gemma4 for MiniMax-H3 Prompt Extend (GGUF Q8_0) | 11,9B | no disponible | Apache-2.0 (ajuste) / Gemma Terms of Use (base) | Hugging Face, Ollama | Especializado en mejora de prompts para MiniMax-H3 |
| Wuli-art Gemma4 for MiniMax-H3 Prompt Extend (bf16 original) | 11,9B | no disponible | Apache-2.0 (ajuste) / Gemma Terms of Use (base) | Hugging Face | Pesos originales en bf16, orientados a ComfyUI |
| google/gemma-4-12B-it | 12B | no disponible | Gemma Terms of Use | Hugging Face | Modelo base generalista sin ajuste de prompts |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye la cuantizacion Q8_0; el autor no realizo comparacion de calidad frente al original en bf16.
- El modelo fue probado unicamente en Ollama y con un numero reducido de prompts.
- El proyector F16 produjo tokens corruptos al introducir imagenes; es obligatorio usar el proyector F32.
- Idiomas limitados a ingles y chino; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinacion y de desviacion del formato esperado por MiniMax-H3 si no se usa el prompt de sistema correcto (FL2VA o Ref2VA).
- La licencia Apache-2.0 declarada por Wuli-art no cubre los pesos base de Google, que se rigen por los Gemma Terms of Use; es necesario revisar ambas antes de redistribuir o desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/CoachBate/Wuli-art-Gemma4-for-MiniMax-H3-Prompt-Extend-GGUF
- Modelo base del ajuste: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Modelo base de Google: https://huggingface.co/google/gemma-4-12B-it
- llama.cpp (conversion a GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
