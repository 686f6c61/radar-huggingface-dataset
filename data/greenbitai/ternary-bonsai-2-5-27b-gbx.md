# GreenBitAI/Ternary-Bonsai-2.5-27B-gbx

## Resumen

Ternary Bonsai 2.5 27B en formato gbx es un empaquetado realizado por GreenBitAI del modelo Ternary Bonsai 2.5 27B de Prism ML, un modelo multimodal de 27.000 millones de parametros con pesos ternarios (2 bits) que procesa texto e imagenes. GreenBitAI redistribuye los pesos sin modificar (revision aa432fd0 del repositorio original) y anade el cabezal de prediccion multi-token (MTP) de Prism ML, renombrando sus tensores, para que la decodificacion especulativa funcione directamente con el runtime gbx-lm del propio GreenBitAI.

El modelo ocupa 8,6 GB en disco y esta pensado para ejecutarse en hardware de consumo: Apple Silicon (macOS 15 o superior) y NVIDIA DGX Spark (GB10). Con el cabezal de borrador activado alcanza 86 tokens por segundo en un Mac Studio M2 Ultra y 62 en un DGX Spark con prompts cortos, segun las mediciones del autor. Su interes radica en combinar un modelo de 27B con cuantizacion ternaria extrema y decodificacion especulativa verificada por el propio modelo, manteniendo ventanas de contexto de hasta 262.144 tokens.

La arquitectura es la de Bonsai 2 (no se detalla en la informacion disponible), con nuevos pesos y torre de vision incluida. El pipeline es image-text-to-text y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (misma arquitectura que Bonsai 2, segun el autor) |
| Parametros totales | 27B (pesos ternarios, 2 bits) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun configuracion de Codex en la model card) |
| Tipos de cuantizacion | Ternaria (2 bits); en DGX Spark el modelo se mantiene en forma de 1,6 bits tras la carga |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); repo de 8,9 GB; pesos de 8,6 GB en disco |

## Arquitectura y entrenamiento

Segun la model card, Ternary Bonsai 2.5 comparte arquitectura con Bonsai 2 y solo cambian los pesos. Los pesos son ternarios (2 bits), lo que reduce el modelo de 27B a 8,6 GB en disco. Incluye una torre de vision para entrada de imagenes junto con texto, y un cabezal de prediccion multi-token (MTP) de segunda version (`mtp/mtp-v2-head.safetensors` en el repositorio original de Prism ML) que GreenBitAI renombra para gbx-lm.

El entrenamiento no se describe en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. La innovacion operativa destacable es la decodificacion especulativa: cada token propuesto por el cabezal MTP es verificado por el propio modelo, de modo que la salida es la del modelo y el cabezal solo reduce pasadas sobre los pesos. Desde gbx-lm v0.8.14 el cabezal se activa por defecto (`GBX_QWEN35_MTP=off` lo desactiva).

## Capacidades

- Generacion de texto conversacional y razonamiento: la model card indica que el modelo razona antes de responder, por lo que conviene fijar `--max-tokens` generoso.
- Comprension de imagenes: pipeline image-text-to-text, con entrada de imagenes como partes `image_url` de la API OpenAI (base64 `data:` URL) o con `--images` en CLI.
- Contexto largo de hasta 262.144 tokens (configuracion de ejemplo para Codex).
- Decodificacion especulativa integrada mediante cabezal MTP verificado por el modelo.
- Servidor compatible con OpenAI (`/v1/chat/completions`), Codex (`/v1/responses`) y Claude Code (`/v1/messages`) en el mismo puerto.
- Uso como agente de codigo: integracion documentada con Codex (`codex -p gbx`) y Claude Code.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo locales: configurar Codex o Claude Code contra el servidor gbx-lm en `127.0.0.1:11688` con `model_context_window = 262144` permite asistencia de codigo en local, sin Python y sobre un Mac o un DGX Spark.
- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens y la torre de vision permiten resumir o preguntar sobre informes que combinan texto extenso y figuras, con decodificacion rapida (62 tokens/s tras un documento de 16k en M2 Ultra).
- Asistente conversacional en estacion de trabajo Apple Silicon: el modelo y el cabezal caben en unos 10 GB de memoria mas la cache, apto para Mac Studio o Mac con Apple Silicon con macOS 15 o superior.
- Prototipado de aplicaciones multimodales: la compatibilidad con la API OpenAI (`/v1/chat/completions`, imagenes como `image_url` en base64) permite cambiar de proveedor sin reescribir el cliente.
- Inferencia de bajo consumo en DGX Spark: sobre GB10 con CUDA 13, el modelo se mantiene en 1,6 bits tras la carga y alcanza 62 tokens/s (corto), 37 tokens/s (tras 16k) y 58 tokens/s (respuesta de 2.048 tokens) con el cabezal activo.
- Investigacion sobre cuantizacion ternaria y decodificacion especulativa: el repositorio permite comparar con Bonsai 2 usando el mismo runtime y medir el efecto del cabezal MTP (86 frente a 61 tokens/s en M2 Ultra con prompt corto).

## Benchmarks y rendimiento

La model card solo publica mediciones de velocidad (decodificacion en tokens por segundo, greedy, sin modo thinking, una peticion a la vez, gbx-lm v0.8.10, medido el 2026-12-09 frente a Bonsai 2):

| Modelo | Mac Studio (M2 Ultra) | DGX Spark |
|---|---|---|
| Bonsai 2.5, cabezal activado | 86 / 62 / 84 | 62 / 37 / 58 |
| Bonsai 2.5, sin cabezal | 61 / 52 / 61 | 31 / 26 / 31 |
| Bonsai 2, cabezal activado | 84 / 61 / 75 | 61 / 37 / 49 |

Los tres valores corresponden a: prompt corto / tras documento de 16k tokens / respuesta de 2.048 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el modelo y su cabezal de borrador ocupan aproximadamente 10 GB, mas la cache de la conversacion.
- Apple Silicon: macOS 15.0 o superior, arm64; no existe compilacion para Intel; el binario de gbx-lm no requiere Python. Sondeo superior: Mac Studio M2 Ultra con 86 tokens/s de decodificacion.
- NVIDIA: solo NVIDIA DGX Spark (GB10) en Linux arm64 con glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver con soporte CUDA 13; no requiere CUDA toolkit ni Python.
- GPU de consumo (RTX 4090 y similares): no soportadas por gbx-lm segun la model card; no hay datos de VRAM para ese escenario.
- Opciones de despliegue: gbx-lm (binarios `gbx_lm-darwin-arm64` y `gbx_lm-linux-arm64` desde las releases de GitHub), con API OpenAI-compatible en el puerto 11688, CLI `gbx_lm generate` y `gbx_lm chat`, y soporte de codex y claude. vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: 86/62/84 tokens/s en M2 Ultra y 62/37/58 en DGX Spark con cabezal activado (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (gbx) | 27B, ternarios 2-bit | 262.144 | 86/62/84 tok/s en M2 Ultra; 62/37/58 en DGX Spark | Apache 2.0 | GreenBitAI/Ternary-Bonsai-2.5-27B-gbx |
| Ternary Bonsai 2.5 27B (mlx-2bit) | 27B, ternarios 2-bit | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit |
| Ternary Bonsai 2 27B (gbx) | 27B, ternarios | No disponible en esta ficha | 84/61/75 tok/s en M2 Ultra; 61/37/49 en DGX Spark | No disponible en esta ficha | GreenBitAI/Ternary-Bonsai-2-27B-gbx |

Solo se dispone de datos de comparacion frente a Bonsai 2 del mismo autor; no hay datos de calidad frente a modelos densos o MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modelo razona antes de responder y la decodificacion especulativa no altera la salida del modelo, pero no se ofrecen evaluaciones de fiabilidad.
- Plataformas restringidas: gbx-lm solo funciona en Apple Silicon (macOS 15+) y en NVIDIA DGX Spark (GB10); otras maquinas Linux no estan soportadas por ahora.
- Memoria: los 10 GB de modelo y cabezal no incluyen la cache de conversacion; los contextos de 262.144 tokens aumentan sustancialmente el consumo de memoria (no cuantificado en la informacion disponible).
- Idioma: no se especifican idiomas soportados, por lo que la calidad multilingue no esta garantizada por la documentacion.
- Requiere fijar `--max-tokens` generoso: el razonamiento previo a la respuesta consume tokens del limite.
- Licencia Apache 2.0: permite uso comercial; los pesos originales son de Prism ML (revision aa432fd0) y el empaquetado de GreenBitAI incluye el cabezal renombrado.
- El modelo en DGX Spark se mantiene en forma de 1,6 bits tras la carga, lo que puede implicar una precision efectiva distinta a la de 2 bits.
- Si Codex o Claude Code solicitan un modelo auxiliar, todos los nombres configurados deben ser modelos servidos por este servidor.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2.5-27B-gbx
- Repositorio base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo anterior: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2-27B-gbx
- Runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Releases de gbx-lm: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz (macOS) y `gbx_lm-linux-arm64.tar.gz` (Linux arm64)
