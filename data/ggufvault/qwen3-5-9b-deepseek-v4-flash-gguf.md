# ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-GGUF

## Resumen

Qwen3.5-9B-DeepSeek-V4-Flash-GGUF es la edicion cuantizada en formato GGUF de Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash, un modelo multimodal (image-text-to-text) de 9.650 millones de parametros derivado de la familia Qwen3.5 y afinado mediante destilacion de datos de tipo cadena de pensamiento larga (long-CoT) procedentes de DeepSeek V4 Flash. La cuantizacion la publica ggufvault, un repositorio especializado en empaquetar pesos GGUF estaticos (K-Quants) listos para llama.cpp, Ollama, LM Studio y Open WebUI.

El modelo resuelve el problema de desplegar localmente un modelo de razonamiento multimodal con capacidad de tool calling y plantilla de chat compatible con modo "thinking", sin necesidad de GPUs de centro de datos. Al estar empaquetado con el proyector de vision (`mmproj`) y la plantilla Jinja2 embebida, permite interactuar con imagenes y texto desde un unico fichero GGUF.

Ahora mismo su relevancia es acotada: el repositorio se creo el 30 de diciembre de 2026 y registra cero descargas y cero "likes" en el Hub, lo que indica que es una publicacion reciente sin validacion comunitaria. La licencia Apache 2.0 hace viable el uso comercial, siempre que se respeten los terminos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,65 B segun la model card; 9.197.093.888 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (GGUF estatico K-Quants); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision; safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa conjuntamente imagenes y texto (pipeline `image-text-to-text`). Incluye un modulo de proyeccion visual (`mmproj`) que se distribuye junto a los pesos cuantizados. La plantilla de chat es ChatML de Qwen, con soporte para razonamiento ("thinking-ready"), marcas `<tool_call>`/`</tool_response>` para llamadas a funciones y plantilla Jinja2 embebida en `tokenizer.chat_template` (4.047 caracteres).

El linaje del modelo es: `unsloth/Qwen3.5-9B` → `Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash` → esta cuantizacion GGUF. El afinado del modelo base se realizo mediante SFT sobre el dataset `Jackrong/DeepSeek-V4-Distill-8000x`, una destilacion de cadenas de pensamiento largas (long chain-of-thought) de DeepSeek V4 Flash. No se especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantizacion se genero con llama.cpp y funciona con corpus de calibracion propio de ggufvault ("bartowski_v6 GGUFVault v6 Hybrid: Chat + Tool + Code + CoT"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en conversacion multiturno, tool calling, matematicas con razonamiento y codigo.

## Capacidades

- Generacion de texto y razonamiento implicito con cadenas de pensamiento largas (long-CoT), heredadas del proceso de destilacion.
- Comprension de imagenes: pipeline image-text-to-text con modulo `mmproj`.
- Tool calling y function calling mediante bloques `<tool_call>` en XML/JSON, con soporte multi-step definido en la plantilla Jinja.
- Multiples idiomas declarados: ingles, chino, coreano, japones, espanol y ruso.
- Generacion de codigo y resolucion de problemas matematicos, favorecida por el corpus de calibracion (gsm8k, Python instructions).
- Modo "thinking" preparado a nivel de plantilla de chat.
- Compatibilidad directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente multimodal: un asistente que recibe capturas de pantalla o fotos de productos y responde en varios idiomas; el soporte de ChatML con system prompt y multiturno lo hace directo en llama-server o Ollama.
- Extraccion de datos de imagenes en backend: procesar facturas, tickets o documentos escaneados y devolver JSON mediante tool calling, aprovechando el bloque `<tool_call>`.
- Asistente de programacion local: integrado en editores por llamada a API compatible con OpenAI, generando parches con razonamiento intermedio activado por la plantilla.
- Soporte tecnico autonomo con agentes: la plantilla incorpora `<tool_response>` para encadenar varios pasos de herramientas sin reescribir el prompt.
- Traduccion y documentacion multilingue: cubre seis idiomas (en, zh, ko, ja, es, ru) en un unico modelo de 9,65 B desplegable en estacion de trabajo.
- Investigacion academica de tecnicas de destilacion: reproducir el pipeline SFT sobre `DeepSeek-V4-Distill-8000x` para evaluar como se transfieren cadenas de pensamiento largas a un modelo de 9 B.
- Educacion y tutoria con apoyo visual: explicaciones paso a paso de ejercicios (matematicas, ciencias) combinando texto e imagenes en un entorno local sin coste de API.

## Benchmarks y rendimiento

La model card incluye enlaces a imagenes publicadas en el repositorio del modelo base (`dsv4_performance`, "Evaluation Report" y "Comparison Method"), pero no transcribe cifras numericas. Por tanto:

| Benchmark | Qwen3.5-9B-DeepSeek-V4-Flash (base) | GGUF Q8_0 / Q6_K / Q5_K_M |
|---|---|---|
| MMLU | no disponible (solo imagen) | no disponible |
| HumanEval | no disponible (solo imagen) | no disponible |
| GSM8K | no disponible (solo imagen) | no disponible |
| Otros | no disponible | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible. La unica comparacion de calidad disponible es cualitativa (perdida tras cuantizacion) y depende del repositorio de iQuants mencionado en la model card.

## Requisitos de hardware

- VRAM para Q8_0: ~10-11 GB solo para pesos (9,65 B × 1 byte); ~11-12 GB con contexto tipico y KV cache.
- VRAM para Q6_K: ~8-9 GB; Q5_K_M: ~6,5-7,5 GB.
- Repo del Hub: 25,8 GB (contiene los tres cuantos completos con mmproj).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) ejecuta Q8_0 con holgura; RTX 4080/4070 Ti (16 GB) ejecuta Q8_0 con contexto moderado o Q6_K; A10/A100/H100 no son necesarias, pero utiles si se quiere servir a varios usuarios.
- Consumer GPU: si cabe en tarjetas de 8-12 GB con Q5_K_M o Q6_K; en tarjetas de 6 GB conviene retroceder a los iQuants (IQ4_NL, IQ4_XS, IQ3_M) del repositorio `ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF`.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan, Open WebUI. No se habilita vLLM con el formato GGUF entregado.
- Latencia y throughput: no disponibles. No hay cifras publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-GGUF | 9,65 B | no disponible | Apache 2.0 | Hub, GGUF | Destilado de DeepSeek V4 Flash, multimodal |
| Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash | 9,65 B | no disponible | Apache 2.0 | Hub, safetensors | Modelo base sin cuantizar |
| unsloth/Qwen3.5-9B | 9 B aprox. | no disponible | Apache 2.0 | Hub | Modelo origen de la cadena Qwen3.5-9B |
| ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF | 9,65 B | no disponible | Apache 2.0 | Hub, GGUF iQuant | Cuantizacion alternativa con imatrix |

No se especifican cifras de rendimiento comparativas en la documentacion disponible; las alternativas de otros desarrolladores (Llama 3.x 8 B, Qwen2.5 7 B, Mistral 7 B) no aparecen referenciadas en la model card.

## Limitaciones y advertencias

- Riesgo de alucinacion no documentado en la model card; los modelos con cadenas de pensamiento largas pueden producir razonamientos plausibles pero incorrectos, especialmente en matematicas.
- Repositorio recien creado (30 de diciembre de 2026) con cero descargas y cero likes: sin validacion externa de calidad ni de la fidelidad de la cuantizacion.
- Las cifras de benchmarks solo se presentan como imagenes en el repositorio del modelo base, por lo que no hay comparacion objetiva publicada del efecto de las cuantizaciones Q6_K y Q5_K_M.
- No se especifica la longitud de contexto efectiva; el rendimiento con contextos largos no se ha evaluado en la documentacion disponible.
- El uso comercial esta permitido por Apache 2.0, pero el modelo base proviene de Qwen3.5 y conviene revisar el aviso de licencia del repositorio original antes de integrar en produccion.
- Seis idiomas declarados, pero sin evaluaciones independientes por idioma; el espanol no dispone de datos especificos.
- La cuantizacion Q5_K_M puede degradar tareas de razonamiento con cadenas de pensamiento largas, en las que los errores se acumulan pasos a lo largo del CoT.
- Modelo multimodal cuantizado: el modulo `mmproj` debe cargarse aparte en llama.cpp, y no todos los clientes (Ollama, LM Studio, Open WebUI) tienen el mismo soporte de vision en GGUF.
- Existen dos repositorios gemelos (`-GGUF` y `-i1-GGUF`); mezclar cuantos de ambos en un mismo despliegue no esta soportado.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-GGUF
- Variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash
- Modelo origen Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset de destilacion: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de rendimiento (base, dsv4_performance): https://cdn-uploads.huggingface.co/production/uploads/66309bd090589b7c65950665/iBQ7B-z3bpdmsJkdmEPGC.png
- Informe de evaluacion (imagen): https://cdn-uploads.huggingface.co/production/uploads/66309bd090589b7c65950665/GtqFy-my7GXQ3xRRXTxYp.png
- Metodologia comparativa (imagen): https://cdn-uploads.huggingface.co/production/uploads/66309bd090589b7c65950665/-w7X_kpErCPYV5QHB-jw3.png
