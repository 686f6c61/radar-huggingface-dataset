# cx-cmu/DeepSeek-V4.1-Flash-prefetchable-routers

## Resumen

DeepSeek-V4.1-Flash-prefetchable-routers es un conjunto de nueve enrutadores de predicción entrenados para el modelo base DeepSeek-V4.1-Flash, un transformer MoE de DeepSeek. No es un modelo generativo completo: el repositorio contiene únicamente los pesos de los enrutadores (formato `moved-store-router` v1.0 en safetensors) y los resúmenes de evaluación, mientras que los pesos congelados del backbone no se distribuyen aquí. El autor es cx-cmu y la licencia es MIT.

El problema que resuelve es el cuello de botella de memoria en la inferencia de MoE de gran escala. En el esquema `prefetchable-store`, los expertos enrutados (288,9 GB) y las tablas FP8 Engram (202,8 GB) permanecen en SSD, y solo residen en memoria los pesos siempre activos (~6,0 GB en 8 bits), el enrutador de predicción temprana (~0,23–0,55 GB) y una caché de expertos en RAM configurable. Cada enrutador predice la distribución de enrutamiento de la capa L con k capas de antelación, de modo que el motor puede precargar desde SSD los expertos que se van a necesitar.

Es relevante porque permite ejecutar un MoE de cientos de gigabytes con una huella de memoria muy reducida, a cambio de un pequeño incremento de la perplejidad. Los enrutadores se entrenaron sobre 120,0M de tokens en cinco dominios (wiki, web, chat, code, agent) contra el backbone congelado, con 40 capas MoE, 384 expertos enrutados nativos por capa en MXFP4 y K=6 expertos activos por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Enrutadores de predicción (MLP o lineal) sobre un backbone transformer MoE (DeepSeek-V4.1-Flash) |
| Parametros totales | 220,4M–554,0M por enrutador (9 variantes) |
| Parametros activos | No aplica (los enrutadores no son MoE; el backbone usa K=6 expertos activos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados en F16 (matrices 2D) y F32 (vectores `emb_norm` y sesgos); en despliegue se citan variantes en 8 bits (~0,23–0,55 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (contenedor `moved-store-router` v1.0) |

## Arquitectura y entrenamiento

Cada enrutador predice la distribución de enrutamiento de expertos de la capa L con k capas de antelación a partir de la entrada `x = [rmsnorm(emb) * emb_norm.weight, h_prev, h_lag]`, donde `h_prev` es la entrada MoE de la capa L en el token anterior (0 en la posición 0) y `h_lag` es la entrada MoE de la capa L−k en el token actual (`h_lag` se omite para L < k). La proyección es `z = lin(x)` o `z = lin(x) + mlp(x)` con activación gelu_erf en las variantes MLP. El enrutador propio del backbone congelado sigue tomando todas las decisiones finales de enrutamiento: el modo `exact` espera a los fallos de caché para producir salidas idénticas bit a bit, y el modo `fast` omite expertos no cacheados de bajo peso.

Las nueve variantes se entrenaron conjuntamente durante 120,0M de tokens (14.648 pasos sobre wiki, web, chat, code y agent) contra el backbone congelado, usando paralelismo de pipeline zero-bubble de 8 etapas (`train/router_deepseek_v41_pp.py`) y empaquetado con `train/export_routers.py`. El empaquetado usa matrices 2D en F16 y vectores 1D `emb_norm` y sesgos en F32 exacto, con 0 valores no finitos y un error de redondeo relativo máximo en F16 inferior al 0,048%. Hay variantes MLP con h=512 (k=1, 2, 4, 6, 8; 521,9–554,0M parámetros; 1,04–1,11 GB) y variantes lineales (k=2, 4, 6, 8; 220,4–232,2M parámetros; 0,44–0,46 GB).

## Capacidades

- Predicción temprana de enrutamiento de expertos MoE con antelación de 1 a 8 capas.
- Precarga de expertos desde SSD a RAM y caché para reducir fallos de caché en inferencia MoE.
- Dos modos de operación: `exact` (salidas bit a bit idénticas al backbone) y `fast` (omite expertos no cacheados de bajo peso).
- Variantes con distinto compromiso entre precisión de predicción y huella de memoria (MLP h=512 frente a lineal).
- Soporte de caché LRU acotada por capacidad (por ejemplo, topes de 64 o 32 expertos).
- Integración con el motor `prefetchable-store-engine` para entrenamiento, exportación y simulación.
- No genera texto ni realiza tareas cognitivas: es un componente auxiliar de infraestructura de inferencia.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash en servidores con poca RAM: los expertos permanecen en SSD y el enrutador predice qué precargar, permitiendo servir el modelo con una fracción de la memoria que exigiría tener todos los pesos residentes.
- Reducción de latencia por fallo de caché en producción: con `mlp_k8_h512` y régimen `(16, 15, none)` se obtiene un ΔNLL medio de +0,0016 con 2,72 lecturas por capa y 2.046 MB/token de NVMe, frente a 4,32 lecturas y 3.252 MB/token del régimen base.
- Entornos con presupuesto de memoria acotado: el régimen `(12, 15, 64)` limita la caché LRU a unos 43,1 GB con ΔNLL de +0,0034, adecuado para nodos con RAM limitada.
- Investigación sobre enrutamiento MoE: los enrutadores y sus resúmenes de evaluación permiten estudiar la predecibilidad del enrutamiento entre capas y tokens sin reentrenar el backbone.
- Simulación y planificación de capacidad: el simulador calibrado para Apple Silicon (`results/mac_sim_results.json`) permite estimar lecturas de NVMe y residentes antes de desplegar.
- Prototipado en estaciones de trabajo: las variantes lineales (0,44–0,46 GB) permiten experimentar con el esquema de precarga con una huella mínima antes de pasar a las MLP.
- Ajuste fino del compromiso precisión/memoria: la tabla de nueve variantes permite elegir entre máxima antelación (`mlp_k8_h512`) y mínimo consumo (`linear_k8`) según el hardware disponible.

## Benchmarks y rendimiento

Métricas de acierto del enrutador sobre una partición retenida de 64 ventanas × 5 dominios:

| Variante | Forma | Lag k | Params | Tamano (GB) | r@6 | r@10 | r@12 | r@16 | w@12 | w@16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mlp_k1_h512 | MLP h=512 | 1 | 554,0M | 1,11 | 0,7530 | 0,8806 | 0,9076 | 0,9384 | 0,9393 | 0,9601 |
| mlp_k2_h512 | MLP h=512 | 2 | 549,4M | 1,10 | 0,7278 | 0,8563 | 0,8855 | 0,9200 | 0,9229 | 0,9468 |
| mlp_k4_h512 | MLP h=512 | 4 | 540,3M | 1,08 | 0,7007 | 0,8293 | 0,8603 | 0,8985 | 0,9040 | 0,9310 |
| mlp_k6_h512 | MLP h=512 | 6 | 531,1M | 1,06 | 0,6825 | 0,8108 | 0,8429 | 0,8831 | 0,8903 | 0,9193 |
| mlp_k8_h512 | MLP h=512 | 8 | 521,9M | 1,04 | 0,6712 | 0,7991 | 0,8318 | 0,8733 | 0,8813 | 0,9116 |
| linear_k2 | Lineal | 2 | 232,2M | 0,46 | 0,7164 | 0,8451 | 0,8753 | 0,9116 | 0,9156 | 0,9410 |
| linear_k4 | Lineal | 4 | 228,3M | 0,46 | 0,6888 | 0,8176 | 0,8495 | 0,8893 | 0,8959 | 0,9244 |
| linear_k6 | Lineal | 6 | 224,4M | 0,45 | 0,6696 | 0,7980 | 0,8310 | 0,8729 | 0,8811 | 0,9117 |
| linear_k8 | Lineal | 8 | 220,4M | 0,44 | 0,6567 | 0,7848 | 0,8184 | 0,8617 | 0,8708 | 0,9028 |

Líneas base sin parámetros en la misma partición: `transplant_k1` y `transplant_k8` obtienen r@12 de 0,7950 y 0,4927 y r@16 de 0,8296 y 0,5358; `prevtok` obtiene r@12 de 0,4570 y r@16 de 0,4930.

Evaluación en bucle cerrado (media de 5 dominios frente al backbone exacto; NLL exacto de referencia: wiki 1,2653, web 2,0971, chat 1,5129, code 0,6089, agent 1,2140):

| Régimen | Variante | (m, W, cap) | ΔNLL medio | Masa | Lecturas/capa | NVMe MB/token | Expertos residentes |
|---|---|---|---|---|---:|---:|---:|---:|
| Base (m=10, W=3) | mlp_k1_h512 | (10, 3, none) | −0,0008 | 94,04% | 4,32 | 3.252 | 998 |
| Base (m=10, W=3) | mlp_k8_h512 | (10, 3, none) | +0,0077 | 89,60% | 4,14 | 3.117 | 976 |
| Casi sin pérdida, lag 8 | mlp_k8_h512 | (16, 15, none) | +0,0016 | 96,14% | 2,72 | 2.046 | 3.275 (60,2 GB) |
| LRU acotada ~43 GB | mlp_k8_h512 | (12, 15, 64) | +0,0034 | 94,11% | 2,59 | 1.949 | 2.346 (43,1 GB) |
| LRU acotada ~23 GB | mlp_k8_h512 | (12, 7, 32) | +0,0043 | 91,89% | 4,11 | 3.094 | 1.271 (23,3 GB) |

## Requisitos de hardware

- VRAM/RAM para el enrutador: entre 0,44 y 0,46 GB (variantes lineales) y entre 1,04 y 1,11 GB (variantes MLP) en F16; en 8 bits, ~0,23–0,55 GB.
- El backbone no se sirve completo en memoria: los expertos enrutados (288,9 GB) y las tablas FP8 Engram (202,8 GB) residen en SSD, y los pesos siempre activos (~6,0 GB en 8 bits) más la caché de expertos en RAM configurable.
- Caché de expertos residente según régimen: 998 expertos en el régimen base, 3.275 expertos (60,2 GB) en el régimen casi sin pérdida, 2.346 expertos (43,1 GB) con LRU de 64 y 1.271 expertos (23,3 GB) con LRU de 32.
- Almacenamiento: se requiere SSD NVMe con capacidad para los ~491,7 GB de expertos y tablas Engram, y ancho de banda suficiente para 1.949–3.252 MB/token según régimen.
- GPU: no disponible en la información proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Despliegue: motor `prefetchable-store-engine` (repositorio cxcscmu/prefetchable-store-engine); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la información solo aporta lecturas por capa y MB/token de NVMe.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Función | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-prefetchable-routers | Enrutadores de predicción sobre MoE | 220,4–554,0M por enrutador | No disponible | Precarga de expertos desde SSD | MIT |
| DeepSeek-V4.1-Flash (base) | Transformer MoE | No disponible (40 capas, 384 expertos/capa, K=6) | No disponible | Generación y razonamiento | No disponible |
| Línea base `transplant_k1` | Sin parámetros | 0 | No aplica | Predicción por transplante de capa | No aplica |

No se dispone de datos de otros enrutadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del backbone DeepSeek-V4.1-Flash; es inutilizable sin descargar el modelo base por separado.
- Los enrutadores no generan texto: son un componente de infraestructura y no deben evaluarse como modelo de lenguaje.
- La precisión de predicción decae con la antelación: r@12 baja de 0,9076 (k=1) a 0,8318 (k=8) en variantes MLP, y de 0,8753 (k=2) a 0,8184 (k=8) en lineales.
- El modo `fast` omite expertos no cacheados de bajo peso, por lo que no garantiza salidas idénticas al backbone; solo el modo `exact` lo hace, a costa de esperar fallos de caché.
- El rendimiento depende críticamente del ancho de banda del SSD: los regímenes evaluados requieren entre 1.949 y 3.252 MB/token de lectura NVMe.
- El entrenamiento se realizó sobre 120,0M de tokens en cinco dominios; no se documenta cobertura multilingüe ni de dominios fuera de wiki, web, chat, code y agent.
- No se publican datos de sesgo, alucinación ni robustez para este componente.
- La licencia MIT se aplica a los enrutadores; el uso comercial del backbone queda sujeto a la licencia de DeepSeek-V4.1-Flash, no disponible en esta información.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cx-cmu/DeepSeek-V4.1-Flash-prefetchable-routers
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Código, scripts de entrenamiento y simulador: https://github.com/cxcscmu/prefetchable-store-engine
- Resultados del motor: `results/deepseek_v41/README.md` en el repositorio de GitHub
- Resumen de evaluación: `results/router_eval_summary.json`
- Simulación calibrada para Apple Silicon: `results/mac_sim_results.json`
