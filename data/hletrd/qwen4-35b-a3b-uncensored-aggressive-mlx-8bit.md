# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer MoE (mezcla de expertos) disperso con arquitectura hibrida de atencion lineal y atencion dispersa, disenado para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Esta variante concreta aplica una "abliteracion agresiva" (v4) que elimina los mecanismos de rechazo del modelo original, orientandola a usos sin filtros de contenido.

La relevancia de esta ficha radica en dos factores: por un lado, permite ejecutar un modelo de gran tamano (55.518.000.128 parametros totales en safetensors) en hardware de Apple con memoria unificada, gracias a la cuantizacion 8-bit MLX; por otro, documenta un proceso de abliteracion medido con rigor sobre HarmBench, XSTest y Alpaca, lo que resulta util para investigadores que estudian alineamiento, refusal y edicion de pesos. La licencia apache-2.0 facilita su uso, pero la eliminacion de salvaguardas plantea riesgos evidentes en produccion.

Conviene senalar que el nombre comercial "35B-A3B" sugiere 35.000 millones de parametros totales y 3.000 millones activos, mientras que los safetensors reportan 55.518.000.128 parametros totales, discrepancia que probablemente refleja la inclusion de embeddings n-gram (tabla PLE de 20B) y del torre de vision en el conteo del repositorio. El modelo base incorpora capacidades multimodales (vision) y modo de razonamiento (thinking).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con embeddings n-gram (PLE) y torre de vision |
| Parametros totales | 55.518.000.128 (segun safetensors del repo); el nombre indica 35B totales / 3B activos |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | 8-bit MLX affine (gs=64); MTP drafter tambien 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas model-mtp.safetensors para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Incorpora embeddings n-gram (tabla PLE de 20B parametros) que mejoran la calidad sin coste adicional de computo ni memoria, y una torre de vision que lo hace multimodal. Es un modelo MoE disperso, pensado para aplicaciones agenticas de horizonte largo. El autor del modelo base indica que fue post-entrenado y distribuido en formato Transformers, compatible con vLLM, SGLang y TokenSpeed.

Esta variante concreta ha sido cuantizada por hletrd mediante un proceso de dos pasadas con Full-Hessian Block-OBS y refit Gauss-Seidel de (scale, bias), manteniendo en BF16 exacto las capas sensibles (router, norm, conv1d). Ademas, se aplico una abliteracion "v4 agresiva": tres pasadas iterativas de ortogonalizacion SVD multi-capa con proyeccion biproyectada y preservacion de norma sobre las capas L4 a L39 (rango total 12, 108 tensores de residual-writer editados, delta maximo de norma de Frobenius relativa de 7,12e-05). Los embeddings, la tabla PLE y la torre de vision no se tocaron. El repo incluye un drafter MTP de 912,9 MB (76 tensores mtp.*) para decodificacion especulativa Lightning MTP en oMLX.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Razonamiento en modo thinking (el modelo base soporta modo de razonamiento; la abliteracion elimina el rechazo tambien en thinking-mode, con 0,0% de refusal medido).
- Procesamiento multimodal de vision (torre de vision intacta respecto al base).
- Capacidades agenticas de horizonte largo, segun el modelo base.
- Soporte de contexto extremadamente largo (hasta 1.000.000 de tokens).
- Decodificacion especulativa mediante MTP drafter (aceptacion K=1/2/3 documentada en BENCHMARKS.md).
- Respuesta sin rechazos ni advertencias de seguridad (0,0% de refusal en HarmBench, XSTest y Alpaca segun el autor).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y refusal: el modelo sirve como referencia abliterada para comparar tasas de rechazo frente al original (97,5% frente a 0,0% en HarmBench) y estudiar el efecto de la edicion de pesos en la coherencia (KL de 0,1617 frente al base).
- Evaluacion de tecnicas de cuantizacion: con KL de 0,030247 en tres corpus y Top-1 de 92,78% en WikiText-2, es un banco de pruebas para medir perdida de fidelidad de la cuantizacion 8-bit MLX frente a BF16.
- Inferencia local en Mac: gracias al formato MLX y a los 59,346 GB de pesos (sin drafter), puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente, sin GPU dedicada.
- Generacion de contenido sin filtros para investigacion creativa o de seguridad: util para red teaming y analisis de riesgos, dado que el modelo no aplica rechazos.
- Pruebas de decodificacion especulativa: el drafter MTP incluido permite medir tasas de aceptacion K=1/2/3 y evaluar el rendimiento de Lightning MTP en oMLX.
- Desarrollo de agentes de contexto largo: la ventana de 1.000.000 de tokens y la arquitectura de atencion lineal permiten procesar documentos extensos o historiales de conversacion largos en local.
- Analisis de documentos con vision: la torre de vision intacta permite tareas de comprension de imagenes, aunque la informacion disponible no detalla su rendimiento.

## Benchmarks y rendimiento

Resultados de abliteracion medidos por el autor:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Variante Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |

Resultados de cuantizacion (KL frente a referencia BF16 exacta, contexto 512):

| Cuantizacion | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 8bit (2-pass Full-H OBS) | 60,259 GB (59,346 GB sin drafter) | 0,030247 | 0,033404 / 92,78% | 0,019560 / 95,29% | 0,037776 / 92,88% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante ni para el modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 60,3 GB para los pesos 8-bit completos; 59,3 GB sin el drafter MTP. Al ser MLX, requiere memoria unificada de Apple Silicon, no VRAM de GPU dedicada.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64/128 GB). No es compatible con CUDA de forma nativa.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Mac con memoria unificada alta. En GPUs NVIDIA consumer (RTX 4090, 24 GB) no cabe en 8-bit.
- Opciones de despliegue: mlx-lm (linea de comandos y libreria) y oMLX >= 0.8.6rc1 para servidor con MTP. El modelo base es compatible con vLLM, SGLang y TokenSpeed, pero esta variante MLX no.
- Latencia y throughput: no disponibles cifras concretas; el autor menciona benchmarks de aceptacion especulativa K=1/2/3 en BENCHMARKS.md, pero no se incluyen valores en la informacion proporcionada.
- Nota del autor: en Macs donde el checkpoint supera el 70% de la RAM, activar qwen4_ple_ssd_offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 55,5B totales (3B activos) | 1.000.000 | apache-2.0 | MLX safetensors | Abliterado, 8-bit, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (3B activos) | 1.000.000 | apache-2.0 | Transformers safetensors | Con salvaguardas, compatible vLLM/SGLang |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B/55,5B | 1.000.000 | apache-2.0 | BF16 | Referencia de la abliteracion, sin cuantizar |

No se dispone de datos de benchmarks estandar para comparar rendimiento con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina practicamente todos los rechazos (0,0% en HarmBench, XSTest y Alpaca), lo que supone un riesgo alto de generar contenido danino, ilegal o inseguro sin advertencia.
- El KL de 0,1617 frente al modelo base indica una deriva de distribucion no trivial tras la abliteracion; puede afectar a la calidad y coherencia en tareas generales.
- La cuantizacion 8-bit introduce una perdida medible (KL 0,030247; Top-1 de 92,78% en WikiText-2), aceptable pero no despreciable en tareas sensibles.
- Solo funciona en Apple Silicon con MLX; no es desplegable en CUDA, vLLM ni SGLang en su formato actual.
- Requiere una cantidad de memoria unificada muy elevada (casi 60 GB), lo que limita su uso a equipos de gama alta.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Aunque la licencia es apache-2.0, el uso comercial de un modelo sin salvaguardas puede contravenir politicas de plataformas y normativa aplicable; se recomienda revision legal.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El conteo de parametros (55,5B) discrepa de la denominacion 35B-A3B; conviene verificar la composicion real antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: BENCHMARKS.md en el repositorio del modelo
