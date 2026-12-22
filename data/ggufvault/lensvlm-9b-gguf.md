# ggufvault/LensVLM-9B-GGUF

## Resumen

LensVLM-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LensVLM-9B de Apple, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo base es un vision-language model de aproximadamente 9.400 millones de parametros, construido sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), lo que lo situa en la familia de modelos Qwen con soporte nativo de imagenes y video.

El repositorio ofrece cuantizaciones estaticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) junto con el proyector multimodal (`mmproj`) necesario para procesar imagenes. Su relevancia actual radica en que permite desplegar un VLM de casi 9.400 millones de parametros en hardware de consumo, manteniendo capacidades de conversacion multi-turno, tool calling y contexto largo, algo reservado habitualmente a infraestructura de servidor.

La model card destaca dos rasgos tecnicos diferenciales: soporte de contexto largo y una tecnica de compresion visual-texto (visual-text compression) que reduce el coste de procesar imagenes en la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card declara 9,41B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetado como "long-context" sin cifra) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |
| Modelo base | apple/LensVLM-9B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 30,9 GB |
| Metodo de cuantizacion | GGUF estatico con llama.cpp + mmproj |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una familia transformer multimodal de Qwen que integra un codificador visual con un LLM de texto y proyecta las representaciones visuales al espacio de embeddings del modelo de lenguaje. La model card menciona explicitamente capacidades de vision y video (la plantilla Jinja contempla tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), lo que confirma un pipeline image-text-to-text con soporte de multiples imagenes o videos por conversacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de atencion o decodificacion especulativa. Lo unico documentado en este repositorio es el proceso de cuantizacion: calibracion con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, codigo y chain-of-thought), combinando `calibration_datav5.txt` de Bartowski con `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`, usando 40 chunks de 512 tokens (unos 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Soporte de video segun la plantilla Jinja del tokenizador (tokens de video pad).
- Tool calling y function calling con formato `<tool_call>` y `<function=...>` documentado en la plantilla.
- Modo "thinking" (razonamiento extendido) heredado de Qwen3.5, con plantilla preparada para ello.
- Contexto largo (etiquetado como long-context, sin cifra concreta).
- Compresion visual-texto para reducir el consumo de tokens al procesar imagenes.
- Capacidades multilingues: no disponibles en los metadatos del repo.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir imagenes de facturas, formularios o contratos y extraer campos estructurados, aprovechando el soporte multimodal y el tool calling para devolver JSON.
- Atencion al cliente con soporte visual: conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos, con contexto largo para mantener el historial.
- Automatizacion de QA visual en CI/CD: integracion via llama.cpp o Ollama para comparar capturas de interfaz contra referencias y detectar regresiones visuales.
- Asistente de accesibilidad: descripcion de imagenes y videos para usuarios con discapacidad visual, ejecutandose en local por privacidad.
- Analisis de video corto: la plantilla soporta tokens de video, util para resumen de clips o extraccion de eventos en grabaciones de vigilancia o demo.
- Agente de escritorio con vision: combinacion de tool calling y vision para que un agente local interprete la pantalla y ejecute acciones sobre aplicaciones.
- Prototipado de asistentes multimodales en portatil: con cuantizacion Q4_K_M cabe en GPU consumer de 8-12 GB, ideal para desarrollo sin coste de API.
- Clasificacion y etiquetado de imagenes en lotes: pipeline offline con llama.cpp server y peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales (MMMU, DocVQA, etc.) para el modelo cuantizado ni para el base.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: ~9,5-10,5 GB (pesos ~9,5 GB) + overhead de contexto y mmproj.
  - Q6_K: ~7,5-8,5 GB.
  - Q5_K_M: ~6,5-7,5 GB.
  - Q4_K_M: ~5,5-6,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q6_K/Q5_K_M; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M.
- Cabe en GPU consumer: si, desde Q4_K_M en GPUs de 8 GB con contexto reducido; Q5_K_M y superiores requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp (CLI y server), Ollama, LM Studio, Jan, Open WebUI. El repo incluye `mmproj` para vision; se necesita cargar ambos ficheros.
- Latencia y throughput: no disponibles; dependen de GPU, cuantizacion y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LensVLM-9B-GGUF (este) | ~9,4B | no disponible (long-context) | Si (imagen y video) | apple-amlr | GGUF en HF |
| Qwen2.5-VL-7B | ~7,6B | 32K (ampliable) | Si (imagen y video) | Apache 2.0 / Qwen | GGUF, safetensors |
| Llama 3.2 Vision 11B | ~10,6B | 128K | Si (imagen) | Llama 3.2 Community | GGUF, safetensors |
| InternVL 2.5 8B | ~8B | 4K-32K segun config | Si (imagen y video) | MIT / InternLM | GGUF, safetensors |

Nota: los datos de los modelos comparables son de referencia general; no se dispone de comparativas oficiales publicadas en la informacion del repositorio.

## Limitaciones y advertencias

- Licencia `apple-amlr`: es una licencia propia de Apple con posibles restricciones de uso comercial; revisar los terminos antes de desplegar en produccion.
- No se documentan idiomas soportados; el rendimiento en castellano no esta garantizado.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas no esta verificado.
- Riesgo de alucinacion inherente a los VLM, especialmente en OCR de documentos densos o imagenes de baja resolucion.
- La cuantizacion K-quant introduce degradacion frente al modelo original en tareas de vision fina (lectura de texto pequeno, detalles).
- El contexto largo esta etiquetado pero sin cifra; no asumir 128K sin verificar en el modelo base.
- Requiere cargar `mmproj` ademas del fichero GGUF; un despliegue solo con el GGUF pierde la capacidad visual.
- El modelo base `apple/LensVLM-9B` puede tener restricciones adicionales no reflejadas en el repo cuantizado.
- Repositorio con 0 likes y creado recientemente (diciembre de 2026): validar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linea upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo de cuantizaciones iQuant: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
