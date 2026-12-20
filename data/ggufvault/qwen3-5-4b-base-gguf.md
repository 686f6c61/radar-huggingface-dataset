# ggufvault/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 4.660 millones de parametros, disenado para ejecutarse localmente mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, ademas de un archivo mmproj para el componente de vision. La relevancia actual reside en que permite desplegar un modelo multimodal de ~4B parametros en hardware de consumo, con plantilla de chat ChatML embebida en cada GGUF y soporte de tool calling mediante etiquetas XML.

La licencia es Apache 2.0 y el modelo esta etiquetado como conversacional, con soporte de vision e image-text-to-text. El repo ocupa 10,4 GB en total y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.660 millones (4.326.350.848 segun metadatos del Hub; 4.66B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de texto e imagen (pipeline image-text-to-text). La plantilla Jinja2 embebida en el GGUF incluye logica para contar imagenes y videos y emitir los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma soporte de vision y video en el modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. Cada archivo GGUF incorpora la plantilla de chat `tokenizer.chat_template` (7.756 caracteres, formato ChatML con soporte de modo thinking) copiada del modelo base. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. El repo incluye un archivo mmproj para el proyector multimodal, necesario para el procesamiento de imagenes.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj.
- Soporte de video segun la plantilla de chat embebida (tokens `<|video_pad|>`).
- Tool calling / function calling mediante etiquetas `<tool_call>` con formato XML de `<function=...>` y `<parameter=...>`.
- Modo thinking (la plantilla se describe como "Thinking-Ready").
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con plantilla ChatML embebida, ejecutandose en Ollama o LM Studio sin configuracion adicional de formato.
- Analisis de imagenes en escritorio: gracias al archivo mmproj y al pipeline image-text-to-text, se puede usar para describir imagenes, extraer texto de capturas o responder preguntas sobre contenido visual en local.
- Automatizacion con tool calling: el formato XML de `<tool_call>` permite integrar el modelo en agentes que invocan funciones externas (APIs, busquedas, calculos) desde llama.cpp o servidores compatibles con OpenAI.
- Prototipado de agentes multi-paso: el modo thinking y el soporte de herramientas facilitan cadenas de razonamiento con llamadas a funciones en entornos de desarrollo.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs consumer y CPUs, adecuado para demos y pruebas offline.
- Clasificacion y resumen de documentos con imagenes: combinando texto e imagen en una misma conversacion, se puede resumir documentacion escaneada o capturas de pantalla.
- Integracion en Open WebUI o Jan: el GGUF con plantilla embebida se carga directamente en interfaces de chat locales para uso personal o de equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 10,4 GB en total, por lo que las cuantizaciones individuales Q4_K_M, Q5_K_M y Q6_K se situan aproximadamente entre 2,5 y 4 GB, mas el mmproj para vision.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, al tratarse de un modelo de ~4B parametros en GGUF cuantizado, es apto para GPUs consumer con 6-8 GB de VRAM (estimacion basada en el tamano, no confirmada por el autor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-Base-GGUF | ~4,66B | no disponible | apache-2.0 | GGUF (K-Quant) | Multimodal, tool calling, mmproj incluido |
| ggufvault/Qwen3.5-4B-Base-i1-GGUF | ~4,66B | no disponible | apache-2.0 | GGUF (iQuant) | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |
| Qwen/Qwen3.5-4B-Base | ~4,66B | no disponible | apache-2.0 | safetensors (original) | Modelo base sin cuantizar |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo base de 4B, cabe esperar limitaciones propias del tamano, pero no hay datos confirmados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes, y fue creado recientemente; no hay validacion comunitaria ni benchmarks publicados. Las cuantizaciones son estaticas K-Quant, no ponderadas; para cuantizaciones iQuant hay que acudir al repo separado.
- El modelo es una cuantizacion de terceros (ggufvault), no la publicacion oficial de Qwen; la fidelidad respecto al modelo base depende del proceso de conversion con llama.cpp.
- Para vision es necesario cargar el archivo mmproj junto con el GGUF; sin el, las capacidades de imagen no estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repo de cuantizaciones iQuant: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
