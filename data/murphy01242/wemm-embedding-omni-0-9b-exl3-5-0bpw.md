# murphy01242/WeMM-Embedding-Omni-0.9B-EXL3-5.0bpw

## Resumen

WeMM-Embedding-Omni-0.9B-EXL3-5.0bpw es una cuantizacion EXL3 de 5 bits del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-0.9B, desarrollado originalmente por el equipo de vision de WeChat (Tencent) y publicado bajo licencia Apache 2.0. La cuantizacion la firma el usuario murphy01242 y comprime las tres torres del modelo original (backbone de lenguaje, torre de vision y torre de audio basada en Whisper con Q-Former) a pesos nativos de ExLlamaV3 en formato trellis `mul1`, eliminando ademas el `lm_head` no utilizado.

El modelo resuelve el problema de generar embeddings unificados para texto, imagen y audio en un unico espacio vectorial, lo que permite recuperacion cross-modal (buscar imagenes con texto, audio con imagen, etc.) con un unico encoder. Frente al modelo base en BF16, esta version reduce el peso en disco a 0,97 GiB y el uso de VRAM a unos 527 MiB en modo omni completo, con una latencia de 9,4 ms en p50.

Es relevante porque demuestra que es posible ejecutar un encoder omni-modal de calidad en GPUs de consumo con un coste de VRAM por debajo de 1 GiB, manteniendo una similitud coseno superior a 0,995 respecto al modelo BF16. La arquitectura base es `qwen3_5` (transformer multimodal), con 472 millones de parametros reales en el checkpoint cuantizado y capacidad de embeddings con dimension reducible (MRL) hasta 1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con backbone de lenguaje, torre de vision Qwen3VLVisionModel y torre de audio Whisper + Q-Former |
| Parametros totales | 472.161.344 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5.0 bpw (backbone y audio), EXL3 6 bpw (vision), embeddings en BF16 |
| Idiomas soportados | no disponible (el corpus de calibracion es chino/ingles/codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis `mul1`, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un encoder omni-modal de tres torres: un backbone de lenguaje Qwen3.5, una torre de vision basada en Qwen3VLVisionModel y una torre de audio que combina Whisper con un Q-Former. Esta version cuantizada mantiene las tres torres en EXL3: el backbone a 5,0 bpw con codebook `mul1` y `out_scales=auto`, la vision a 6 bpw y el audio a 5 bpw con calibracion Hessiana real sobre audio y padding Hadamard alineado a 128 con slicing de salida sin perdida. Los embeddings de tokens (`embed_tokens`) se conservan en BF16 y se mantienen en CPU por defecto mediante `prefer_cpu` de ExLlamaV3, sin consumir VRAM.

La calibracion se realizo con un corpus publico bilingue (chino/ingles), codigo, Wiki y C4, con 320 filas de 1024 tokens formateadas con la plantilla de chat nativa de WeMM (etiquetas ``). No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion principal de esta ficha es la cuantizacion omni-modal completa en ExLlamaV3, incluyendo la torre de audio, algo poco habitual en el ecosistema EXL3.

## Capacidades

- Generacion de embeddings de texto con dimension configurable (MRL) hasta 1024.
- Embeddings de imagen a traves de la torre de vision.
- Embeddings de audio a traves de la torre Whisper + Q-Former.
- Recuperacion cross-modal: texto-a-imagen, imagen-a-texto, audio-a-texto, texto-a-audio, etc.
- Busqueda semantica y similitud coseno en un espacio vectorial unificado.
- Servidor compatible con la API `/v1/embeddings` de OpenAI incluido en el repositorio.
- Carga selectiva de torres (`load_vision`, `load_audio`) para ajustar el consumo de VRAM.
- Soporte de calibracion y ejecucion en GPUs Blackwell (verificado en NVIDIA GB10).
- No se documentan capacidades de tool calling, agentes ni generacion de texto (el `lm_head` se elimina).

## Casos de uso

- Busqueda multimodal en produccion: indexar un catalogo de imagenes y audios junto a descripciones textuales, y permitir consultas en lenguaje natural que recuperen el elemento correcto en un unico espacio vectorial. El bajo consumo (527 MiB en modo omni) permite desplegarlo junto a otros servicios en la misma GPU.
- Moderacion de contenido audiovisual: generar embeddings de clips de audio e imagenes subidas por usuarios y compararlos contra un conjunto de referencia de contenido prohibido mediante similitud coseno, con latencias de 9,4 ms p50.
- Sistemas de recomendacion cross-modal: representar articulos con imagen, audio de presentacion y texto en un mismo vector para calcular afinidad entre usuarios y productos sin necesidad de tres modelos separados.
- Asistentes de accesibilidad: transcribir y representar audio en el mismo espacio que texto e imagenes para construir interfaces que permitan buscar contenido hablado mediante consultas escritas o visuales.
- Deduplicacion y clustering de medios: agrupar imagenes y audios similares en grandes repositorios calculando distancias entre embeddings, con la ventaja de un unico modelo y un footprint de disco inferior a 1 GiB.
- Recuperacion aumentada (RAG) multimodal: indexar documentos que combinan texto, figuras y notas de audio en una base vectorial unica, y recuperar fragmentos relevantes para un LLM posterior.
- Servicio de embeddings compatible con OpenAI: desplegar `serve_wemm_exl3.py` en el puerto 11436 y sustituir llamadas a la API de OpenAI en pipelines existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento

Los datos disponibles son metricas de la cuantizacion frente al modelo base BF16, no benchmarks estandar de tareas (MMLU, etc.).

| Metrica | Valor |
|---|---|
| Calidad MMEB-v3 del modelo base (BF16) | 58,1 |
| Huella en disco (omni completo EXL3) | 0,97 GiB |
| VRAM GPU (solo texto + vision) | 457,9 MiB |
| VRAM GPU (omni completo: texto + vision + audio) | 526,9 MiB |
| VRAM pico en runtime | 600,5 MiB |
| Latencia por consulta (p50 / p95) | 9,4 ms / 11,0 ms |
| Recuperacion cross-modal 4-way (sanity) | 4/4 Top-1 |
| Coseno BF16 vs EXL3 (text_zh) | 0,995974 |
| Coseno BF16 vs EXL3 (text_en) | 0,998241 |
| Coseno BF16 vs EXL3 (image_photo) | 0,997147 |
| Coseno BF16 vs EXL3 (audio_clip) | 0,996970 |
| Coseno torre de audio EXL3 vs BF16 (3 clips) | 0,998853 / 0,998833 / 0,998487 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 457,9 MiB para texto + vision; 526,9 MiB para omni completo; 600,5 MiB de pico en runtime.
- GPU recomendadas: cualquier GPU compatible con ExLlamaV3; verificado en NVIDIA GB10 Blackwell. Se espera compatibilidad con RTX 3090, RTX 4090, A100 y H100, aunque no se documenta explicitamente.
- Cabe holgadamente en cualquier GPU de consumo con al menos 1 GiB de VRAM libre.
- Despliegue: ExLlamaV3 (runtime `wemm_omni_exl3.py` incluido) y servidor compatible con OpenAI (`serve_wemm_exl3.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 9,4 ms p50 y 11,0 ms p95 por consulta en GB10. Throughput no disponible.
- Los embeddings de tokens se mantienen en CPU por defecto (`prefer_cpu`), sin coste de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-EXL3-5.0bpw | 472 M | no disponible | texto, imagen, audio | Apache 2.0 | safetensors EXL3 |
| tencent/WeMM-Embedding-Omni-0.9B (base BF16) | ~0,9 B | no disponible | texto, imagen, audio | Apache 2.0 | safetensors BF16 |
| Alternativas de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings multimodales en la informacion proporcionada. La comparacion directa mas fiable es contra el modelo base BF16, del que esta version conserva una similitud coseno superior a 0,995 en las cuatro modalidades evaluadas.

## Limitaciones y advertencias

- Requiere ExLlamaV3 y el runtime personalizado incluido en el repositorio; no es compatible con transformers estandar ni con llama.cpp.
- El modelo es unicamente un encoder de embeddings: no genera texto (el `lm_head` se ha eliminado).
- Los idiomas soportados no estan documentados; la calibracion se hizo con corpus chino/ingles, por lo que el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta disponible; no se debe asumir una ventana larga.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero la similitud coseno puede producir falsos positivos en recuperacion con umbrales mal calibrados.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion al modelo base de Tencent.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad; conviene validar la calidad en el dominio propio antes de produccion.
- La cuantizacion a 5 bpw introduce una perdida minima pero medible (coseno ~0,996); para tareas de altisima precision puede ser preferible el modelo BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/WeMM-Embedding-Omni-0.9B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
