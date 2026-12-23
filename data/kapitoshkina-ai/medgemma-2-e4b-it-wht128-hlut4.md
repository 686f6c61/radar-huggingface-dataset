# kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-E4B-IT-WHT128-HLUT4 es una version cuantizada del modelo multimodal medico google/medgemma-2-e4b-it, publicada por el usuario kapitoshkina-ai. El modelo base es un transformer denso de 42 capas con Per-Layer Embeddings (PLE=256), 18 capas con KV compartida, torre de vision de 16 capas y torre de audio de 12 capas, disenado para tareas de imagen-texto-a-texto en el ambito sanitario. Esta variante aplica una cuantizacion propietaria WHT128-HLUT4 de 4.125 bits por peso, con centroides Lloyd-Max monotonicos de 0 a 15 y formato planar SoA de 64 bytes.

El repositorio ocupa 10.2 GB (9.4403 GiB empaquetados en dos shards safetensors sin partir) y declara 8.000 millones de parametros totales con 4.000 millones activos efectivos, aunque los metadatos del Hub registran 4.574.888.906 parametros de pesos completos. La model card indica que esta version esta retirada y congelada como linea base de archivo, sustituida por la familia E8-RANS4 del mismo autor.

Su relevancia es limitada: se trata de un experimento de cuantizacion de terceros sobre un modelo medico de Google, con muy poca traccion (69 descargas, 0 likes) y sin resultados de benchmarks estandar publicados. Resulta util unicamente como referencia tecnica de compresion extrema de pesos para despliegue en hardware no convencional (Tenstorrent Blackhole P150A, AMD MI50/gfx906, TPU v6e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (gemma4): 42 capas de lenguaje, PLE=256, 18 capas con KV compartida, torre de vision de 16 capas, torre de audio de 12 capas |
| Parametros totales | 8.000 millones declarados en la model card; 4.574.888.906 en metadatos del Hub; 7.996.157.418 en el indice de safetensors |
| Parametros activos | 4.000 millones efectivos (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona anillos KV deslizantes con chunks de 1024 slots y una prueba de paridad en posicion 2055 |
| Tipos de cuantizacion | WHT128-HLUT4 (4.125 bpw, bloques 1x128, centroides Lloyd-Max 0..15); componentes de vision, audio, embeddings y RMSNorm en BF16 sin tocar |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (Google), licencia "other" con terminos propios |
| Formato de pesos | safetensors (2 shards, 9.4403 GiB), mas SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma4 del modelo base google/medgemma-2-e4b-it: un transformer denso de 42 capas con Per-Layer Embeddings de dimension 256, 18 capas que comparten KV (donantes en las capas 22 y 23) y anillos KV deslizantes seguros por chunks de 1024 slots. Incorpora ademas torres separadas de vision (16 capas) y audio (12 capas), lo que justifica el pipeline any-to-any declarado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

La contribucion de esta variante es exclusivamente de cuantizacion: se aplica un esquema WHT128-HLUT4 implementado en C++17 con aritmetica FP64, que transforma los pesos con una transformada de Walsh-Hadamard de tamano 128 y los codifica con 4 bits por peso usando centroides Lloyd-Max monotonicos de 0 a 15, con relleno de ceros cuando K modulo 128 no es cero. Se cuantizan 294 matrices lineales (30.822.400 bloques de 1x128) con un SQNR medio en dominio de pesos de 20.5911 dB. Quedan intactos en BF16 los embeddings de tokens (tied con lm_head), la torre de vision, la proyeccion de embeddings de vision, los Per-Layer Embeddings, la torre de audio, layer_scalar y los pesos de RMSNorm.

## Capacidades

- Generacion de texto e imagen-texto-a-texto (pipeline any-to-any), incluyendo entrada de imagen y audio segun las torres declaradas.
- Razonamiento multimodal orientado a dominios clinicos y biomedicos, heredado del modelo base MedGemma.
- Procesamiento de contexto largo mediante anillos KV deslizantes con chunks de 1024 slots; la model card reporta paridad de paridad en posicion 2055.
- Soporte de cuantizacion agresiva a 4.125 bpw con degradacion controlada frente al oraculo BF16 (coseno 0.972172 en 64 sondas, top-1 44/64, top-5 64/64).
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue de asistencia clinica en hardware de borde: la cuantizacion a 4.125 bpw reduce el peso a 9.44 GiB, lo que permite ejecutar un modelo medico multimodal en aceleradores con memoria limitada como AMD MI50 (gfx906) o Tenstorrent Blackhole P150A, donde el autor reporta 37.94 tok/s en decodificacion.
- Investigacion en compresion de modelos medicos: sirve como linea base reproducible para estudiar el impacto de la cuantizacion WHT128-HLUT4 sobre tareas de imagen-texto-a-texto, con metricas de paridad KLD y SQNR ya publicadas.
- Prototipado de pipelines de vision medica en TPU: la model card reporta 109.57 tok/s en Cloud TPU Trillium v6e-1 con 9.0002 GiB de pesos BF16 en HBM y coseno 0.999960 frente a MI50, lo que permite validar despliegues en infraestructura TPU.
- Evaluacion comparativa de esquemas de cuantizacion: al estar congelado como baseline archivado, es util para comparar frente a la familia E8-RANS4 del mismo autor en experimentos de fidelidad numerica.
- Docencia y formacion en tecnicas de cuantizacion extrema: el codigo companion en C++17/C++20 (Apache-2.0) y la documentacion de 294 matrices cuantizadas con bloques 1x128 sirven como material de estudio.
- Pruebas de integracion con transformers: al ser compatible con la libreria transformers y con endpoints compatibles, permite validar cargas de shards safetensors y verificacion SHA256 en pipelines de MLOps.
- No se recomienda su uso en produccion clinica real: la licencia Health AI Developer Foundations impone restricciones y el modelo esta retirado como baseline de archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible. La model card unicamente reporta metricas de paridad numerica frente al oraculo BF16 y rendimiento de hardware:

| Metrica | Valor |
|---|---|
| Paridad 64 sondas WHT128-HLUT4 vs BF16 (vocab 262.144) | cos = 0.972172, mean D_KL = 0.208116, logit SQNR = 12.68 dB, top-1 44/64, top-5 64/64 |
| Paridad contexto largo split-K (pos = 2055) | cos = 0.999999, SQNR = 56.90 dB, D_KL = 3.08e-08 |
| SQNR medio en dominio de pesos (294 matrices) | 20.5911 dB |
| Throughput 2x Tenstorrent Blackhole P150A (TT-Metalium --hifi4) | 442.58 tok/s prefill, 37.94 tok/s decode |
| Throughput Cloud TPU Trillium v6e-1 | 109.57 tok/s |
| Paridad MI50 vs TPU BF16 | cos = 0.999960, 64/64 top-1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.44 GiB de pesos empaquetados mas overhead de activaciones y anillos KV; el autor reporta 9.0002 GiB de pesos BF16 en HBM en TPU v6e-1.
- GPU recomendadas: AMD MI50 (gfx906) y Tenstorrent Blackhole P150A segun los tags y la model card; Cloud TPU Trillium v6e-1 para despliegue en TPU.
- Cabe en GPU de consumo: no disponible de forma explicita; con 9.44 GiB de pesos mas overhead, encaja teoricamente en GPUs de 16 GB o superiores, pero no se documenta soporte verificado en RTX 4090 u otras consumer.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; el autor mantiene repositorios companion en C++17/C++20 para MI50/P150A y TPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 37.94 tok/s decode y 442.58 tok/s prefill en 2x Blackhole P150A; 109.57 tok/s en TPU v6e-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedGemma-2-E4B-IT-WHT128-HLUT4 (este) | 8B totales / 4B efectivos | No disponible (anillos KV de 1024 slots) | Health AI Developer Foundations | Hugging Face, 69 descargas | Cuantizacion WHT128-HLUT4 a 4.125 bpw, baseline archivado |
| google/medgemma-2-e4b-it (base) | 8B totales / 4B efectivos | No disponible | Health AI Developer Foundations | Hugging Face (modelo oficial de Google) | Pesos BF16 sin cuantizar, referencia de calidad |
| kapitoshkina-ai/CellGemma-E4B-E8-RANS4 | No disponible | No disponible | Health AI Developer Foundations | Hugging Face | Variante E8-RANS4 del mismo autor, sustituta declarada |
| kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4 | No disponible | No disponible | Health AI Developer Foundations | Hugging Face | Modelo de embeddings biomedicos, no comparable directamente en tarea |

## Limitaciones y advertencias

- Estado retirado: la model card indica explicitamente que WHT128-HLUT esta retirado y congelado como baseline de archivo, sustituido por la familia E8-RANS4 en la Wave 12. No recibira mantenimiento.
- Degradacion por cuantizacion: la paridad frente a BF16 en 64 sondas muestra coseno 0.972172 y top-1 de 44/64, lo que implica perdida de fidelidad en la distribucion de logits; el D_KL medio de 0.208116 es apreciable.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni benchmarks clinicos para esta variante cuantizada; el dominio medico exige validacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base google/medgemma-2-e4b-it, no documentados aqui.
- Restricciones de licencia: los pesos se rigen por los Health AI Developer Foundations Terms of Use de Google, con restricciones para uso comercial y clinico; los repositorios companion de codigo son Apache-2.0.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Contexto: no se especifica longitud maxima de contexto; solo se mencionan anillos KV deslizantes de 1024 slots y una prueba en posicion 2055.
- Soporte de tooling: no se documenta tool calling, function calling ni soporte en vLLM/llama.cpp/Ollama, lo que limita su integracion en stacks de produccion habituales.
- Traccion minima: 69 descargas y 0 likes; no hay evidencia de uso comunitario ni validacion independiente.
- Hardware especializado: el rendimiento reportado se ha medido en Tenstorrent Blackhole P150A, AMD MI50 y TPU v6e-1, no en GPUs NVIDIA convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio companion MI50/P150A: https://github.com/bespokeontology/medgemma-mi50-p150a
- Repositorio companion TPU: https://github.com/bespokeontology/medgemma-tpu
- Flagship E8-RANS4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Hub clinico E8-RANS4: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Hub clinico E8-RANS4: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
