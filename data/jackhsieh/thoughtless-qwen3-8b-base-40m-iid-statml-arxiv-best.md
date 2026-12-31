# JackHsieh/Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best es un modelo de lenguaje de tipo transformer derivado de Qwen/Qwen3-8B-Base (8.190.735.360 parametros totales) mediante continuacion de preentrenamiento (CPT) supervisada y sin "thinking" sobre una ventana de 40 millones de tokens del corpus statML-arxiv. Lo desarrolla JackHsieh como parte del estudio TRIP (arXiv:2612.05253), donde se usa como reproduccion de referencia para medir el efecto de entrenar con predicciones razonadas frente a CPT convencional sin traza de razonamiento.

El modelo resuelve una pregunta metodologica concreta: cuanto mejora la eficiencia en datos de un CPT con 40M de tokens cuando se anaden "pensamientos" durante el preentrenamiento. Por eso el checkpoint se publica como linea base y su metrica principal es la NLL de validacion (1.1943 nats por token), no un benchmark de generacion.

Es relevante ahora porque permite replicar experimentalmente la parte de Qwen3-8B-base del articulo TRIP y usar la misma configuracion (25% de replay, 3e-6 de learning rate, 2 epocas) en dominios tecnicos concretos como estadistica y machine learning en articulos de arXiv, todo con pesos safetensors compatibles con transformers y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (según base_model Qwen/Qwen3-8B-Base); detalles de capas y heads no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (sequence length 4.096); maxima de inferencia no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); el Hub indica idiomas no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 32.8 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only de 8.190.735.360 parametros, y aplica un CPT "standard" (sin thoughts) sobre el tramo `train[:9728]` del dataset JackHsieh/statML-arxiv.train-160M.test-20M, es decir, aproximadamente 40M de tokens de articulos de estadistica y machine learning. La composicion completa del dataset estadistico no se detalla en la informacion disponible.

La configuracion de entrenamiento es explicita: 25% de proporción de replay con JackHsieh/dclm-replay.32B-tokens, learning rate 3e-6, 2 epocas (812 pasos), optimizador AdamW (beta 0.9 y 0.95, eps 1e-8, weight decay 0.01), schedule coseno con 5% de warmup, gradient clipping 1.0, batch de 32 documentos y secuencia de 4.096 tokens, con semilla 0. La seleccion de learning rate, proporción de replay y epocas se hizo sobre NLL de validacion (apendice A.6 del paper), y el experimento traza en W&B con el id pil970sf. No se mencionan RLHF, DPO ni fases de alineacion: es un checkpoint puramente de preentrenamiento continuado. La salida de este proceso es una NLL de validacion de 1.1943 nats por token.

## Capacidades

- Generacion de texto y modelado de lenguaje autoregresivo, heredados de Qwen3-8B-Base.
- Adaptacion de dominio a texto tecnico de estadistica y machine learning en ingles (stat.ML de arXiv).
- Capacidad base de razonamiento, codigo y matematicas del modelo original, segun las capacidades tipicas de Qwen3-8B-Base (no se documentan evaluaciones especificas de este checkpoint).
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles (`en`) para este ajuste.
- No se declara soporte de tool calling, function calling, agentes ni modo thinking; etiquetas think no aparecen como funcionalidad documentada de este checkpoint.
- Sin modalidada vision ni audio: es un modelo exclusivamente de texto.
- Uso como punto de partida para experimentos de CPT en el marco TRIP.

## Casos de uso

- Reproducibilidad de investigacion: linea base frozen para comparar en el mismo corpus de 40M tokens un CPT con thoughts frente a este CPT convencional, usando la NLL de validacion (1.1943) como metrica controlada.
- Modelado de lenguaje sobre literatura tecnica: preentrenamiento continuado con articulos de stat.ML y arXiv para reducir la perplexidad del modelo sobre terminologia matematica y referencias bibliograficas.
- Generacion de resumenes o completados de fragmentos de papers: el checkpoint esta adaptado al registro lingueistico de abstracts y secciones de articulos de estadistica, aunque requiere instrucciones de prompt para tareas concretas.
- Prototipado de herramientas eduativas de estadistica: preguntas sobre conceptos de machine learning sobre un modelo de 8B parametros con licencia Apache-2.0 que permite redistribucion y despliegue interno.
- Servicios de autocompletado en entornos de documentacion tecnica: al manejar 4096 tokens de contexto, puede completar secciones de formulas y definiciones a partir del preambulo de un articulo.
- Punto de inicio para fine-tuning posterior (SFT, LoRA) en dominios con pocos datos: sirve como backbone ya expuesto al vocabulario y estilos del corpus stat.ML, reduciendo el numero de tokens necesarios en un ajuste supervisado posterior.
- Experimentos de ablacion sobre replay y learning rate: la configuracion detallada (25% replay, 3e-6, 2 epocas, 812 pasos) hace que el checkpoint sea un control util para medir variables de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la de preentrenamiento:

| Metrica | Valor | Reparto | Notas |
|---|---|---|---|
| Validation NLL | 1.1943 nats/token | Validacion del dataset statML-arxiv | Metrica usada para seleccionar hiperparametros |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: alrededor de 16 a 17 GB solo de pesos, mas KV cache; en la practica conviene reservar 20-24 GB para 4096 tokens de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, mixtas A10G 24 GB o RTX 4090 24 GB con margen limitado.
- Cabe en GPU de consumo: si en bf16 con una unica RTX 4090 24 GB, con KV cache reducida; en GPUs de 16 GB como RTX 4080 solo mediante cuantizacion, que no se distribuye oficialmente para este checkpoint.
- Opciones de despliegue: transformers (libreria original del repo), text-generation-inference (etiqueta TGI y endpoints_compatible en el Hub), y opciones basadas en conversiones a GGUF/llama.cpp, vLLM o Ollama que no se documentan en la model card y requieren conversión manual de los safetensors.
- Latencia y throughput: no disponible; no se publican velocidades ni throughput del modelo.
- Tamano en disco: 32.8 GB de repositorio, que incluye varios formatos de pesos safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best | 8.190.735.360 | 4.096 tokens de entrenamiento | NLL de validacion 1.1943 nats/token | Apache-2.0 | Hugging Face (34 descargas, 0 likes) |
| Qwen/Qwen3-8B-Base | ~8.190.735.360 | no disponible en los datos de ficha | no disponible | Apache-2.0 | Hugging Face, modelo base oficial |
| Otras variantes de TRIP sobre Qwen3-8B-Base con thoughts | mismas de Qwen3-8B-Base | 4.096 tokens | no disponible en la informacion proporcionada | Apache-2.0, segun el autor del estudio | repositorios del mismo autor en el marco del articulo 2612.05253 |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo de instrucciones: no esta alineado con preferencias y puede requerir plantillas de chat y ajuste posterior.
- Riesgo de alucinacion inherente a modelos base de 8B sin RLHF, especialmente al citar resultados o referencias arXiv.
- Documentado solo para ingles y para el dominio stat.ML; no hay evaluaciones en castellano ni en otros dominios.
- Contexto de entrenamiento limitado a 4.096 tokens; no se certifica el comportamiento con ventanas mayores.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones; conviene revisar las menciones exigidas por el estudio original si se cita el resultado.
- La linea base no incorpora trazas de razonamiento ("thoughts"), por lo que su ejecucion se limita a prediccion directa; no debe esperarse un modo de razonamiento explicito ni etiquetas think en la salida.
- Repositorio con 34 descargas y 0 likes: muy poca adopcion publica, sin issues ni validaciones de terceros; conviene verificar el comportamiento antes de uso en produccion.
- El sufijo "iid" y el nombre del repo abreviado "40M" indican configuraciones experimentales; hay que validar el id exacto del checkpoint contra el articulo antes de replicar.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best
- Paper TRIP (Thoughtful Prediction for Data-Efficient Pretraining): https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Registro en Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/pil970sf
