# bitlamas/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de mezcla dispersa de expertos (MoE) desarrollado por Qwen, capaz de procesar texto e imagenes con una ventana de contexto nativa de 1.048.576 tokens. El modelo combina una arquitectura `qwen4exp` de 40 capas con atencion completa en una de cada cuatro capas, 256 expertos enrutados (8 activos por token) mas un experto compartido, y una capa de prediccion multi-token (MTP) de 0,86B. Su licencia Apache 2.0 y su soporte nativo de tool calling y vision lo hacen relevante para flujos de trabajo agenticos y tareas de codigo con repositorios extensos.

Esta ficha corresponde a las cuantizaciones GGUF publicadas por bitlamas en el repositorio `bitlamas/Qwen4-35B-A3B-GGUF`, generadas con llama.cpp (build b13017) sobre un AMD Strix Halo de 128 GB LPDDR5X con Windows 11. El repositorio ofrece cinco niveles de cuantizacion (Q8_0, Q6_K_XL, Q5_K_XL y tres variantes inferiores) junto con un proyector multimodal (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`) y una receta de despliegue optimizada para mantener el contexto de 1M dentro de un presupuesto de memoria ajustado.

La relevancia de esta publicacion reside en que documenta mediciones reales de memoria y velocidad en hardware consumer de gama alta (Ryzen AI MAX+ 395 / Radeon 8060S), incluyendo elaboracion de la tabla de embeddings por capa (PLE) en disco, decodificacion especulativa con `ngram-mod` y un parche propio de llama.cpp para acumulacion en FP32 en productos matriciales agrupados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`, transformer MoE de 40 capas, atencion completa cada cuatro capas; capa MTP de 0,86B |
| Parametros totales | 35B en el cuerpo del modelo; metadatos del Hub: 56.376.690.560 |
| Parametros activos | 8 de 256 expertos enrutados + 1 experto compartido por token (PLE de 20,5B valores almacenado en RAM del host) |
| Longitud de contexto | 1.048.576 tokens nativos (entrada `image-text-to-text`) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL y tres cuantizaciones menores con tabla PLE en IQ4_NL; proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE disperso con 40 capas en las que la atencion completa aparece en una de cada cuatro capas. Cada token activa 8 de sus 256 expertos enrutados mas un experto compartido, lo que reduce el coste computacional por token frente a un dense de 35B. Incluye dos componentes singulares: una capa de prediccion multi-token (MTP) de 0,86B parametros y una tabla de embeddings por capa (PLE) de 20,5B valores que llama.cpp mantiene en la RAM del host y consulta bajo demanda mediante `-lzm on` y `-lm none`.

Las cuantizaciones se generaron a partir del GGUF BF16 de bartowski aplicando una matriz de importancia propia y una receta unica de tipos tensoriales, manteniendo los tensores no-expertos en Q8_0 o superior y añadiendo la capa MTP de unsloth. Las mediciones de velocidad, calidad y memoria se obtuvieron con llama.cpp b13323 y un parche propio (`method/patches/`) que fuerza acumulacion FP32 en productos matriciales agrupados y desactiva la ruta de cooperacion int8. Los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan publicados en la informacion disponible y corresponden a la publicacion original del modelo base.

## Capacidades

- Generacion de texto y razonamiento con control granular via `reasoning_effort` en `chat_template_kwargs` (`xhigh`, `high` por defecto, `low`, `off`; valores invalidos hacen fallar la plantilla).
- Procesamiento multimodal de imagen y texto mediante un unico proyector (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`).
- Programacion y trabajo agentico con herramientas y ficheros, con soporte nativo de tool calling.
- Ventana de contexto de 1.048.576 tokens, con cache KV de 25,0 KiB por token en f16 (25 GiB a 1M).
- Capacidad de prediccion multi-token (MTP) para decodificacion especulativa.
- Decodificacion especulativa adicional mediante `ngram-mod` (drafting sin modelo auxiliar).
- Despliegue multiplataforma: Windows, Linux y macOS via llama.cpp; probado en hardware AMD Vulkan.
- Soporte de multiples slots concurrentes (por ejemplo, cuatro slots de 262.144 tokens con `-np 4 --kv-unified --cache-ram 0`).

## Casos de uso

- Revision de repositorios completos: la ventana de 1M tokens permite cargar bases de codigo extensas en una sola peticion, eliminando la necesidad de recuperacion fragmentada. El modelo es competente en tareas de codigo segun la model card.
- Agentes de desarrollo con herramientas: integrable en un harness (el autor usa `gatto`, un C# open source) para ejecutar tareas multi-paso de edicion de ficheros, ejecucion de herramientas y generacion de parches.
- Asistencia tecnica multimodal: dada la entrada `image-text-to-text`, el modelo puede interpretar capturas de pantalla, diagramas de arquitectura o interfaces de usuario y responder preguntas sobre ellas.
- Analisis de documentacion larga: ingestion de manuales tecnicos, contratos o articulos de investigacion de centenares de miles de tokens con consultas de seguimiento sobre contenido especifico.
- Despliegue en hardware consumer de gama alta: el repositorio incluye configuraciones verificadas para AMD Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S), ejecutables en Windows sin GPU CUDA y sin cortar el contexto a 1M.
- Servicio de inferencia local con multiples usuarios: la configuracion de cuatro slots de 262.144 tokens con cache unificada (`--kv-unified --cache-ram 0`) permite atender sesiones concurrentes sin saturacion de memoria.
- Automatizacion de tareas de extraccion de informacion: combinando `reasoning_effort=high` con tool calling para pipelines de procesamiento estructurado sobre entradas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta mediciones propias de calidad (divergencia KL contra BF16 en wikitext-2 y transcripciones agenticas) y de velocidad en el hardware del autor:

| Metrica | Valor medido | Condiciones |
|---|---|---|
| KLD vs BF16 (Q6_K_XL) | inferior a unsloth UD-Q6_K_XL | wikitext-2 y transcripciones agenticas |
| KLD vs BF16 (Q5_K_XL y menores) | inferior o igual a unsloth de tamano similar | mismas referencias |
| Prefill 64k tokens (Q8_0) | 986-990 tok/s (arranque fresco); 689-721 tok/s tras 5,6 dias encendido | AMD Strix Halo, b13017 |
| Decode (Q8_0, prompt 600 tokens) | 39,7-40,0 tok/s | arranque fresco |
| Relleno completo 1M tokens | 426 tok/s media (1.044.527 tokens) | Q8_0, 1M contexto |
| Q8_0 en modo 96 GB carve-out | 0,993 (prefill) y 1,040 (decode) respecto a modo dinamico | arranque fresco |

## Requisitos de hardware

- VRAM estimada: Q8_0 consume 66,2 GiB de memoria GPU tras llenar 1M tokens; con 96 GB carve-out carga 1M con 65,4 GiB en GPU. Para cuantizaciones menores, consultar `memory-context.svg` del repositorio.
- GPU recomendadas: AMD Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S) con 128 GB LPDDR5X, entorno de referencia probado. Para matrices de 35B en Q8_0 tambien se requiere hardware con >=80 GB de memoria unificada o VRAM efectiva; no se han publicado pruebas en GPU NVIDIA o AMD discretas en la model card.
- Orientacion consumer: apto en iGPU de 128 GB LPDDR5X. No cabe en consumer GPU convencionales (RTX 4090 de 24 GB) con Q8_0; las cuantizaciones menores y el contexto reducido podrian permitirlo, aunque no se detallan cifras.
- Modo de memoria: en Windows, la particion entre asignacion dinamica (hasta 123 GB) y carve-out fijo (96 GB) determina el contexto maximo y la velocidad; Linux con GTT no tiene esta division.
- Opciones de despliegue: llama.cpp (b13017/b13323), llama-server con `-hf`, flags recomendados `-c 1048576 -ub 1024 -ngl 99 -fa on -ctk f16 -ctv f16 -np 1 --jinja -lm none -lzm on` y drafting `ngram-mod` (`--spec-type ngram-mod --spec-ngram-mod-n-min 16 --spec-ngram-mod-n-max 128 --spec-ngram-mod-n-match 48`). No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: prefill 986-990 tok/s en arranque fresco y decode ~40 tok/s (Q8_0, prompt corto); el rendimiento absoluto deriva con el tiempo de encendido. Con `draft-mtp` solo se ha probado un test de 128 tokens en cada una de las cinco cuantizaciones menores, sin mediciones de velocidad ni tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta publicacion, GGUF de bitlamas) | 35B cuerpo, 8/256 expertos activos, MTP 0,86B | 1M tokens | KLD propio vs BF16, sin benchmarks publicos | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B cuerpo, 8/256 activos | 1M tokens | Modelo base de esta cuantizacion | apache-2.0 | Hugging Face |
| unsloth UD-Q6_K_XL y similares | Cuantizaciones GGUF de Qwen4-35B-A3B | 1M tokens | KLD igual o menor desde Q5_K_XL; Q6_K_XL mayor que este | apache-2.0 (heredada) | Hugging Face |
| ggml-org cuantizaciones de Qwen4-35B-A3B | Cuantizaciones GGUF oficiales del ecosistema llama.cpp | 1M tokens | Comparadas en wikitext-2 y transcripciones segun la model card | apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; inherente a cualquier LLM de 35B.
- Idiomas soportados: no especificados; no se ha detallado cobertura multilingue.
- Calidad relativa: la model card reconoce que las cuantizaciones UD de unsloth miden mejor o igual en KLD a partir de Q5_K_XL, y que Q6_K_XL de este repo queda por debajo de UD-Q6_K_XL. Q8_0 es la unica referencia que no se ve superada.
- Dependencia de parche: las mediciones precisas usan llama.cpp b13323 con un parche propio (acumulacion FP32, sin ruta cooperativa int8); sin el parche los numeros pueden variar.
- `-ub 2048` reserva 3,2 GiB de buffer de computo en host frente a 567 MiB con `-ub 1024`; a 1M se recomienda mantener 1024.
- `reasoning_effort`: cualquier valor distinto de `xhigh`, `high`, `low` u `off` detiene la plantilla con error.
- `draft-mtp`: solo se ha verificado un test de 128 tokens en cuantizaciones menores; no hay mediciones de velocidad ni aceptacion.
- Plataformas: Linux y macOS son soportadas por llama.cpp pero no han sido probadas por el autor; las cifras de memoria y velocidad son exclusivamente de Windows.
- Cache KV: 25,0 KiB por token en f16 implica 25 GiB malloc a 1M antes de contar pesos; planificar la memoria total con margen.
- Restricciones comerciales: licencia Apache 2.0 sin restricciones adicionales, siempre que se mantenga el aviso de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bitlamas/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness gatto (C#): https://github.com/bitlamas/gatto
- Documentacion tecnica del repositorio: `TECHNICAL.md` (incluido en el repo), con recetas de construccion, sumas de comprobacion y logs en `method/`.
