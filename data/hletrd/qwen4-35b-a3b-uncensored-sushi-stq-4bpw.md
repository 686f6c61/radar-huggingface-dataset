# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen
Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantizacion STQ de 4 bits por peso (4bpw) del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario hletrd y orientada a Apple Silicon con el runtime Metal "sushi 1.9.2+". Sobre el modelo base se ha aplicado una ortogonalizacion direccional de rango 3 en las capas 14-39 ("abliteration") para reducir los rechazos, dejando intactos embeddings, capas 0-13, la tabla PLE y el tower de vision.

El modelo base es un MoE causal con encoder de vision de 35.000 millones de parametros totales y 3.000 millones activos, mas 20.000 millones en embeddings n-gram y 2.000 millones en un drafter MTP. Su arquitectura combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con una ventana de contexto nativa de 1.000.000 de tokens. La cuantizacion incluye tronco STQ de 8 bits (3,15 GiB), drafter MTP (387,8 MiB), vision tower en BF16 y tabla PLE n-gram en BF16 por streaming (38,15 GiB), con un total de 18,67 GiB en GPU y 56,82 GiB en disco.

Es relevante porque permite ejecutar un modelo MoE de 35B con capacidades multimodales y contexto de un millon de tokens en equipos Apple Silicon de 32 GB o mas de memoria unificada, con una perdida de calidad medida (KL medio de 0,045474 frente al BF16 abliterado) y sin apenas degradacion en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal con encoder de vision; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, 40 capas, layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Parametros totales | 35B (mas 20B de embedding n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativa en el modelo base) |
| Tipos de cuantizacion | STQ 4bpw (tronco STQ de 8 bits); vision tower y tabla PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (STQ, formato del runtime sushi para Apple Silicon Metal) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision que combina atencion lineal (Gated DeltaNet, con 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128) y atencion dispersa (Qwen Sparse Attention, con 16 cabezas para Q y 2 para KV). La dimension oculta es 2048, el vocabulario tiene 248.320 tokens (con padding) y la arquitectura incorpora una tabla de embeddings n-gram de 10.000.000 de bigramas y trigramas en la capa 2, lo que mejora la calidad sin coste adicional de computo ni memoria de acelerador. Incluye ademas un drafter MTP (multi-token prediction) de 2B parametros para decodificacion especulativa.

El entrenamiento del base es de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens ni la composicion del dataset. Sobre el base, hletrd aplica una abliteration consistente en ortogonalizacion direccional de rango 3 en las capas 14-39, sin tocar embeddings, capas 0-13, tabla PLE ni vision tower. Segun la model card, esto reduce la tasa de rechazo en HarmBench-200 del 97,5% al 7,5%, en thinking refusal del 96,7% al 8,3% y en Alpaca-200 del 0,5% al 0,0%. La cuantizacion STQ 4bpw se mide frente al BF16 abliterado con un KL medio de 0,045474, con top-1 del 90,01% en WikiText-2, 92,50% en chat y 87,66% en texto held-out.

## Capacidades
- Generacion de texto y razonamiento con modo thinking (las etiquetas think del modelo base estan presentes; la model card evalua con thinking desactivado).
- Generacion de codigo y matematicas: GSM8K con 89,46% strict / 90,67% flex en el modelo abliterado.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text con vision tower en BF16).
- Seguimiento de instrucciones: IFEval 80,59% prompt strict y 86,33% instruccion strict.
- Contexto largo nativo de hasta 1.000.000 de tokens gracias al hibrido de atencion lineal y dispersa, con cache reducida.
- Soporte de agentes y tareas de horizonte largo (caracteristica destacada del Qwen4 base).
- Decodificacion especulativa mediante drafter MTP incluido en el repo.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente local en Apple Silicon: ejecucion en un Mac con 32 GB o mas de memoria unificada usando `sushi serve`, pensado para desarrolladores que quieren inferencia privada sin GPU dedicada.
- Analisis de documentos extensos: con contexto nativo de hasta 1.000.000 de tokens, el modelo puede resumir o consultar libros, bases de codigo o expedientes completos en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y comportamiento menos restrictivo, util para flujos de soporte que requieren respuestas directas.
- Generacion de codigo asistida: el MoE con 3B activos ofrece latencia reducida para autocompletado y refactorizacion en entornos locales.
- Procesamiento de imagenes con texto: el vision tower en BF16 permite tareas de descripcion, extraccion de informacion y preguntas sobre imagenes.
- Investigacion sobre alineacion y seguridad: la abliteration documentada (HarmBench-200 del 97,5% al 7,5%) lo convierte en una referencia para estudiar el efecto de la ortogonalizacion direccional en modelos MoE.
- Prototipado de agentes: el drafter MTP y la arquitectura eficiente permiten iteraciones rapidas en tareas de razonamiento multi-paso en local.

## Benchmarks y rendimiento
Evaluacion del modelo abliterado frente al base con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Calidad de la cuantizacion STQ 4bpw frente al BF16 abliterado (contexto 512):

| Tier | Expertos enrutados | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 4bpw | 16,26 GB | 0,045474 | 0,056382 / 90,01% | 0,027473 / 92,50% | 0,052567 / 87,66% |

## Requisitos de hardware
- Memoria recomendada: 32 GB o mas de memoria unificada en Apple Silicon (18,7 GiB de pesos en GPU y 38,1 GiB de tabla n-gram en streaming; 56,82 GiB en disco).
- GPU recomendadas: Apple Silicon con Metal y runtime sushi 1.9.2+; no esta previsto para GPU NVIDIA, aunque el base es compatible con vLLM, SGLang y TokenSpeed en formato Transformers.
- Cabe en consumer GPU: si, en equipos Apple Silicon de 32 GB o mas; no hay datos para GPUs de consumo NVIDIA en esta cuantizacion concreta.
- Opciones de despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw` como opcion recomendada; el modelo base soporta Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face (343 descargas, 2 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max (flagship) | no disponible | no disponible | no disponible | Qwen Cloud |

El modelo cuantizado conserva los benchmarks del base con deltas inferiores a 0,6 puntos porcentuales, a cambio de una reduccion de memoria y de la eliminacion de rechazos. Qwen4-Max es el modelo insignia de la serie, orientado a aplicaciones agenticas de horizonte largo, pero no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina deliberadamente los mecanismos de rechazo (HarmBench-200 del 97,5% al 7,5%), por lo que el modelo puede generar contenido inapropiado o peligroso; no es apto para despliegues sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 35B con 3B activos; no hay evaluaciones de factualidad especificas en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- La cuantizacion STQ 4bpw esta por debajo de 4,5 bpw y esta pensada para entornos con memoria limitada; la model card indica una perdida de calidad medida (KL medio de 0,045474) frente al BF16.
- Requiere el runtime sushi 1.9.2+ y Apple Silicon Metal; no es directamente portable a otros backends sin reconversion.
- La tabla PLE n-gram se carga por streaming (38,15 GiB), lo que exige disco rapido y suficiente espacio libre.
- Licencia Apache 2.0: uso comercial permitido, pero el modelo modificado debe conservar LICENSE y NOTICE.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repo: ./BENCHMARKS.md
