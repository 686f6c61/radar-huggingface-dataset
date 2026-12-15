# kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF es una cuantización de 4 bits del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777 en Hugging Face. El modelo base es un MoE híbrido derivado de Qwen3.5, con 40 capas de atención lineal combinadas con atención completa cada cuatro capas, 256 expertos enrutados (8 activos por token más un experto compartido) y una ventana de contexto de 262.144 tokens. El GGUF contiene aproximadamente 34.660 millones de parámetros en disco (18,7 GB, 4,32 bits por peso) y está pensado para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el runtime Super Roc y el formato ROCmFP4.

La relevancia de esta ficha reside en que documenta un formato de cuantización propietario (Q4_0_ROCMFP4_STRIX_LEAN) que no carga en llama.cpp estándar, sino únicamente en el fork ROCmFPX y en el motor Super Roc. El autor reporta velocidades de prompt processing de 1.786,7 tok/s y generación de 73,7 tok/s en una configuración con 128 GB de memoria unificada, lo que lo convierte en una opción orientada a inferencia local en equipos con GPU integrada AMD de gran capacidad de memoria.

Se trata de una build solo de texto y solo de tronco (sin torre de visión y sin cabeza MTP), por lo que no ofrece capacidades multimodales ni decodificación especulativa desde este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE híbrido: atención lineal + atención completa cada 4 capas) |
| Parametros totales | 34.660.610.688 (según metadatos del Hub) |
| Parametros activos | 8 expertos enrutados activos por token de 256 + experto compartido; número exacto de parámetros activos no disponible |
| Longitud de contexto | 262.144 tokens (cargado a 131.072 en la medición del autor) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_FAST (x380), Q4_0_ROCMFP4 (x50), Q5_K (embedding de tokens), Q6_K (output.weight), F32 (x301) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 106, Q4_0_ROCMFP4_STRIX_LEAN) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE híbrida de 40 capas en la que la atención lineal se intercala con atención completa cada cuarta capa, con 256 expertos enrutados de los que 8 se activan por token, más un experto compartido. El checkpoint original tiene `tie_word_embeddings: false`, de modo que `output.weight` es un tensor independiente, y el autor lo protege explícitamente en Q6_K para no degradar los logits. La cuantización se realizó sobre 15 shards safetensors (71.903.869.048 bytes) verificados por sha256, convertidos a bf16 con `--no-mtp` y cuantizados con `llama-quantize` del árbol ROCmFPX. El resultado son 733 tensores y un archivo de 18.744.343.808 bytes (17,46 GiB) a 4,32 bpw.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta la innovación técnica del modelo base más allá de su arquitectura híbrida de atención. La model card menciona que el checkpoint original incluye una torre de visión y una cabeza MTP, pero esta build GGUF las excluye: es solo texto y solo tronco. La conversión falló en el merge de MTP (`KeyError` en `model.layers.0.mlp.experts.0.down_proj.weight` dentro del bucle de merge de Qwen2Moe), por lo que se usó `--no-mtp`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking opcional, activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Soporte de tool calling: el autor reporta 7/8 en llamadas obligatorias y 7/8 en modo automático.
- Capacidad de agente multi-paso implícita en el soporte de tool calling y en la ventana de contexto de 262.144 tokens.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).
- Sin visión: la torre multimodal del modelo base no está incluida (no hay mmproj).
- Sin decodificación especulativa MTP: la cabeza MTP no está en el archivo.
- Caché de prompt: el autor reporta 6.962 tokens cacheados de 6.986 en el segundo turno.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el modelo está optimizado para el formato ROCmFP4 en gfx1151 y se ejecuta con Super Roc o Lemonade, aprovechando los 128 GB de memoria unificada para cargar el archivo completo con `-ngl 999 --no-mmap`.
- Asistente de código en estación de trabajo: con 74,0 tok/s de generación en prompts de código y tool calling funcional, es adecuado para autocompletado y edición asistida en un IDE local sin depender de la nube.
- Agentes con llamadas a herramientas: el soporte de tool calling (7/8 en las pruebas del autor) y el contexto de 262.144 tokens permiten cadenas de razonamiento multi-paso con varias herramientas en una sola sesión.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y la caché de prompt (6.962/6.986 tokens reutilizados en el segundo turno) lo hacen apto para resumir o consultar repositorios y expedientes extensos en local.
- Chat multi-turno con privacidad de datos: al ejecutarse íntegramente en hardware local, es adecuado para atención al cliente o análisis interno donde los datos no pueden salir de la organización.
- Evaluación de cuantizaciones y desarrollo de runtimes: el archivo sirve como referencia para probar el formato ROCmFP4 y comparar el tier LEAN frente al tier COHERENT del mismo autor.
- Prototipado de pipelines de generación de texto con la API compatible de endpoints: el tag `endpoints_compatible` facilita integrarlo en servidores compatibles con OpenAI.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia, no de calidad de modelo:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 10 s |
| Prompt processing (p1k) | 1.786,7 tok/s |
| Prompt processing (p8k) | 1.860,6 tok/s |
| Generación (p1k) | 73,7 tok/s |
| Generación (p8k) | 67,37 tok/s |
| Generación de código | 74,0 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Medido en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez, el 23-11-2026. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,46 GiB para el archivo GGUF; con `--no-mmap` y offload completo se necesita esa cantidad más el espacio de contexto y caché (la medición se hizo con 131.072 tokens de contexto en 128 GB de memoria unificada).
- GPU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151); no hay datos de ejecución en NVIDIA u otras GPU.
- GPU de consumo: cabe en equipos con 24 GB o más de VRAM, aunque el formato ROCmFP4 solo está disponible en el fork ROCmFPX de llama.cpp, no en builds estándar.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull` / `lemonade chat`) y el fork ROCmFPX de llama.cpp. llama.cpp estándar no carga el archivo.
- Latencia y throughput: 1.786,7 tok/s de prompt processing y 73,7 tok/s de generación en p1k; 1.860,6 y 67,37 tok/s en p8k. No hay números de offload parcial publicados porque el autor considera que miden streaming de pesos por CPU, no la ruta ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-STRIX_LEAN (esta build) | 34,66 B totales (MoE, 8 activos) | 262.144 | Apache 2.0 | GGUF solo para ROCmFPX/Super Roc |
| Apodex-1.1-mini (base) | 34,66 B totales (MoE) | 262.144 | Apache 2.0 | Safetensors en Hugging Face, multimodal con torre de visión y MTP |
| Tier COHERENT del mismo autor | no disponible | 262.144 | Apache 2.0 | GGUF con embeddings en Q6_K en lugar de Q5_K |
| Otros modelos Qwen3.5 MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no está disponible en la información proporcionada. La diferencia principal frente al base es que esta build elimina visión y MTP y reduce los embeddings a Q5_K para ahorrar tamaño, manteniendo la cabeza de salida en Q6_K.

## Limitaciones y advertencias

- No carga en llama.cpp estándar: el formato Q4_0_ROCMFP4_STRIX_LEAN es exclusivo del fork ROCmFPX y del motor Super Roc.
- Sin visión: la torre multimodal del modelo base no está incluida; no hay mmproj.
- Sin MTP: no se puede usar decodificación especulativa con cabeza MTP desde este archivo.
- Idiomas no declarados: no hay información sobre el soporte multilingüe real del modelo.
- Riesgo de alucinación: no hay benchmarks de calidad publicados que permitan evaluarlo.
- Sesgos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del fork ROCmFPX y de Super Roc, que son componentes separados.
- Las métricas de rendimiento se midieron con una sola petición simultánea y en una versión release candidate de Super Roc 0.20.0; no hay datos de concurrencia ni de offload parcial.
- El modelo tiene 0 likes y 276 descargas en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp con formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
