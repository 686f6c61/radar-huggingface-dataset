# barozp/Qwen-3.5-28B-A3B-REAP-GGUF

## Resumen

Qwen-3.5-28B-A3B-REAP-GGUF es una compilacion de ficheros GGUF para llama.cpp del checkpoint podado 0xSero/Qwen3.5-28B, que a su vez deriva del modelo MoE Qwen/Qwen3.5-35B-A3B de Alibaba. El autor de esta cuantizacion es barozp, que convierte el safetensors BF16 original a formato GGUF y publica tres niveles: BF16, Q4_K_M e IQ3_XXS. El proposito es facilitar la ejecucion local del modelo podado en hardware de consumo mediante llama.cpp, sin necesidad de infraestructura de servidor.

El modelo subyacente es un transformer MoE hibrido con atencion lineal y atencion completa, 256 expertos enrutados por capa y aproximadamente 3B parametros activos por token, con una ventana de contexto de 262.144 tokens. La poda REAP elimina 51 de los 256 expertos enrutados por capa (se conservan 205), renormalizando los pesos del router y manteniendo 8 expertos activos por token. El checkpoint resultante contiene 28.239.147.648 parametros en los ficheros GGUF, que incluyen unicamente el modelo de texto (sin codificador de vision).

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de contexto largo y arquitectura MoE en equipos locales con 16-24 GB de VRAM en cuantizacion de 4 bits, si bien el autor no ha publicado mediciones de calidad, velocidad ni consumo de memoria. La licencia Apache-2.0 heredada del modelo original permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion completa), poda REAP de expertos |
| Parametros totales | 28.239.147.648 (28,24B) en los ficheros GGUF; el checkpoint fuente declara 28,69B incluyendo codificador de vision |
| Parametros activos | Aproximadamente 3B por token (8 expertos activos de 205 conservados por capa) |
| Longitud de contexto | 262.144 tokens (heredado de Qwen/Qwen3.5-35B-A3B) |
| Tipos de cuantizacion | BF16, Q4_K_M, IQ3_XXS |
| Idiomas soportados | Ingles (declarado en la model card); no se han verificado otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo original Qwen/Qwen3.5-35B-A3B emplea una arquitectura MoE con atencion hibrida: combina capas de atencion lineal con capas de atencion completa, 256 expertos enrutados por capa y aproximadamente 3B parametros activos por token sobre un total de 35B. El checkpoint intermedio 0xSero/Qwen3.5-28B aplica la tecnica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999) capa por capa, eliminando 51 de los 256 expertos enrutados de cada capa y conservando 205, con renormalizacion de los pesos del router y 8 expertos activos por token. El resultado reduce el total de parametros hasta aproximadamente 28,7B incluyendo el codificador de vision del checkpoint fuente.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` a BF16 y posteriormente con `llama-quantize` de llama.cpp b8565 para los niveles Q4_K_M e IQ3_XXS. La matriz de importancia (imatrix) para IQ3_XXS se genero con `llama-imatrix` sobre el split de test de WikiText-2 (`wiki.test.raw`), usado exclusivamente como datos de calibracion. La metadata del fichero IQ3_XXS registra 30 chunks, aunque el comando documentado en la model card indica `--chunks 128`, por lo que el comando publicado podria no coincidir con la ejecucion real. No se documenta el proceso de entrenamiento original de Qwen3.5-35B-A3B (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y finalizacion de prompts, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento multi-paso y arquitectura MoE con 8 expertos activos por token, heredada del modelo base Qwen3.5-35B-A3B.
- Ventana de contexto de 262.144 tokens en el modelo base, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling y function calling: no verificado en estos ficheros GGUF; la model card lo lista explicitamente como no medido.
- Capacidades multilingues: la model card declara solo ingles; no se ha verificado el resto de idiomas del modelo base.
- Capacidades de vision: no disponibles en estos ficheros (no se incluye fichero mmproj); el checkpoint fuente si contiene codificador de vision.
- Modo thinking: no documentado en la informacion disponible para esta cuantizacion.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con contexto largo gracias a los 262.144 tokens del modelo base, ejecutandose en llama.cpp con `llama-server` y una ventana configurable (`-c`) segun la VRAM disponible.
- Procesamiento de documentos extensos en equipo local: con el fichero Q4_K_M (17,26 GB) y una GPU de 24 GB, es posible cargar contratos, informes o codigo fuente de decenas de miles de tokens y realizar resumenes o extraccion de datos.
- Prototipado de agentes y tool calling en estaciones de trabajo: la arquitectura MoE con 3B parametros activos reduce el coste computacional por token frente a un modelo denso de 28B, lo que facilita iteraciones rapidas en entornos de desarrollo con llama.cpp u Ollama.
- Despliegue en entornos con RAM limitada: el fichero IQ3_XXS (11,15 GB) permite ejecutar el modelo en equipos con 16 GB de VRAM o en configuracion CPU+GPU parcial, a costa de una perdida de calidad no medida.
- Evaluacion comparativa de tecnicas de poda: investigadores que estudien REAP pueden usar estos GGUF como referencia practica del checkpoint podado frente al modelo original de 35B, aunque el autor no publica metricas de calidad.
- Generacion de codigo y texto tecnico en pipelines offline: al ser un modelo Apache-2.0 sin restricciones comerciales, puede integrarse en flujos internos de documentacion o autocompletado sin dependencia de APIs externas.
- Fine-tuning ligero o experimentacion con LoRA: el fichero BF16 (56,53 GB) sirve como base para adaptaciones posteriores, aunque requiere hardware de gama alta (A100 80 GB o varias GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se midio KLD, perplejidad ni puntuaciones de tarea para ningun fichero de este repositorio, y que los resultados del checkpoint BF16 publicados en la model card fuente no se reprodujeron aqui. Tampoco se midieron velocidad, VRAM/RAM pico, contexto largo, tool calling ni idiomas distintos del ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no midio el consumo pico. Como referencia, planificar el tamano del fichero mas la cache KV para el contexto configurado. El fichero Q4_K_M ocupa 17,26 GB y el IQ3_XXS 11,15 GB; el BF16 requiere 56,53 GB solo para los pesos.
- GPU recomendadas: no especificadas por el autor. Por tamano de fichero, el Q4_K_M encaja en GPU de 24 GB (RTX 4090, RTX 3090, A10G) con contexto moderado; el IQ3_XXS puede caber en 16 GB (RTX 4080, RTX 4060 Ti 16 GB) o en configuracion parcial CPU+GPU.
- Cabe en GPU de consumo: si, en los niveles Q4_K_M e IQ3_XXS, siempre que se ajuste la ventana de contexto para no exceder la VRAM.
- Opciones de despliegue: llama.cpp b8565 (build con el que se generaron los ficheros; no se verifico la carga), `llama-cli` y `llama-server` con API compatible con OpenAI. LM Studio, Ollama y Jan figuran como no probados en la model card.
- Latencia y throughput estimados: no disponibles; no se realizaron mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-3.5-28B-A3B-REAP-GGUF (este) | 28,24B (GGUF, solo texto) | ~3B | 262.144 | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-35B-A3B (original) | 35B | ~3B | 262.144 | Apache-2.0 | Pesos originales en Hugging Face |
| 0xSero/Qwen3.5-28B (checkpoint podado) | ~28,69B (con vision) | ~3B | 262.144 | Apache-2.0 | Safetensors BF16 |

No se dispone de comparaciones de rendimiento medidas entre estas variantes. La model card indica explicitamente que no se compararon otras compilaciones GGUF de este checkpoint ni de otras variantes podadas de Qwen3.5-35B-A3B.

## Limitaciones y advertencias

- Calidad no medida: no se calculo KLD, perplejidad ni puntuaciones de tarea para ningun fichero; no hay garantia de que la cuantizacion preserve la calidad del checkpoint BF16.
- Rendimiento no medido: velocidad, VRAM/RAM pico, comportamiento en contexto largo, tool calling e idiomas distintos del ingles no fueron verificados.
- Sin vision: estos GGUF no incluyen fichero mmproj, por lo que no aceptan entrada de imagenes aunque el checkpoint fuente tenga codificador de vision.
- Pocos niveles de cuantizacion: solo se ofrecen Q4_K_M e IQ3_XXS entre BF16 y el fichero mas pequeno, lo que limita el ajuste fino a la VRAM disponible.
- Inconsistencia en nombres de fichero: el IQ3_XXS empieza por `Qwen3.5-` mientras que los otros dos empiezan por `Qwen-3.5-`, lo que puede romper scripts automatizados.
- Imatrix no reproducible: la metadata del IQ3_XXS registra 30 chunks, pero el comando documentado usa `--chunks 128`; la receta publicada podria no coincidir con la ejecucion real.
- Sesgos y alucinaciones: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base, hereda los sesgos del modelo original sin analisis adicional.
- Idioma: la model card declara solo ingles; el uso en castellano no esta verificado.
- Licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-35B-A3B conviene revisar los terminos del modelo original y del checkpoint podado antes de un despliegue en produccion.
- Entorno de construccion: los ficheros se generaron en una maquina Windows local con llama.cpp b8565; no hay verificacion de carga en otras versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen-3.5-28B-A3B-REAP-GGUF
- Checkpoint podado fuente: https://huggingface.co/0xSero/Qwen3.5-28B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Paper REAP: https://arxiv.org/abs/2510.13999
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset WikiText-2 (calibracion): https://huggingface.co/datasets/Salesforce/wikitext
- Fichero BF16: https://huggingface.co/barozp/Qwen-3.5-28B-A3B-REAP-GGUF/blob/main/Qwen-3.5-28B-A3B-REAP-BF16.gguf
- Fichero Q4_K_M: https://huggingface.co/barozp/Qwen-3.5-28B-A3B-REAP-GGUF/blob/main/Qwen-3.5-28B-A3B-REAP-Q4_K_M.gguf
- Fichero IQ3_XXS: https://huggingface.co/barozp/Qwen-3.5-28B-A3B-REAP-GGUF/blob/main/Qwen3.5-28B-A3B-REAP-IQ3_XXS.gguf
