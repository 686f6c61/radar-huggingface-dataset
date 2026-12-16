# axiomorph-research/Axiomorph-ChronosBolt-Small-v1

## Resumen

Axiomorph-ChronosBolt-Small-v1 es un modelo fundacional de series temporales para prediccion probabilistica zero-shot, desarrollado por Axiomorph Research como un ajuste posterior (post-training) del modelo amazon/chronos-bolt-small. Mantiene exactamente la misma arquitectura, el mismo numero de parametros (47,7 M) y la misma interfaz de inferencia ChronosBoltPipeline, por lo que funciona como sustituto directo sin coste adicional de latencia ni parametros extra.

El modelo aborda el problema de la calibracion probabilistica en prediccion de series temporales: mejora las metricas de calidad de distribucion (CRPS normalizado, WQL, MSIS) respecto al modelo base de Amazon en los 97 conjuntos de GIFT-Eval, en los 7 dominios evaluados y en los 3 horizontes temporales. Con 47,7 M de parametros, cierra el 94 % de la brecha de CRPS normalizado frente a chronos-bolt-base (205 M), lo que lo hace relevante para despliegues con recursos limitados que necesitan predicciones probabilisticas bien calibradas.

El entrenamiento se realizo estrictamente sobre el corpus Salesforce/GiftEvalPretrain, marcado como no filtrado (testdata_leakage: "No", 0 % de solapamiento con los splits de test de GIFT-Eval), lo que garantiza que las mejoras reportadas no provienen de fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (Chronos-Bolt), tokenizacion de series temporales |
| Parametros totales | 47.718.016 (47,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de contexto de la serie de entrada; la model card cita contextos ultra-cortos de L=12) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card usa bfloat16 en evaluacion) |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria chronos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Chronos-Bolt de Amazon, basada en un transformer T5 encoder-decoder adaptado a series temporales: los valores numericos se tokenizan y el modelo produce directamente cuantiles de la distribucion predictiva en una sola pasada (a diferencia de Chronos original, que requiere muestreo autoregresivo). El pipeline de inferencia es ChronosBoltPipeline con trust_remote_code=False.

El ajuste posterior se realizo sobre el corpus oficial Salesforce/GiftEvalPretrain, con 0 % de solapamiento con los splits de test de GIFT-Eval. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no disponible). La innovacion principal es la mejora de calibracion probabilistica sin cambiar arquitectura ni interfaz: se reportan mejoras en CRPS normalizado (-2,38 %), WQL (-2,86 %) y MSIS (-13,71 %) sobre el modelo base, con tasas de victoria de 69/97, 69/97 y 67/97 respectivamente.

## Capacidades

- Prediccion probabilistica de series temporales zero-shot mediante cuantiles (predict_quantiles) y media.
- Prediccion multi-horizonte: la model card reporta mejoras en los 3 terminos de horizonte evaluados (corto, medio y largo).
- Cobertura de 7 dominios de GIFT-Eval: Web/CloudOps, Healthcare, Energy, Nature, Transport, Econ/Fin y Sales.
- Robustez ante casos limite verificada: 0 salidas no finitas en series constantes (0, 42, -100), huecos NaN del 40 % y 65 %, contextos ultra-cortos (L=12) y rollouts largos.
- Invarianza de escala exacta (error 0,0 entre 1e-6 y 1e8).
- Sin inversiones de cuantiles externos (0) y una unica inversion minima adyacente en deciles sobre flatline cero (max_inv = 3e-6, inferior a las 6 del modelo base).
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es un modelo especializado en series temporales.

## Casos de uso

- Prediccion de demanda en retail y e-commerce: el modelo genera cuantiles de demanda futura a partir del historial de ventas, lo que permite planificar stock con intervalos de confianza en lugar de una unica prediccion puntual. La mejora en MSIS (-13,71 %) es directamente relevante para decisiones de inventario.
- Monitorizacion de infraestructura cloud: en el dominio Web/CloudOps (mejora de -3,99 % en CRPS normalizado, 16/20 victorias), el modelo predice metricas como latencia, uso de CPU o trafico para disparar alertas y escalado automatico.
- Gestion energetica: en el dominio Energy (mejora de -2,49 %, 22/32 victorias), se usa para predecir consumo o generacion renovable y programar la carga de baterias o la compra de energia.
- Series financieras y economicas: en Econ/Fin (mejora de -0,81 %, 5/6 victorias), el modelo produce distribuciones predictivas para indicadores macro o series de mercado con cuantiles calibrados.
- Prediccion en sanidad: en el dominio Healthcare (mejora de -2,62 %, 5/5 victorias), se aplica a series de demanda hospitalaria o constantes vitales monitorizadas, donde la calibracion de los intervalos es critica.
- Transporte y logistica: en Transport (mejora de -1,47 %, 9/15 victorias), el modelo predice volumen de pasajeros o tiempos de trayecto para planificacion de flotas y rutas.
- Sustituto directo en pipelines existentes: al mantener la interfaz ChronosBoltPipeline y el mismo numero de parametros, cualquier despliegue que ya use amazon/chronos-bolt-small puede cambiar el identificador del modelo sin modificar codigo ni infraestructura.

## Benchmarks y rendimiento

Resultados oficiales en GIFT-Eval (97/97, to_univariate=True, bfloat16, testdata_leakage: "No"):

| Metrica | amazon/chronos-bolt-small | Axiomorph-ChronosBolt-Small-v1 | Delta | Victorias |
|---|---:|---:|---:|---:|
| CRPS normalizado (media geometrica) | 0,57671 | 0,56296 | -2,38 % | 69/97 |
| MASE normalizado (media geometrica) | 0,82210 | 0,82278 | +0,08 % | 58/97 |
| WQL medio | 0,22946 | 0,22291 | -2,86 % | 69/97 |
| MSIS medio | 32,601 | 28,131 | -13,71 % | 67/97 |

Barrido por dominio (CRPS normalizado): Web/CloudOps -3,99 % (16/20), Healthcare -2,62 % (5/5), Energy -2,49 % (22/32), Nature -2,07 % (9/15), Transport -1,47 % (9/15), Econ/Fin -0,81 % (5/6), Sales -0,02 % (3/4).

Barrido por horizonte: corto -0,31 % CRPS y -2,10 % MSIS; medio -6,29 % CRPS y -22,42 % MSIS (21/21 victorias); largo -3,76 % CRPS y -24,22 % MSIS (21/21 victorias).

Comparacion de tier: con 47,7 M de parametros (4,3 veces menor que chronos-bolt-base, 205 M), alcanza 0,56296 de CRPS normalizado frente a 0,56215 del base, cerrando el 94 % de la brecha.

fev-bench zero-shot (tasks_mini.yaml, 20/20 tareas) frente al modelo base: SQL -1,15 % (17/20), WQL -1,59 % (16/20), MASE -0,80 % (16/20), WAPE -0,85 % (17/20).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (47,7 M de parametros, aproximadamente 0,1 GB de pesos mas activaciones y contexto); el tamano del repo es de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para cargas por lotes pequenas. Para evaluacion completa de GIFT-Eval se recomienda A100 o H100 por volumen, no por requisito de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: libreria chronos (BaseChronosPipeline.from_pretrained con device_map y dtype), con soporte de bfloat16. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que no hay sobrecoste de latencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRPS norm. (GIFT-Eval) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Axiomorph-ChronosBolt-Small-v1 | 47,7 M | no disponible | 0,56296 | Apache 2.0 | Hugging Face |
| amazon/chronos-bolt-small | 47,7 M | no disponible | 0,57671 | Apache 2.0 | Hugging Face |
| amazon/chronos-bolt-base | 205 M | no disponible | 0,56215 | Apache 2.0 | Hugging Face |

El modelo iguala practicamente el rendimiento de chronos-bolt-base con 4,3 veces menos parametros y supera de forma consistente a chronos-bolt-small en metricas de calibracion probabilistica (CRPS, WQL, MSIS), manteniendo la misma licencia permisiva y el mismo formato de despliegue.

## Limitaciones y advertencias

- Es un modelo de series temporales: no procesa texto, codigo ni imagenes, y no tiene capacidades de tool calling ni de agentes.
- La mejora en MASE normalizado es marginal y ligeramente negativa (+0,08 %), con 58/97 victorias: la ventaja se concentra en metricas probabilisticas, no en error puntual.
- La mejora en el dominio Sales es practicamente nula (-0,02 %, 3/4 victorias) y en Nature y Transport las tasas de victoria son cercanas a la mitad (9/15).
- Riesgo de alucinacion no aplica en el sentido de texto, pero las predicciones zero-shot sobre series con regimenes no vistos pueden estar mal calibradas; la model card solo verifica casos limite sinteticos.
- La longitud de contexto soportada no se documenta explicitamente; se cita L=12 como contexto ultra-corto, pero no se indica el maximo.
- Licencia Apache 2.0: uso comercial permitido, con obligacion de atribucion y de conservar el aviso de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados reportados por el autor.
- Los benchmarks son autoinformados por Axiomorph Research; el codigo y los CSV estan publicados en su repositorio, pero no se ha verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Small-v1
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks/tree/main/time-series
- Organizacion en GitHub: https://github.com/axiomorph-research
