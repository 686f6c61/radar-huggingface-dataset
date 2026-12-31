# nandakishorm/srishti-qwen3.5-4b

## Resumen

Srishti Qwen3.5-4B es una distribucion cuantizada en un unico archivo `.ch` (formato CHQ1) del modelo base Qwen/Qwen3.5-4B, publicada por el usuario nandakishorm bajo el ecosistema de inferencia `srishti`. El archivo pesa 2.77 GiB (2,837 MiB), aproximadamente 3.1 veces menos que los safetensors BF16 originales de 8.7 GB, y esta disenado para inferencia en CPU pura con kernels C99 SIMD (ARM64 NEON DotProd y x86_64 AVX2/FMA), sin GGUF ni llama.cpp.

La arquitectura subyacente del modelo base es un transformer hibrido de 32 capas: 24 capas DeltaNet (atencion linear/recurrente) y 8 capas GQA (atencion clasica con query, key, value y output). El paquete incluye una cabeza de prediccion multi-token (MTP) preentrenada para decodificacion especulativa nativa, un tokenizador BPE embebido de 248,320 tokens y un estado de "aprendizaje continuo" basado en EWRLS (minimos cuadrados recursivos ponderados exponencialmente) que actualiza matrices de covarianza en RAM sin almacenar texto.

Su relevancia radica en tres puntos: soporte de contexto largo con coste O(1) hasta 131,072 tokens en CPU, decodificacion especulativa sin perdida (paridad AR == MTP del 100%) y un diseno de privacidad con retencion cero (cabeceras `Cache-Control: no-store` y adaptadores sin persistencia de prompts ni token IDs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas DeltaNet + 8 capas GQA (32 capas totales) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base etiquetado como 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K-128K+ segun la model card; escalado O(1) medido hasta 131,072 tokens |
| Tipos de cuantizacion | Q8_0 (embeddings hot/draft, capas GQA, proyecciones ssm_out, mlp.down_proj, MTP), MSE-Q4_0 (resto de pesos y cola de vocabulario), FP32 (RMSNorm y dinamica DeltaNet) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ch` (formato propietario CHQ1, archivo unico con mmap y manifiesto JSON de 56.9 KB) |
| Tamano del archivo | 2.77 GiB (2,837 MiB) |
| Libreria de inferencia | `srishti` (C99 + SIMD, sin dependencias de PyTorch ni llama.cpp) |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina 24 capas DeltaNet (mecanismo de atencion lineal con estado recurrente) con 8 capas GQA de atencion completa. Esta mezcla permite un escalado de contexto con memoria constante (O(1)) hasta 131,072 tokens. La distribucion Srishti preserva esta arquitectura y aplica cuantizacion selectiva: Q8_0 en los tensores mas sensibles (q/k/v/o de las 8 capas GQA, proyecciones `ssm_out` de las 24 capas DeltaNet, `mlp.down_proj` en los bordes y la cabeza MTP), MSE-Q4_0 en el resto y FP32 en las RMSNorm con factor `1+w` y en la dinamica DeltaNet. Incluye ademas 1.27 MB de estado NPZ con 24 atractores paired-SiLU de recuperacion post-cuantizacion ("Sthiti"), una puerta de confianza (`WellsConfidenceGate`) y un predictor CHJEPA basado en OnlineEWRLS.

En cuanto al entrenamiento, la model card no detalla el proceso del modelo base: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Si se explicita que la cabeza MTP (multi-token prediction) esta preentrenada y se usa para decodificacion especulativa con paridad sin perdida frente a la generacion autoregresiva (AR == MTP). El aprendizaje continuo se implementa como un adaptador online (OnlineEWRLS) que retiene un maximo de 382 actualizaciones y 8 atractores plasticos, sin almacenar texto crudo ni token IDs. El proceso de empaquetado parte directamente de los safetensors BF16 oficiales de Hugging Face, sin pasar por GGUF.

## Capacidades

- Generacion de texto en ingles y multilingue con plantilla ChatML compatible con la API OpenAI (`/v1/chat/completions`).
- Razonamiento de sentido comun y cientifico: 91.0% en ARC-Challenge (100 items).
- Generacion de codigo: medido con tareas tipo `binary_search` en Python (77.9% de aceptacion MTP).
- Recuperacion de informacion en contexto largo: needle recall 100% (3/3) a 2K tokens y escalado O(1) hasta 131,072 tokens.
- Decodificacion especulativa nativa con MTP integrado (`draft_k` configurable en la API).
- Aprendizaje continuo en linea mediante OnlineEWRLS con 48x48 matrices de covarianza en RAM.
- Servidor HTTP/SSE compatible con OpenAI y CLI (`srishti serve`).
- Inferencia en CPU pura con SIMD (NEON DotProd en ARM64, AVX2/FMA en x86_64).
- Privacidad: cabeceras `Cache-Control: no-store` y cero persistencia de prompts, completions, IPs o disco.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales multirrol en CPU sin GPU: el modelo gestiona conversaciones con contexto reutilizado (se midio `42` tokens de historial reutilizados con latencia de `447.6 ms` de prefill y `51.62 tok/s` en turno 2), apto para despliegues en servidores sin acelerador.
- Generacion de codigo en entornos de desarrollo con restricciones de hardware: la paridad AR == MTP y la aceptacion MTP del 77.9% en tareas Python permiten autocompletado y generacion de funciones en maquinas sin GPU dedicada.
- Procesamiento de documentos largos con memoria constante: el escalado O(1) hasta 131,072 tokens mantiene throughput estable (de 14.53 a 10.07 tok/s entre 64 y 131K tokens), adecuado para analisis de contratos, informes o transcripciones extensas en un unico archivo de 2.77 GiB.
- Despliegue en entornos con requisitos de privacidad y retencion cero: el servidor OpenAI-compatible con `Cache-Control: no-store` y adaptadores sin almacenamiento de texto encaja en sectores regulados (salud, legal, administracion publica) donde no se pueden persistir prompts.
- Aprendizaje continuo en produccion sin reentrenamiento completo: los adaptadores OnlineEWRLS (382 actualizaciones retenidas, 7 cambios CUSUM, 8 atractores) permiten adaptar el modelo al dominio del usuario en RAM, lo que resulta util en asistencia tecnica especializada.
- Razonamiento de preguntas cientificas y de sentido comun: con 91.0% en ARC-Challenge (100 items) se puede usar como clasificador/generador en pipelines educativos o de QA cientifica.
- Inferencia en dispositivos ARM64 edge: al usar NEON DotProd y C99 puro sin PyTorch, se puede desplegar en portatiles Apple Silicon o servidores ARM sin stack de CUDA.
- Evaluacion comparativa reproducible de cuantizacion: la model card ofrece 8.52 de PPL en WikiText-2, lo que permite usar el modelo como referencia para estudios de cuantizacion Q8_0/MSE-Q4_0.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M5 CPU (6 threads, C99 + NEON DotProd, sin GPU, sin GGUF, sin PyTorch):

| Metrica | Resultado | Detalles |
|---|---|---|
| Tamano de archivo | 2.77 GiB (2,837 MiB) | 3.1x menor que BF16 safetensors (8.7 GB) |
| Carga mmap sin copia | 275-361 ms | Archivo unico autocontenido |
| Paridad especulativa | 100% (AR == MTP) | Rollback de rank-1 Gated DeltaNet + KV GQA sin replay |
| Latencia turno 2 multi-turno | 447.6 ms prefill / 51.62 tok/s | 42 tokens de historial reutilizados via `/v1/chat/completions` |
| Chat OpenAI 5 turnos | 19.7-31.24 tok/s | 77.9% de aceptacion MTP en `binary_search` Python |
| Aprendizaje continuo | 378 actualizaciones, `ema_err` 27.43 -> 24.76 | 7 cambios CUSUM, 8 atractores plasticos, 382 actualizaciones retenidas |
| WikiText-2 PPL | 8.52 | 94.81% cobertura de vocabulario hot (16 parrafos) |
| ARC-Challenge (100 items) | 91.0% (91/100) | Plantilla ChatML oficial, inferencia C99 directa |
| Needle recall 2K (`max_seq=2048`) | 3/3 (100%) | 14.2 ms en prompts de ~1,270 tokens |
| Needle recall 2K (`max_seq=512`) | 3/3 (100%) | KV con 4x compresion Salience-Gated Landmark, 11.2-14.3 tok/s |
| Escalado de contexto 64 -> 131K | 14.53 -> 10.07 tok/s | Memoria y throughput constantes hasta 131,072 tokens |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: sin necesidad de GPU; el paquete completo ocupa 2.77 GiB en disco y la inferencia se ejecuta en CPU (mmap sin copia, por lo que el pico de RAM depende del contexto activo y del estado KV comprimido).
- GPU recomendadas: no aplica, el diseno es CPU-only (C99 + SIMD).
- CPUs compatibles: ARM64 con NEON DotProd (por ejemplo Apple M5, utilizado para los benchmarks) y x86_64 con AVX2/FMA.
- Cabe en GPU consumer: no aplica; en cambio cabe en cualquier portatil moderno ARM64 o x86_64 con al menos ~3 GiB libres para mmap.
- Opciones de despliegue: paquete Python `srishti` (instalacion via `pip install git+https://github.com/NandhaKishorM/srishti.git`) y servidor compatibles con OpenAI (`srishti serve ... --port 8080 --threads 8`). No soporta vLLM, llama.cpp, Ollama ni TGI (el formato es `.ch` propietario, sin GGUF).
- Latencia y throughput medidos: 275-361 ms de carga, 51.62 tok/s en turno 2 reutilizando 42 tokens, 19.7-31.24 tok/s en chat de 5 turnos y 14.53 -> 10.07 tok/s escalando de 64 a 131K tokens de contexto (todo en Apple M5 con 6 threads).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Srishti Qwen3.5-4B (este) | No disponible (base 4B) | 64K-128K+ (medido 131,072) | `.ch` CHQ1 | Apache 2.0 | ARC-C 91.0% (100 items), WikiText-2 PPL 8.52, 19.7-31.24 tok/s en CPU |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la informacion proporcionada | safetensors BF16 | Apache 2.0 | No disponible |
| Qwen3.5-4B en GGUF Q4 | No disponible | No disponible | GGUF | Apache 2.0 (heredada) | No disponible; requiere llama.cpp |
| Modelos CPU-only de 3-4B (familia Qwen2.5 u otros) | No disponible | No disponible | safetensors / GGUF | Apache 2.0 | No disponible |

La comparativa cuantitativa con alternativas equivalentes no esta disponible en la informacion proporcionada; los unicos numeros verificables son los del propio Srishti Qwen3.5-4B. Los datos de Qwen3.5-4B base en safetensors BF16 se reducen al tamano de repo (8.7 GB) mencionado en la model card del propio paquete Srishti.

## Limitaciones y advertencias

- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta), lo que implica ausencia de validacion independiente de los benchmarks del autor.
- Los benchmarks reportados se midieron en un unico equipamiento (Apple M5, 6 threads); no hay datos de escalado en x86_64 con AVX2 ni en otras configuraciones CPU.
- El conjunto de evaluacion de ARC-Challenge es de solo 100 items, por lo que el 91.0% tiene un margen de error estadistico elevado.
- La cobertura de vocabulario hot en WikiText-2 es del 94.81%, de modo que parte del calculo de PPL depende de la cola de vocabulario MSE-Q4_0, con posible degradacion en dominios fuera del hot set.
- La cuantizacion MSE-Q4_0 en la mayor parte de los pesos (y Q8_0 solo en tensores seleccionados) introduce una perdida de precision no cuantificada frente a los safetensors BF16 originales, mas alla de la PPL declarada.
- El learning online (OnlineEWRLS) modifica comportamiento en tiempo de ejecucion sin validacion de deriva a largo plazo; la model card reporta 382 actualizaciones retenidas, pero no se publican curvas de degradacion de calidad tras muchas sesiones.
- Formato y libreria propietarios: `.ch` y `srishti` no son compatibles con vLLM, llama.cpp, Ollama, TGI ni la mayoria de herramientas del ecosistema; la dependencia del repositorio GitHub del autor es total.
- Idiomas: la model card solo declara ingles y "multilingue" sin cobertura cuantificada; no hay datos de rendimiento en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento extendido; no deben asumirse en produccion.
- Licencia Apache 2.0 en el repositorio Srishti, heredando restricciones del modelo base Qwen3.5-4B; conviene verificar la licencia del modelo base antes de uso comercial.
- La model card no publica numero de parametros totales, composicion del dataset de entrenamiento, ni si el modelo base recibio RLHF/DPO.
- La afirmacion de "SOC 2 e India DPDP Act 2023" se atribuye a Embedding Space Private Limited en el texto de la model card sin documentacion de auditoria adjunta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nandakishorm/srishti-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del paquete de inferencia `srishti`: https://github.com/NandhaKishorM/srishti
- Paper: no disponible
- Blog o demo: no disponible
