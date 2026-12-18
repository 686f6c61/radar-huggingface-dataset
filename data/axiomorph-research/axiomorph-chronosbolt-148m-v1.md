# axiomorph-research/Axiomorph-ChronosBolt-148M-v1

## Resumen

Axiomorph-ChronosBolt-148M-v1 es un checkpoint de prediccion probabilistica de series temporales derivado de `amazon/chronos-bolt-base` mediante un proceso de reduccion de parametros (un 28,0 % menos: 147,9 M frente a 205,3 M). Lo publica Axiomorph Research bajo licencia Apache-2.0 y mantiene compatibilidad directa con `ChronosBoltPipeline` de la libreria `chronos-forecasting >= 2.0`, sin codigo personalizado (`trust_remote_code=False`).

El modelo conserva la ventana de contexto nativa de 2048 pasos y un horizonte directo de 64 pasos con prediccion multi-cuantil (q0.1 a q0.9) mediante 12 cabezas de atencion en el encoder/decoder. Su relevancia radica en que reduce huella de memoria y mejora la calibracion probabilistica en benchmarks no vistos (GIFT-Eval y fev-bench) respecto al modelo base del que deriva, lo que lo hace atractivo para despliegues con restricciones de VRAM en entornos de telemetria, energia o finanzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (Chronos-Bolt), 12 cabezas de atencion |
| Parametros totales | 147.870.208 (147,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Chronos-Bolt, un transformer encoder-decoder de tipo T5 adaptado a series temporales: los valores numericos se tokenizan y se procesan para producir directamente cuantiles de prediccion en un solo paso (horizonte directo de 64 pasos, cuantiles q0.1 a q0.9), en lugar de la generacion autoregresiva por tokens del Chronos original. Mantiene el layout completo de 12 cabezas de atencion del modelo base.

Se trata de un fine-tune/reduccion de `amazon/chronos-bolt-base` (205,3 M) con un 28,0 % menos de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La evaluacion declarada se realizo sin exposicion al conjunto de test (`testdata_leakage: "No"`) sobre las 97 configuraciones oficiales de GIFT-Eval y las 20 tareas de `fev-bench` (`tasks_mini.yaml`).

## Capacidades

- Prediccion probabilistica de series temporales con cuantiles q0.1 a q0.9 y media puntual.
- Horizonte directo de hasta 64 pasos y contexto de hasta 2048 pasos.
- Evaluado en 7 dominios (Web/CloudOps, Econ/Fin, Transport, Healthcare, Energy, Sales, Nature) y 10 frecuencias.
- Robustez declarada ante valores NaN (40 %-65 % de ausencia con huecos), demanda intermitente con 80 % de ceros, picos atipicos, cambios abruptos de regimen y contextos muy cortos (L=12).
- Equivarianza de escala verificada entre 1e-6 y 1e8 con error 0.00000.
- Sin inversiones de cuantiles ni cruces de deciles adyacentes en 13 escenarios limite sinteticos.
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es un modelo especializado exclusivamente en forecasting numerico.

## Casos de uso

- Monitorizacion de infraestructura cloud: predecir metricas de CPU, latencia o trafico con cuantiles para disparar alertas basadas en intervalos de confianza en lugar de umbrales fijos, aprovechando el contexto de 2048 pasos para capturar estacionalidad diaria y semanal.
- Gestion de energia y demanda electrica: generar pronosticos probabilisticos por intervalos (q0.1-q0.9) para planificacion de carga y compra de energia, con buen comportamiento declarado en el dominio Energy (-2,59 % de CRPS frente al baseline oficial).
- Prevision de ventas y demanda minorista: usar la media y los cuantiles para dimensionar stock de seguridad; el modelo tolera demanda intermitente con hasta un 80 % de ceros, habitual en retail.
- Telemetria industrial y sensores: el modelo mantiene salidas finitas con hasta un 65 % de valores ausentes y huecos de apagon, adecuado para series de sensores con perdida de datos frecuente.
- Analisis financiero y economico: pronostico de series economicas con cuantiles para modelar riesgo; el dominio Econ/Fin mejora un 3,52 % en CRPS frente al baseline oficial.
- Prediccion de series sanitarias: series de ocupacion hospitalaria o incidencia con horizontes cortos, medio y largo (mejoras declaradas de -0,98 %, -5,45 % y -3,93 % por horizonte frente al baseline oficial).
- Despliegue en entornos con VRAM limitada: al ser un 28 % mas pequeno que el base, cabe en GPUs de consumo para inferencia por lotes de series cortas con bfloat16.

## Benchmarks y rendimiento

Resultados declarados en las 97/97 configuraciones oficiales de GIFT-Eval (CRPS, MASE, WQL y MSIS normalizados; menor es mejor):

| Modelo | Parametros | Norm. CRPS | Norm. MASE | Mean WQL | Median WQL | Mean MSIS |
|---|---:|---:|---:|---:|---:|---:|
| amazon/chronos-bolt-small (stock) | 47,7 M | 0.57671 | 0.82210 | 0.22946 | 0.12778 | 32.601 |
| amazon/chronos-bolt-base (repo oficial) | 205,3 M | 0.57430 | 0.80759 | 0.22437 | 0.12503 | 32.581 |
| amazon/chronos-bolt-base (eval local emparejada) | 205,3 M | 0.56215 | 0.80958 | 0.21920 | no disponible | 29.084 |
| Axiomorph-ChronosBolt-148M-v1 | 147,9 M | 0.55935 | 0.81175 | 0.21927 | 0.11325 | 26.835 |

Resultados declarados en fev-bench de AutoGluon (20/20 tareas de `tasks_mini.yaml`, comparacion emparejada con el base stock de 205,3 M):

| Metrica (menor es mejor) | Base stock 205,3 M | Axiomorph 147,9 M | Delta geometrico | Tasa de victorias |
|---|---:|---:|---:|---:|
| SQL (probabilistico principal) | 1.32332 | 1.30071 | -1,24 % | 15/20 (75 %) |
| WQL | 0.26413 | 0.26091 | -1,46 % | 14/20 (70 %) |
| MASE | 1.65850 | 1.62258 | -0,94 % | 14/20 (70 %) |
| WAPE | 0.32145 | 0.31883 | -1,03 % | 13/20 (65 %) |

Frente al baseline oficial de GIFT-Eval, la model card declara -2,60 % de CRPS (68/97 victorias en WQL) y -17,64 % de MSIS (64/97 victorias), con mejoras en 6 de 7 dominios (Nature empeora +1,06 %). Frente a chronos-bolt-small: -3,01 % de CRPS (71/97 victorias) y -17,69 % de MSIS (82/97 victorias). Las cifras proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 147,9 M de parametros en bfloat16 (unos 296 MB de pesos) mas overhead de activaciones para contexto de 2048 pasos, la inferencia cabe con holgura en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de bfloat16 o float16 (RTX 3060 en adelante, RTX 4090, A100, H100); el ejemplo oficial usa `device_map="cuda"` con `dtype=torch.bfloat16`.
- Despliegue: libreria `chronos-forecasting >= 2.0` mediante `ChronosBoltPipeline.from_pretrained`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento GIFT-Eval (Norm. CRPS) | Disponibilidad |
|---|---:|---:|---|---:|---|
| Axiomorph-ChronosBolt-148M-v1 | 147,9 M | 2048 pasos | Apache-2.0 | 0.55935 (declarado) | Hugging Face |
| amazon/chronos-bolt-base | 205,3 M | 2048 pasos | Apache-2.0 | 0.57430 (repo oficial) / 0.56215 (eval local) | Hugging Face |
| amazon/chronos-bolt-small | 47,7 M | 2048 pasos | Apache-2.0 | 0.57671 | Hugging Face |

El modelo se posiciona entre el small y el base de Chronos-Bolt: con un 28 % menos de parametros que el base, declara mejor CRPS y MSIS que ambos en GIFT-Eval. No se dispone de comparacion con otros modelos de forecasting como TimesFM, Moirai o Lag-Llama en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especifico de series temporales: no genera texto, codigo ni admite instrucciones en lenguaje natural.
- Las cifras de benchmarks son declaradas por el autor en la model card; no hay verificacion independiente ni repositorio de evaluacion enlazado.
- El dominio Nature empeora un 1,06 % en CRPS frente al baseline oficial, segun los propios datos del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y una fecha de creacion posterior a la fecha actual conocida (2026-12-17); debe tratarse con cautela hasta confirmar su procedencia y reproducibilidad.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni limitaciones por frecuencia o dominio mas alla de los benchmarks declarados.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de `amazon/chronos-bolt-base` conviene conservar las atribuciones y avisos de licencia del modelo base.
- El modelo no esta cuantizado oficialmente; las opciones de cuantizacion no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-148M-v1
- Modelo base: https://huggingface.co/amazon/chronos-bolt-base
- Organizacion: https://axiomorph-research.org
- Contacto de evaluacion: evals@axiomorph-research.org
- Libreria de inferencia: `chronos-forecasting >= 2.0` (no se proporciona URL en la informacion disponible)
- GIFT-Eval: no se proporciona URL en la informacion disponible
- fev-bench de AutoGluon: no se proporciona URL en la informacion disponible
