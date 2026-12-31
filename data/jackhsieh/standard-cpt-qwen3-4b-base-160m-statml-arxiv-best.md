# JackHsieh/standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best es un modelo de lenguaje de 4.022.468.096 parambetros derivado de Qwen/Qwen3-4B-Base mediante preentrenamiento continuado (CPT, continual pre-training) estandar sin pensamientos sobre una ventana de 160 millones de tokens del dominio stat.ML extraida de arXiv. Lo publica el usuario JackHsieh en Hugging Face como artefacto de investigacion asociado al paper TRIP (arXiv:2612.05253, "Thoughtful Prediction for Data-Efficient Pretraining").

El modelo cumple dos funciones experimentales dentro del paper: sirve como linea base de CPT sin pensamientos en el escenario de 160M de tokens y como linea base de "doble datos" del escenario de 80M de tokens (seccion 5.2). La relevancia es por tanto metodologica: permite aislar el efecto de tecnicas de prediccion deliberativa frente a un CPT convencional en un presupuesto de datos muy reducido.

Al estar inicializado desde Qwen3-4B-Base, hereda la arquitectura transformer de Qwen3 y su ventana de contexto, y se distribuye en safetensors bajo licencia Apache 2.0 con un repositorio de 16,1 GB. El entrenamiento reportado emplea 2 epocas (2.704 pasos) y alcanza una NLL de validacion de 1,2297 nats por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada de Qwen/Qwen3-4B-Base mediante preentrenamiento continuado |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa secuencia de 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card; metadatos del Hub sin idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano de 16,1 GB, 28 descargas, 0 likes, creado el 2026-11-10 y actualizado el 2026-12-30. Compatible con text-generation-inference y endpoints compatibles.

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen/Qwen3-4B-Base y aplica CPT estandar sin fases de "pensamiento" (sin etiquetas think ni razonamiento explicito durante el entrenamiento). Los documentos de entrenamiento provienen del split `train` del dataset JackHsieh/statML-arxiv.train-160M.test-20M, es decir, 160 millones de tokens de articulos de estadistica y aprendizaje automatico de arXiv. Se mezcla un 10% de documentos de replay procedentes de JackHsieh/dclm-replay.32B-tokens, lo que aporta aproximadamente 32.000 millones de tokens de replay durante el proceso.

Los hiperparametros reportados son: learning rate 1e-5, 2 epocas (2.704 pasos), optimizador AdamW con beta 0,9 y 0,95, epsilon 1e-8, weight decay 0,01, schedule coseno con 5% de warmup, gradient clipping de 1,0, batch de 32 documentos, longitud de secuencia 4.096 y semilla 0. La seleccion de learning rate, proporcion de replay y numero de epocas se realizo sobre NLL de validacion (apendice A.6 del paper).

Como innovacion tecnica del trabajo, el paper TRIP propone "thoughtful prediction" para preentrenamiento eficiente en datos; este checkpoint concreto es precisamente el control sin pensamientos, de modo que su interes no reside en una tecnica nueva aplicada al modelo, sino en su papel como referencia experimental. Se reporta una NLL de validacion de 1,2297 nats por token.

## Capacidades

- Generacion de texto autoregresiva en ingles, con el pipeline `text-generation` de transformers.
- Preentrenamiento continuado en dominio stat.ML/arXiv: mejor modelado de texto tecnico y matematico de ese dominio frente al modelo base, segun la NLL de validacion reportada.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito (thinking mode); explicitamente es la variante "sin pensamientos".
- No se documentan capacidades de agentes, multi-step reasoning, vision ni audio.
- Capacidad multilingue: solo se declara ingles; no hay evaluacion multilingue publicada.

## Casos de uso

- Linea base experimental en investigacion sobre preentrenamiento eficiente en datos: permite comparar tecnicas de prediccion deliberativa (TRIP) frente a CPT convencional con el mismo presupuesto de 160M de tokens y los mismos datos.
- Estudio del efecto del replay en CPT de dominio: con un 10% de replay y dos epocas, sirve para analizar como la mezcla de datos generales mitiga el olvido catastrofico al especializar sobre arXiv.
- Modelado de lenguaje en textos de estadistica y machine learning: adecuado para tareas de continuacion de texto o scoring de articulos arXiv en stat.ML, donde el modelo ha visto 160M de tokens del dominio.
- Evaluacion de NLL en validacion de dominio: el valor reportado (1,2297 nats/token) sirve como referencia reproducible para nuevos experimentos con el mismo split `test-20M`.
- Fine-tuning posterior en aplicaciones cientificas: por su licencia Apache 2.0 y tamano de 4B, puede usarse como punto de partida ajustable en tareas de asistencia sobre literatura estadistica.
- Despliegue local para prototipos de generacion de texto en ingles: cabe en GPUs de consumo con cuantizacion y en GPUs de datacenter sin ella, por lo que es util para pruebas de inferencia en pipelines de investigacion.
- Reproduccion de experimentos del paper TRIP: el enlace de W&B (run r9m9qb4u) y la semilla 0 documentada facilitan replicar el entrenamiento y validar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la NLL de validacion de 1,2297 nats por token sobre el split de validacion de statML-arxiv, sin comparativa tabulada frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,02 mil millones de parametros en FP16/BF16, aproximadamente 8-9 GB solo de pesos, mas overhead de KV cache; en int8 alrededor de 4-5 GB; en int4 alrededor de 2,5-3,5 GB (estimaciones calculadas a partir del tamano, no publicadas por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o A10G para produccion; RTX 4090 o RTX 3090 suficientes para FP16 y contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin cuantizar, y en GPUs de 8-12 GB con cuantizacion int8/int4.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM no se mencionan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best | 4,02B | No disponible (entrenado con secuencias de 4.096) | CPT 160M tokens stat.ML arXiv + 10% replay | Apache 2.0 | Linea base sin pensamientos de TRIP; NLL val 1,2297 |
| Qwen/Qwen3-4B-Base | 4B (aprox.) | No disponible en esta ficha | Preentrenamiento general de Qwen3 | Apache 2.0 | Modelo base del que deriva; referencia natural |
| Otros checkpoints TRIP (p. ej. variantes con pensamientos) | No disponible | No disponible | Mismos datos stat.ML arXiv | No disponible | Comparacion directa propuesta en la seccion 5.2 del paper |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias de rendimiento frente a estos modelos.

## Limitaciones y advertencias

- Modelo de investigacion: es un artefacto experimental de un paper, no un modelo afinado para produccion; no se documenta alineacion (RLHF/DPO) ni instrucciones de uso conversacional, pese a la etiqueta `conversational`.
- Sesgos conocidos: no documentados; al entrenarse sobre arXiv stat.ML en ingles, el modelo puede estar sesgado hacia vocabulario y estilo academico.
- Riesgo de alucinacion: no evaluado ni documentado.
- Limitaciones de idioma: solo se declara ingles; no hay evaluacion multilingue.
- Limitaciones de contexto: la model card no especifica la ventana de contexto final; el entrenamiento uso secuencias de 4.096, por lo que el comportamiento en contextos mas largos no esta validado.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones de copyleft, pero el modelo base Qwen3-4B-Base impone sus propios terminos que conviene revisar.
- Caveats de produccion: 28 descargas y 0 likes indican un modelo poco validado por la comunidad; no hay cuantizaciones oficiales ni evaluaciones de seguridad publicadas.
- El checkpoint puede mostrar olvido catastrofico de capacidades generales tras el CPT, mitigado solo parcialmente por el 10% de replay.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best
- Paper TRIP (arXiv:2612.05253): https://arxiv.org/abs/2612.05253
- Modelo base Qwen/Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento/validacion: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Run de W&B: https://wandb.ai/latent-thoughts/prestar/runs/r9m9qb4u
