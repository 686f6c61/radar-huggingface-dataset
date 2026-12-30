# haihengh/Qwen3.6-35B-A3B-finch-4bit-vision

## Resumen

Qwen3.6-35B-A3B-finch-4bit-vision es un empaquetado para el motor de inferencia out-of-core FinchMoE del checkpoint Qwen/Qwen3.6-35B-A3B, un modelo MoE multimodal de ~35.000 millones de parametros totales con ~3.000 millones activos por token, publicado por el usuario haihengh el 27 de diciembre de 2026. No es un checkpoint de Transformers: los pesos se reorganizan en el contenedor propio `.finch` (manifiesto, pesos residentes, expertos enrutados empaquetados por capa, tokenizador y torre de vision).

El repack cuantiza a 4 bits los expertos enrutados (afine con grupo 64, escalas y sesgos en BF16), mantiene atencion, GDN, expertos compartidos y embeddings en 4 bits, y router y atencion lineal en 8 bits. Ademas incrusta la torre de vision original de Qwen3.6 (333 tensores BF16, 851,8 MiB) copiada byte a byte, de modo que el modelo puede procesar imagenes ademas de texto.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware con VRAM limitada o memoria unificada (por ejemplo, Apple Silicon), aprovechando la carga bajo demanda de expertos desde disco. El repositorio ocupa 20,9 GB y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion y GDN/atencion lineal (hereda la de Qwen3.6-35B-A3B), torre de vision ViT incluida |
| Parametros totales | ~35B (35B-A3B, segun el checkpoint base) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible (medido en 4K en la ficha del autor) |
| Tipos de cuantizacion | 4-bit en expertos enrutados, atencion, GDN, expertos compartidos y embeddings; 8-bit en router y atencion lineal; BF16 en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Finch `.finch` (manifest + `model_weights.bin` + `packed_experts/layer_XX.bin` + tokenizer + `vision/vision.safetensors`) |

Otros datos del artefacto: 256 expertos enrutados por capa x 40 capas, stride de 1.769.472 bytes por experto, pool de expertos de 18.119.393.280 bytes (16,88 GiB), pesos residentes de 1.894.721.536 bytes, tokenizador de 22.912.168 bytes, tamano total declarado de 20.952.704.434 bytes (19,51 GiB).

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion lineal/GDN combinada con atencion, 40 capas y 256 expertos enrutados por capa que activan ~3B parametros por token. El repack de FinchMoE no modifica la arquitectura ni reentrena: convierte el contenedor, cuantiza bloques concretos (expertos enrutados, atencion, GDN, expertos compartidos y embeddings a 4 bits; router y atencion lineal a 8 bits) y empaqueta cada capa de expertos en su propio fichero (`packed_experts/layer_XX.bin`) para permitir carga secuencial desde disco.

La torre de vision es la original de Qwen3.6 (`model.visual.*`), con 333 tensores BF16 (851,8 MiB), el config de vision y el preprocesador de Qwen3.6 copiados tal cual en `vision/`. Los bytes de texto son byte-identicos al build 4 bits solo texto del mismo autor (`Qwen3.6-35B-A3B-4bit.finch`, 49 ficheros compartidos con el mismo SHA-256); este repo solo anade el payload de vision. No hay datos publicados sobre corpus de entrenamiento, tokens, RLHF/DPO ni innovaciones de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B totales con ~3B activos.
- Codigo y matematicas: capacidades heredadas de Qwen3.6-35B-A3B (no verificadas en esta ficha).
- Vision: procesamiento de imagen + texto (pipeline `image-text-to-text`). El autor verifico la descripcion de una imagen de prueba de 512 px (cuadrado rojo, circulo azul, rectangulo verde y la palabra FINCH) con 284 tokens de prompt y 13,8 s de proceso.
- Multilingue: no disponible (idiomas no declarados en el repo).
- Tool calling y agentes: no documentado en la informacion disponible; depende del soporte del checkpoint base y de la plantilla de chat incluida en `tokenizer/`.
- Modo thinking: no documentado en la informacion disponible.
- Inferencia out-of-core con carga de expertos bajo demanda y payload de vision mapeado solo al codificar imagenes.

## Casos de uso

- VQA y descripcion de imagenes en local: usar el pipeline `image-text-to-text` con la torre de vision incluida para generar descripciones o responder preguntas sobre imagenes sin salir del dispositivo, aprovechando que la torre solo se mapea al procesar la imagen (~851,8 MiB extra).
- Asistentes multimodales en macOS/iOS: integrar el instalador en la app nativa FinchMoE, que descarga este repo y lo ofrece como fila "Qwen 3.6 35B-A3B 4-bit (Vision)", para chatbots locales de texto e imagen con privacidad total.
- Extraccion de informacion de capturas o fotos: clasificar y resumir imagenes de documentos simples, tickets o diagramas en flujos offline donde no se puede enviar la imagen a la nube.
- Evaluacion de MoE en hardware de consumo con memoria limitada: ejecutar un MoE de 35B en Mac con 36 GB (medido: 32,7 tok/s en decodificacion y 0,57 s de TTFT medio con prompts de 26-55 tokens) gracias al repack 4-bit y la carga por capas de expertos.
- Prototipado de agentes multimodales sin GPU de datacenter: usar el CLI `FinchMoECLI` con `messages.json` para experimentar con razonamiento y vision en pipelines locales sencillos.
- Comparativa de cuantizaciones para seleccion de despliegue: usar la paridad 4-bit texto vs 4-bit vision (32,7 vs 33,1 tok/s) para presupuestar almacenamiento (20,95 GB vs 20,01 GB) y memoria pico (~1,34 GB de RSS en servidor en los prompts medidos).
- Investigacion en tecnicas de inferencia out-of-core: emplear los expertos empaquetados en ficheros por capa para estudiar politicas de prefetch, cache y almacenamiento externo sobre modelos MoE reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta solo mediciones de inferencia en Apple M5 Max (36 GB), macOS 27.2.1, contexto 4K, temperatura 0, max 256 tokens nuevos, tres prompts de 26/55/36 tokens:

| Modelo | Instalado | TTFT medio | Prefill (tok/s) | Decode (tok/s) | Total medio |
|---|---:|---:|---:|---:|---:|
| Qwen3.6 35B 4-bit vision (este repo) | 20,95 GB | 0,57 s | ~76 | 32,7 | 7,60 s |
| Qwen3.6 35B 3-bit vision | 16,93 GB | 0,29 s | ~132 | 40,8 | 5,65 s |
| Qwen3.6 35B 4-bit texto | 20,01 GB | 0,62 s | ~64 | 33,1 | 7,47 s |

Prueba de vision (imagen 512 px, 284 tokens de prompt, 13,8 s incluyendo prefill desde volumen externo): respuesta correcta describiendo las figuras y la palabra FINCH. Pico de RSS del servidor: ~1,34 GB en los prompts medidos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 20,95 GB de instalacion (16,88 GiB de pool de expertos, 1,89 GB residentes, 851,8 MiB de torre de vision). Al ser out-of-core, los expertos se cargan por capadas desde disco, por lo que el pico residente medido es muy inferior (~1,34 GB de RSS en servidor); se recomienda almacenamiento rapido (SSD) con al menos ~21 GB libres.
- GPU recomendadas: el motor FinchMoE esta disenado para Mac/iOS (Apple Silicon). No hay datos de despliegue en A100, H100, RTX 4090 u otras GPU NVIDIA en la informacion disponible.
- Hardware de consumo: medido en Apple M5 Max de 36 GB; con ~21 GB de instalacion y carga bajo demanda deberia caber en Mac con 24-32 GB de memoria unificada (no verificado); no disponible para GPUs consumer de 16 GB o menos.
- Opciones de despliegue: motor FinchMoE (`FinchMoECLI` y app Mac/iOS) exclusivamente; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario `.finch`.
- Latencia y throughput estimados: medido a 32,7 tok/s de decodificacion, ~76 tok/s de prefill y 0,57 s de TTFT medio en M5 Max con disco externo; el 3-bit del mismo autor alcanza 40,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-finch-4bit-vision (este) | ~35B totales / ~3B activos | no disponible (testeado a 4K) | 32,7 tok/s decode en M5 Max | Apache 2.0 | `.finch`, solo FinchMoE |
| Qwen3.6-35B-A3B-finch-4bit (solo texto, hermano) | ~35B / ~3B | no disponible | 33,1 tok/s decode en M5 Max | Apache 2.0 | `.finch`, solo FinchMoE |
| Qwen3.6-35B-A3B-finch-3bit-vision (hermano) | ~35B / ~3B | no disponible | 40,8 tok/s decode en M5 Max, 16,93 GB | Apache 2.0 | `.finch`, solo FinchMoE |
| Qwen/Qwen3.6-35B-A3B (base BF16) | ~35B / ~3B | no disponible en esta ficha | no disponible | Apache 2.0 | safetensors (BF16), ampliamente soportado |

La comparativa con modelos de otros laboratorios de tamano o tarea similar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario `.finch`: no carga en Transformers, llama.cpp, vLLM ni Ollama; requiere el motor FinchMoE y sus apps, lo que limita la portabilidad.
- Calidad de cuantizacion: los expertos y embeddings estan a 4 bits y el router a 8 bits; no hay datos de perdida de precision frente al checkpoint BF16.
- Torre de vision en BF16 mapeada solo al codificar imagen: los consumidores solo texto deben apuntar a la version texto o el runtime puede rechazar el directorio `vision/`.
- Idiomas y capacidades exactas no documentadas: no se pueden garantizar cobertura multilingue, tool calling ni razonamiento en modo thinking sin probar el checkpoint base.
- Sin benchmarks publicados: no hay comparativas objetivas frente a otros modelos; solo metricas de throughput en un Apple M5 Max concreto.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no hay evaluaciones de seguridad en la informacion disponible.
- Rendimiento dependiente del almacenamiento: los expertos se leen desde disco; un volumen externo o lento empeora latencia (en la prueba de vision, 13,8 s para 284 tokens de prompt).
- Repositorio recien creado (27-12-2026) sin descargas ni likes: ecosistema y soporte comunitario inexistentes por ahora.
- Licencia Apache 2.0 en el repo, pero al ser obra derivada de Qwen/Qwen3.6-35B-A3B se deben cumplir tambien las condiciones de la licencia upstream.
- El instalador omite `verified-install.json` por diseno; la verificacion se hace reescribiendo el recibo localmente contra `manifest.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haihengh/Qwen3.6-35B-A3B-finch-4bit-vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Hermano 3-bit con vision: https://huggingface.co/haihengh/Qwen3.6-35B-A3B-finch-3bit-vision
- Motor FinchMoE: https://github.com/haihengh/finchMoE
