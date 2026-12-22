# kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF es una cuantización en 4 bits del modelo base apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo original es un MoE híbrido derivado de Qwen3.5, con 40 capas que combinan atención lineal con atención completa cada cuatro capas, 256 expertos enrutados (8 activos por token más un experto compartido) y una ventana de contexto de 262.144 tokens. El checkpoint GGUF resultante pesa 18,48 GiB con 34.660.610.688 parámetros totales según los metadatos del Hub.

La cuantización está diseñada específicamente para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el formato ROCmFP4 y el runtime Super Roc 0.20.0. El autor reporta velocidades de 1881 tok/s en procesamiento de prompt y 70,55 tok/s en generación sobre una máquina con 128 GB de memoria. La build protege la tabla de embeddings y la cabeza LM en Q6_K para preservar la coherencia de los logits, dado que el modelo tiene `tie_word_embeddings` en falso.

Es relevante porque ofrece una opción de inferencia local en hardware AMD de consumo para un modelo MoE de 34B con contexto muy largo, aunque con limitaciones importantes: es solo texto (sin torre de visión) y no incluye cabeza MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE híbrido: atención lineal + atención completa cada 4 capas) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 8 expertos enrutados de 256 + 1 experto compartido por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens (cargado a 131.072 en la medición del autor) |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (cuerpo), Q6_K (token embedding y output.weight), F32 (301 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido derivado de Qwen3.5 con 40 capas: atención lineal en la mayoría de capas y atención completa cada cuarta capa. Utiliza 256 expertos enrutados con 8 activos por token más un experto compartido, y una ventana de contexto de 262.144 tokens. El checkpoint original tiene 15 shards safetensors con 71.903.869.048 bytes totales y tensores de expertos fusionados (`mlp.experts.gate_up_proj` y `mlp.experts.down_proj`).

La cuantización se realizó con `convert_hf_to_gguf.py` en bf16 con `--no-mtp` (733 tensores, 69.376.638.528 bytes) y posteriormente `llama-quantize` con `--output-tensor-type q6_K`. El formato ROCmFP4 usa un layout de escala UE4M3 de 4 bits. La tabla de embeddings de tokens y la cabeza LM se mantienen en Q6_K porque el modelo tiene `tie_word_embeddings` en falso y una cabeza en 4 bits degradaría los logits de todos los tokens. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo thinking opcional: se activa por petición con `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Soporte de tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Capacidad multilingüe: no disponible (el campo de idiomas del Hub está vacío).
- Sin visión: el GGUF es solo texto, no incluye torre de visión ni mmproj, aunque el repo original sea multimodal.
- Sin cabeza MTP: no hay decodificación especulativa disponible desde este archivo.
- Caché de prompt: el autor reporta 6962 tokens cacheados de 6986 en el segundo turno.

## Casos de uso

- Asistente conversacional local en Strix Halo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens (131.072 cargados en la medición), aprovechando la caché de prompt para reducir el coste de turnos sucesivos.
- Generación de código en local: el autor reporta 70,5 tok/s en generación de código (media de 2 prompts) y soporte de tool calling, lo que permite integrarlo en flujos de edición de código asistida sin depender de la nube.
- Agentes con llamadas a herramientas: con 7/8 en tool calls requeridos y automáticos, es viable para agentes que consulten APIs o ejecuten funciones en un bucle de varios pasos.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o consultar documentos extensos (contratos, informes, bases de código) en una sola pasada.
- Razonamiento con modo thinking: para tareas de matemáticas o lógica se puede activar `enable_thinking` por petición y desactivarlo en consultas simples para ahorrar latencia.
- Despliegue con Lemonade: el autor documenta la integración con Lemonade (`lemonade pull` y `lemonade chat`) para usar el modelo desde una interfaz de chat local en AMD.
- Servidor local compatible con endpoints: la etiqueta `endpoints_compatible` y el comando `superroc serve` permiten exponerlo como API HTTP en `127.0.0.1:8080` para integrarlo en aplicaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una petición a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 22 s |
| Prompt tok/s (p1k) | 1881,0 |
| Prompt tok/s (p8k) | 1950,4 |
| Generacion tok/s (p1k) | 70,55 |
| Generacion tok/s (p8k) | 64,5 |
| Generacion de codigo tok/s | 70,5 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

## Requisitos de hardware

- VRAM estimada: 18,48 GiB para el archivo GGUF completo; en la práctica el autor indica que una GPU con menos memoria puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, donde se midieron las velocidades anteriores.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1; sin velocidades publicadas para esos chips.
- GPUs NVIDIA: no disponible; el archivo está orientado al runtime Super Roc y al formato ROCmFP4.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (configurando `llamacpp.rocm_bin`), y llama.cpp como base del proyecto (el autor indica que Super Roc se construye sobre llama.cpp/ggml).
- Latencia y throughput: 1881,0 tok/s de prompt a p1k, 70,55 tok/s de generación a p1k, 64,5 tok/s a p8k y 22 s de carga, medidos en Strix Halo con una petición concurrente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de comparativas publicadas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF | 34,66B totales (MoE, 8 activos) | 262.144 | Apache 2.0 | GGUF 4-bit, orientado a AMD Strix Halo |
| apodex/Apodex-1.1-mini (base) | 34,66B totales (MoE, 8 activos) | 262.144 | no disponible en la informacion | safetensors, multimodal (incluye vision) |
| Qwen3.5 (familia de la que deriva) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: no incluye torre de visión ni mmproj, aunque el modelo base sea multimodal; no sirve para tareas de imagen.
- Sin cabeza MTP: la conversión se hizo con `--no-mtp` porque el merge de MTP falla con los tensores de expertos de-fusionados del checkpoint; no hay decodificación especulativa disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base apodex/Apodex-1.1-mini, que no figura en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe sin evaluarla.
- Riesgo de alucinación: no hay benchmarks de calidad publicados que permitan estimar la fiabilidad del modelo base.
- La cuantización a 4 bits del cuerpo puede degradar la precisión frente al modelo en bf16, aunque se protegen embeddings y cabeza LM en Q6_K.
- Rendimiento medido solo en Strix Halo con Super Roc 0.20.0 y una petición concurrente; en otras GPUs AMD las velocidades no están publicadas y pueden ser inferiores.
- El contexto cargado en la medición fue de 131.072 tokens, la mitad de la ventana máxima de 262.144; el comportamiento a contexto completo no está verificado en la información disponible.
- El repositorio tiene 280 descargas y 2 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (runtime de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
