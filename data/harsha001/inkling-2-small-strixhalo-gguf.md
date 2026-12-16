# Harsha001/Inkling-2-Small-StrixHalo-GGUF

## Resumen

Inkling 2 Small StrixHalo GGUF es una compresión extrema del modelo base Inkling 2 Small de Thinking Machines, un mixto de expertos (MoE) de 594B parámetros totales con 384 expertos por capa y 8 activos por token. El autor, Harsha001, ha creado esta versión cuantizada a 92 GiB (98,5 GB) para que quepa en la memoria de una máquina AMD Strix Halo con 128 GB de RAM unificada, partiendo de los 366 GiB del checkpoint original.

La compresión combina dos técnicas agresivas: poda de expertos (se conservan 307 de los 384 por capa, eliminando el 20% menos usado según el router) y cuantización de los expertos restantes a IQ1_S (aproximadamente 1,3 bits por peso), mientras que atención, router y convoluciones se mantienen en Q8_0 o F32. El resultado es una pérdida de calidad considerable pero documentada: perplejidad de 5,08 frente a 3,52 del original, con un 79,7% de coincidencia en el token más probable.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de escala frontera en hardware consumer de gama alta (AMD Strix Halo con 128 GB), algo imposible con el checkpoint original. No obstante, es una versión experimental: solo se ha probado en CPU y requiere un fork específico de llama.cpp (ROCmFPX) que entienda la arquitectura `inkling2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), 384 expertos por capa, 8 activos por token |
| Parametros totales | 594B (475.977.614.712 parámetros en metadatos del Hub) |
| Parametros activos | 8 expertos por token (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | IQ1_S (expertos enrutados), Q8_0/F32 (atención, router, convoluciones), Q6_K (embeddings y capa de salida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 partes: 46,0 GB + 45,8 GB + 6,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 594B parámetros con 384 expertos por capa y 8 activos por token, desarrollado por Thinking Machines. La model card menciona que el original incluye un codificador de visión y un drafter de predicción multi-token, ambos ausentes en esta versión GGUF (solo texto). También se mencionan "short convolutions" dentro de la arquitectura, lo que sugiere un diseño híbrido con capas convolucionales cortas además de atención.

El proceso de cuantización de Harsha001 combina poda de expertos y cuantización extrema: los expertos se rankearon por frecuencia de enrutamiento sobre 71.000 tokens de texto de calibración (`calibration_datav3`), conservando 307 de 384 por capa (el 97% de los tokens enrutados). Los expertos restantes se cuantizaron a IQ1_S, mientras que el resto de componentes quedó en Q8_0 o F32. Se usó una matriz de importancia (imatrix) generada sobre el GGUF de referencia. Los expertos NVFP4 originales llevan una escala por experto que se conserva como tensor `.scale` separado y se aplica en tiempo de ejecución.

El autor documenta que la poda de expertos degrada más la calidad que reducir bits: la configuración ganadora fue IQ1_S con 307 expertos (KL 0,36), frente a alternativas como IQ1_M con 275 expertos (KL 0,37) o IQ2_XXS con 233 expertos (KL 0,39). Para referencia, IQ1_M con los 384 expertos (126 GiB, demasiado grande para 128 GB) obtiene KL 0,23.

## Capacidades

- Generación de texto en inglés (el autor solo ha verificado texto general en inglés; no hay datos sobre otros idiomas).
- Razonamiento matemático básico: en una prueba con decodificación greedy, resolvió correctamente 17 × 23 = 391 con un breve razonamiento intermedio.
- Generación de código: en una prueba con una función Fibonacci, planificó una versión iterativa pero no terminó dentro del límite de 300 tokens del test.
- Modo de razonamiento ("thinking"): el modelo produce borradores de pensamiento antes de responder (etiquetas think).
- Conversación multi-turno: etiquetado como `conversational` y compatible con `--jinja` para plantillas de chat.
- No incluye visión ni predicción multi-token (eliminados en esta versión).
- No hay información sobre soporte de tool calling o function calling en la model card.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada con un split de BIOS de aproximadamente 110 GiB para la GPU, permitiendo ejecutar un MoE de 594B parámetros sin GPU dedicada de datacenter.
- Experimentación con técnicas de compresión extrema: el repositorio documenta el proceso completo (poda por frecuencia de router, imatrix, comparación de configuraciones), útil para investigadores que estudian límites de cuantización en MoE.
- Generación de texto general en inglés: pruebas cualitativas muestran respuestas correctas sobre geografía (ciudades de Alemania) y matemáticas simples, adecuado para tareas de texto no críticas.
- Chat conversacional con contexto moderado: con `--jinja` y una ventana de 8.192 tokens (valor actualizado de `log_scaling_n_floor`), puede gestionar conversaciones multi-turno.
- Evaluación de hardware ROCm/Vulkan en Strix Halo: el autor pide feedback sobre rendimiento en Vulkan y ROCm, por lo que es útil como banco de pruebas para el fork ROCmFPX.
- Prototipado de aplicaciones que requieren un modelo grande en hardware consumer: permite validar pipelines antes de migrar a infraestructura con el modelo original o versiones menos comprimidas.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Pesos originales (NVFP4, referencia, no publicado) | 366 GiB | 3,52 | - | - |
| Este repo: IQ1_S, 307 expertos/capa | 92 GiB | 5,08 | 0,36 | 79,7% |
| IQ1_M gate/up + IQ2_XXS down, 259 expertos | ~92 GiB | - | 0,37 | 79,2% |
| IQ1_M, 275 expertos | ~92 GiB | - | 0,37 | 78,7% |
| IQ2_XXS, 233 expertos | ~92 GiB | - | 0,39 | 79,0% |
| IQ1_M con selección REAP, 275 expertos | ~92 GiB | - | 0,51 | 75,7% |
| IQ1_M con 384 expertos (no cabe en 128 GB) | 126 GiB | - | 0,23 | - |

Medición: `llama-perplexity --kl-divergence` contra un GGUF de referencia con expertos NVFP4 originales, 40 chunks de 512 tokens de wikitext-2 en inglés, en CPU. El autor advierte que estos datos no dicen nada directo sobre código, tool use u otros idiomas.

## Requisitos de hardware

- VRAM/RAM unificada: 92 GiB (98,5 GB) para los pesos; el autor recomienda configurar el split de BIOS para que la GPU acceda a unos 110 GiB (un split 64/64 es insuficiente para HIP/ROCm).
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada.
- No cabe en GPUs consumer convencionales (RTX 4090 con 24 GB, etc.) ni en configuraciones de 64 GB.
- Backend requerido: fork ROCmFPX de llama.cpp (`main`, desde el 15 de noviembre de 2026), compilado con Vulkan. Ningún otro build de llama.cpp reconoce la arquitectura `inkling2`.
- Comando de ejemplo: `llama-server -m ...-00001-of-00003.gguf -ngl 99 -c 8192 --jinja`.
- Latencia y throughput: no disponibles (solo probado en CPU; el autor solicita reportes en Vulkan/ROCm).
- Advertencia: esta primera versión usa atención plana (no flash); conviene empezar con contexto pequeño e ir subiendo con cuidado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Small (original, Thinking Machines) | 594B MoE | No disponible | Apache 2.0 | Hugging Face (366 GiB) |
| Inkling 2 Small StrixHalo GGUF (este) | 594B MoE, 307 expertos/capa en IQ1_S | No especificado (ejemplo con 8K) | Apache 2.0 | Hugging Face (92 GiB) |
| Otras builds del mismo autor (~92 GiB) | 594B MoE con distintas combinaciones de cuantización | No disponible | Apache 2.0 | Documentadas en la model card, no publicadas como repos separados |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (MoE de ~600B) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad significativa: perplejidad 5,08 frente a 3,52 del original; KL 0,36; solo el 79,7% de coincidencia en el token más probable. El autor lo califica explícitamente como "pérdida grande".
- Eliminación del 20% de expertos (77 de 384 por capa), lo que afecta a capacidades que dependan de esos expertos.
- Solo texto: sin codificador de visión ni drafter de predicción multi-token.
- Solo inglés verificado: no hay datos sobre rendimiento en otros idiomas.
- Backend experimental: requiere ROCmFPX `main`; no funciona con llama.cpp estándar ni con Ollama, vLLM o TGI sin soporte para `inkling2`.
- Solo probado en CPU: no hay datos de rendimiento real en Vulkan ni ROCm; el autor pide feedback en la pestaña Community.
- Atención no flash en esta versión: el contexto debe subirse con cuidado.
- Configuración de memoria delicada: requiere split de BIOS para ~110 GiB; un split 64/64 falla.
- Cambio de configuración el 20 de noviembre de 2026: `log_scaling_n_floor` pasó de 128000 a 8192; si se descargó la parte 1 antes, hay que aplicar `--override-kv inkling2.attention.log_scaling_n_floor=float:8192` o redescargar.
- No es una release oficial de Thinking Machines; el crédito del modelo es del autor original.
- Licencia Apache 2.0 permite uso comercial, pero la degradación de calidad hace desaconsejable su uso en producción para tareas sensibles.
- Riesgo de alucinación no cuantificado en la model card; las pruebas cualitativas son limitadas (tres casos con decodificación greedy).
- Los benchmarks de perplejidad se midieron en wikitext-2 en inglés, por lo que no son extrapolables a código, tool use u otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Small-StrixHalo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Otro modelo del autor para Strix Halo (DeepSeek-V4.1-Flash-1214): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
