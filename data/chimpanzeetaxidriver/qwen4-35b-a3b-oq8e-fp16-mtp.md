# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta no es un modelo entrenado desde cero, sino un checkpoint cuantizado publicado por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), con destino principal a inferencia en hardware Apple Silicon a traves de la libreria MLX.

El checkpoint conserva la estructura MoE del modelo base (35.038B de parametros en el language model, con un subconjunto activo por token, de ahi la nomenclatura A3B) e incorpora ademas tres componentes adicionales: una tabla de embeddings N-gram de 20.480B de parametros, una torre de vision de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B. En total, el repositorio suma 56.823.261.843 parametros y 63.0 GB de almacenamiento.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion mixta poco habitual (mezcla de affine 8-bit con distintos tamanos de grupo, FP16, FP32 y una tabla N-gram cuantizada a 9 bits efectivos), y por otro advierte de que se trata de un artefacto de autor independiente, sin model card oficial, sin licencia declarada y sin benchmarks publicados. Cualquier uso en produccion exige verificar primero la procedencia y los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con torre de vision y cabeza MTP; pesos en formato MLX |
| Parametros totales | 56.823.261.843 (language model 35.038B + N-gram embedding 20.480B + vision 0.447B + MTP head 0.859B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, N-gram affine 8-bit grupo 32, FP16, FP32; media efectiva 8.862 bits/peso (8.784 excluyendo la tabla N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`mlx`, `oq`, `quantized`, `mtp`) |
| Tamano del repositorio | 63.0 GB (58.624 GiB de pesos efectivos) |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con atencion estandar, segun se deduce del tag `qwen4_moe` y de la nomenclatura 35B-A3B (35.038B de parametros totales en el language model, con un numero reducido de expertos activos por token; el sufijo A3B apunta a ~3B activos, aunque la informacion disponible no lo confirma de forma explicita). Sobre esa base, el checkpoint anade tres modulos: una tabla de embeddings N-gram de gran tamano (20.480B de parametros, el 36% del total) que sugiere un esquema de recuperacion o memorizacion basada en n-gramas, una torre de vision de 0.447B de parametros que habilita entrada multimodal, y una cabeza MTP (multi-token prediction) de 0.859B que permite decodificacion especulativa o prediccion de varios tokens por paso.

El proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta documentado en la informacion disponible. Lo que si se detalla es el esquema de cuantizacion aplicado por oQ: el 60.779% de los pesos logicos (34.537B) se almacena en affine 8-bit con grupo 64 a 8.50 bits/peso efectivos; el 36.042% (20.480B, la tabla N-gram) en affine 8-bit con grupo 32 a 9.00 bits/peso; el 2.351% (1.336B) en affine 8-bit con grupo 128 a 8.25 bits/peso; el 0.786% (0.447B, la torre de vision) en FP32; y el 0.041% (0.023B) en FP16. El resultado es una media efectiva de 8.862 bits/peso para el checkpoint completo, lo que reduce el peso de ~113 GB en FP16 a ~63 GB sin degradar a 4 bits los componentes mas sensibles.

## Capacidades

- Generacion de texto y razonamiento: el language model de 35.038B con arquitectura MoE esta disenado para tareas de generacion y razonamiento multi-paso, aunque no se publican evaluaciones que lo confirmen.
- Procesamiento de vision: la torre de vision de 0.447B de parametros habilita entrada de imagenes, presumiblemente para tareas de VQA, OCR o descripcion.
- Prediccion multi-token (MTP): la cabeza de 0.859B permite decodificacion especulativa, con el potencial de aumentar el throughput de generacion.
- Recuperacion via N-gram embedding: la tabla de 20.480B de parametros sugiere un mecanismo de memorizacion o recuperacion basada en n-gramas que podria mejorar la fidelidad en dominios con vocabulario repetitivo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: al estar en formato MLX y ocupar 63 GB, el checkpoint esta pensado para ejecutarse en Macs con memoria unificada de 64 GB o mas (por ejemplo, Mac Studio M2/M3 Ultra), donde MLX aprovecha la memoria compartida entre CPU y GPU. Es el escenario natural para el que se publico este artefacto.
- Prototipado de pipelines multimodales: la combinacion de language model, torre de vision y cabeza MTP permite experimentar con tareas de imagen+texto en local sin depender de APIs, util para investigadores que quieran validar ideas antes de escalar a infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint es en si mismo un caso de estudio de oQ, con una distribucion de bits documentada por componente. Sirve para medir la degradacion de calidad frente al modelo base en FP16 y para comparar esquemas de cuantizacion.
- Generacion de texto con decodificacion especulativa: la cabeza MTP permite implementar speculative decoding, reduciendo la latencia por token en generacion autoregresiva, especialmente en hardware con ancho de banda de memoria limitado como Apple Silicon.
- Experimentacion con recuperacion N-gram: la tabla de 20.480B de parametros abre la puerta a probar si el modelo mejora en tareas de copia fiel, citas o dominios con jerga repetitiva, comparandolo con el modelo base sin esa tabla.
- Docencia y divulgacion: como ejemplo didactico de arquitectura MoE con componentes auxiliares (vision, MTP, N-gram) y de cuantizacion mixta por capas, adecuado para cursos de sistemas de IA.
- No recomendado para produccion sin validacion: al no haber licencia, benchmarks ni model card oficial, no deberia desplegarse en atencion al cliente, generacion de codigo en CI/CD ni pipelines regulados sin una auditoria previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el desglose de almacenamiento, sin metricas de calidad (MMLU, HumanEval, GSM8K, MMMU u otras) ni comparaciones con el modelo base en FP16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 63.0 GB de pesos en disco; en inferencia MLX se necesita al menos esa cantidad de memoria unificada mas overhead de KV cache y activaciones, por lo que se recomienda un minimo de 64 GB y, para contextos largos, 96-128 GB.
- GPU Apple Silicon recomendadas: Mac Studio M2 Ultra (192 GB), M3 Ultra (hasta 512 GB), MacBook Pro M3/M4 Max con 64-128 GB. El formato MLX no esta pensado para GPUs NVIDIA.
- GPU NVIDIA (si se convierte el checkpoint): no disponible; al ser pesos MLX cuantizados de forma mixta, la conversion a otro runtime (vLLM, TGI, llama.cpp) no es trivial y requeriria de-cuantizar o reimplementar el esquema oQ.
- Cabe en GPU consumer: en el ecosistema Apple, si, en equipos con 64 GB o mas de memoria unificada. En GPUs consumer NVIDIA (RTX 4090 24 GB) no cabe sin una cuantizacion mucho mas agresiva (4-bit), que no se ofrece en este repositorio.
- Opciones de despliegue: `mlx-lm` y el propio stack oMLX/oQ son las vias naturales. vLLM, llama.cpp, Ollama y TGI no soportan de forma nativa el esquema de cuantizacion mixta ni la cabeza MTP tal como se publican aqui.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere que el autor busca mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (este) | 56.823B totales (35.038B LM + 20.480B N-gram + 0.447B vision + 0.859B MTP) | no disponible | no disponible | MLX safetensors, 8.862 bits/peso | Hugging Face, 0 descargas |
| Modelo base Qwen4-35B-A3B en FP16 | ~35B LM (mas componentes auxiliares) | no disponible | no disponible | safetensors | Presumiblemente en el hub de Qwen, no verificado |
| Cuantizaciones 4-bit tipo GGUF del mismo modelo base | ~35B | no disponible | no disponible | GGUF | Multiples autores en Hugging Face, no verificado |
| Modelos MoE comparables de la generacion Qwen3 (p. ej. Qwen3-30B-A3B) | ~30B totales, ~3B activos | 128K-256K segun variante | Apache 2.0 en la mayoria de variantes | safetensors, GGUF | Amplia disponibilidad |

La comparacion con Qwen3-30B-A3B se incluye como referencia de categoria (MoE de ~30B con ~3B activos), no como equivalente exacto: Qwen4 no esta documentado en la informacion disponible y las cifras de contexto y licencia del modelo base no se pueden confirmar.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial esta permitido. Es un bloqueante para produccion.
- Artefacto de autor independiente: publicado por un usuario particular (chimpanzeetaxidriver) sin vinculo verificado con el equipo Qwen. No es una version oficial.
- Sin model card sustantiva: no hay descripcion de capacidades, idiomas, datos de entrenamiento ni evaluaciones. La informacion se limita a la distribucion de bits.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a cualquier LLM; sin benchmarks no se puede acotar su magnitud en este checkpoint.
- Degradacion por cuantizacion: aunque la media es 8.862 bits/peso, la tabla N-gram esta a 9 bits y el language model a 8.25-8.50 bits; puede haber perdida de calidad frente al modelo base en FP16, no medida.
- Dependencia de MLX: los pesos estan en formato MLX y el esquema oQ es propietario de oMLX; migrar a otros runtimes requiere trabajo adicional y puede no ser viable sin de-cuantizar.
- Requisito de memoria elevado: 63 GB de pesos implican un minimo de 64 GB de memoria unificada, lo que excluye a la mayoria de portatiles consumer y a todas las GPUs NVIDIA de gama consumer.
- Componentes auxiliares no estandar: la cabeza MTP y la tabla N-gram requieren soporte especifico en el runtime; su comportamiento en produccion no esta documentado.
- Idiomas y sesgos: no disponibles; no se puede asumir cobertura multilingue ni evaluar sesgos sin informacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Documentacion de MLX: no disponible en la informacion proporcionada
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
