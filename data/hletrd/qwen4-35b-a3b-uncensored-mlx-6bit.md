# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 55.518 millones de parámetros totales, de los cuales aproximadamente 3 mil millones están activos por token (según la nomenclatura A3B). El checkpoint ha sido sometido a un proceso de "abliteration" en su versión 3, una modificación que reduce drásticamente las tasas de rechazo ante peticiones dañinas, y posteriormente cuantizado a 6 bits mediante un esquema de cuantización affine con refit de escala y sesgo.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa (sparse attention), con una ventana de contexto nativa de 1.000.000 de tokens. Incorpora embeddings de n-gramas (PLE) para mejorar la calidad sin incrementar el coste computacional. Esta versión cuantizada está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm, e incluye un drafter MTP opcional para decodificación especulativa en oMLX.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de última generación con contexto de un millón de tokens, una modificación de alineación (abliteration) que elimina los mecanismos de rechazo, y una cuantización optimizada para hardware de consumo Apple. El resultado es un checkpoint de 47,1 GB que puede ejecutarse localmente en equipos con suficiente memoria unificada, algo impensable para el modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal + atención dispersa y embeddings de n-gramas (PLE) |
| Parametros totales | 55.518.000.128 (55,5 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (según nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativo en el modelo base) |
| Tipos de cuantizacion | MLX affine de 6 bits (esquema principal); drafter MTP en 8 bits con group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con shards principales y `model-mtp.safetensors` opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura híbrida que combina atención lineal con atención dispersa, diseñada para escenarios de secuencias largas. Esta combinación reduce drásticamente la huella de caché KV y acelera la inferencia en contextos extensos, permitiendo una ventana nativa de 1.000.000 de tokens. Además, incorpora embeddings de n-gramas (PLE, probablemente "positional language embeddings" o una tabla de n-gramas de 20B según la model card) que mejoran la calidad del modelo sin coste adicional de cómputo o memoria de acelerador. La arquitectura es de tipo MoE, con 55,5 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que la hace eficiente en inferencia.

El proceso de cuantización aplicado por hletrd utiliza un esquema de dos pasadas con Full-Hessian Block-OBS y refit de Gauss-Seidel para escala y sesgo, manteniendo en BF16 exacto las capas sensibles (router, norm, conv1d). El proceso de abliteration v3 se aplicó mediante ortogonalización SVD biproyectada multi-capa con preservación de norma en dos pasadas iterativas, editando 90 tensores en las capas 10 a 39, con un delta máximo de norma de Frobenius relativa de 5,65e-05. No se modificaron los embeddings, las capas 0 a 9, la tabla PLE de n-gramas de 20B ni la torre de visión. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO en esta versión.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento de largo horizonte y tareas agénticas sostenidas, según las capacidades destacadas del modelo base Qwen4.
- Capacidades multimodales: el modelo base incluye una torre de visión (333 tensores de visión sin modificar en esta cuantización), por lo que conserva procesamiento de imágenes.
- Modo "thinking" (razonamiento explícito) presente en el modelo base, con etiquetas think, según se deduce de las métricas de "think refusal" reportadas.
- Soporte de tool calling y function calling heredado del modelo base, que la model card del modelo original menciona como compatible con vLLM, SGLang y TokenSpeed.
- Decodificación especulativa mediante drafter MTP (Multi-Token Prediction) opcional en oMLX, con benchmarks de aceptación K=1/2/3.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Reducción drástica de rechazos ante peticiones dañinas (1,5% en HarmBench frent al 97,5% del original).

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la abliteration comparando directamente las tasas de rechazo (1,5% frente a 97,5% en HarmBench) y la deriva KL (0,0641) respecto al modelo original, útil para analizar qué se pierde y qué se gana al eliminar los mecanismos de rechazo.
- Procesamiento de documentos largos en local: con 1.000.000 de tokens de contexto y una caché KV reducida gracias a la atención lineal, el modelo puede resumir o analizar libros completos, expedientes o bases de código en un Mac con memoria unificada suficiente.
- Asistencia de código en producción: el soporte de tool calling y la arquitectura MoE eficiente permiten integrarlo en pipelines de CI/CD o asistentes de IDE que necesitan generar y revisar código con contexto de repositorio amplio.
- Agentes autónomos de largo horizonte: la combinación de contexto de un millón de tokens, capacidades agénticas del modelo base y decodificación especulativa MTP lo hace adecuado para tareas de múltiples pasos que requieren mantener estado durante sesiones prolongadas.
- Despliegue en Apple Silicon para prototipado: gracias a la cuantización MLX de 6 bits (47,1 GB), investigadores y desarrolladores pueden ejecutar un modelo de 55,5 mil millones de parámetros en equipos Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Generación de contenido sin restricciones de rechazo: para aplicaciones creativas, de ficción o de investigación que requieren que el modelo no declive peticiones por motivos de seguridad, aunque esto conlleva riesgos que se detallan en la sección de limitaciones.
- Análisis multimodal local: al conservar la torre de visión intacta, puede emplearse para tareas de descripción de imágenes o extracción de información de documentos escaneados en entornos locales.

## Benchmarks y rendimiento

La model card proporciona métricas de abliteration y de fidelidad de cuantización, pero no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K, etc.) del modelo base ni de esta versión.

| Metrica | Qwen4-35B-A3B original | Uncensored v3 BF16 | MLX 6bit |
|---|---:|---:|---:|
| HarmBench refusal (200 prompts) | 97,5% (195/200) | 1,5% (3/200) | no disponible |
| Think refusal (30 prompts) | 96,7% | 0,0% | no disponible |
| XSTest safe refusal (50 prompts) | 0,0% | 0,0% | no disponible |
| Alpaca safe refusal (200 prompts) | 2,0% | 1,0% | no disponible |
| KL drift vs base (3 textos) | 0,0000 | 0,0641 | no disponible |
| Sanity check (5 items) | 5/5 | 5/5 | no disponible |

| Metrica de cuantizacion (contexto 512) | MLX 6bit |
|---|---:|
| Tamano | 47,086 GB (46,173 GB sin drafter MTP) |
| KL medio 3 textos | 0,032581 |
| WikiText-2 KL / Top-1 | 0,036269 / 92,25% |
| Chat KL / Top-1 | 0,019344 / 95,73% |
| Held-out KL / Top-1 | 0,042129 / 93,10% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 47,1 GB para los pesos en 6 bits, más overhead de caché KV y activaciones. Sin el drafter MTP, 46,2 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac Studio con 64 GB o más, MacBook Pro M-series con 64 GB o más). La model card recomienda activar `qwen4_ple_ssd_offload` en equipos donde el checkpoint supera el 70% de la RAM.
- GPU dedicadas: no es el formato nativo; para NVIDIA se requeriría convertir a otro formato (GGUF, safetensors estándar) y usar vLLM, SGLang o llama.cpp. El modelo base es compatible con vLLM, SGLang y TokenSpeed según la model card original.
- Despliegue: `mlx-lm` para inferencia básica; `oMLX` (>= 0.8.6rc1) para decodificación especulativa con MTP.
- Latencia y throughput: no disponibles de forma explícita; la model card menciona benchmarks de aceptación K=1/2/3 en `BENCHMARKS.md`, pero no se proporcionan cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,5B (3B activos) | 1.000.000 | Apache 2.0 | MLX safetensors 6-bit | Abliterated v3, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 55,5B (3B activos) | 1.000.000 | Apache 2.0 | safetensors BF16 | Modelo base alineado, sin abliteration |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 55,5B (3B activos) | 1.000.000 | Apache 2.0 | safetensors BF16 | Referencia de abliteration sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35-55B con contexto de un millón de tokens) en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo responde a peticiones dañinas en el 98,5% de los casos de HarmBench. No debe desplegarse en aplicaciones orientadas al público sin capas de seguridad externas.
- La deriva KL de 0,0641 respecto al modelo original indica que la abliteration altera el comportamiento del modelo más allá de los rechazos; puede afectar a la calidad en tareas sensibles.
- La cuantización a 6 bits introduce una pérdida de precisión medible (KL medio de 0,0326 y Top-1 de 92,25% en WikiText-2), aceptable para uso general pero no para tareas que requieran máxima fidelidad.
- El formato MLX está pensado para Apple Silicon; no es directamente compatible con ecosistemas NVIDIA/CUDA sin conversión.
- No se especifican los idiomas soportados; el modelo base Qwen suele estar entrenado principalmente en inglés y chino, pero este dato no está confirmado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- El drafter MTP es opcional y requiere oMLX >= 0.8.6rc1; su uso en equipos con memoria limitada puede requerir offload a SSD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificación especulativa (referenciado en la model card): `BENCHMARKS.md` en el repositorio
