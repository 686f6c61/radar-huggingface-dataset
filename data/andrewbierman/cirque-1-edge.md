# andrewbierman/cirque-1-edge

## Resumen

Cirque-1 es una familia de modelos ligeros de prediccion de nieve en montana desarrollada por Andrew Bierman. A diferencia de los modelos de lenguaje habituales, se trata de perceptrones multicapa (MLP) de regresion cuantil monotona con arquitectura `14 -> 128 -> 64 -> 32 -> 3`, normalizacion LayerNorm, activacion GELU y cuantiles acumulados con softplus. Los artefactos pesan entre 102 KB y 202 KB, lo que permite inferencia en menos de 5 ms en TypeScript puro sobre Cloudflare Workers.

El modelo se obtiene por destilacion de un ensamble docente de CatBoost y LightGBM con 18 caracteristicas, y se calibra mediante prediccion conforme partida (split-conformal) para ofrecer intervalos de confianza con cobertura nominal del 80%. La ficha de Hugging Face corresponde al identificador `andrewbierman/cirque-1-edge`, que agrupa las variantes `Cirque-1.4-Edge-CONUS` y `Cirque-1.6-Edge-Global` (la model card tambien documenta variantes posteriores de la serie 2.x).

Su relevancia radica en que sustituye a los metodos clasicos de post-procesado estadistico de predicciones numericas de tiempo (NWP) para acumulacion de nieve, con mejoras estadisticamente significativas en CRPS frente a HRRR bruto, EMOS y regresion cuantil lineal, a un coste computacional minimo y desplegable en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de regresion cuantil monotona (`14 -> 128 -> 64 -> 32 -> 3`), LayerNorm + GELU, cuantiles acumulados con softplus |
| Parametros totales | No disponible de forma explicita; el artefacto pesa entre 102 KB y 202 KB segun variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible; los artefactos son JSON de pesos en precision nativa |
| Idiomas soportados | No disponible (modelo numerico/tabular, sin capacidades linguisticas) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | JSON (`cirque-2.1-global.json`, `edge_model_v5.json`, `edge_model_global_v7.json`, `edge_model_v4.json`, `edge_model_global_v6.json`) y libreria PyTorch |

## Arquitectura y entrenamiento

Cirque-1 no es un transformer ni un modelo de lenguaje: es un perceptron multicapa tabular de tres capas ocultas que recibe 14 caracteristicas de entrada y produce 3 cuantiles de acumulacion de nieve. La monotonicidad de los cuantiles se garantiza mediante una parametrizacion acumulada con softplus, de modo que los cuantiles predichos son coherentes por construccion. El entrenamiento se realiza por destilacion de conocimiento desde un ensamble docente de CatBoost y LightGBM entrenado sobre 18 caracteristicas, seguido de calibracion con prediccion conforme partida para ajustar la cobertura empirica de los intervalos al 80% nominal.

Los datos de entrenamiento provienen del dataset `cirque-snotel-hrrr-3km`: estaciones SNOTEL del oeste de Estados Unidos combinadas con reanalisis HRRR a 3 km para la variante CONUS, y estaciones GHCN junto con ARCO-ERA5 para la variante global. La evaluacion se hace sobre retenciones cronologicas (por ejemplo, 15.933 tormentas en 176 dias para CONUS 2024-25, y 2.233 filas de 65 estaciones para global 2024-25) con tests Diebold-Mariano agrupados por fecha (Harvey-Leybourne-Newbold) para comparar frente a lineas base.

## Capacidades

- Prediccion de acumulacion de nieve en montana a horizontes de 24 h, 48 h y 72 h.
- Regresion cuantil con intervalos calibrados (cobertura nominal del 80%).
- Post-procesado estadistico de salidas NWP (HRRR, ERA5) frente a metodos clasicos como EMOS o regresion cuantil lineal.
- Inferencia en el borde en TypeScript puro con latencia inferior a 5 ms por peticion.
- Ejecucion en Cloudflare Workers sin dependencias nativas ni GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico especializado.

## Casos de uso

- Prediccion operativa de nieve en estaciones de montana: el modelo transforma variables NWP en cuantiles de acumulacion con intervalos calibrados, util para boletines de avalanchas y planificacion de accesos a pistas.
- Post-procesado en tiempo real de HRRR en el borde: al ejecutarse en Cloudflare Workers con menos de 5 ms de latencia, puede servir predicciones por estacion a peticiones HTTP sin infraestructura GPU.
- Gestion de carreteras de montana: los cuantiles al 80% permiten decidir umbrales de cierre o despliegue de quitanieves con una medida explicita de incertidumbre.
- Integracion en aplicaciones moviles o web de meteorologia de montana: el artefacto de 102-202 KB cabe en un bundle y se ejecuta en cliente sin backend dedicado.
- Investigacion en post-procesado estadistico: la comparativa frente a EMOS y regresion cuantil lineal con tests Diebold-Mariano sirve como referencia reproducible para nuevos metodos.
- Sistemas de alerta temprana en zonas remotas: al no requerir GPU ni servicios pesados, puede desplegarse en nodos de computo limitado junto a sensores SNOTEL.
- Evaluacion de riesgo de aludes o acumulacion en cuencas hidrologicas: los horizontes de 24-72 h y la cobertura del 80% permiten alimentar modelos hidrologicos aguas abajo con incertidumbre cuantificada.

## Benchmarks y rendimiento

Retencion cronologica CONUS 2024-25 (15.933 tormentas, 176 dias):

| Modelo | CRPS (cm) [IC 95%] | MAE (cm) | Cobertura 80% | Brier 12" | DM vs. Cirque-1.4 |
|---|---:|---:|---:|---:|---|
| Raw HRRR 10:1 | 5.63 [5.20, 6.02] | 6.98 | 19.8% | 0.0597 | DM = -18.48, p = 5.58e-43 |
| HRRR ASNOW | 5.61 [5.22, 6.04] | 6.98 | 19.8% | 0.0558 | DM = -20.57, p = 1.41e-48 |
| HRRR Kuchera | 5.47 [5.11, 5.86] | 6.80 | 20.8% | 0.0543 | DM = -19.29, p = 3.57e-45 |
| Climatology | 3.38 [3.15, 3.62] | 5.24 | 93.1% | 0.0265 | DM = -12.12, p = 6.03e-25 |
| EMOS (Censored-Normal) | 2.79 [2.64, 2.93] | 4.33 | 85.8% | 0.0228 | DM = -10.88, p = 2.20e-21 |
| Linear Quantile Reg. | 2.66 [2.52, 2.81] | 4.23 | 80.4% | 0.0223 | DM = -6.32, p = 2.06e-09 |
| Cirque-1.4-Edge-CONUS | 2.61 [2.46, 2.75] | 4.13 | 80.8% | 0.0214 | Referencia |

Retencion global multi-horizonte 2024-25 (2.233 filas, 65 estaciones):

| Modelo | CRPS (cm) | MAE (cm) | Cobertura 80% | p vs. Cirque-1.6 |
|---|---:|---:|---:|---|
| Raw ERA5 | 7.16 | No disponible | No disponible | 3.48e-22 |
| EMOS | 4.85 | No disponible | No disponible | 2.08e-07 |
| Linear Quantile Reg. | 4.59 | No disponible | No disponible | 3.53e-05 |
| Cirque-1.6-Edge-Global | 4.18 | 6.07 | 80.7% | Referencia |

Desglose por horizonte de Cirque-1.6-Edge-Global: 24 h con 3.46 cm CRPS y 79.5% de cobertura; 48 h con 4.61 cm y 81.2%; 72 h con 4.94 cm y 82.3%.

Variantes posteriores documentadas en la model card:

| Modelo | Artefacto | Tamano | Dominio | CRPS holdout | MAE | Cobertura 80% |
|---|---|---:|---|---:|---:|---:|
| Cirque-2.1-Edge-Global | `cirque-2.1-global.json` | 102 KB | Global (227 GHCN + ARCO-ERA5, 24/48/72 h) | 3.36 cm [3.15, 3.58] | 5.05 cm | 81.7% |
| Cirque-2.0-Edge-CONUS | `edge_model_v5.json` | 202.09 KB | Oeste de EE. UU. (506 SNOTEL, 2025-26) | 2.71 cm [2.51, 2.90] | 4.31 cm | 80.6% |
| Cirque-2.0-Edge-Global | `edge_model_global_v7.json` | 132.14 KB | Global (65 GHCN, 24/48/72 h) | 4.15 cm | 6.07 cm | 80.6% |

## Requisitos de hardware

- Inferencia en CPU en cualquier entorno capaz de ejecutar TypeScript o Python: el modelo pesa 102-202 KB en JSON y la latencia declarada es inferior a 5 ms en Cloudflare Workers.
- No requiere GPU; cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) pero no la aprovecha.
- Despliegue en Cloudflare Workers como opcion principal; tambien puede cargarse en Python con PyTorch o portarse a cualquier runtime que lea JSON.
- Throughput estimado: no disponible de forma explicita, aunque la latencia sub-5 ms por peticion permite miles de peticiones por segundo por instancia en el borde.
- No se recomienda vLLM, llama.cpp, Ollama ni TGI: son runtimes para modelos de lenguaje y no aplican a este artefacto tabular.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento (CRPS CONUS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cirque-1.4-Edge-CONUS | MLP cuantil destilado | 171.14 KB | No aplica | 2.61 cm | GPL-3.0-or-later | Hugging Face, GitHub |
| EMOS (Censored-Normal) | Post-procesado estadistico | No aplica | No aplica | 2.79 cm | Depende de implementacion | Metodo clasico |
| Linear Quantile Reg. | Regresion cuantil lineal | No aplica | No aplica | 2.66 cm | Depende de implementacion | Metodo clasico |
| Raw HRRR Kuchera | Salida NWP | No aplica | No aplica | 5.47 cm | Datos publicos NOAA | Publico |
| Climatology | Baseline estadistico | No aplica | No aplica | 3.38 cm | No aplica | Publico |

Frente a los metodos clasicos de post-procesado, Cirque-1.4 reduce el CRPS en 0.05 cm respecto a la regresion cuantil lineal y 0.18 cm respecto a EMOS, con tests Diebold-Mariano significativos (p = 2.06e-09 y p = 2.20e-21). Frente a la salida NWP bruta, la mejora es de mas del 50% en CRPS.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice acumulacion de nieve; no es un modelo de lenguaje ni un modelo meteorologico general.
- La variante CONUS esta entrenada con estaciones SNOTEL del oeste de Estados Unidos; extrapolar a otras regiones o a estaciones fuera de la distribucion de entrenamiento puede degradar la calibracion.
- La cobertura del 80% es nominal y depende de la prediccion conforme; cambios en la distribucion de datos (nuevos sensores, cambios en HRRR) pueden romper la garantia.
- La licencia GPL-3.0-or-later es copyleft: si se integra en un producto distribuido, puede obligar a liberar el codigo derivado. Revisar compatibilidad antes de uso comercial cerrado.
- El modelo depende de caracteristicas de entrada generadas por HRRR o ERA5; errores o cambios en esos campos afectan directamente a la prediccion.
- No hay informacion publicada sobre sesgos por altitud, tipo de precipitacion o regimenes de nieve extrema mas alla de los benchmarks reportados.
- El identificador `andrewbierman/cirque-1-edge` tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y soporte es minimo.
- La model card mezcla variantes 1.x y 2.x bajo el mismo identificador, lo que puede generar confusion sobre que artefacto corresponde a cada version.

## Enlaces

- Hugging Face: https://huggingface.co/andrewbierman/cirque-1-edge
- Repositorio GitHub: https://github.com/andrew-bierman/cirque
- White paper: https://cirque.ski/research
- Dataset: `cirque-snotel-hrrr-3km` (referenciado en la model card; no se proporciona URL directa)
