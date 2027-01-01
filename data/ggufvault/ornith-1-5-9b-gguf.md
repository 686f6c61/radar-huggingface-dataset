# ggufvault/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Ornith-1.5-9B, desarrollado por ornith-ai y convertida por ggufvault mediante llama.cpp. El modelo base es un modelo de generacion de texto e imagen a texto (pipeline image-text-to-text) con arquitectura Qwen3_5ForConditionalGeneration, pensado para despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Con 9.650 millones de parametros segun la model card (9.197.093.888 parametros en los metadatos del Hub) y licencia MIT, la relevancia de esta ficha reside en que ofrece una via practica de ejecutar un modelo multimodal de casi 10B en hardware de consumo mediante cuantizacion estatica K-Quants (Q6_K, Q5_K_M, Q4_K_M) y un proyector multimodal separado (mmproj) para la torre de vision. El repositorio ocupa 22,6 GB e incluye plantilla de chat ChatML compatible con modo thinking.

La cuantizacion se ha calibrado con un corpus hibrido multi-dominio (chat multi-turno, tool calling, matematicas con cadena de razonamiento y codigo), lo que orienta el modelo hacia casos de uso conversacionales y de agentes con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Proyector multimodal | mmproj incluido en el repositorio |
| Plantilla de chat | ChatML estilo Qwen (con soporte de thinking), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 22,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que admite entradas de texto, imagen y video. La plantilla Jinja2 incrustada en los metadatos GGUF define tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma el soporte de imagenes por turno y la posibilidad de multiples imagenes o videos en una conversacion. El sistema de vision se distribuye como archivo mmproj aparte, el esquema habitual de llama.cpp para modelos con torre visual.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni sobre fases de alineacion (RLHF, DPO). Lo que si documenta esta ficha es el proceso de cuantizacion: conversion estatica K-Quant con llama.cpp calibrada sobre el corpus denominado GGUFVault v6 Hybrid (chat, tool, codigo y cadena de pensamiento), formado por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El soporte de modo thinking en la plantilla de chat sugiere capacidades de razonamiento extendido en el modelo base, aunque sin confirmacion documentada en los metadatos disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagen a texto (pipeline image-text-to-text) mediante proyector mmproj.
- Entrada de video con tokens especiales `video_pad` en la plantilla.
- Tool calling / function calling con formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y seccion `# Tools` en el mensaje de sistema.
- Modo thinking potenciado por una plantilla Qwen - Thinking-Ready.
- Soporte multilingue: no disponible (no se listan idiomas).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python, aunque esto no es garantia directa de calidad).
- Razonamiento matematico (gsm8k presente en el dataset de calibracion).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno e incorporar capturas o fotos enviadas por el usuario en el hilo, interpretandolas junto al contexto textual. Es adecuado porque admite imagenes por turno mediante tokens de vision y mantiene la plantilla ChatML estandarizada.
- Asistentes locales con tool calling: al soportar el formato `<tool_call>` y disponer de cuantizaciones Q4_K_M practicables en portatiles, se puede empaquetar en una aplicacion de escritorio (LM Studio o llama.cpp CLI) y conectar herramientas locales o API externas.
- Analisis de documentos escaneados en local: conversion de recibos, facturas o formularios a datos estructurados invocando el modelo como image-text-to-text con el mmproj, sin enviar informacion sensible a la nube.
- Agentes de codigo asistido en IDE: combinando modo thinking y salida estructurada con `<tool_call>`, puede razonar sobre planes de edicion y emitir llamadas a herramientas tipo aplicar patch o ejecutar tests.
- Resumen de videos cortos: la plantilla soporta tokens `video_pad`, por lo que se puede condensar contenido de clips breves en descripciones textuales en un pipeline offline.
- Evaluacion academica con razonamiento paso a paso: la calibracion incluye gsm8k y el modo thinking esta habilitado en la plantilla, lo que favorece respuestas detalladas con cadena de razonamiento para ejercicios de matematicas o puzzles.
- Chat de soporte tecnico con captura de pantalla: el usuario puede adjuntar imagenes del error y el asistente diagnosticar junto al texto, ejecutable integramente en un equipo con RTX 4060 Ti o equivalente.

## Benchmarks y rendimiento

La model card enlaza una imagen remota (`ornith_9b_eval.png`) con resultados del modelo base Ornith-1.5-9B pre-cuantizacion, pero los valores numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB para Q6_K (incluyendo overhead de contexto y mmproj), 9-10 GB para Q5_K_M y 7-8 GB para Q4_K_M. El repositorio completo ocupa 22,6 GB porque contiene todas las variantes.
- GPU recomendadas: NVIDIA RTX 4090, RTX 4080 o RTX 3090 para Q6_K con contexto amplio; RTX 4060 Ti 16 GB, RTX 4070 o similares para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; en RTX 3080 10 GB solo Q4_K_M con contexto reducido.
- No cabe practicamente en GPU de 8 GB (solo con mayor cuantizacion IQ3_M del repositorio i1 o ejecucion hibrida CPU+GPU).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien variable `--jinja` para usar la plantilla ChatML embebida. La libreria indicada en el Hub es transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF | 9,65B | no disponible | MIT | GGUF | Hub de Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | safetensors, GGUF | Hub |
| Qwen2.5-VL 7B | ~8B | 128K | Apache 2.0 (segun version) | safetensors, GGUF | Hub |
| Gemma 2 9B | 9,24B | 8K | Gemma Terms | safetensors, GGUF | Hub |

Nota: los datos de los modelos comparados son orientativos y no se han extraido de la informacion proporcionada en esta busqueda; se incluyen solo como referencia de categoria. Ornith-1.5-9B es aparentemente derivado o compatible con la arquitectura Qwen3.5 (por el tag `qwen3_5` y el identificador `Qwen3_5ForConditionalGeneration`), lo que lo situa en la misma familia de transformers multimodales que los Qwen-VL recientes.

## Limitaciones y advertencias

- No se han publicado card del modelo base con politicas de uso ni datos de sesgo; el riesgo de alucinacion en tareas factuales sin RAG es inherente a un modelo de 9B.
- Los idiomas soportados no estan documentados; no se puede asumir buen rendimiento en castellano sin evaluacion propia.
- La licencia MIT se hereda del modelo base y permite uso comercial, pero conviene verificar la cadena de licencias del modelo original Ornith-1.5-9B y de los datos de calibracion (OpenHermes, GSM8K, Python instructions) por si hubiera restricciones indirectas.
- La plantilla Jinja embebida prohibe imagenes o videos en el mensaje de sistema (excepcion explicita `System message cannot contain images/videos`); hay que respetarlo para no romper la generacion.
- El modelo se distribuye como cuantizacion estatica K-Quant; la degradacion respecto al modelo base en tareas sensibles (matematicas complejas, tool calling con argumentos largos) no esta documentada.
- El repositorio ocupa 22,6 GB; descargar solo el archivo de la cuantizacion y el mmproj para no saturar disco.
- No hay resultados de benchmarks numericos disponibles en la ficha; cualquier afirmacion de rendimiento debe validarse empiricamente antes de produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de cuantizaciones iMatrix del mismo autor: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Datasets usados en calibracion: https://huggingface.co/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
