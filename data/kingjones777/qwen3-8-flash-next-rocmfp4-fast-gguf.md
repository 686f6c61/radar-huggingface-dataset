# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF es una cuantización en 4 bits del modelo Qwen3.8-Flash-Next (modelo base de Qwen, con 176.943.899.520 parámetros según los metadatos del Hub), publicada por el usuario kingjones777. El fichero emplea el formato ROCmFP4, un tipo de tensor de 4 bits diseñado específicamente para GPU AMD (4,25 bits por peso con una escala por cada 32 pesos), y está empaquetado como GGUF para su uso con llama.cpp y con el motor Super Roc. El repositorio ocupa 94,4 GB y está orientado a ejecución local en hardware AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de casi 177.000 millones de parámetros en un único chip con memoria unificada, con procesamiento de prompt de hasta 2.171 tok/s (release 0.22.8, benchmark del motor) y generación de 86,5 tok/s en Lemonade (Super Roc 0.26.6, mediana de tres primeras peticiones sin caché de prompt), con una ventana de contexto configurada de 131.072 tokens. No obstante, no funciona con llama.cpp estándar: requiere un fork concreto (kingjones30/ROCmFPX) que incluye tanto la arquitectura `qwen4exp` como los tipos de tensor ROCmFP4.

La licencia declarada es `qwen-community-1.0`, una licencia comunitaria de Qwen etiquetada como "other" en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (arquitectura no estándar reconocida por el fork de llama.cpp; el modelo base incluye capas recurrentes, expertos y cabeza MTP de predicción multi-token) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de ejecución del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q6_K (6,56 bits/peso para la cabeza de salida), FP32 (32 bits para routers y capas recurrentes); media de 4,27 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (shards: Qwen3.8-Flash-Next-Q4_0-ROCmFP4-FAST-00001-of-00003.gguf y siguientes; 94,4 GB en total) |

Desglose de precisión declarado por el autor (leído de las cabeceras del fichero):

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos, embedding de entrada, atención, capas recurrentes, capas feed-forward, expertos compartidos | ROCmFP4 | 4,25 | 93,63 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,52 GB |
| Routers y capas recurrentes | FP32 | 32 | 0,26 GB |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta el entrenamiento del modelo base. Lo que sí se deduce de la información disponible es que el modelo base Qwen3.8-Flash-Next emplea la arquitectura `qwen4exp` en el fork de llama.cpp, con presencia de expertos (MoE), routers que seleccionan expertos, expertos compartidos, capas recurrentes y una cabeza de multi-token prediction (MTP) utilizable como drafter especulativo (`--spec-type draft-mtp`). Esta combinación de capas recurrentes y expertos es coherente con una arquitectura híbrida orientada a contexto largo (el ejemplo de ejecución carga 131.072 tokens de contexto).

El proceso de cuantización sí está descrito: el autor parte de un build de imatrix propio denominado STRIX_LEAN (con `hcq8` y `ssmf32`) y aplica la receta ROCmFP4 FAST, almacenando la práctica totalidad del modelo a 4,25 bits por peso, la cabeza de salida en Q6_K y los routers y capas recurrentes en FP32. No se indica en el material disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se indica si existen parámetros activos por token.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento opcional: la ficha indica que el "thinking" está desactivado en el comando de ejemplo y puede activarse por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think del chat template).
- Contexto largo: el ejemplo carga 131.072 tokens; se reportan medidas de procesamiento de prompt en rangos de 14.400 a 22.200 tokens (1.909 tok/s en Lemonade).
- Generación de código: el autor reporta 33,7 tok/s en una media de dos prompts de código (release 0.20.2).
- Soporte de tool calling / function calling: se reportan tasas de 7/8 en modo required y 6/8 en modo auto (release 0.20.2, Ryzen AI Max+ 395).
- Caché de prompt entre turnos: 6.961 de 6.986 tokens reutilizados en el segundo turno según la tabla de medidas.
- Multilingüismo: no disponible (el Hub no lista idiomas para este repositorio).
- Decodificación especulativa con la cabeza MTP del modelo base, disponible si se aplica el parche `qwen4exp-mtp-graph-fork.patch` y se lanza con `--spec-type draft-mtp`.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional local de contexto largo en un Ryzen AI Max+ 395: con 131.072 tokens de ventana y 128 GiB de memoria unificada, el modelo mantiene conversaciones multi-turno extensas sin salir del chip, con reutilización de caché de prompt (6.961/6.986 tokens en el segundo turno medido).
- Edición y análisis de código en local: el modelo cubre generación de código con una tasa medida de 33,7 tok/s (release 0.20.2) y la cabeza MTP puede acelerar la decodificación con especulación, útil en asistentes de IDE instalados en estación de trabajo.
- Resumen y question answering sobre documentos de 14.000 a 22.000 tokens: el autor mide 1.909 tok/s de procesamiento de prompt en Lemonade sobre ese rango, lo que hace viable procesar informes, expedientes o contratos completos por petición.
- Agentes con tool calling: las tasas medidas (7/8 en modo required, 6/8 en modo auto) permiten construir flujos donde el modelo invoque funciones, aunque con la advertencia de que una de cada ocho llamadas puede fallar en modo auto, por lo que conviene validar la salida y aplicar reintentos.
- Servidor de inferencia local tipo OpenAI: el ejemplo `superroc serve --host 127.0.0.1 --port 8080 ... --served-model-name qwen38-flash-next-fast` expone el modelo en red local para integrarlo en aplicaciones internas o pipelines de CI.
- Inferencia en portátiles y mini-PC con memoria unificada AMD: al estar empaquetado en GGUF y soportar descarga de capas a memoria del sistema (a menor velocidad), permite trabajar con un modelo de 177.000 millones de parámetros en equipos sin GPU discreta de gran VRAM.
- Experimentación con cuantización de 4 bits para AMD: el repositorio sirve como banco de pruebas para comparar ROCmFP4 frente a otros formatos en Strix Halo (gfx1151) y en las GPU RDNA 3 y RDNA 4 del preview build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia y de fiabilidad de tool calling, medidos por el autor:

| Metrica | Valor | Contexto de la medida |
|---|---|---|
| Prompt processing (prompt de 8.192 tokens) | 2.171 tok/s | Super Roc 0.22.8, engine benchmark, Ryzen AI Max+ 395, 128 GiB |
| Prompt processing (prompt de 2.048 tokens) | 2.063 tok/s | Super Roc 0.22.8, mismo entorno |
| Generacion | 86,5 tok/s | Lemonade con Super Roc 0.26.6, mediana de tres primeras peticiones, sin caché |
| Prompt processing en Lemonade (14.400–22.200 tokens) | 1.909 tok/s | Lemonade, mismo entorno |
| Prompt tok/s (p1k) | 1.435,9 | Super Roc 0.20.2, medida de 2026-11-24 |
| Prompt tok/s (p8k) | 1.591,6 | Super Roc 0.20.2 |
| Generation tok/s (p1k) | 33,95 | Super Roc 0.20.2 |
| Generation tok/s (p8k) | 33,38 | Super Roc 0.20.2 |
| Generacion de codigo | 33,7 tok/s | Super Roc 0.20.2, media de dos prompts |
| Tool calls (required / auto) | 7/8 / 6/8 | Super Roc 0.20.2 |
| Prompt cache turno 2 (cached / total) | 6.961 / 6.986 tokens | Super Roc 0.20.2 |
| Tiempo de carga | 28 s | Super Roc 0.20.2 |
| Contexto cargado | 131.072 tokens | Super Roc 0.20.2 |

Nota del autor sobre versiones: las cifras de prompt processing proceden de Super Roc compilado con ROCm 7.13; con ROCm 10.2 el procesamiento de prompt baja aproximadamente un 8 % (1.909 frente a 2.062 tok/s en Lemonade, 2026-12-20), con generación similar. Recomienda usar un build con ROCm 7.13 hasta que se corrija. Las cifras de 86,5 y 2.171 tok/s corresponden al build STRIX_LEAN (hcq8, ssmf32) con cabeza MTP; los ficheros de este repositorio usan la receta FAST.

## Requisitos de hardware

- Memoria necesaria: el fichero pesa 94,4 GB, por lo que se requiere un sistema con al menos ~95–100 GB de memoria accesible (GPU con VRAM o memoria unificada). El hardware de referencia es AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB.
- Cabe en GPU de consumo con memoria unificada (Ryzen AI Max+ 395 y placas con 128 GB). No cabe en ninguna GPU de consumo con VRAM discreta convencional (RTX 4090 con 24 GB, RTX 5090 con 32 GB): el autor indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema, a menor velocidad.
- GPU AMD soportadas: Strix Halo (gfx1151) de forma nativa y medida; preview build para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Motores de despliegue: Super Roc (motor local para Strix Halo), Lemonade (`lemonade pull Qwen3.8-Flash-Next-ROCmFP4-FAST`), y llama.cpp únicamente a través del fork kingjones30/ROCmFPX compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. vLLM, TGI y Ollama no están documentados para este fichero en la información disponible.
- Compilación del fork: `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y `cmake --build build --target llama-server llama-quantize -j$(nproc)`. Deben aplicarse los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (si se usa `--spec-type draft-mtp`). Verificado por el autor el 2026-08-27 en gfx1151 con 0 errores de compilación.
- Latencia y throughput: ver la tabla de benchmarks (1.436–2.171 tok/s de prompt processing y 33,4–86,5 tok/s de generación según release, motor y prompt). Medido con una petición a la vez; el throughput agregado con concurrencia no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF (este) | 176.943.899.520 (4,27 bits/peso efectivos) | 131.072 tokens (configurado) | 86,5 tok/s gen. / 2.171 tok/s prompt (Strix Halo, Super Roc) | qwen-community-1.0 (`other`) | GGUF en Hugging Face; requiere fork de llama.cpp o Super Roc |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 176.943.899.520 | no disponible | no disponible | licencia del modelo base (no disponible en esta ficha) | Hugging Face |
| Quantizaciones estándar GGUF del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos cuantizados en otros formatos de 4 bits para AMD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en el material proporcionado de datos sobre otros modelos comparables de la misma familia o de otras cuantizaciones del mismo base, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: llama.cpp estándar no carga el fichero. Se necesita el fork kingjones30/ROCmFPX (que combina ROCmFP4 y la arquitectura `qwen4exp`) o el motor Super Roc. Los tipos de tensor ROCmFP4 también están en charlie12345/ROCmFPX, pero ese árbol no tiene `qwen4exp`.
- Parches obligatorios: `qwen4exp-qsa-checkpoint-fix.patch` debe aplicarse siempre antes de compilar; sin él el proceso no está soportado según el autor.
- Etiquetado de precisión engañoso en el Hub: Hugging Face no reconoce los tipos de tensor ROCmFP4 y puede mostrar un número de bits distinto; la tabla de precisión del autor está leída de las cabeceras del fichero (4,27 bits/peso de media).
- Rendimiento dependiente de la versión de ROCm: con ROCm 10.2 el prompt processing cae aproximadamente un 8 %; el autor recomienda builds con ROCm 7.13.
- Cifras de rendimiento no equivalentes entre releases: 33,95 tok/s de generación en Super Roc 0.20.2 frente a 86,5 tok/s en Lemonade con Super Roc 0.26.6, medidos con protocolos diferentes (primeras peticiones sin caché frente a ejecuciones individuales). No comparables directamente.
- Fiabilidad de tool calling: 7/8 en modo required y 6/8 en modo auto; en producción hay que validar la salida y prever reintentos.
- Las medidas de rendimiento corresponden a una única petición a la vez; no hay datos de concurrencia ni de latencia en carga.
- No hay datos de idiomas soportados, sesgos, tasas de alucinación ni evaluaciones de calidad en la información disponible.
- Restricciones de licencia: qwen-community-1.0 es una licencia comunitaria etiquetada como `other`; debe revisarse el texto completo antes de cualquier uso comercial, ya que los términos de uso comercial no se detallan en el material disponible.
- Precisión de 4,25 bits por peso: cabe esperar degradación respecto al modelo base en tareas sensibles a la precisión, aunque no se aportan evaluaciones cuantitativas al respecto.
- Requisitos de memoria elevados (~95–100 GB) que dejan fuera la mayoría de GPU de consumo con VRAM discreta; con menos memoria se produce descarga de capas a RAM del sistema y la velocidad cae.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp con `qwen4exp` y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build preview para otras GPU AMD (RDNA 3, 3.5 y 4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc para reportar resultados en otras GPU: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX upstream (tipos ROCmFP4 en llama.cpp): https://github.com/charlie12345/ROCmFPX
- Vídeo de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
