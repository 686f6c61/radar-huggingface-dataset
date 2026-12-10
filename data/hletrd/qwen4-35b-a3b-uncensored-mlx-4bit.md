# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura híbrida de atención lineal y atención dispersa, diseñado para inferencia eficiente en secuencias largas. La versión aquí descrita incorpora un proceso de "abliteration" (v3) que elimina los mecanismos de rechazo del modelo original, manteniendo el resto de pesos prácticamente inalterados.

El modelo base Qwen4-35B-A3B forma parte de la familia Qwen4 de Qwen y está pensado para aplicaciones agénticas de largo horizonte, con una ventana de contexto nativa de 1.000.000 de tokens. Esta cuantización concreta está empaquetada para Apple Silicon mediante la librería `mlx-lm`, con un tamaño de repositorio de 35,3 GB y pesos en safetensors. Incluye además un drafter MTP (multi-token prediction) de 8 bits para decodificación especulativa en `oMLX`.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización de 4 bits con preservación de capas sensibles en BF16, eliminación de rechazos medida con benchmarks de seguridad, y soporte de decodificación especulativa en hardware de Apple. El modelo cuenta con 55.518.000.128 parámetros totales según los safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos), una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con híbrido de atención lineal y atención dispersa, más embeddings n-gram |
| Parametros totales | 55.518.000.128 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo; no confirmado en la información disponible) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según la model card del modelo base) |
| Tipos de cuantizacion | 4 bits (MLX affine, con router, norm y conv1d en BF16 exacto); drafter MTP en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), más `model-mtp.safetensors` para el drafter |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos construida sobre un híbrido de atención lineal y atención dispersa. Esta combinación reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings n-gram que mejoran la calidad del modelo sin coste adicional de cómputo ni de memoria del acelerador.

La cuantización de hletrd aplica un proceso de dos pasadas con Full-Hessian Block-OBS y un refit Gauss-Seidel de escala y sesgo, manteniendo el router, las capas de normalización y las convoluciones 1D en BF16 exacto. La abliteration v3 se realizó mediante ortogonalización SVD multi-capa con preservación de norma y biproyección iterativa sobre las capas 10 a 39 (90 tensores editados, con un delta máximo de norma de Frobenius relativa de 5,65e-05). No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento en modo "thinking" (la model card menciona thinking-mode y etiquetas think).
- Capacidades de visión: el modelo base incluye una torre de visión (333 tensores de visión mencionados), aunque no se detalla su funcionamiento en esta cuantización.
- Soporte de tool calling y function calling, según la model card del modelo base.
- Capacidades agénticas de largo horizonte, orientadas a tareas sostenidas de productividad.
- Generación de código, incluido código visual y creativo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante drafter MTP incluido (aceptación medida para K=1/2/3 en BENCHMARKS.md).
- Modelo "uncensored"/abliterated: rechazo reducido al 1,5% en HarmBench y 0,0% en modo thinking.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas sostenidas con contexto de hasta 1.000.000 de tokens, adecuado para flujos de trabajo que requieren memoria de estado prolongada.
- Análisis de documentos extensos: gracias a la ventana de contexto nativa, puede procesar libros completos, expedientes o bases de código sin truncamiento.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD y en asistentes de programación que invocan herramientas externas.
- Investigación sobre alineación y seguridad: la versión abliterated es útil para estudiar el comportamiento del modelo sin mecanismos de rechazo, con métricas de deriva KL medidas (0,0641 frente al base).
- Despliegue local en Apple Silicon: la cuantización MLX de 4 bits (35,255 GB) permite ejecutar el modelo en Macs con memoria unificada suficiente, con decodificación especulativa vía oMLX.
- Atención al cliente automatizada: la combinación de contexto largo y tool calling permite gestionar conversaciones multi-turno con acceso a sistemas externos.
- Prototipado de aplicaciones de visión-lenguaje: la torre de visión del modelo base se conserva intacta, lo que permite experimentar con entradas multimodales.

## Benchmarks y rendimiento

Resultados de abliteration y cuantización publicados en la model card:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3-textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |

Precisión de la cuantización MLX 4bit frente a la referencia BF16 (contexto 512):

| Cuantización | Tamano | KL medio 3-textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 4bit (2-pass Full-H OBS) | 35,255 GB | 0,058557 | 0,059247 / 90,17% | 0,034549 / 94,47% | 0,081876 / 90,61% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 35,255 GB para los pesos en 4 bits, más 912,9 MB del drafter MTP; se recomienda memoria unificada holgada para el contexto.
- Hardware objetivo: Apple Silicon con MLX (Macs con memoria unificada suficiente). La model card sugiere activar `qwen4_ple_ssd_offload` en Macs donde el checkpoint supere el 70% de la RAM.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX; para esos entornos habría que usar el modelo base en Transformers, vLLM, SGLang o TokenSpeed.
- Cabe en GPU de consumo: no en el formato MLX; el modelo base cuantizado requeriría evaluar variantes GGUF no disponibles en esta información.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `oMLX` (>= 0.8.6rc1) con soporte MTP.
- Latencia y throughput: no disponibles; la model card menciona benchmarks de aceptación de decodificación especulativa K=1/2/3 en BENCHMARKS.md, pero no se incluyen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,5B (safetensors); 35B-A3B nominal | 1.000.000 | Apache 2.0 | MLX safetensors 4bit | Abliterated v3, drafter MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | 1.000.000 | Apache 2.0 | Transformers safetensors | Sin abliteration, compatible con vLLM/SGLang |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Modelo ultra-disperso para agentes de largo horizonte |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o inseguro. No es adecuado para despliegues públicos sin filtros externos.
- La deriva KL frente al modelo base es de 0,0641, lo que indica cambios medibles en la distribución de salida que pueden afectar a la calidad en tareas sensibles.
- Discrepancia entre el nombre comercial (35B-A3B) y los parámetros reales en safetensors (55,5B); conviene verificar el uso de memoria real antes de desplegar.
- La cuantización de 4 bits introduce pérdida de precisión (KL de 0,0586 y Top-1 de 90,17% en WikiText-2); no es equivalente al modelo BF16 en tareas de alta sensibilidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Formato MLX exclusivo para Apple Silicon; no es directamente portable a CUDA sin reconvertir.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la eliminación de rechazos en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated; la responsabilidad legal recae en el desplegador.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y configuración manual (`mtp_enabled = true`); no funciona con `mlx-lm` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificación especulativa: BENCHMARKS.md en el repositorio del modelo
