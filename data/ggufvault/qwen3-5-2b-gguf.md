# ggufvault/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.5-2B de Alibaba Qwen, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto e imagen (pipeline `image-text-to-text`) con arquitectura `Qwen3_5ForConditionalGeneration`, pensado para ejecucion local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo base cuenta con aproximadamente 2.270 millones de parametros segun la model card (los metadatos del Hub reportan 1.942.653.248 parametros de pesos completos), lo que lo situa en la categoria de modelos pequenos aptos para GPU de consumo. La cuantizacion estatica en GGUF reduce el peso en disco y la VRAM necesaria, manteniendo soporte de vision mediante un proyector multimodal (`mmproj`) independiente.

Su relevancia actual radica en que permite desplegar un asistente conversacional multimodal con soporte de tool calling y modo de razonamiento (etiquetas think) en hardware modesto, con licencia Apache 2.0 y plantilla de chat ChatML compatible con el ecosistema Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 2,27B segun model card (1.942.653.248 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagenes (y videos, segun la plantilla Jinja) mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`. El modelo base es `Qwen/Qwen3.5-2B`, derivado de `Qwen/Qwen3.5-2B-Base`. La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de llamadas a herramientas mediante bloques `<tool_call>`.

La cuantizacion se realizo con llama.cpp usando cuantizacion estatica y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Soporte de video en la plantilla de chat (tokens `<|video_pad|>`).
- Modo de razonamiento con etiquetas think (thinking-ready).
- Llamada a funciones y herramientas (`tool_call`) con formato estructurado JSON y parametros con nombre.
- Razonamiento matematico y generacion de codigo, evidenciado por el corpus de calibracion (GSM8K y Python code instructions).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatible con endpoints y con el runtime de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local multimodal en escritorio: el modelo puede procesar capturas de pantalla o fotos junto con preguntas de texto gracias al proyector `mmproj`, ejecutandose en GPU de consumo con cuantizacion Q4_K_M.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con plantilla ChatML y puede invocar herramientas (consultas a bases de datos, creacion de tickets) mediante `tool_call`.
- Generacion de codigo asistida en IDE local: integrado en herramientas tipo Continue o similares via Ollama, con cuantizacion Q5_K_M para equilibrar calidad y velocidad.
- Analisis de documentos con imagenes: extraccion de informacion de graficos, tablas o diagramas combinando vision y razonamiento en modo think.
- Agentes de automatizacion de bajo coste: el soporte de function calling permite encadenar llamadas a APIs en flujos multi-paso sin depender de servicios en la nube.
- Prototipado e investigacion en entornos sin conectividad: al ser Apache 2.0 y ejecutable con llama.cpp, permite experimentar con modelos multimodales en maquinas aisladas.
- Clasificacion y resumen de contenido visual en pipelines de moderacion o catalogacion, aprovechando la ventana de contexto (longitud no disponible) para lotes de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni proyector): aproximadamente 2,5 GB en Q8_0, 2,0 GB en Q6_K, 1,7 GB en Q5_K_M y 1,4 GB en Q4_K_M, calculado a partir de los 2,27B parametros.
- El proyector multimodal `mmproj` anade un consumo adicional no cuantificado en la misma medida que el modelo de lenguaje; su tamano no esta especificado.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4_K_M/Q5_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque las dos ultimas estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4-6 GB de VRAM o incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (este) | 2,27B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | 2,27B | no disponible | Si | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3.5-2B-i1-GGUF | 2,27B | no disponible | Si | Apache 2.0 | GGUF iMatrix en Hugging Face |
| Alternativas de ~2B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion; al ser un modelo pequeno de 2B parametros es esperable menor robustez que modelos mayores, aunque no se documenta explicitamente.
- Riesgo de alucinacion: inherente a modelos de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; conviene verificar en el modelo base `Qwen/Qwen3.5-2B`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; revisar obligaciones de aviso de licencia.
- Caveat de cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas sensibles (matematicas, codigo); para produccion con requisitos de precision se recomienda Q8_0 o el modelo base en safetensors.
- El proyector multimodal (`mmproj`) debe descargarse y cargarse por separado en llama.cpp; sin el, el modelo no procesa imagenes.
- La plantilla de chat incluye logica especifica para vision y tool calling; usar `--jinja` en llama.cpp para respetarla correctamente.
- El repo ocupa 7,3 GB, por lo que incluye todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base preentrenado: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Variante iMatrix: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
