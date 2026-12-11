# guychuk/newton-rl-e1-main-merged

## Resumen

Newton-RL (E1) es un ajuste fino por refuerzo del modelo abierto `gpt-oss-20b` de OpenAI, desarrollado por el equipo de GuyNachshon para la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo parte de la version BF16 de `gpt-oss-20b` publicada por Unsloth y ha sido entrenado para una tarea concreta: el descubrimiento cientifico activo, es decir, la inferencia de leyes fisicas ocultas mediante experimentacion controlada bajo un presupuesto fijo.

El modelo hereda la arquitectura MoE de `gpt-oss-20b` (20.914.757.184 parametros totales, ~3,6 mil millones activos) y la licencia Apache 2.0. Durante el entrenamiento se aplico GRPO ambiental con DAPO sin KL y R3 routing replay sobre un adaptador LoRA de rango 32 que posteriormente se fusiono en el modelo base. El resultado es un modelo que interactua con un entorno simulado mediante tres herramientas (`experiment`, `fit`, `submit_model`) para proponer leyes fisicas.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de RL aplicado a razonamiento cientifico sobre un modelo abierto; por otro, sirve de referencia sobre el comportamiento de `gpt-oss-20b` como base para tareas agenticas con herramientas. El modelo tiene un uso muy especializado y no esta pensado como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt_oss), heredada de `gpt-oss-20b` |
| Parametros totales | 20.914.757.184 |
| Parametros activos | ~3,6 mil millones (segun model card del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativa en capas MoE (heredada del base); pesos publicados en safetensors BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | unsloth/gpt-oss-20b-BF16 |
| Dataset de entrenamiento | OzLabs/newton-rl-bundle |
| Metodo de entrenamiento | GRPO ambiental, DAPO sin KL, R3 routing replay, LoRA r=32 fusionado |
| Pasos de entrenamiento | 128, lr 1e-5, seed 42 |
| Tamano del repositorio | 41,9 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de `gpt-oss-20b`: un transformer con mezcla de expertos (MoE) de aproximadamente 21 mil millones de parametros totales y unos 3,6 mil millones activos por token, con cuantizacion MXFP4 nativa en las capas MoE. El modelo base fue entrenado por OpenAI con el formato de respuesta harmony, que debe respetarse en inferencia. Esta version E1 no modifica la arquitectura, solo los pesos mediante ajuste fino.

El entrenamiento se realizo con la herramienta Halo 1.3.0 aplicando GRPO ambiental sobre un entorno simulado de descubrimiento fisico. Se empleo una variante DAPO sin termino KL, con R3 routing replay (una tecnica de replay de enrutamiento de expertos para estabilizar el entrenamiento MoE) y un adaptador LoRA de rango 32 que se fusiono en el modelo base al terminar. El proceso consto de 128 pasos con learning rate 1e-5 y semilla 42. El dataset `OzLabs/newton-rl-bundle` se genero de forma procedural mediante el script `build_datasets.py`. El modelo aprende a emitir llamadas a tres herramientas (`experiment(inputs)`, `fit(expression)`, `submit_model(expression)`) y a razonar sobre los resultados para proponer una ley fisica que luego se evalua en 64 puntos ocultos.

## Capacidades

- Razonamiento cientifico activo: el modelo formula hipotesis, disena experimentos y ajusta expresiones simbolicas en un entorno simulado.
- Uso de herramientas estructuradas: invoca `experiment`, `fit` y `submit_model` con argumentos tipados.
- Razonamiento multi-paso bajo presupuesto: planifica una secuencia de experimentos con un numero limitado de consultas (B=4 u B=8).
- Cadena de pensamiento completa: hereda el modo de razonamiento de `gpt-oss` con etiquetas think y niveles de esfuerzo configurables (low, medium, high).
- Generacion de texto y codigo: capacidades generales del base, preservadas segun la evaluacion del autor (95,0% en 60 items de capacidad general, identico al base).
- Soporte de function calling nativo (heredado de `gpt-oss-20b`).
- Capacidades multilingues: no documentadas especificamente para esta version.

## Casos de uso

- Descubrimiento de leyes fisicas en entornos simulados: el modelo puede integrarse en pipelines de investigacion que requieran proponer relaciones funcionales a partir de observaciones ruidosas, usando las herramientas `experiment` y `fit` para reducir el espacio de hipotesis.
- Aprendizaje por refuerzo aplicado a ciencia: sirve como referencia reproducible (receta Halo, seed 42, configuracion publicada) para equipos que quieran replicar experimentos de RL con recompensas ambientales sobre modelos abiertos.
- Investigacion en agentes con presupuesto: util para estudiar como un modelo distribuye un numero fijo de consultas entre exploracion y explotacion, gracias a la metrica R0 y a los escenarios B=4 y B=8.
- Evaluacion de tecnicas de RL para MoE: el uso de R3 routing replay y DAPO sin KL lo convierte en un caso de estudio para quienes investigan estabilidad de entrenamiento en modelos con mezcla de expertos.
- Generacion de expresiones simbolicas asistida: en dominios donde la ley subyacente es desconocida pero medible, el modelo puede proponer candidatos que un humano revise, aun con la advertencia de que la recuperacion exacta es baja (0-5%).
- Base para ajustes especificos en dominios cientificos: al estar publicado en safetensors y con licencia Apache 2.0, puede reutilizarse como punto de partida para fine-tunings en fisica, quimica o ingenieria con entornos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor (metrica R0 = clip(1 − NMSE, 0, 1), media de 3 semillas):

| Evaluacion | Base | E1 |
|---|---|---|
| Estructuras no vistas, B=8, auto-seleccion | 0,2855 | 0,5161 |
| Estructuras no vistas, B=4, auto-seleccion | 0,1977 | 0,3373 |
| In-distribution, B=8, auto-seleccion | 0,2071 | 0,4900 |
| Capacidad general (60 items) | 95,0% | 95,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un MoE de ~21B con MXFP4 nativa, el modelo base cabe en torno a 16 GB de memoria en su configuracion optimizada; los pesos publicados en safetensors BF16 requieren aproximadamente 42 GB, por lo que la inferencia en BF16 necesita una GPU de 48 GB o mas (A6000, A100 80GB, H100). Con cuantizacion a 4 bits puede reducirse a ~12-16 GB.
- GPU recomendadas: H100 o H200 para BF16 sin cuantizar; A100 80GB valida; RTX 4090 (24 GB) solo con cuantizacion agresiva y posible offload.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 4090, RTX 3090) usando llama.cpp, Ollama o vLLM con cuantizacion.
- Opciones de despliegue: transformers (con chat template harmony), vLLM, TGI, llama.cpp, Ollama. La model card del base documenta `transformers serve` y vLLM con endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles para esta version. El autor indica que la reproduccion de la evaluacion completa requiere 1x H200 y ~12 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Newton-RL E1 (este) | 20,9B totales / ~3,6B activos | no disponible | RL para descubrimiento cientifico | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | 21B totales / 3,6B activos | no disponible | Razonamiento y agentes generalistas | Apache 2.0 | Hugging Face, Ollama |
| gpt-oss-120b | 117B totales / 5,1B activos | no disponible | Razonamiento de alta capacidad | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos especializados en descubrimiento cientifico en la informacion proporcionada.

## Limitaciones y advertencias

- Recuperacion simbolica exacta baja: el propio autor reporta 0-5% de acierto en la forma exacta de la ley.
- A B=2 el modelo no supera al base, por lo que el ajuste solo aporta ventaja con presupuestos mayores (B=4 y B=8).
- Especializacion extrema: fuera del entorno de descubrimiento fisico con las herramientas `experiment`, `fit` y `submit_model`, el comportamiento puede degradarse respecto al base.
- Requiere el formato harmony de `gpt-oss`; usarlo con otro formato produce resultados incorrectos.
- Riesgo de alucinacion en la propuesta de expresiones: el modelo puede generar leyes plausibles pero incorrectas, especialmente cuando el ruido del entorno es alto.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al de modelos generalistas.
- Sesgos: no documentados por el autor; al derivar de `gpt-oss-20b` hereda los sesgos del base.
- Licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias sobre idoneidad en produccion.
- El repositorio ocupa 41,9 GB en safetensors BF16, lo que encarece el almacenamiento y la distribucion.
- Fecha de creacion futura (2026-12-08) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guychuk/newton-rl-e1-main-merged
- Writeup de la competicion: https://huggingface.co/spaces/OzLabs/newton-rl
- Codigo y receta: https://github.com/ozlabsai/halo/tree/newton-rl
- Dataset: https://huggingface.co/datasets/OzLabs/newton-rl-bundle
- Demo en vivo: https://huggingface.co/spaces/guychuk/newton-rl-live
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo base original (OpenAI): https://huggingface.co/openai/gpt-oss-20b
- Formato harmony: https://github.com/openai/harmony
- System card de gpt-oss: https://openai.com/index/gpt-oss-model-card
