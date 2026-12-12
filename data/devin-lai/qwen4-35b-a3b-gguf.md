# devin-lai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por el usuario devin-lai para su uso con llama.cpp. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) orientado a conversacion y a tareas de imagen-texto, con soporte de prediccion multi-token (MTP) y capacidades multimodales opcionales mediante un proyector de vision separado.

El paquete incluye pesos de expertos calibrados en 4, 5, 6 y 8 bits, la capa MTP actualizada y todos los embeddings de n-gramas, lo que permite decodificacion especulativa. El autor reporta un rendimiento de 87,9 tokens/s en un Apple M5 Pro con MTP activado, frente a los 51,2 tokens/s de la generacion estandar sin MTP.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de gran tamano en hardware de consumo o estaciones de trabajo con memoria unificada, manteniendo el soporte multimodal mediante un fichero adicional de 0,90 GB. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con capa de prediccion multi-token (MTP) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de prueba documentada (no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Pesos de expertos calibrados en 4, 5, 6 y 8 bits; paquete principal en Q4_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards divididos y proyector de vision F16 separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atencion estandar tipo transformer. La cuantizacion GGUF preserva la capa MTP, que actua como cabecera de borrador para decodificacion especulativa, y mantiene los embeddings de n-gramas en un shard independiente de 11,52 GB que llama.cpp lee bajo demanda mediante carga perezosa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta distribucion es la calibracion por bits de los pesos de expertos (4, 5, 6 y 8 bits) y la inclusion del proyector de vision en F16 como fichero opcional, lo que permite activar capacidades multimodales sin recargar el paquete de texto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activable mediante el flag `--reasoning on` (etiquetas think).
- Procesamiento de imagen-texto mediante el proyector de vision `mmproj-Qwen4-35B-A3B-F16.gguf`.
- Decodificacion especulativa con MTP mediante `--spec-type draft-mtp`, con aceleracion de hasta 1,63x en prompts de codigo.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con el endpoint OpenAI en llama-server (`/v1`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con una ventana de 8.192 tokens en hardware de consumo, adecuado para prototipos y uso personal sin dependencia de la nube.
- Generacion de codigo asistida: el prompt de prueba de Python alcanza 87,9 tokens/s con MTP, lo que lo hace viable para autocompletado y explicacion de fragmentos en entornos de desarrollo locales.
- Analisis de imagenes con descripcion textual: cargando el proyector de vision, puede procesar capturas, diagramas o documentos escaneados y generar descripciones o resumenes en ingles o chino.
- Despliegue en estaciones de trabajo Apple Silicon: con memoria unificada de 64 GiB se ejecuta el paquete completo de 36,51 GB, util para equipos de investigacion sin GPU dedicada.
- Servicio de inferencia local con API compatible OpenAI: llama-server expone `/v1`, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Experimentacion con decodificacion especulativa: la capa MTP incluida permite medir tasas de aceptacion y aceleracion en distintos prompts sin necesidad de un modelo borrador externo.
- Evaluacion de tecnicas de cuantizacion mixta: los pesos calibrados en 4, 5, 6 y 8 bits permiten estudiar el impacto de la precision en perplexidad y velocidad.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Pro con 16 nucleos GPU y 64 GiB de memoria unificada, con Metal y flash attention:

| Carga de trabajo | Resultado | Protocolo |
|---|---|---|
| Procesamiento de prompt | 1.006 tokens/s | llama-bench, 512 tokens de prompt, mediana de diez ejecuciones |
| Generacion (MTP off) | 51,2 tokens/s | llama-bench, 128 tokens generados, mediana de diez ejecuciones |
| Perplexidad WikiText-2 raw | 7,5373 ± 0,1273 | llama-perplexity, primeros 100 fragmentos de 512 tokens |
| Generacion con MTP (prompt Python) | 87,9 tokens/s (1,63x) | llama-server, un slot, decodificacion greedy, contexto 8.192 |
| Generacion con MTP (explicacion eclipse solar) | 68,0 tokens/s (1,25x) | mismo protocolo |
| Generacion con MTP y proyector cargado (Python) | 86,5 tokens/s (mediana de tres ejecuciones) | llama-server con mmproj |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 36,51 GB para el paquete de texto completo (24,99 GB de modelo y MTP mas 11,52 GB de embeddings de n-gramas); 0,90 GB adicionales para el proyector de vision.
- GPU recomendadas: no se documentan GPU dedicadas; las pruebas se realizaron en Apple M5 Pro con 64 GiB de memoria unificada.
- Cabe en consumer GPU: si, en GPUs con 48 GB o mas de VRAM (por ejemplo, RTX A6000 o RTX 6000 Ada); en GPUs de 24 GB no cabe el paquete completo sin offload parcial a RAM.
- Opciones de despliegue: llama.cpp (revision probada a48159c con soporte `qwen4exp`), llama-server con API compatible OpenAI; existe una edicion MLX en el repositorio del mismo autor.
- Latencia y throughput: 1.006 tokens/s de procesamiento de prompt y 51,2 tokens/s de generacion sin MTP en M5 Pro; hasta 1,63x con MTP segun el prompt.
- Almacenamiento: se recomienda mantener ambos shards en almacenamiento local rapido por la carga perezosa de n-gramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 56,4 B totales | 8.192 en pruebas | 51,2 tok/s gen sin MTP; 87,9 con MTP (M5 Pro) | Apache 2.0 | GGUF en HF |
| Unsloth UD-Q4_K_M (Qwen4-35B-A3B) | mismos pesos base | no disponible | comparado por el autor en el mismo Mac, resultados no incluidos en el extracto | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-mlx (mismo autor) | mismos pesos base | no disponible | no disponible | Apache 2.0 | MLX en HF |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La ventana de contexto probada es de 8.192 tokens; no se confirma el maximo soportado por el modelo base.
- Requiere una revision reciente de llama.cpp con soporte `qwen4exp`; versiones anteriores no cargaran el modelo.
- El paquete de 36,51 GB exige al menos 48 GB de VRAM para ejecucion completa en GPU o memoria unificada de 64 GiB en Apple Silicon.
- La carga perezosa de embeddings de n-gramas requiere almacenamiento local rapido; el uso desde discos lentos degradara el rendimiento.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes, lo que limita su uso en pipelines automatizados complejos.
- La aceleracion con MTP depende de la tasa de aceptacion de tokens borrador y varia segun el prompt y el hardware.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/devin-lai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion MLX del mismo autor: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Ficheros del repositorio: https://huggingface.co/devin-lai/Qwen4-35B-A3B-GGUF/tree/main
- Checksums SHA-256: https://huggingface.co/devin-lai/Qwen4-35B-A3B-GGUF/blob/main/SHA256SUMS
- Resultados de benchmarks: https://huggingface.co/devin-lai/Qwen4-35B-A3B-GGUF/blob/main/benchmark-results.json
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision probada de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/a48159cd9903ccaaa585f393ec086a0a921d89b5
- Cuantizacion Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-Q4_K_M
- Dataset WikiText-2 para pruebas: https://huggingface.co/datasets/ggml-org/ci/blob/main/wikitext-2-raw-v1.zip
