# JackHsieh/standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best

## Resumen
`standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best` es un checkpoint de continuacion de pretraining (CPT, por sus siglas en ingles) derivado de Qwen3-4B-Base y publicado por el usuario JackHsieh. Se trata de la linea base "2x-data" del escenario peS2o humanities del articulo TRIP (arXiv:2612.05253), que investiga el pretraining eficiente en datos mediante prediccion "pensada" (thoughtful prediction). El modelo se ha entrenado con 80 millones de tokens del subconjunto de humanidades de peS2o, con un 25% de replay de dclm-replay.32B-tokens.

El modelo conserva la arquitectura y el vocabulario del Qwen3-4B-Base original (4.022.468.096 parametros, transformers, safetensors) y se publica bajo licencia Apache-2.0. Solo se declara soporte para ingles (`language: en`), y su uso previsto es experimental: validar la eficacia del pipeline TRIP y servir como baseline de comparacion frente a variantes con "thoughts" del mismo articulo.

Por su naturaleza (checkpoint CPT sin ajuste de instrucciones), el modelo esta orientado a generacion de texto autoregresiva y a experimentacion academica en investigacion de pretraining, no a despliegues conversacionales o de agentes. El repo ocupa 16,1 GB y tiene 10 descargas y 0 likes en el momento de la consulta, lo que subraya su caracter de artefacto de investigacion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base), contexto de entrenamiento 4.096 tokens |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (secuencia de entrenamiento: 4.096) |
| Tipos de cuantizacion | no disponible (no se publican GGUF ni cuantizaciones; solo safetensors en bf16/fp16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

Metadatos adicionales: modelo base `Qwen/Qwen3-4B-Base`, relacion `finetune`, pipeline `text-generation`, `region: us`, tags `trip`, `conversational`, `endpoints_compatible`, `text-generation-inference`.

## Arquitectura y entrenamiento
La arquitectura subyacente es la del Qwen3-4B-Base: transformer decoder-only con atencion causal, sin componentes MoE. Sobre esa base, el autor aplica un continuacion de pretraining estandar (sin "thoughts" en los datos) sobre los primeros 19.456 documentos de `JackHsieh/peS2o-humanities.train-160M.test-20M`, mezclados con `JackHsieh/dclm-replay.32B-tokens` al 25% como replay.

Hiperparametros declarados: learning rate 7e-6, 2 epocas (1.622 pasos), AdamW (beta = 0,9 y 0,95; eps = 1e-8; weight decay 0,01), scheduler coseno con 5% de warmup, gradient clipping 1,0, batch size de 32 documentos, secuencia de 4.096 tokens, semilla 0. La seleccion de learning rate, proporcion de replay y epocas se realizo sobre NLL de validacion (Ap. A.6 del articulo TRIP). NLL de validacion registrada: 2,3841 nats por token. No se reporta RLHF, DPO ni instruction tuning.

La innovacion tecnica destacada del escenario es la metodologia TRIP: comparar continuacion de pretraining "estandar" frente a variantes con prediccion "thoughtful" en un presupuesto de 80M tokens, evaluando el impacto en NLL de validacion con el mismo dataset de replay. El run de entrenamiento esta disponible en Weights & Biases (run `wnwi22h4`, proyecto `latent-thoughts/prestar`).

## Capacidades
- Generacion de texto autoregresiva en ingles (modelo base, no chat).
- Modelado de lenguaje sobre dominio humanidades/cientifico (peS2o) con continuacion de pretraining.
- Evaluacion de perplejidad/NLL como task primaria en el marco del articulo TRIP.
- Servible con libraries estandar de transformers y TGI (`text-generation-inference`, `endpoints_compatible`).
- Tool calling y function calling: no disponible (no se declara en la model card ni se entrena para ello).
- Modo "thinking" o razonamiento explicito: no disponible; el checkpoint se describe explicitamente como CPT "sin thoughts".
- Capacidades multilingues: no disponibles; solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso
- Investigacion de pretraining eficiente en datos: usar el checkpoint como baseline "2x-data" del escenario peS2o humanities de TRIP, midiendo NLL de validacion frente a variantes con "thoughts" para cuantificar la ganancia de la metodologia.
- Reproducibilidad academica: reentrenar o comparar configuraciones (learning rate, replay, epocas) partiendo de Qwen3-4B-Base con la receta documentada (7e-6, 25% replay, 2 epocas, 32 docs/batch, seq 4.096).
- Estudios de catastrofe oligotropica y replay: medir cuanto olvido general introduce el CPT en peS2o-humanities cuando se mezcla 25% de dclm-replay.32B-tokens, con particiones controladas de validacion.
- Exploracion de corpus de humanidades: emplear el modelo para puntuar o filtrar documentos scientificos de peS2o por NLL, util como prior de seleccion de datos antes de un CPT mayor.
- Experimentos de scaling de tokens de CPT: usar el checkpoint como punto intermedio de una curva de presupuesto de datos (80M) para decidir si merece la pena aumentar el budget en dominios especificos.
- Evaluacion comparativa de modelos base 4B en tareas de modelado de lenguaje: servir como run "standard CPT" frente a Qwen3-4B-Base original y variantes TRIP, con TGI o transformers en un pipeline de evaluacion automatizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es NLL de validacion:

| Metrica | Valor |
|---|---|
| Validation NLL | 2,3841 nats/token |
| Contexto de entrenamiento | 4.096 tokens |
| Pasos totales | 1.622 (2 epocas) |
| Documentos de entrenamiento | train[:19456] de peS2o-humanities |
| Replay | 25% de dclm-replay.32B-tokens |

No se ofrecen resultados de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB para pesos (~8,04 GB solo de pesos) mas activaciones y KV cache; con overhead de runtime se suele necesitar 10-12 GB.
- VRAM en cuantizacion int8: ~4,5-5 GB (requiere conversion propia; no hay GGUF publicado).
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 24GB o RTX 3090 24GB para bf16; RTX 4060 Ti 16GB o similar si se cuantiza.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con bf16 y en GPUs de 16 GB con int8/4 bits; en 8 GB solo con cuantizacion agresiva (no hay pesos GGUF oficiales, habria que generarlos con llama.cpp o AutoAWQ).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y Ollama/llama.cpp tras conversion a GGUF, aunque no se proporcionan cuantizaciones.
- Latencia y throughput estimados: no disponible. El repo ocupa 16,1 GB, consistente con pesos en fp32/bf16 mas ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best | 4,02 B | 4.096 (entrenamiento) | Apache-2.0 | Hugging Face (10 descargas) | Baseline CPT "2x-data" de TRIP, solo ingles |
| Qwen/Qwen3-4B-Base | 4,02 B | contexto nativo Qwen3 (no disponible en esta ficha) | Apache-2.0 | Hugging Face (oficial) | Modelo base antes del CPT del run |
| Variantes TRIP con "thoughts" del mismo articulo | mismo backbone Qwen3-4B-Base | 4.096 | Apache-2.0 | no disponible en la informacion | Contrapartida experimental frente a este baseline |
| Qwen3-4B (instruction-tuned) | 4,02 B | contexto nativo Qwen3 | Apache-2.0 | Hugging Face (oficial) | Uso conversacional; no comparable en pretraining CPT |

Los datos de rendimiento comparativo (MMLU, etc.) no estan disponibles; la comparacion se limita a parametros, licencia y naturaleza del artefacto.

## Limitaciones y advertencias
- Al ser un checkpoint CPT sin instruction tuning ni RLHF, las salidas pueden no seguir instrucciones y no es adecuado como modelo de chat por defecto.
- Riesgo de alucinacion: alto en generacion abierta, inherente a un modelo base de 4 B sin alineamiento.
- Cobertura linguistica limitada al ingles; no se garantiza calidad en castellano u otros idiomas.
- Ventana de contexto de entrenamiento de 4.096 tokens; no se declara contexto extendido en la model card, por lo que no se debe asumir soporte para secuencias largas.
- Sesgos y filtraciones de datos: el corpus peS2o procede de articulos scientificos de S2ORC y puede contener sesgos de dominio; no se ha aplicado filtrado de toxicidad documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la condicion de modelo derivado de Qwen3-4B-Base obliga a respetar la licencia del modelo base.
- Uso previsto experimental y de investigacion; solo 10 descargas y 0 likes indican que no hay validacion comunitaria extensa.
- No se publican cuantizaciones oficiales ni benchmarks downstream; cualquier despliegue en produccion requiere validacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best
- Articulo TRIP (arXiv:2612.05253): https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset peS2o humanities: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Dataset dclm-replay.32B-tokens: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Run W&B: https://wandb.ai/latent-thoughts/prestar/runs/wnwi22h4
