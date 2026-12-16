# halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-abliterated-W4A16-Merlin es una cuantización W4A16 en formato Merlin del modelo Huihui-Qwen4-35B-A3B-abliterated, una versión editada mediante abliteration (eliminación de direcciones de rechazo en capas 3 a 31) del Qwen4-35B-A3B original de Qwen. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidad de visión.

El checkpoint está empaquetado específicamente para el motor de inferencia Merlin (versión 3.0.3.0) del autor halt95, con expertos enrutados cuantizados a INT4 en base rotada por Hadamard (receta W4A16 propia de Merlin) y una tabla de embeddings n-grama (PLE) de 20.000 millones de parámetros en FP8 E4M3 alojada en RAM del host. El objetivo declarado es servir el contexto completo de 1.048.576 tokens (1M) sobre dos o cuatro GPU RTX 3090 de 24 GB con P2P activo, algo que un único modelo de este tamaño no permite en una sola tarjeta de 24 GB.

Su relevancia radica en que combina un MoE grande con contexto de 1M, visión, decodificación especulativa (capa MTP con drafter DFlash2) y caché KV en FP8 calibrada, todo con licencia Apache-2.0. Es un modelo de nicho: requiere el motor Merlin, hardware con P2P y una configuración multi-GPU concreta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas de atención completa; 40 capas en total, 256 expertos enrutados por capa |
| Parámetros totales | 35B (según nombre y model card; recuento no verificado) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | W4A16 (expertos enrutados INT4 g128 simétrico en base rotada Hadamard); PLE en FP8 E4M3; resto en BF16; caché KV en FP8 con escalas calibradas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pack Merlin, librería vllm); requiere motor Merlin 3.0.3.0 |
| Tamaño en disco | 42,3 GiB |
| RAM de host requerida | 69 GiB disponibles (unos 20 GiB para tabla n-grama y embeddings) |
| Pipeline | image-text-to-text (visión) |
| Modelo base | huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (revisión ab982bc91941d8fb1404683ba9e8d3baef3ebe39) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE híbrida: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa, con 256 expertos enrutados por capa. La torre de visión, los expertos compartidos, los routers, los embeddings, el lm_head y la capa MTP están en BF16. La tabla de embeddings n-grama (PLE, 20.000 millones de parámetros) se almacena en FP8 E4M3 con una escala global y reside en RAM del host durante el servicio.

La cuantización es la contribución técnica central de este checkpoint: los expertos enrutados se cuantizan a INT4 con grupo 128 simétrico en una base rotada por Hadamard que solo el motor Merlin puede leer. El checkpoint incluye una capa MTP (Multi-Token Prediction) en BF16 para decodificación especulativa con el drafter DFlash2, y una caché KV en FP8 con escalas calibradas (`qsa_kv_scales.json`). La abliteration (edición de rechazo) fue realizada por huihui-ai sobre capas 3 a 31 del Qwen4-35B-A3B original; este checkpoint solo cuantiza esa versión, no modifica el comportamiento de la edición. No se dispone de datos sobre el número de tokens de entrenamiento ni de la composición del dataset del modelo original.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (thinking) y nivel de esfuerzo alto configurable.
- Capacidad de visión: pipeline image-text-to-text, con torre de visión en BF16.
- Contexto largo de hasta 1M tokens, con caché KV en FP8 calibrada.
- Decodificación especulativa mediante capa MTP y drafter DFlash2 (con menor tasa de aceptación en este fine-tune que en el modelo base).
- Servidor compatible con la API de OpenAI a través del motor Merlin.
- Múltiples flujos concurrentes: hasta 8 peticiones simultáneas con prompts de 4K tokens.
- Comportamiento de rechazo editado (abliterated): no rechaza solicitudes del modo en que lo hace el modelo base.

## Casos de uso

- Análisis de documentos extensos: el contexto de 1M tokens permite procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación ni recuperación externa, con la caché KV en FP8 reduciendo el coste de memoria.
- Procesamiento de imágenes con texto asociado: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados y razonar sobre ellos en conversaciones multi-turno.
- Servicio de chat multi-usuario en entorno de laboratorio: con 8 flujos concurrentes a 941-1.063 tok/s agregados sobre 2 o 4 RTX 3090, es viable para equipos pequeños que quieran servir un MoE de 35B sin GPUs de datacenter.
- Investigación sobre seguridad y alineación: al ser una versión abliterated, sirve para estudiar el efecto de la eliminación de direcciones de rechazo en un MoE con visión y contexto largo, comparando contra el Qwen4-35B-A3B original.
- Generación de código y razonamiento técnico en inglés: el modo thinking con esfuerzo alto y la capa MTP para decodificación especulativa aceleran tareas de análisis y síntesis de código en pipelines internos.
- Evaluación de cuantización W4A16 rotada: el checkpoint permite medir la degradación de calidad de la receta INT4 g128 en base Hadamard frente al BF16 del modelo base en tareas de razonamiento y visión.
- Despliegue de bajo coste con hardware de consumo: dos RTX 3090 con P2P ofrecen 274 tok/s en decodificación de un flujo y 9.093 tok/s de prefill en frío con prompt de 32K, una alternativa a GPUs profesionales para prototipos.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (thinking activado, esfuerzo alto; 8 flujos simultáneos = ocho streams con prompt de 4K; prefill en frío con prompt de 32K):

| GPUs | Decode, un flujo (4K / 1M) | 8 simultáneos | Prefill (frío, 32K) | Contexto máximo | Pool KV |
|---|---|---|---|---|---|
| 4× RTX 3090 (24 GB), P2P | 268 / 241 tok/s | 1.063 tok/s | 15.750 tok/s | 1M | 4.644.803 tokens |
| 2× RTX 3090 (24 GB), P2P | 274 / 254 tok/s | 941 tok/s | 9.093 tok/s | 1M | 1.477.361 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco; no cabe en una sola GPU de 24 GB. Configuración mínima probada: 2× RTX 3090 de 24 GB con P2P (layout TP2+EP). Configuración de 4× RTX 3090 (layout TP2×PP2+EP) ofrece mayor pool KV y throughput.
- GPU recomendadas: RTX 3090 (Ampere, sm86) es el hardware validado por el autor. Existe una matriz de hardware en el repositorio de Merlin para otras tarjetas, pero no se detalla en la información disponible.
- P2P obligatorio entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`).
- RAM de host: 69 GiB disponibles, de los cuales unos 20 GiB son para la tabla n-grama y los embeddings.
- Despliegue: motor Merlin 3.0.3.0 (servidor compatible con OpenAI en `127.0.0.1:8000`). No se menciona soporte para vLLM estándar, llama.cpp, Ollama ni TGI; el formato rotado Hadamard es exclusivo de Merlin.
- Latencia y throughput: ver tabla de benchmarks (268-274 tok/s en decodificación de un flujo; 941-1.063 tok/s con 8 flujos; 9.093-15.750 tok/s de prefill en frío con 32K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-W4A16-Merlin (este) | 35B totales / 3B activos | 1M | Sí | Apache-2.0 | Requiere motor Merlin 3.0.3.0 y 2-4 GPU con P2P |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 35B totales / 3B activos | no disponible | Sí (según pipeline del modelo base) | Apache-2.0 | Pesos BF16 originales, sin cuantizar |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Sí | Apache-2.0 | Pesos originales sin abliteration |

La comparativa con otros MoE de tamaño similar (por ejemplo, familias de 30-40B con 3B activos de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de seguridad difiere del Qwen4-35B-A3B original y no rechaza solicitudes del mismo modo. El autor declara que la responsabilidad de uso recae en el usuario.
- Solo inglés: la model card declara únicamente `en` como idioma soportado.
- Dependencia exclusiva del motor Merlin: los expertos están en base rotada por Hadamard y solo Merlin puede leerlos; no es un checkpoint portable a vLLM estándar, llama.cpp u otros motores.
- Requisitos de hardware estrictos: mínimo 2 GPU de 24 GB con P2P y 69 GiB de RAM de host; una sola tarjeta de 24 GB no es suficiente.
- Calidad de cuantización no medida: no hay benchmarks de calidad publicados que cuantifiquen la pérdida del W4A16 rotado frente al BF16.
- Decodificación especulativa degradada: el drafter DFlash2 fue entrenado sobre el modelo base y acepta menos tokens en este fine-tune, según el autor.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación; el contexto de 1M no garantiza fidelidad en documentos muy largos.
- Recuento de parámetros sin verificar: el tamaño de 35B proviene del nombre y la model card, no de un recuento verificado.
- Licencia Apache-2.0: permite uso comercial, pero la abliteration puede implicar riesgos legales o de política de contenido en productos expuestos a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.0/benchmarks/2026-12-14/Qwen4-35B-A3B-abliterated-BENCH-CARD.md
- Changelog de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.0/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.0/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/blob/main/LICENSE
