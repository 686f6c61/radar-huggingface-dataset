# andrewbierman/cirque-1-edge

## Resumen

Cirque-1 es una familia de modelos ligeros de predicción probabilística de nieve desarrollada por andrewbierman, orientada a la predicción de acumulación de nieve en estaciones de montaña. A diferencia de los grandes modelos de lenguaje, se trata de perceptrones multicapa (MLP) de regresión cuantílica monótona con una arquitectura muy compacta (`14 -> 128 -> 64 -> 32 -> 3`), destilados desde un ensemble profesor de CatBoost y LightGBM de 18 características y calibrados mediante predicción conformal por partición (split-conformal).

La familia incluye dos variantes: `Cirque-1.4-Edge-CONUS`, entrenada para el oeste de Estados Unidos con 486 estaciones SNOTEL y horizonte de 24 horas, y `Cirque-1.6-Edge-Global`, entrenada a escala global con 65 estaciones GHCN y horizontes de 24, 48 y 72 horas. Ambos artefactos pesan menos de 200 KB y están diseñados para inferencia en el edge en TypeScript puro en menos de 5 ms, lo que permite desplegarlos en entornos como Cloudflare Workers.

El modelo resuelve el problema de la predicción de nieve con incertidumbre calibrada: los modelos numéricos de predicción meteorológica (NWP) como HRRR o ERA5 ofrecen predicciones deterministas con cobertura de intervalos muy baja (en torno al 20 %), mientras que Cirque-1 proporciona cuantiles calibrados con una cobertura del 80 % y mejoras estadísticamente significativas en CRPS frente a todos los baselines. Es relevante para aplicaciones de nieve y montaña que requieren predicciones rápidas, ligeras y con incertidumbre cuantificada en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de regresión cuantílica monótona (`14 -> 128 -> 64 -> 32 -> 3`), LayerNorm + GELU, cuantiles acumulativos con softplus |
| Parametros totales | no disponible (artefacto de 171,14 KB en CONUS y 122,14 KB en Global) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada de 14 características) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye como JSON, no como pesos cuantizados) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | JSON (`edge_model_v4.json`, `edge_model_global_v6.json`); librería PyTorch |

## Arquitectura y entrenamiento

Cirque-1 es un MLP de tres capas ocultas (128, 64 y 32 unidades) con LayerNorm y activación GELU, que produce tres cuantiles acumulativos mediante una transformación softplus monótona. La monotonicidad garantiza que los cuantiles predichos no se crucen, una propiedad esencial en regresión cuantílica. El modelo se destila desde un ensemble profesor compuesto por CatBoost y LightGBM entrenado sobre 18 características, y se calibra con predicción conformal por partición para obtener intervalos con cobertura nominal.

Los datos de entrenamiento provienen del dataset `cirque-snotel-hrrr-3km` para la variante CONUS (486 estaciones SNOTEL, horizonte de 24 horas) y de estaciones GHCN para la variante global (65 estaciones, horizontes de 24, 48 y 72 horas). La evaluación se realiza sobre un holdout cronológico 2024-25 con 15.933 tormentas y 176 días para CONUS, y 2.233 filas con 65 estaciones para la variante global. La innovación principal es la combinación de destilación desde un ensemble de gradient boosting hacia un MLP ultraligero, calibración conformal y despliegue en TypeScript puro en el edge, con latencia inferior a 5 ms.

## Capacidades

- Predicción probabilística de acumulación de nieve mediante tres cuantiles calibrados.
- Predicción a 24 horas en la variante CONUS y a 24, 48 y 72 horas en la variante global.
- Cuantificación de incertidumbre con cobertura de intervalos calibrada (en torno al 80 %).
- Inferencia ultraligera en el edge en TypeScript puro, con latencia inferior a 5 ms.
- Entrada tabular de 14 características derivadas de datos NWP y observaciones de estaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Predicción de nieve en estaciones de montaña: el modelo genera cuantiles de acumulación a 24 horas para estaciones SNOTEL del oeste de Estados Unidos, permitiendo a los operadores de estaciones de esquí anticipar acumulaciones con intervalos de incertidumbre calibrados.
- Avisos meteorológicos en el edge: al ejecutarse en Cloudflare Workers con latencia inferior a 5 ms, puede servir predicciones de nieve bajo demanda desde una API distribuida sin infraestructura de GPU.
- Aplicaciones móviles de montaña: el artefacto de 122-171 KB cabe en el cliente y permite calcular predicciones localmente sin llamadas a servidor, reduciendo coste y latencia.
- Planificación de operaciones de quitanieves: los cuantiles calibrados permiten estimar escenarios pesimistas y optimistas de acumulación para dimensionar recursos en carreteras de montaña.
- Investigación meteorológica: sirve como baseline ligero de post-procesamiento estadístico frente a EMOS o regresión cuantílica lineal, con mejor CRPS documentado.
- Predicción global multi-horizonte: la variante global cubre 65 estaciones GHCN con horizontes de 24, 48 y 72 horas, útil para agregadores de datos meteorológicos internacionales.
- Integración en pipelines de datos: al ser un JSON con pesos, puede cargarse en entornos serverless y ejecutarse junto a ingestas de datos NWP para generar predicciones en tiempo casi real.

## Benchmarks y rendimiento

Holdout cronológico CONUS (2024-25, 15.933 tormentas, 176 días):

| Modelo | CRPS (cm) [IC 95%] | MAE (cm) | Cobertura 80% | Brier 12" | DM vs. Cirque-1.4 |
|---|---:|---:|---:|---:|---|
| Raw HRRR 10:1 | 5,63 [5,20, 6,02] | 6,98 | 19,8% | 0,0597 | DM = -18,48, p = 5,58e-43 |
| HRRR ASNOW | 5,61 [5,22, 6,04] | 6,98 | 19,8% | 0,0558 | DM = -20,57, p = 1,41e-48 |
| HRRR Kuchera | 5,47 [5,11, 5,86] | 6,80 | 20,8% | 0,0543 | DM = -19,29, p = 3,57e-45 |
| Climatology | 3,38 [3,15, 3,62] | 5,24 | 93,1% | 0,0265 | DM = -12,12, p = 6,03e-25 |
| EMOS (Censored-Normal) | 2,79 [2,64, 2,93] | 4,33 | 85,8% | 0,0228 | DM = -10,88, p = 2,20e-21 |
| Linear Quantile Reg. | 2,66 [2,52, 2,81] | 4,23 | 80,4% | 0,0223 | DM = -6,32, p = 2,06e-09 |
| Cirque-1.4-Edge-CONUS | 2,61 [2,46, 2,75] | 4,13 | 80,8% | 0,0214 | Referencia |

Holdout global multi-horizonte (2024-25, 2.233 filas, 65 estaciones):

| Modelo | CRPS (cm) | MAE (cm) | Cobertura 80% | p vs. Cirque-1.6 |
|---|---:|---:|---:|---|
| Raw ERA5 | 7,16 | no disponible | no disponible | p = 3,48e-22 |
| EMOS | 4,85 | no disponible | no disponible | p = 2,08e-07 |
| Linear Quantile Reg. | 4,59 | no disponible | no disponible | p = 3,53e-05 |
| Cirque-1.6-Edge-Global | 4,18 | 6,07 | 80,7% | Referencia |

Desglose por horizonte de Cirque-1.6: 24 h 3,46 cm (cobertura 79,5 %), 48 h 4,61 cm (81,2 %), 72 h 4,94 cm (82,3 %).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un MLP tabular de menos de 200 KB que puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; la inferencia está diseñada para TypeScript puro en el edge.
- Cabe en cualquier GPU consumer y en entornos serverless sin acelerador.
- Opciones de despliegue: Cloudflare Workers (diseño objetivo), cualquier runtime de JavaScript/TypeScript, y PyTorch para la versión de referencia.
- Latencia: inferior a 5 ms en inferencia TypeScript pura en el edge (dato declarado por el autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CRPS CONUS (cm) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Cirque-1.4-Edge-CONUS | MLP cuantílico destilado | no disponible (< 200 KB) | no aplica | 2,61 | GPL-3.0-or-later | Hugging Face |
| EMOS (Censored-Normal) | Post-procesamiento estadístico | no aplica | no aplica | 2,79 | no disponible | Método publicado |
| Linear Quantile Reg. | Regresión cuantílica lineal | no aplica | no aplica | 2,66 | no disponible | Método publicado |
| Raw HRRR Kuchera | NWP determinista | no aplica | no aplica | 5,47 | no disponible | Servicio NOAA |

## Limitaciones y advertencias

- Modelo específico de predicción de nieve: no es un modelo de lenguaje y no sirve para tareas de texto, código o razonamiento general.
- La variante CONUS está entrenada para el oeste de Estados Unidos (486 estaciones SNOTEL); su uso fuera de esa región no está validado.
- La variante global cubre solo 65 estaciones GHCN, por lo que la cobertura geográfica es limitada.
- La cobertura del 80 % es nominal; en condiciones extremas o fuera de distribución puede degradarse.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones mal calibradas fuera del dominio de entrenamiento.
- Licencia GPL-3.0-or-later: el uso comercial requiere cumplir las obligaciones de copyleft de la GPL, lo que puede condicionar la integración en productos propietarios.
- El artefacto se distribuye como JSON, no como safetensors ni GGUF; requiere el cargador o la implementación compatible del autor.
- No se han publicado datos de sesgos, idiomas ni rendimiento fuera de los holdouts documentados.

## Enlaces

- Hugging Face: https://huggingface.co/andrewbierman/cirque-1-edge
- Repositorio GitHub: https://github.com/andrew-bierman/cirque
- White paper: https://cirque.ski/research
