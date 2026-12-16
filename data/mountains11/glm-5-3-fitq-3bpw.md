# mountains11/GLM-5.3-FITQ-3bpw

## Resumen

GLM-5.3-FITQ-3bpw es una cuantización de precisión mixta (~3,17 bits por peso) del modelo completo GLM-5.3 en formato FP8, publicada por el usuario mountains11 sobre el checkpoint base zai-org/GLM-5.3-FP8. Se trata de un transformer MoE con 78 capas (`GlmMoeDsaForCausalLM`) empaquetado en el formato nativo `fitq-index/1`, que vLLM carga directamente sin conversión previa. El repositorio ocupa 299,5 GB y los pesos pesan 279 GiB repartidos en 7 shards de hasta 42 GiB cada uno.

La relevancia de esta ficha radica en que reduce el peso de un modelo de gran escala a ~3,17 bpw mediante una asignación de precisión por capa y por tipo de tensor: los expertos MoE base van a 3,0 bpw, los expertos calientes a 3,5 bpw, las proyecciones sensibles (`o_proj`, `q_a`, `q_b`, `kv_a`, `kv_b`, `down_proj` compartido) a 5 y 6 bpw, y las normas, gates y sesgos se mantienen exactos. El autor verifica una ventana de contexto de 196.608 tokens sobre un mesh de 352 GiB (`1× 96 GiB + 4× 64 GiB`, `PP=5`), e incluye soporte completo de tool calling y parser de razonamiento `glm47`.

El modelo está pensado para despliegues de inferencia con vLLM sobre hardware heterogéneo (sm_80 y sm_120), con decodificación especulativa mediante el drafter oficial GLM-5.3-DFlash2. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`GlmMoeDsaForCausalLM`), 78 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (192K) verificados |
| Tipos de cuantizacion | FITQ v1 mixta (~3,17 bpw efectivos): t3 (3,0 bpw), t3p5 (3,5 bpw), t4 (4,0 bpw), t5 (5,0 bpw), t6 (6,0 bpw), int8row, exact |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ v1 sharded (`fitq-index/1`, 7 shards `.fitq`, 279 GiB) |
| Modelo base | zai-org/GLM-5.3-FP8 |
| Libreria | vLLM |
| Tamano del repo | 299,5 GB |
| Drafter especulativo recomendado | GLM-5.3-DFlash2 (`num_speculative_tokens=7`, `draft_sample_method="probabilistic"`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 78 capas identificado como `GlmMoeDsaForCausalLM`, con atención de tipo MLA (multi-head latent attention) y enrutamiento disperso de expertos. El checkpoint no ha sido entrenado desde cero: es una conversión del modelo base zai-org/GLM-5.3-FP8 realizada con `fitq 1.0.0` (commit del conversor `pkg-992ba3246578`), que aplica una asignación de bits por tensor según su sensibilidad. El desglose de precisión mixta es el siguiente: 36.962 tensores a 3,0 bpw (`pmfast32`, `keep=128`, expertos MoE base), 1.276 a 3,5 bpw (`keep=512`, expertos `down` calientes), 283 a 4,0 bpw (expertos compartidos `gate/up` y expertos sensibles), 62 a 5,0 bpw (`o_proj`), 61 a 6,0 bpw (`q_a`, `q_b`, `kv_a`, `kv_b`, `down_proj` de experto compartido), 1 tensor `int8row` (`embed_tokens`/`lm_head`), 949 tensores exactos (normas, gates, sesgos) y 19.516 vectores de signo Hadamard.

La calibración se realizó con 1.024 filas de 2.048 tokens (`fitq.text.ingest`), 768 filas de cobertura y Hessianos `hout` por capa en las 78 capas. El autor indica que reconvertir el mismo checkpoint a ~3,17 bpw con `fitq v1.0.4+` mantendría el mismo consumo de VRAM y velocidad de decodificación pero reduciría el KLD en cargas agenticas, tool-call y contexto largo, gracias a un corpus de calibración de 7 dominios (`2.332 × 2.048` filas), medición aislada de subcapas de atención y MLP, y un pase de enrutamiento de sensibilidad para expertos fríos. El `config.json` ya incluye `"quantization_config": {"quant_method": "fitq"}`.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con parser de razonamiento `glm47`.
- Generación de código, con rendimiento medido en cargas de razonamiento más código y edición de código de contexto largo.
- Tool calling y function calling completos mediante los endpoints `/v1/chat/completions` y `/v1/messages`.
- Flujos agenticos multi-paso, con decodificación especulativa DFlash2 (`k=7`, `probabilistic`).
- Contexto largo verificado hasta 196.608 tokens (197.440 tokens KV a 192K, 207.488 a 131K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches y generación de tests, con tool calling nativo sobre `/v1/chat/completions` y contexto de 192K para mantener archivos completos y diffs en la ventana.
- Edición de código de contexto largo: con 196.608 tokens verificados y decodificación especulativa DFlash2 (`Mean acc ~5.0–5.7` en cargas de alta aceptación), es adecuado para refactorizaciones que abarcan múltiples ficheros de un mismo repositorio.
- Agentes autónomos multi-paso: el soporte de tool calling y parser de razonamiento `glm47` permite orquestar bucles de planificación-acción-observación sobre endpoints compatibles con OpenAI.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 192K, con temperatura 0,7 y concurrencia 2 medida en ~57–70 tok/s agregados.
- Razonamiento técnico y matemático: el modo thinking con `temp=0.0` y `--async-scheduling` rinde ~41 tok/s con `Mean acc ~3.4`, adecuado para consultas de análisis o resolución de problemas con traza de razonamiento.
- Despliegue en clúster heterogéneo: el mesh de referencia combina una GPU sm_120 (96 GiB) con cuatro sm_80 (64 GiB) sobre PCIe Gen2 x4 con `PP=5`, lo que permite servir el modelo en infraestructura mixta sin GPUs homogéneas.
- Evaluación de cuantizaciones FITQ: útil como referencia para comparar el impacto de precisión mixta a ~3,17 bpw frente a FP8 en cargas agenticas y de contexto largo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de throughput y aceptación especulativa sobre un mesh `PP=5` heterogéneo (`sm_120` + `4× sm_80`, PCIe Gen2 x4):

| Carga de trabajo | Concurrencia | DFlash2 (`k=7`, `probabilistic`) | Throughput |
|---|---|---|---|
| Razonamiento (etiquetas think) + código (`temp=0.0`, `--async-scheduling` + `GLUON`) | `c=1` | `Mean acc ~3.4` (`12.0 steps/s`) | ~41 tok/s |
| Código de alta aceptación / ediciones de contexto largo | `c=1` | `Mean acc ~5.0–5.7` | 60–69 tok/s |
| Tráfico concurrente mixto (`temp=0.7`) | `c=2` | `Mean acc ~3.4–4.0` | 57–70 tok/s agregados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~279 GiB de pesos en formato FITQ v1; el autor reporta un mesh de 352 GiB (`1× 96 GiB + 4× 64 GiB`) para servir hasta 192K tokens con `PP=5`.
- GPU recomendadas: el mesh de referencia combina una GPU `sm_120` de 96 GiB con cuatro `sm_80` de 64 GiB; el repositorio de soporte incluye parches para `sm_80` y `sm_120`.
- Consumer GPU: no cabe en una GPU de consumo; el checkpoint requiere un despliegue multi-GPU por el tamaño de los pesos (279 GiB) y el contexto KV.
- Opciones de despliegue: vLLM nativo con `fitq-index/1`, kernel Union Sparse MLA (`_fitq_C`) y el launcher `serve.sh` del repositorio `CaseyMountains/glm53-fitq-vllm-mesh`. No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~41 tok/s en `c=1` con razonamiento y código a `temp=0.0`; 60–69 tok/s en código de alta aceptación; 57–70 tok/s agregados con `c=2` y `temp=0.7`. El drafter DFlash2 alcanza 12,0 steps/s con `Mean acc ~3.4`.
- Descarga: `hf download mountains11/GLM-5.3-FITQ-3bpw --local-dir ./GLM-5.3-FITQ-3bpw`, seguido de `MODEL_DIR=./GLM-5.3-FITQ-3bpw DRAFT_MODEL_DIR=./GLM-5.3-DFlash2 ./serve.sh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-FITQ-3bpw (este) | no disponible (MoE, 78 capas) | 196.608 tokens | FITQ v1 mixta ~3,17 bpw, 279 GiB | MIT | Hugging Face, vLLM |
| zai-org/GLM-5.3-FP8 (base) | no disponible | no disponible en la informacion | FP8 | no disponible en la informacion | Hugging Face |
| GLM-5.3-DFlash2 | no disponible (drafter especulativo) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva (~3,17 bpw): el propio autor advierte de mayor KLD en cargas agenticas, tool-call y contexto largo frente a reconvertir con `fitq v1.0.4+`, que mejora la calidad sin cambiar el consumo de VRAM.
- Cobertura de expertos fríos: la calibración con `fitq 1.0.0` tiene menor cobertura Hessiana en expertos raramente enrutados, lo que puede producir picos de error en la cola y reducir la aceptación de DFlash2.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque el modelo base zai-org/GLM-5.3-FP8 no incluye su licencia en la información proporcionada y conviene verificarla.
- Requisitos de despliegue: no es viable en GPU de consumo; necesita un mesh multi-GPU de ~352 GiB para el contexto completo de 192K y parches específicos para `sm_80`/`sm_120`.
- Dependencia de kernel y receta: el rendimiento reportado depende del kernel `_fitq_C`, de `--async-scheduling` con `GLUON` y del drafter DFlash2; sin ellos las cifras de throughput no son extrapolables.
- El repositorio tiene solo 73 descargas y 2 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mountains11/GLM-5.3-FITQ-3bpw
- Repositorio de receta de servicio y parches vLLM: https://github.com/CaseyMountains/glm53-fitq-vllm-mesh
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-FP8
- Drafter especulativo recomendado: GLM-5.3-DFlash2 (referenciado en la model card, sin URL directa en la información disponible)
