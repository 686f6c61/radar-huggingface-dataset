# ggufvault/Affine-I-9B-GGUF

## Resumen

Affine-I-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Affine-I-9B, desarrollado en el ecosistema Affine (subnet 120 de Bittensor) y derivado por destilacion de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. La cuantizacion la firma ggufvault y esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y una familia aparte de iQuants ponderados con iMatrix.

El modelo combina vision, texto y audio en una arquitectura Qwen3_5ForConditionalGeneration de unos 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub), con plantilla de chat ChatML preparada para modo pensamiento, soporte de tool calling y etiquetas de vision y audio en la propia plantilla Jinja2. Su relevancia actual radica en que ofrece capacidades de agente, codigo y contexto largo en un tamano que cabe en GPU de consumo, con licencia MIT y pesos ya listos para inferencia local.

El repo ocupa 22,0 GB e incluye proyector multimodal (mmproj) para image-text-to-text. La model card reporta cifras de referencia del modelo base pre-cuantizacion, no del GGUF en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision + audio) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |
| Modelo base | affine-sn120/Affine-I-9B |
| Linaje upstream | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0,6, top_p=0,95, top_k=20 |
| Corpus de calibracion | bartowski_v6 (chat + tool + code + CoT) |
| Tamano del repo | 22,0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal con proyector de vision (mmproj en GGUF) y soporte de audio mediante tokens especiales (`<|mimo_audio_start|>`, `<|audio_pad|>`, `<|mimo_audio_end|>`), ademas de tokens de vision y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La plantilla Jinja2 embebida en el GGUF gestiona contenido multimodal en lista, tool calling con bloque `<tools>` y llamadas en formato `<tool_call>` con nombre y argumentos JSON.

El modelo base es un destilado SFT de MiMo-V2.6-Distill-Qwen-9B (XiaomiMiMo), afinado dentro del ecosistema Affine (Bittensor subnet 120). No se detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La cuantizacion se realizo con llama.cpp y calibracion sobre el corpus bartowski_v6, que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar calidad en chat multi-turno, function calling, razonamiento matematico y codigo. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con plantilla ChatML.
- Modo pensamiento (thinking-ready) segun la plantilla de chat incluida.
- Vision: entrada de imagenes (image-text-to-text) mediante proyector mmproj y tokens de vision.
- Audio: la plantilla contempla partes de audio (`input_audio`, `audio_url`), aunque no se detalla el soporte efectivo en los GGUF.
- Video: la plantilla contempla partes de video con tokens `<|video_pad|>`.
- Tool calling / function calling con formato `<tools>` y `<tool_call>` JSON.
- Capacidades de agente y razonamiento multi-paso (tags "agent", "coding", "long-context").
- Generacion de codigo, con enfasis en tareas tipo SWE y terminal segun los benchmarks del base.
- Contexto largo (declarado en tags, sin longitud concreta publicada).
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente de codigo en local: el modelo puede resolver tareas tipo SWE y de terminal (el base reporta 61,1 en SWE Verified y 37,1 en Terminal Bench 2.1) y ejecutarse con Q4_K_M en GPU de consumo, util para revision de parches y generacion de scripts sin enviar codigo a la nube.
- Agente con tool calling en pipelines internos: la plantilla incluye bloque `<tools>` y salida `<tool_call>` JSON, lo que permite orquestar llamadas a APIs y funciones desde un runtime compatible con --jinja como llama.cpp u Ollama.
- Automatizacion de tareas de oficina y escritorio: los benchmarks del base incluyen OfficeQA (19,5) y AutomationBench (30,3), escenarios donde el modelo interpreta instrucciones y ejecuta acciones encadenadas.
- Analisis de imagenes en local: al ser image-text-to-text con mmproj, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin salir del equipo.
- Chatbot de atencion al cliente con contexto largo: la combinacion de ChatML, modo pensamiento y tag long-context permite mantener conversaciones extensas con historial, aunque la longitud exacta de ventana no esta publicada.
- Razonamiento matematico asistido: el corpus de calibracion incluye gsm8k y el modelo base procede de un destilado con enfasis en CoT, adecuado para resolver problemas paso a paso en entornos educativos o de soporte tecnico.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q4_K_M y Q5_K_M permiten ejecucion en CPU con llama.cpp u Ollama para prototipado y pruebas de integracion.

## Benchmarks y rendimiento

Cifras copiadas de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (referencia pre-cuantizacion, no medidas sobre el GGUF):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No hay benchmarks publicados especificos para las variantes GGUF de ggufvault; las cifras anteriores corresponden al modelo base antes de cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros): aproximadamente 6-7 GB en Q4_K_M, 7-8 GB en Q5_K_M, 8-9 GB en Q6_K y 10-11 GB en Q8_0, mas el proyector mmproj si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti para cuantizaciones altas con vision; A100/H100 solo si se busca throughput alto o contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M o Q5_K_M; en 6 GB conviene bajar a cuantizaciones iQuant IQ4 o inferencia parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con el formato original del base.
- Latencia y throughput: no disponible; depende del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Affine-I-9B-GGUF (este) | 9,41B | no disponible | MIT | GGUF en HF | Multimodal (vision/audio), tool calling, agente |
| Qwen3.5-9B | ~9B | no disponible | no disponible | HF | Referencia en los benchmarks del base; menor en SWE Pro y agentes |
| MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | HF | Modelo upstream del que deriva Affine-I-9B |
| Affine-I-9B (base) | 9,41B | no disponible | MIT | HF | Pesos sin cuantizar; mismo rendimiento sin perdida de cuantizacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen y MiMo hereda los sesgos de sus datasets, no auditados aqui.
- Riesgo de alucinacion: inherente a modelos de 9B; los benchmarks de agentes (AutomationBench 30,3, JobBench 18,3) indican margen de error considerable en tareas autonomos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y los idiomas soportados figuran como no disponibles; no asumir multilingue sin validar.
- Cuantizacion: las cifras de benchmarks son del base pre-cuantizacion; Q4_K_M y Q5_K_M pueden degradar tareas de codigo y razonamiento.
- Soporte de audio y video: la plantilla los contempla, pero no se confirma que los GGUF incluyan los proyectores necesarios; validar antes de usar.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del upstream MiMo por si anaden restricciones.
- Produccion: sin datos de latencia ni de contexto maximo verificado, requiere pruebas propias antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante iQuant: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
