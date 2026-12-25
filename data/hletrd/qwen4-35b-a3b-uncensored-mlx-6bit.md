# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd el 6 de diciembre de 2026 y actualizada el 24 de diciembre del mismo ano. Se distribuye como pesos safetensors en formato MLX para la libreria `mlx-lm`, con un repo de 47,1 GB, y anade un drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa.

El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4, una arquitectura hibrida de atencion lineal y atencion dispersa, con embeddings de n-gramas y una ventana de contexto nativa de 1.000.000 de tokens. La variante de hletrd aplica una abliteracion v3 (ortogonalizacion ortogonal de dos pasadas con preservacion de norma) sobre las capas 10-39, lo que reduce la tasa de rechazo de HarmBench-200 del 97,5% al 1,5% a cambio de una degradacion media de KL de 0,0641 frente al base.

Su relevancia practica es doble: por un lado, permite ejecutar un MoE de 35B en Apple Silicon con cuantizacion de 6 bits y precision cercana a la de 8 bits (KL medio 0,0678 frente a 0,0635); por otro, ofrece un modelo sin filtros de rechazo con perdidas de capacidad medidas y acotadas (MMLU -0,40 pp, GSM8K -0,45 pp) para cargas de trabajo que requieren contenido sin rechazo sistematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa, embeddings de n-gramas) |
| Parametros totales | 35B (A3B indica ~3B activos segun la nomenclatura del modelo base; recuento sin verificar por el autor de la ficha) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens nativos (modelo base) |
| Tipos de cuantizacion | MLX 6-bit (esta variante); el autor publica tambien 8-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` para el drafter MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts construida sobre un hibrido de atencion lineal y atencion dispersa. Segun la model card del base, este diseno reduce el footprint de la cache KV y acelera la inferencia en secuencias largas, lo que habilita el contexto nativo de 1.000.000 de tokens. Adicionalmente, incorpora embeddings de n-gramas que mejoran la calidad del modelo sin anadir coste computacional ni memoria adicional en el acelerador. La nomenclatura A3B sugiere aproximadamente 3 mil millones de parametros activos por token sobre un total de 35B, propio de un MoE disperso orientado a aplicaciones agente de largo horizonte.

Sobre el base, hletrd aplica una abliteracion v3: una ortogonalizacion ortogonal en dos pasadas con preservacion de norma sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de vision, lo que indica que el base es multimodal. El resultado reportado es una caida de la tasa de rechazo en HarmBench-200 del 97,5% al 1,5% (3/200) y del 96,7% al 0,0% en modo thinking, con un XSTest safe del 0,0%, Alpaca safe del 1,0% y una divergencia KL media frente al base de 0,0641. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

La cuantizacion a 6 bits se evalua con logits de referencia BF16 del Qwen4-35B-A3B original mediante `mlx-lm` sobre WikiText-2, chat y texto reservado, a contexto 512. Los resultados son: KL medio 0,067831, top-1 en WikiText-2 del 89,02% (KL 0,070374), top-1 en chat del 91,75% (KL 0,048998) y top-1 en texto reservado del 89,88% (KL 0,084122).

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`), con modo thinking (la model card reporta metricas especificas de rechazo en thinking).
- Presunta capacidad multimodal (torre de vision presente y no modificada por la abliteracion), aunque la model card no detalla tareas de vision.
- Razonamiento y matematicas segun los resultados del base: GSM8K 89,54% strict / 90,52% flex tras abliteracion.
- Aplicaciones agente de largo horizonte: la model card del Qwen4 base destaca capacidades agenticas para "long-horizon agentic applications" y el autor incluye un drafter MTP para acelerar la generacion.
- Seguimiento de instrucciones: IFEval 78,74% prompt strict / 85,49% inst strict tras abliteracion.
- Conocimiento y comprension: MMLU 82,05% (5-shot), ARC-Challenge 72,44%, HellaSwag 85,16%.
- Contexto muy largo: 1.000.000 de tokens nativos en el base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (la model card solo menciona "official built-in tools" para la API Qwen Cloud, no para las variantes open-weight).

## Casos de uso

- Despliegue local en Apple Silicon: con 47,1 GB en 6 bits puede ejecutarse en Mac con memoria unificada amplia (64 GB o mas); la model card indica activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- Agentes de codigo de larga duracion: el contexto de 1.000.000 de tokens permite mantener repositorios, historiales de conversacion y trazas de herramientas sin truncar; la model card incluye incluso un prompt listo para que un agente de codigo instale y ejecute el modelo.
- Generacion acelerada con decodificacion especulativa: el drafter MTP (`model-mtp.safetensors`, 912,9 MB) de 8 bits permite activar MTP en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`, reduciendo latencia en generacion autoregresiva.
- Investigacion sobre abliteracion y alineacion: con metricas documentadas de HarmBench-200, XSTest, Alpaca y KL frente al base, es un punto de referencia para estudiar el trade-off entre supresion de rechazo y degradacion de capacidad.
- Trabajos que requieren contenido sin rechazo sistematico: con tasa de rechazo del 1,5% en HarmBench-200 y 0,0% en thinking, resulta adecuado para entornos controlados donde las politicas de censura impiden completar tareas legitimas (analisis de seguridad, redaccion creativa sin filtros).
- Prototipado offline en macOS: integracion con `mlx-lm` permitiendo ejecucion sin GPU dedicada ni dependencia de APIs externas, para experimentos de razonamiento y generacion de codigo.
- Evaluacion comparada de cuantizaciones: el autor publica tablas de KL y top-1 para 8, 6, 4 y 3 bits, lo que permite decidir el punto de equilibrio entre memoria y calidad (6 bits frente a 4 bits: KL 0,0678 frente a 0,0915).

## Benchmarks y rendimiento

Capacidad frente al base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Calidad de cuantizacion MLX a contexto 512 (logits de referencia BF16 del base):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Abliteracion (HarmBench-200 y otras pruebas de rechazo): rechazo 97,5% → 1,5% (3/200), thinking refusal 96,7% → 0,0%, XSTest safe 0,0%, Alpaca safe 1,0%, KL medio frente al base 0,0641, sanity 5/5. La model card remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para comparativas de terceros y benchmarks de MTP.

## Requisitos de hardware

- Espacio en disco: 47,1 GB para el repo de 6 bits; el drafter MTP opcional anade 912,9 MB.
- VRAM / memoria unificada: la model card no publica cifras exactas de VRAM; el tamano del repo (47,1 GB) indica que se necesita un Mac con al menos ~64 GB de memoria unificada para cargar los pesos completos. La propia model card advierte de activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- GPU recomendadas: equipos Apple Silicon (M-series) con memoria unificada amplia; no es un formato dirigido a NVIDIA (MLX). Para GPUs NVIDIA el autor no publica variantes GGUF, aunque el base Qwen4-35B-A3B es compatible con Transformers, vLLM, SGLang y TokenSpeed en formato Transformers.
- Cabe en consumer GPU: no en el sentido habitual (GPU de consumo NVIDIA con 24 GB); si en Mac con memoria unificada de 64 GB o superior. La variante 4-bit del autor (35,255 GB) y la 3-bit (28,669 GB) reducen el requisito para equipos con menos memoria.
- Opciones de despliegue: `mlx-lm` (requiere la version con el PR #2140, o `git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2140/head`), `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true`; el base tambien admite vLLM, SGLang y TokenSpeed en formato Transformers.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card menciona benchmarks de MTP en `BENCHMARKS.md` pero no incluye cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B (A3B) | 1.000.000 | Apache 2.0 | MLX safetensors | Abliterado v3; KL 0,0678; repo 47,1 GB |
| Qwen4-35B-A3B (base) | 35B (A3B) | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed | Sin abliterar; MMLU 82,45%, GSM8K 89,99% |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B (A3B) | 1.000.000 | Apache 2.0 | MLX safetensors | Mejor KL (0,0635) a cambio de 60,26 GB |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B (A3B) | 1.000.000 | Apache 2.0 | MLX safetensors | 35,26 GB, KL 0,0915, para equipos con menos memoria |
| Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B (A3B) | 1.000.000 | Apache 2.0 | BF16 | Referencia completa sin cuantizar, publicado por el mismo autor |

No se dispone de comparativas con modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina en gran medida los rechazos (HarmBench-200 al 1,5%, Alpaca safe al 1,0%, XSTest safe al 0,0%), por lo que el modelo puede generar contenido sensible o inapropiado sin aviso; requiere politicas de uso y filtros aguas arriba si se despliega de cara al publico.
- La abliteracion degrada capacidades de forma no uniforme: IFEval pierde 1,66 pp en prompt strict, MMLU 0,40 pp y GSM8K 0,45 pp, con riesgo de deterioro mayor en tareas de seguimiento de instrucciones.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o hallucination para esta variante; el contexto de 1.000.000 de tokens agrava el riesgo si no se controla la recuperacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y NOTICE; no obstante, la model card no detalla obligaciones adicionales derivadas de la abliteracion.
- Compatibilidad limitada a Apple Silicon: los pesos estan en formato MLX y requieren `mlx-lm` con el PR #2140 (no incluido en `mlx-lm` 0.32.2); no hay version GGUF para llama.cpp ni despliegue estandar en NVIDIA.
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1`; sin esa condicion no se aprovecha la decodificacion especulativa.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue sin verificacion.
- Recuento de parametros sin verificar por el autor de la ficha, y sin datos de latencia o throughput en la informacion proporcionada.
- El modelo base reporta capacidades agenticas y torre de vision, pero la model card no documenta evaluaciones de tool calling ni de vision para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 completa: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Cuantizacion 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- PR de mlx-lm que anade soporte: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md (relativo al repo): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (relativo al repo): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
