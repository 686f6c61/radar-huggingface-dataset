# Nafty/kl-voi-probes

## Resumen

`kl-voi-probes` es un repositorio de artefactos de investigación publicado por el autor Nafty que contiene sondas (probes) de detención temprana basadas en KL-VOI (Value of Information) entrenadas de forma autosupervisada para modelos de razonamiento congelados y modelos de profundidad en bucle. No es un modelo generativo en sí, sino un conjunto de pesos auxiliares (probes lineales y cabezas MLP) que se acoplan a modelos base como `Qwen/Qwen3.5-4B` y `tomg-group-umd/huginn-0125` para decidir cuándo detener el cómputo durante la inferencia.

El problema que resuelve es el coste de test-time compute en modelos de razonamiento: en lugar de generar siempre la cadena de pensamiento completa, las sondas estiman el valor marginal de información de continuar y permiten una salida temprana. Según la model card, en un benchmark en vivo sobre una RTX 5060 Ti con `Qwen3.5-4B` se reporta una aceleración de 2,00x en tiempo de reloj con una precisión macro de 67,1% frente a 65,8% del modelo sin sonda, usando un único umbral `tau = 0.3485`.

El repositorio es relevante ahora porque propone una vía práctica de ahorro de cómputo en inferencia sin reentrenar el modelo base, con licencia MIT y artefactos muy pequeños (desde 308 KB hasta 21,67 MB), lo que facilita su integración en pipelines existentes de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de detención: regresión ridge lineal sobre estados ocultos EMA de 32 tokens y cabeza MLP de detención vertical (5,4 M de parámetros) |
| Parametros totales | No es un modelo base; los artefactos van de 308 KB a 21,67 MB. La cabeza MLP de Huginn tiene 5,4 M de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se aplica) |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en `.pt` de PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El repositorio incluye cuatro artefactos. `qwen35_ema_klvoi_final.pt` (308 KB) es una sonda de regresión ridge lineal entrenada sobre estados ocultos con media móvil exponencial (EMA) de 32 tokens de las capas L16, L20, L24 y L28 de `Qwen/Qwen3.5-4B`, más la velocidad de la capa L24. `qwen35_cot_klvoi_probes.pt` (1,87 MB) contiene sondas de ablación de una sola capa y de objetivo sobre el mismo modelo base. `huginn_klvoi_head.pt` (21,67 MB) es una cabeza MLP de detención vertical de 5,4 M de parámetros para el modelo congelado `tomg-group-umd/huginn-0125`, entrenada durante 7 minutos sobre FineWeb en bruto y que lee directamente `[RMSNorm(z), RMSNorm(dz)]`. `huginn_marginal_klvoi_head.pt` (21,67 MB) es una cabeza de ablación KL-VOI marginal miope de un paso para `Huginn-3.5B`.

El entrenamiento es autosupervisado: las sondas aprenden a predecir el valor marginal de información de continuar el cómputo, sin necesidad de etiquetas de razonamiento humano. La innovación técnica destacable es el uso de KL-VOI como criterio de parada aplicable tanto a modelos de razonamiento con cadena de pensamiento como a modelos de profundidad en bucle (looped-depth), lo que permite detención temprana adaptativa por instancia en lugar de un presupuesto fijo de tokens o iteraciones.

## Capacidades

- Estimación del valor marginal de información (KL-VOI) para decidir cuándo detener la generación en modelos de razonamiento.
- Detención temprana (early-exit) en modelos de profundidad en bucle como Huginn mediante una cabeza MLP vertical que lee estados normalizados y su derivada.
- Aplicación sobre modelos base congelados: no requiere reentrenar el modelo generativo, solo cargar la sonda.
- Sondas de ablación por capa y por objetivo para analizar qué capas aportan más señal de detención.
- Uso con umbral único configurable (`tau = 0.3485` en el benchmark reportado).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni multilingüismo propias; estas dependen del modelo base sobre el que se acoplan las sondas.

## Casos de uso

- Aceleración de inferencia en modelos de razonamiento: acoplar `qwen35_ema_klvoi_final.pt` a `Qwen3.5-4B` para salir antes en consultas cuya cadena de pensamiento ya no aporta información marginal, con la aceleración reportada de 2,00x en RTX 5060 Ti.
- Despliegue en GPU de consumo: el benchmark en vivo se realizó en una RTX 5060 Ti, lo que muestra que el esquema es viable en hardware de gama media sin infraestructura dedicada.
- Investigación sobre test-time compute: usar las sondas de ablación `qwen35_cot_klvoi_probes.pt` para estudiar qué capas (L16, L20, L24, L28) concentran la señal de parada y comparar estrategias de detención.
- Optimización de modelos de profundidad en bucle: cargar `huginn_klvoi_head.pt` sobre `tomg-group-umd/huginn-0125` para decidir el número de iteraciones de profundidad por instancia en lugar de fijar un presupuesto constante.
- Análisis de coste-calidad en producción: calibrar el umbral `tau` para ajustar el compromiso entre latencia y precisión macro (67,1% frente a 65,8% en el benchmark reportado).
- Reproducción de experimentos: el repositorio enlaza los logs JSON en bruto y el código, lo que permite reproducir el benchmark y adaptar las sondas a otros modelos base con capas y estados ocultos compatibles.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Modelo base | `Qwen/Qwen3.5-4B` con `qwen35_ema_klvoi_final.pt` |
| Hardware | RTX 5060 Ti |
| Aceleracion en tiempo de reloj | 2,00x |
| Precision macro con sonda | 67,1% |
| Precision macro sin sonda | 65,8% |
| Umbral usado | `tau = 0.3485` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; las sondas ocupan entre 308 KB y 21,67 MB y el requisito dominante es el del modelo base (`Qwen3.5-4B` o `Huginn-3.5B`).
- GPU recomendadas: el benchmark reportado se ejecutó en una RTX 5060 Ti; no se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, según el benchmark en RTX 5060 Ti con `Qwen3.5-4B`.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub` (`hf_hub_download` y `torch.load`), según el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,00x de aceleración en tiempo de reloj en el benchmark reportado; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo y no se han encontrado en la información proporcionada alternativas comparables de sondas de detención KL-VOI para modelos de razonamiento o de profundidad en bucle.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo base compatible (`Qwen/Qwen3.5-4B` o `tomg-group-umd/huginn-0125`) las sondas no tienen utilidad.
- Los artefactos están entrenados para capas y arquitecturas concretas (L16, L20, L24, L28 de Qwen3.5-4B; estados `z` y `dz` de Huginn); no se garantiza su transferencia a otros modelos.
- La precisión reportada (67,1% macro) es baja en términos absolutos; el beneficio principal es la reducción de cómputo, no una mejora sustancial de calidad.
- El umbral `tau = 0.3485` está calibrado para el benchmark reportado; cambiarlo puede alterar el compromiso latencia-precisión.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación propios, ya que dependen del modelo base.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni idiomas; se trata de un artefacto de investigación reciente y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Nafty/kl-voi-probes
- Writeup del autor: https://nafty.is-a.dev/posts/kl-voi/
- Código y logs JSON: https://github.com/Nominy/kl-voi-halting
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Huginn: https://huggingface.co/tomg-group-umd/huginn-0125
