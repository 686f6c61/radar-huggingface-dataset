# DaizeDong/moe-routing-predictors

## Resumen

MoE Routing Predictors es un conjunto de 551 predictores de enrutamiento de expertos entrenados por Daize Dong (AMD), Ximeng Sun, Shwai He, Huanwei Di, Ang Li, Hongyi Wang y Jiang Liu, en colaboración con Rutgers University y University of Maryland. No es un modelo de lenguaje generativo, sino un artefacto auxiliar que se ejecuta junto a modelos Mixture-of-Experts (MoE) congelados para anticipar qué expertos serán seleccionados en pasos de decodificación futuros. El trabajo se documenta en el artículo "How Predictable Is Expert Routing in MoE Models?".

El problema que resuelve es el coste de memoria y latencia en la inferencia de modelos MoE: en cada capa MoE y para cada token, el router selecciona k de E expertos, lo que obliga a cargar pesos de forma dinámica. Si se puede predecir con antelación qué expertos se van a activar, es posible precargarlos (prefetching), cachearlos o planificar su offloading con mayor eficacia. Cada predictor lee el estado computado hasta el paso t y devuelve, para cada capa y experto, la probabilidad de inclusión en el paso t+N (donde N es el "lead" o adelanto).

Los predictores no modifican el modelo MoE y se ejecutan en CPU junto a él, con dependencias mínimas (PyTorch y safetensors). El repositorio cubre 13 modelos base distintos, desde OLMoE-1B-7B hasta DeepSeek-V3-Base, Kimi-Linear-48B-A3B o Qwen3-30B-A3B, lo que lo convierte en una infraestructura transversal para investigación en eficiencia de inferencia MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores auxiliares sobre modelos MoE congelados: regresión ridge (linear-stack), MLP en streaming, Transformer en streaming, Transformer con búsqueda de arquitectura y estudiantes destilados |
| Parametros totales | No disponible (551 predictores individuales; tamaño del repo 16,7 GB) |
| Parametros activos | No aplica (no es un modelo MoE generativo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los predictores se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (los predictores operan sobre señales internas, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + model.safetensors por predictor; parameters.safetensors para los pipelines lineales) |

## Arquitectura y entrenamiento

El repositorio contiene varios tipos de predictor. El `linear-stack` aplica regresión ridge sobre todas las familias de señales (historial, puntuación del router, transición, estado oculto, siguiente token y atención) para producir probabilidades de inclusión multi-etiqueta, no un softmax. El `nonlinear-scale-full-mlp` es un MLP en streaming que consume el estado actual y una ventana de enrutamiento reciente. El `nonlinear-scale-full-tf1` es un Transformer en streaming con una capa que atiende sobre el historial de estados ocultos y su enrutamiento. El `arch-v1` es un Transformer cuya arquitectura (capas de entrada, longitud de ventana y distribución del siguiente token) se busca por modelo y lead. Los estudiantes destilados (`distill-linear`, `distill-mlp8`, `distill-mlp16`, `distill-tf32`, `distill-last32`, `distill-last64`) usan rutas pasadas con medias móviles y, en los dos últimos, una proyección fija de 64 dimensiones del estado oculto final.

El entrenamiento se realizó sobre el dataset `DaizeDong/moe-routing-predictor-prompts`, con ablaciones de datos que van de 7k a 18,9k rutas de decodificación (`data-curve-7k`, `14k`, `max`, `native`, `equal`). Según el artículo, el mejor predictor es el Transformer con búsqueda en N=1, el mejor entre MLP y Transformer en streaming en N=2 y N=4, y el predictor lineal en N=16. El `config.json` de cada predictor marca con el rol `best` el predictor neuronal seleccionado para cada lead. Cada predictor está ligado a una revisión concreta del modelo fuente (campo `source_model`), porque otra revisión altera los estados que lee.

## Capacidades

- Predicción de enrutamiento de expertos a distintos horizontes (lead N=1, 2, 4 y 16 según el modelo fuente).
- Salida de probabilidades de inclusión multi-etiqueta por capa MoE y por experto, aptas para umbralizar y planificar precarga.
- Soporte de prefetching de expertos: anticipar qué pesos cargar antes de que el router los seleccione.
- Soporte de caching de expertos: decidir qué expertos mantener en memoria rápida según su probabilidad predicha.
- Soporte de offloading planificado: ordenar transferencias entre CPU/GPU con antelación.
- Ejecución en CPU junto al modelo MoE congelado, sin modificar sus pesos ni su grafo.
- Cobertura de 13 modelos base, incluidos DeepSeek-V3-Base, DeepSeek-R1-Zero, Kimi-Linear-48B-A3B, gpt-oss-20b, Qwen3-30B-A3B (Instruct y Thinking) y OLMoE-1B-7B.
- Incluye pipelines lineales completos que transforman señales crudas en entradas de los predictores `linear-stack`.
- No incluye capacidades generativas, de visión, audio ni tool calling: es infraestructura de inferencia.

## Casos de uso

- Servicio de inferencia MoE con memoria limitada: usar el predictor en N=1 o N=2 para precargar expertos antes de que el router los active, reduciendo bloqueos por carga de pesos en GPUs con VRAM ajustada.
- Caché jerárquica de expertos: mantener en HBM los expertos con mayor probabilidad predicha y relegar a memoria host los de baja probabilidad, usando las probabilidades multi-etiqueta del predictor lineal para priorizar.
- Offloading planificado en modelos grandes: en DeepSeek-V3-Base o Kimi-Linear-48B-A3B, emplear el lead N=16 del predictor lineal para organizar transferencias por adelantado y solapar cómputo con comunicación.
- Investigación en eficiencia de inferencia: comparar los cuatro tipos de predictor (lineal, MLP, Transformer, Transformer con búsqueda) sobre el mismo modelo para estudiar el techo de predictibilidad por capa.
- Análisis de comportamiento del router: usar las probabilidades por capa y experto para caracterizar la estabilidad del enrutamiento en modelos como OLMoE o Ling-mini-2.0.
- Validación de infraestructura de serving: integrar los predictores en un runtime de CPU (PyTorch + safetensors) junto a vLLM o un motor propio para medir ganancias reales de latencia y aciertos de prefetch.
- Estudio de destilación de predictores: emplear los estudiantes `distill-*` como referencia de bajo coste frente a los predictores completos en despliegues con presupuesto de cómputo estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `results/e14_small_models/` con `rho.csv` (techo por capa), `memory.csv` (memoria de enrutamiento) y `linear.csv` (puntuaciones del predictor lineal) de seis modelos adicionales, así como `LINEAR_VALIDATION.json` con una réplica independiente de cada predictor lineal, pero no se detallan cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los predictores en sí; el runtime declarado es CPU con PyTorch y safetensors.
- GPU recomendadas: no aplica a los predictores (CPU); el modelo MoE acompañante determina los requisitos (por ejemplo, A100/H100 para DeepSeek-V3-Base, RTX 4090 para modelos pequeños como OLMoE-1B-7B).
- Cabe en consumer GPU: los predictores son ligeros y se ejecutan en CPU; el modelo MoE fuente condiciona si cabe en una GPU de consumo.
- Opciones de despliegue: runtime propio `release_runtime.py` y `release_linear.py` sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas directamente comparables de predictores de enrutamiento MoE publicados con el mismo alcance (551 predictores sobre 13 modelos base).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts; su uso es exclusivamente como componente de infraestructura.
- Cada predictor está ligado a una revisión concreta del modelo fuente (`source_model` en `config.json`); cargar otra revisión invalida las predicciones.
- Las probabilidades son de inclusión multi-etiqueta, no un softmax; un umbral mal calibrado puede provocar prefetch excesivo o insuficiente.
- El rendimiento de predicción decae con el lead: el mejor resultado se obtiene en N=1 y el predictor lineal domina en N=16, lo que limita la anticipación útil en horizontes largos.
- El repositorio no incluye rutas de decodificación, ramas muestreadas ni pesos de los modelos base, por lo que la reproducibilidad completa exige descargar los modelos fuente por separado.
- El tamaño del repo (16,7 GB) y la fragmentación en 551 carpetas complican la gestión de artefactos en producción.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los modelos base (algunos, como gpt-oss-20b o DeepSeek, tienen condiciones propias).
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque los predictores operan sobre señales internas y no sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/DaizeDong/moe-routing-predictors
- Dataset de prompts: https://huggingface.co/datasets/DaizeDong/moe-routing-predictor-prompts
- Blog post: https://daizedong.github.io/posts/2026/12/moe-routing-predictability/
- Código: https://github.com/DaizeDong/moe-routing-predictability
- Modelos base referenciados: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct, https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat, https://huggingface.co/deepseek-ai/DeepSeek-V3-Base, https://huggingface.co/deepseek-ai/DeepSeek-R1-Zero, https://huggingface.co/amd/Instella-MoE-16B-A3B-SFT, https://huggingface.co/amd/Instella-MoE-16B-A3B-Think, https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct, https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct, https://huggingface.co/inclusionAI/Ling-mini-2.0, https://huggingface.co/openai/gpt-oss-20b, https://huggingface.co/thinkingmachines/Inkling-2-Mini, https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507, https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
