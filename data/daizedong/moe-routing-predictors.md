# DaizeDong/moe-routing-predictors

## Resumen

`DaizeDong/moe-routing-predictors` es un repositorio de 551 predictores de enrutamiento de expertos entrenados para 13 modelos Mixture-of-Experts (MoE) distintos, publicado por Daize Dong, Ximeng Sun, Shwai He, Huanwei Di, Ang Li, Hongyi Wang y Jiang Liu (AMD, Rutgers University y University of Maryland) junto al articulo "How Predictable Is Expert Routing in MoE Models?" (arXiv:2612.13265). No es un modelo de lenguaje generativo, sino un conjunto de cabezales auxiliares (adapters) que leen el estado computado por un modelo MoE congelado hasta el paso de decodificacion `t` y estiman, para cada capa MoE y cada experto, la probabilidad de que ese experto sea seleccionado en el paso `t+N` (donde `N` es el "lead").

El problema que resuelve es el de la imprevisibilidad del enrutamiento en inferencia MoE: cuando los expertos no caben en memoria y se descargan a disco o se cachean, la seleccion depende del token actual y provoca latencias de carga impredecibles. Si se puede predecir con antelacion que expertos se van a necesitar, es posible hacer prefetching y caching proactivos. Los predictores se ejecutan en CPU junto al modelo, sin modificarlo, y producen probabilidades multi-etiqueta de inclusion (no un softmax).

La relevancia actual radica en que el repositorio cubre modelos MoE muy dispares (OLMoE, DeepSeek-V2-Lite, DeepSeek-V3, DeepSeek-R1-Zero, Instella-MoE, Moonlight, Kimi-Linear, Ling-mini, gpt-oss-20b, Inkling-2-Mini y Qwen3-30B-A3B), lo que permite estudiar la predictibilidad del enrutamiento de forma transversal a arquitecturas y tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores auxiliares sobre modelos MoE congelados: regresion ridge lineal, MLP en streaming, Transformer en streaming, Transformer buscado por arquitectura y estudiantes destilados |
| Parametros totales | No disponible (depende del predictor; el repo ocupa 16,7 GB en total) |
| Parametros activos | No aplica (los predictores no son MoE; el modelo base si lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con `config.json` por predictor) |

## Arquitectura y entrenamiento

Cada predictor lee lo que un modelo MoE congelado ha computado hasta el paso `t` y emite, por cada capa MoE y experto, una probabilidad de inclusion en el paso `t+N`. El repositorio define cuatro familias principales: `linear-stack` (regresion ridge sobre todas las familias de senal, en el orden historia, router score, transicion, hidden, next-token y atencion), `nonlinear-scale-full-mlp` (MLP en streaming sobre el estado actual y una ventana de enrutamiento reciente), `nonlinear-scale-full-tf1` (Transformer en streaming de una capa que atiende sobre la historia de estados ocultos y su enrutamiento) y `arch-v1` (Transformer cuya arquitectura, ventana y uso de la distribucion next-token se eligen mediante busqueda para cada modelo y lead). Ademas incluye estudiantes destilados (`distill-linear`, `distill-mlp8`, `distill-mlp16`, `distill-tf32`, `distill-last32`, `distill-last64`) y ablaciones de datos (`nonlinear-scale-small_*`, `nonlinear-data-curve-*`) entrenadas con 7k, 14k y 18,9k trayectorias de decodificacion.

El entrenamiento se realizo sobre el dataset `DaizeDong/moe-routing-predictor-prompts`. Los predictores se ejecutan en CPU con PyTorch y safetensors como unicas dependencias de runtime; el modelo MoE base no se modifica. Segun la model card, el mejor predictor del articulo es el Transformer buscado para `N=1`, el mejor entre MLP y Transformer en streaming para `N=2` y `N=4`, y el predictor lineal para `N=16`; `config.json` marca el predictor neuronal seleccionado en cada lead con el rol `best`. El repositorio incluye `pipelines/<model>/` con los parametros congelados del predictor lineal que transforman senales crudas en las entradas de los predictores `linear-stack`.

## Capacidades

- Prediccion multi-etiqueta de inclusion de expertos por capa MoE y por paso futuro (`t+N`), con leads `N=1, 2, 4, 16` segun el modelo.
- Cuatro familias de predictor (lineal, MLP en streaming, Transformer en streaming y Transformer buscado) mas estudiantes destilados y ablaciones.
- Ejecucion en CPU junto al modelo MoE congelado, sin modificar sus pesos ni su ruta de decodificacion.
- Soporte para 13 modelos base MoE distintos, incluidos DeepSeek-V3, DeepSeek-R1-Zero, Qwen3-30B-A3B (Instruct y Thinking), gpt-oss-20b, Kimi-Linear-48B-A3B, Moonlight-16B-A3B, Instella-MoE-16B-A3B, OLMoE-1B-7B, DeepSeek-V2-Lite, Ling-mini-2.0 e Inkling-2-Mini.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; no soporta tool calling ni agentes por si mismo.

## Casos de uso

- Prefetching de expertos en inferencia MoE con offloading: el predictor estima que expertos se necesitaran en los proximos pasos y el runtime puede cargarlos desde disco o host memory antes de que el router los pida, reduciendo la latencia de carga.
- Gestion de cache de expertos en GPU: con probabilidades de inclusion por experto y por capa, un planificador puede priorizar que expertos mantener residentes en VRAM y cuales evacuar.
- Planificacion de memoria en despliegues multi-modelo: al conocer la demanda futura de expertos, se puede reservar memoria de forma anticipada y evitar picos de latencia.
- Investigacion sobre predictibilidad del enrutamiento: el repositorio permite reproducir el estudio comparativo entre familias de predictor y leads sobre 13 modelos MoE.
- Diseno de sistemas de serving (vLLM, SGLang, TensorRT-LLM): los predictores pueden integrarse como modulo auxiliar para informar politicas de scheduling y offloading.
- Analisis de sensibilidad a revisiones del modelo base: la model card exige cargar el modelo en la revision registrada en `config.json`, lo que permite estudiar como cambian las rutas entre revisiones.
- Evaluacion de estudiantes destilados para prediccion de rutas: los `distill-*` ofrecen alternativas mas ligeras que los predictores completos para entornos con restricciones de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `results/e14_small_models/` con `rho.csv` (techo por capa), `memory.csv` (memoria de enrutamiento) y `linear.csv` (puntuaciones de predictores lineales) para seis modelos adicionales, asi como `LINEAR_VALIDATION.json` con una replica independiente de cada predictor lineal, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los predictores corren en CPU y el requisito de VRAM depende del modelo MoE base sobre el que se apliquen.
- GPU recomendadas: no disponible para los predictores; para los modelos base, las necesidades son las de cada modelo MoE (por ejemplo, DeepSeek-V3 o Kimi-Linear-48B-A3B requieren hardware de centro de datos, mientras que OLMoE-1B-7B o Qwen3-30B-A3B pueden ejecutarse en GPU de consumo con cuantizacion).
- Cabe en GPU de consumo: los predictores en si corren en CPU; el modelo base determina si cabe o no.
- Opciones de despliegue: runtime propio en CPU con PyTorch y safetensors (`code/release_runtime.py`, `code/release_linear.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada predictores de enrutamiento MoE comparables publicados con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los predictores no son modelos generativos: no deben evaluarse con benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni usarse para tareas de texto.
- Cada predictor esta ligado a un modelo base y a una revision concreta; cargar otra revision invalida las predicciones porque cambian los estados que el predictor lee.
- Las probabilidades son multi-etiqueta de inclusion, no un softmax; no deben interpretarse como distribucion normalizada sobre expertos.
- El repositorio no incluye rutas de decodificacion, ramas muestreadas ni pesos de los modelos base.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no genera texto.
- La licencia MIT permite uso comercial de los predictores, pero el uso de los modelos base subyacentes queda sujeto a sus propias licencias.
- El repositorio ocupa 16,7 GB, lo que puede ser relevante para entornos con espacio limitado.
- No se documentan integraciones listas para produccion con motores de serving; la integracion corre a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/DaizeDong/moe-routing-predictors
- Dataset de prompts: https://huggingface.co/datasets/DaizeDong/moe-routing-predictor-prompts
- Paper: https://arxiv.org/abs/2612.13265
- Blog: https://daizedong.github.io/posts/2026/12/moe-routing-predictability/
- Codigo: https://github.com/DaizeDong/moe-routing-predictability
