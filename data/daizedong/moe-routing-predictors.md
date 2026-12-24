# DaizeDong/moe-routing-predictors

## Resumen

MoE Routing Predictors es un repositorio de 551 predictores entrenados que anticipan qué expertos serán seleccionados por un modelo Mixture-of-Experts (MoE) congelado en futuros pasos de decodificación. Lo desarrolla Daize Dong y colaboradores (Ximeng Sun, Shwai He, Huanwei Di, Ang Li, Hongyi Wang, Jiang Liu) dentro del trabajo "How Predictable Is Expert Routing in MoE Models?" (arXiv:2612.13265). El problema que resuelve es el coste de mover expertos entre memoria y cómputo durante la inferencia de MoEs: si se puede predecir el enrutamiento por adelantado, es posible precargar y cachear expertos antes de que se necesiten.

Cada predictor lee el estado computado por un modelo MoE congelado hasta el paso de decodificación *t* y devuelve, para cada capa MoE y cada experto, la probabilidad de que ese experto sea seleccionado en el paso *t+N* (donde *N* es el "lead" o horizonte de predicción). Las salidas son probabilidades de inclusión multi-etiqueta, no un softmax. Los predictores no modifican el modelo MoE: se ejecutan en paralelo a él sobre CPU.

Es relevante ahora porque cubre 13 modelos MoE distintos (desde OLMoE-1B-7B hasta DeepSeek-V3-Base, Kimi-Linear-48B-A3B y Qwen3-30B-A3B) y cuatro familias de predictor (lineal, MLP en streaming, Transformer en streaming y Transformer buscado por arquitectura), con horizontes de N = 1, 2, 4 y 16. Existe además un runtime CPU en PyTorch con dependencias mínimas (PyTorch y safetensors).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Predictores de enrutamiento: lineal (regresión ridge), MLP en streaming, Transformer en streaming y Transformer con arquitectura buscada; estudiantes destilados y ablaciones de datos |
| Parámetros totales | No disponible (el repo ocupa 16.7 GB); incluye 551 predictores individuales |
| Parámetros activos | No aplica (son predictores de enrutamiento, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (los tags de Hugging Face no declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (con `config.json` por predictor) y `parameters.safetensors` para los pipeline lineales |

## Arquitectura y entrenamiento

El repositorio contiene cuatro tipos de predictor principales, todos predictores de enrutamiento entrenados para estimar la probabilidad de inclusión de cada experto en cada capa MoE:

- `linear-stack-N<N>`: regresión ridge sobre todas las familias de señal (historial, score del router, transiciones, estado oculto, siguiente token, atención), usando vectores de probabilidad ajustados en un orden fijo.
- `nonlinear-scale-full-mlp-N<N>`: MLP en streaming que consume el estado actual y una ventana de enrutamiento reciente.
- `nonlinear-scale-full-tf1-N<N>`: Transformer en streaming con una capa que atiende sobre el historial de estados ocultos y su enrutamiento.
- `arch-v1-N<N>`: Transformer cuya arquitectura (capas de entrada, longitud de ventana y distribución del siguiente token) se eligió mediante búsqueda para cada modelo y lead.

Además se incluyen estudiantes destilados (`distill-linear`, `distill-mlp8`, `distill-mlp16`, `distill-tf32`, `distill-last32`, `distill-last64`) y ablaciones de datos del MLP y del Transformer en streaming (`data-curve-7k`, `14k`, `max`, `native`, `equal`). Según el paper, el mejor predictor es el Transformer buscado para N = 1, el mejor entre MLP en streaming y Transformer en streaming para N = 2 y 4, y el predictor lineal para N = 16. El campo `role` de cada `config.json` marca con `best` el predictor neural seleccionado en cada lead.

Los predictores se entrenaron sobre el dataset de prompts `DaizeDong/moe-routing-predictor-prompts` y abarcan 13 modelos base en revisiones concretas (OLMoE-1B-7B-0125-Instruct, DeepSeek-V2-Lite-Chat, DeepSeek-V3-Base, DeepSeek-R1-Zero, Instella-MoE-16B-A3B-SFT/Think, Moonlight-16B-A3B-Instruct, Kimi-Linear-48B-A3B-Instruct, Ling-mini-2.0, gpt-oss-20b, Inkling-2-Mini y Qwen3-30B-A3B-Instruct/Thinking-2507). Para los modelos con todas las familias disponibles (Instella, Moonlight, Qwen3) se entrenaron todos los tipos; para el resto, el predictor lineal a N = 1. El repositorio no incluye pesos de los modelos base ni rutas de decodificación.

## Capacidades

- Predicción de enrutamiento de expertos en cada capa MoE y cada experto con horizonte N = 1, 2, 4 y 16 pasos de decodificación.
- Salidas de probabilidad multi-etiqueta (inclusión), no distribución softmax, calibradas para seleccionar k de E expertos.
- Ejecución en CPU junto al modelo MoE congelado, sin modificar sus pesos ni su grafo de cómputo.
- Soporte para 13 arquitecturas MoE distintas mediante adaptadores por modelo y revisión (`source_model` en `config.json`).
- Familia lineal de bajo coste con versión de pipeline (`pipelines/<model>/parameters.safetensors`) que transforma señales brutas en entradas del predictor `linear-stack`.
- Predictores neurales en streaming (MLP y Transformer) para horizontes cortos.
- Estudiantes destilados de distinta capacidad (lineal, MLP de 8 y 16 dimensiones, Transformer de 32 y versiones last32/last64 con proyección fija de 64 dimensiones del estado oculto final).
- Ablaciones de datos para reproducir el estudio sobre el tamaño del conjunto de entrenamiento (7k, 14k, 18.9k rutas).
- Runtime autocontenido en `code/` con captura de features (`release_features.py`, `release_linear_features.py`, `release_source_capture.py`) y ejecución (`release_runtime.py`, `release_linear.py`).
- Reproducibilidad verificable mediante `MANIFEST.json`, `SHA256SUMS` y `LINEAR_VALIDATION.json` (replay independiente de cada predictor lineal).

## Casos de uso

- Precarga de expertos en sistemas con disco/NVMe y VRAM limitada: los predictores a N = 4 o 16 dan la probabilidad de que cada experto se use en los próximos pasos, permitiendo lanzar transferencias asíncronas antes de que el router real decida, reduciendo el tiempo de espera por carga de datos en modelos MoE como DeepSeek-V3 o Qwen3-30B-A3B.
- Caché de expertos con eviction guiada por predicción: en lugar de estrategias LRU por frecuencia histórica, el próxima-uso predicho por el predictor permite mantener en memoria los expertos con mayor probabilidad en el horizonte inmediato y desalojar el resto, con despliegue en servidores con GPU de VRAM inferior al tamaño total del modelo.
- Planificación de offloading en entornos multi-GPU: los vectores de probabilidad por capa y experto se usan para decidir qué expertos residen en qué dispositivo y anticipar recomputaciones o movimientos entre placas, útil en despliegues con más expertos que espacio computable en una sola GPU.
- Investigación sobre predictibilidad de enrutamiento: el repositorio proporciona el material experimental (datasets de resultados por capa, techo teórico `rho.csv`, memoria de enrutamiento `memory.csv` y puntuaciones de predictores lineales) para reproducir y comparar estrategias de predicción entre modelos MoE de distintas familias.
- Integración en motores de inferencia custom: las interfaces `release_runtime.py` y `release_features.py` permiten acoplar la captura de señales (router score, estados ocultos, atención) a un runtime propio escrito en Python con PyTorch, sin depender de marcos externos.
- Validación de calibración de predictores: `LINEAR_VALIDATION.json` y `EVALUATION.md` definen cada campo held-out y permiten comprobar el rendimiento de un predictor concreto antes de integrarlo en producción, útil como test de regresión en pipelines de CI.
- Entrenamiento de estudiantes destilados ligeros para hardware embebido: los modelos `distill-linear` y `distill-mlp8/mlp16` ofrecen predicciones de menor coste computacional que las variantes Transformer, adecuadas cuando la CPU disponible no permite ejecutar los predictores de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `results/e14_small_models/` con métricas por capa (`rho.csv`), memoria de enrutamiento (`memory.csv`) y puntuaciones de predictores lineales (`linear.csv`) para seis modelos adicionales, y `LINEAR_VALIDATION.json` contiene el replay independiente de cada predictor lineal, pero los valores numéricos concretos no se detallan en la información proporcionada.

## Requisitos de hardware

- Los predictores se ejecutan en CPU junto al modelo MoE congelado, según la documentación del repositorio; no requieren GPU para la predicción en sí, aunque el modelo base sí necesita GPU para su inferencia.
- VRAM para los predictores: no disponible; el runtime declara como dependencias PyTorch y safetensors, y los predictores lineales son de coste reducido, mientras que los Transformer en streaming requieren más memoria.
- GPU recomendadas: no disponibles específicamente para los predictores; el modelo base que se use condiciona el hardware (por ejemplo, DeepSeek-V3-Base es un MoE de gran tamaño que requiere múltiples aceleradores; OLMoE-1B-7B-0125-Instruct cabe en GPU de consumo).
- Cabe en GPU de consumo: no disponible para el modelo base; el repositorio almacena 16.7 GB de predictores en disco, lo que da idea del espacio mínimo de almacenamiento más allá del modelo fuente.
- Opciones de despliegue: runtime propio en `code/` (`release_runtime.py`, `release_linear.py`) con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de predictores de enrutamiento y no un modelo generativo comparable con LLMs MoE de la misma categoría. Los modelos base con los que se asocian (OLMoE-1B-7B, DeepSeek-V3, Qwen3-30B-A3B, etc.) son los objetos sobre los que operan, no alternativas que sustituyan a los predictores. No se han identificado predictores de enrutamiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Los predictores están atados a una revisión concreta de cada modelo fuente: si se carga otra revisión, los estados que leen cambian y la predicción no es válida. Es obligatorio usar la revisión registrada en `config.json` bajo `source_model`.
- No se incluyen pesos de los modelos base ni rutas de decodificación; el repositorio es solo de predictores, pipelines de señales y código de captura.
- Las salidas son probabilidades de inclusión multi-etiqueta, no un softmax; integrarlas como si fueran logits de router produce errores conceptuales.
- No hay métricas de rendimiento publicadas en la información disponible, por lo que el beneficio real en latencia o throughput depende de la integración y del hardware concreto.
- Los idiomas soportados no están declarados en los tags; no se puede asumir cobertura multilingüe de los predictores (aunque el modelo base la tenga).
- No se documentan cuantizaciones, por lo que el tamaño efectivo en memoria y el coste de arranque de los predictores deben medirse directamente sobre el hardware objetivo.
- Los predictores nunca modifican el modelo MoE; no caben esperar efectos en la calidad de generación, solo en la gestión de recursos.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales de licencia: la licencia MIT permite uso comercial, pero el autor no detalla condiciones de atribución más allá de la propia licencia.
- El repo depende de un paper y un blog de carácter reciente; conviene revisar la versión del paper y el estado del código antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaizeDong/moe-routing-predictors
- Paper: https://arxiv.org/abs/2612.13265
- Blog: https://daizedong.github.io/posts/2026/12/moe-routing-predictability/
- Código: https://github.com/DaizeDong/moe-routing-predictability
- Dataset de prompts: https://huggingface.co/datasets/DaizeDong/moe-routing-predictor-prompts
- Modelos base referenciados en el repo: OLMoE-1B-7B-0125-Instruct, DeepSeek-V2-Lite-Chat, DeepSeek-V3-Base, DeepSeek-R1-Zero, Instella-MoE-16B-A3B-SFT, Instella-MoE-16B-A3B-Think, Moonlight-16B-A3B-Instruct, Kimi-Linear-48B-A3B-Instruct, Ling-mini-2.0, gpt-oss-20b, Inkling-2-Mini, Qwen3-30B-A3B-Instruct-2507, Qwen3-30B-A3B-Thinking-2507 (todos disponibles en Hugging Face).
