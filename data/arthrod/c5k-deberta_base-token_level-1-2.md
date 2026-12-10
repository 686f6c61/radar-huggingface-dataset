# arthrod/c5k-deberta_base-token_level-1-2

## Resumen

`arthrod/c5k-deberta_base-token_level-1-2` es un checkpoint legacy de un modelo GLiNER para deteccion de informacion personal identificable (PII), desarrollado por el usuario arthrod. Se trata de un fine-tune de `urchade/gliner_multi_pii-v1` continuado sobre un corpus interno de PII en mensajes de spam (`arthrod/gliner-flex-pii-ready-v5`, con 1.111.948 ejemplos de entrenamiento y 526.449 de evaluacion). El entrenamiento se interrumpio en el paso 6.500 de 12.000, aproximadamente 0,19 epocas, con una perdida de evaluacion que descendio de 48,9 (paso 500) a 25,1 (paso 6.500).

El nombre del repositorio es enganoso en dos aspectos documentados por el propio autor. Primero, el encoder real es mDeBERTa-v3-base (vocabulario de 250.105 tokens), no DeBERTa-v3-base, pese a lo que indica el YAML de configuracion. Segundo, el modelo es de tipo span-level con `span_mode: markerV0` (clase `UniEncoderSpanGLiNER`), no token-level. Ademas, el `gliner_config.json` de la raiz del repositorio fue escrito a mano y no coincide con los pesos, por lo que el autor recomienda cargar `checkpoint-6500/` en su lugar.

El modelo esta marcado como superseded por el propio autor, que remite a alternativas mas recientes para deteccion de PII en portugues de Brasil. Su interes es principalmente historico y de trazabilidad: cuenta con DOI (10.57967/hf/8514) y sirve como registro de un experimento de adaptacion de dominio sobre GLiNER. No es un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER span-level (`UniEncoderSpanGLiNER`, `span_mode: markerV0`) sobre encoder mDeBERTa-v3-base |
| Parametros totales | no disponible (encoder base mDeBERTa-v3-base, ~86M en el encoder; total del modelo GLiNER no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; el repo incluye ONNX segun tags) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), ONNX; tamano del repo 46,2 GB (incluye 13 checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, un enfoque de reconocimiento de entidades nombradas (NER) zero-shot que combina un encoder transformer con un modulo de matching de spans basado en representaciones de etiquetas. En este caso, el encoder es mDeBERTa-v3-base y el modo de span es `markerV0`, segun los registros de entrenamiento citados en la model card. El fine-tune parte de `urchade/gliner_multi_pii-v1` y aplica solo tres overrides sobre la configuracion YAML: `max_types` de 25 a 100, `max_neg_type_ratio` de 3 a 2 y `dropout` de 0,4 a 0,25.

El entrenamiento se realizo sobre el dataset interno `arthrod/gliner-flex-pii-ready-v5` (1.111.948 ejemplos de train, 526.449 de eval) en una sola GPU, con un total previsto de 12.000 pasos del que solo se completaron 6.500 (0,19 epocas). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La perdida de evaluacion disminuyo de forma monotona desde 48,9 hasta 25,1, lo que sugiere que el modelo no habia convergido cuando se interrumpio el run. Los pesos de la raiz corresponden a `checkpoint-6500`, el mejor y ultimo checkpoint disponible.

## Capacidades

- Deteccion de PII a nivel de span mediante etiquetas definidas por el usuario (enfoque zero-shot de GLiNER).
- Extraccion de entidades en textos en portugues e ingles.
- Adaptacion especifica a mensajes de spam con contenido de PII, segun el corpus de entrenamiento.
- Soporte de hasta 100 tipos de entidad simultaneos (`max_types: 100`).
- Inferencia en PyTorch y exportacion ONNX (segun tags del repositorio).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo exclusivamente de clasificacion de tokens/span.

## Casos de uso

- Deteccion de PII en correos y mensajes de spam: el modelo fue adaptado especificamente a este dominio, por lo que puede usarse para marcar nombres, correos, telefonos u otros identificadores en cuerpos de spam antes de su filtrado o almacenamiento.
- Anonimizacion previa a logging: integrado en un pipeline de preprocesado, permite enmascarar entidades sensibles en textos en portugues antes de persistirlos en sistemas de observabilidad.
- Clasificacion de entidades configurables en ingesta de datos: gracias a `max_types: 100`, un equipo puede definir un conjunto amplio de etiquetas de PII y aplicarlas sin reentrenar.
- Investigacion y reproducibilidad: al disponer de DOI, sirve como referencia citables en estudios sobre adaptacion de dominio de GLiNER para PII.
- Evaluacion comparativa de checkpoints legacy: util para reproducir el barrido de febrero de 2026 documentado por el autor y comparar con modelos mas recientes de su suite.
- Prototipado rapido en entornos de habla portuguesa: como punto de partida para experimentos de NER zero-shot, aunque el autor recomienda modelos posteriores para uso real.
- No se recomienda su uso en produccion: el propio autor lo marca como superseded y advierte de problemas de configuracion en la raiz del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el barrido de febrero de 2026 en `arthrod/gliner_eval_folder` (privado) excluyo este repositorio por "50 garbage preds, all scores ~0.50", lo que el autor atribuye a un desajuste entre configuracion y pesos. No se proporcionan metricas numericas de MMLU, HumanEval, GSM8K ni de NER (F1, precision, recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder mDeBERTa-v3-base (~86M parametros) es ligero, pero el repositorio completo ocupa 46,2 GB por incluir 13 checkpoints. Cargar solo `checkpoint-6500/` reduce drasticamente el espacio en disco.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano del encoder, cabria en GPUs consumer, pero no se confirma.
- Cabe en consumer GPU: probablemente si, dado el tamano del encoder, aunque no hay confirmacion en la model card.
- Opciones de despliegue: libreria `gliner` (PyTorch) y ONNX segun los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `arthrod/c5k-deberta_base-token_level-1-2` | no disponible (encoder mDeBERTa-v3-base) | no disponible | Apache 2.0 | Legacy, superseded | Entrenamiento interrumpido en 6.500/12.000 pasos; config raiz incorrecta |
| `arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1` | no disponible (mmBERT-small) | no disponible | no disponible | Recomendado por el autor | Alternativa actual para PII en pt-BR |
| `arthrod/gliner-opf-ptbr-pii-v1` | no disponible | no disponible | no disponible | Actual | Fine-tune del OpenAI Privacy Filter para PII pt-BR |
| `arthrod/c3750-mdeberta_base-vanilla-1-2` | no disponible (mDeBERTa-v3-base) | no disponible | no disponible | Legacy (ago 2025) | GLiNER span markerV0, 15 checkpoints |
| `urchade/gliner_multi_pii-v1` | no disponible | no disponible | no disponible | Modelo base | Punto de partida del fine-tune |

## Limitaciones y advertencias

- Modelo marcado como superseded por el propio autor; no recomendado para uso en produccion.
- El `gliner_config.json` de la raiz no coincide con los pesos: cargar el repositorio raiz con GLiNER produce predicciones basura (50 predicciones invalidas con scores ~0,50 en el barrido del autor). Debe cargarse `checkpoint-6500/`.
- El nombre del repositorio es incorrecto en dos aspectos: el encoder es mDeBERTa-v3-base (no DeBERTa-v3-base) y el modelo es span-level markerV0 (no token-level).
- Entrenamiento incompleto: solo 0,19 epocas de las previstas, lo que implica riesgo de infraentrenamiento y baja calidad de extraccion.
- Cobertura linguistica limitada a portugues e ingles; no se documenta soporte para castellano.
- Riesgo de alucinacion de entidades inherente a los modelos GLiNER zero-shot, especialmente con etiquetas poco representadas en el corpus de entrenamiento.
- No se documentan sesgos especificos, pero el corpus de spam puede introducir sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el estado legacy y los problemas de configuracion desaconsejan su despliegue sin validacion exhaustiva.
- El repositorio ocupa 46,2 GB por los 13 checkpoints; conviene descargar solo el checkpoint necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/c5k-deberta_base-token_level-1-2
- DOI: https://doi.org/10.57967/hf/8514
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Alternativa recomendada (pt-BR PII): https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Fine-tune OpenAI Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Benchmark de la suite actual: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Dataset de revision comparativa: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- Demo interactiva: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Modelo legacy relacionado (mDeBERTa span): https://huggingface.co/arthrod/c3750-mdeberta_base-vanilla-1-2
- Modelo legacy relacionado (Ettin-68M LoRA): https://huggingface.co/arthrod/v0-ettin68m-token_level-0-3
- Modelo legacy relacionado (DeBERTa-large): https://huggingface.co/arthrod/v1-deberta_large-token_level-1-7
- Modelo legacy relacionado (DeBERTa-small fallido): https://huggingface.co/arthrod/v1-deberta_small-token_level-0-6
- Log de experimentos: https://huggingface.co/arthrod/attempt_vanilla
