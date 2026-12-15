# GlucoseDao/glumind-global-h12

## Resumen

GluMind 1-hour forecast (ID `GlucoseDao/glumind-global-h12`) es un modelo Transformer de predicción de series temporales desarrollado por GlucoseDAO, entrenado desde cero para pronosticar valores de glucosa en sangre una hora hacia delante a partir de lecturas de monitorización continua de glucosa (CGM) combinadas con frecuencia cardíaca y conteo de pasos. El modelo pertenece a la familia GluMind y se distribuye bajo licencia Apache 2.0 con el pipeline `time-series-forecasting`.

Se trata de un Transformer compacto y especializado: recibe 80 pasos de entrada y predice un horizonte de 12 pasos de 5 minutos cada uno (60 minutos en total). Su dimensión de modelo es de solo 32 con 4 cabezas de atención, 3 bloques y 128 unidades en la capa feed-forward, lo que lo convierte en un modelo muy ligero orientado a inferencia en entornos con recursos limitados, como dispositivos vestibles o aplicaciones de salud móvil.

Es relevante porque aborda un problema clínico concreto —la predicción a corto plazo de glucosa para pacientes con diabetes— con una arquitectura entrenada de forma global (modo `global`) sobre datos multimodales, y publica métricas de validación y test (MAE, RMSE, MARD) que permiten evaluar su utilidad real antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para series temporales |
| Parametros totales | no disponible (d_model=32, n_blocks=3, ff_units=128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 80 pasos de entrada (lecturas CGM); horizonte de prediccion de 12 pasos x 5 min = 60 min |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch state dict (`best_model.pt`) |

## Arquitectura y entrenamiento

GluMind es un Transformer encoder de 3 bloques con dimensión de modelo 32, 4 cabezas de atención, 128 unidades feed-forward y dropout de 0.1. El modelo opera en modo de entrenamiento `global` con esquema de partición `classic`, lo que indica que se entrena un único modelo compartido entre sujetos en lugar de modelos personalizados por paciente. La entrada combina lecturas de CGM con características de frecuencia cardíaca y conteo de pasos, y produce una predicción multi-paso de 12 valores de glucosa (horizonte de una hora a intervalos de 5 minutos).

El entrenamiento se realizó desde cero en el repositorio `glucose-forecasting` de GlucoseDAO (run `glumind_global_h12_20260226_032703`), alcanzando su mejor época en la 26 con una pérdida de validación de 0.0015516681092495107. No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de forecasting numérico). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Pronóstico de glucosa a una hora vista (12 pasos de 5 minutos) a partir de 80 pasos de historial CGM.
- Fusión multimodal de señales: lecturas de CGM, frecuencia cardíaca y conteo de pasos como entradas conjuntas.
- Entrenamiento global: un único modelo aplicable a múltiples sujetos sin reentrenamiento por paciente.
- Inferencia numérica de series temporales en PyTorch.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas simbólicas, visión, audio, tool calling ni agentes.
- No es un modelo multilingüe (no procesa lenguaje natural).

## Casos de uso

- Predicción de hipoglucemia inminente: el modelo anticipa valores de glucosa a 60 minutos, lo que permite generar alertas tempranas en sistemas de monitorización de pacientes diabéticos antes de que se produzca una caída peligrosa.
- Sistemas de páncreas artificial (closed-loop): las predicciones a una hora pueden alimentar algoritmos de dosificación de insulina que ajustan la administración de forma anticipada, aprovechando el horizonte de 12 pasos.
- Aplicaciones móviles de salud: por su tamaño reducido (d_model=32, 3 bloques), el modelo puede ejecutarse en dispositivos con recursos limitados o en el propio teléfono del paciente para estimaciones offline.
- Investigación clínica en diabetes: evaluación de modelos de forecasting con métricas estandarizadas (MAE, RMSE, MARD) sobre cohortes CGM para comparar estrategias de tratamiento.
- Integración con wearables: al combinar CGM con frecuencia cardíaca y pasos, el modelo puede enriquecer análisis de actividad física y su impacto glucémico en aplicaciones de salud deportiva o metabólica.
- Sistemas de recomendación conductual: usar la predicción glucémica para sugerir ajustes de actividad, alimentación o descanso en aplicaciones de gestión de diabetes tipo 1 y tipo 2.
- Benchmarking de modelos de forecasting: servir como línea base reproducible (con métricas publicadas y código de evaluación) para comparar nuevas arquitecturas de predicción glucémica.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card:

| Conjunto | MAE | RMSE | MARD |
|---|---|---|---|
| Validación (overall) | 11.434 | 17.870 | 8.463 |
| Test (overall) | 11.699 | 18.457 | 8.520 |

No se han publicado resultados comparativos frente a otros modelos de forecasting glucémico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la arquitectura (d_model=32, 3 bloques, ff_units=128), el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente (RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (los pesos se distribuyen como `best_model.pt`, state dict). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de forecasting glucémico en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GluMind 1-hour forecast | d_model=32, 3 bloques (total no disponible) | 80 pasos entrada / 12 pasos horizonte | MAE test 11.70, RMSE 18.46, MARD 8.52 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en modo global sobre una cohorte concreta (los datos de test referencian `livia_glumind_ready.csv`), el rendimiento puede degradarse en poblaciones con distribuciones glucémicas distintas.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de predicciones erróneas en situaciones fisiológicas no representadas en el entrenamiento (ejercicio intenso, enfermedad, errores de sensor).
- Limitaciones de contexto o idioma: el modelo solo admite 80 pasos de entrada y un horizonte de 12 pasos; no procesa lenguaje natural ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de una aplicación clínica potencial, debe validarse regulatoria y clínicamente antes de cualquier uso en pacientes reales.
- Caveats para producción: no se documentan cuantizaciones ni formatos optimizados (ONNX, TorchScript); el repo indica tamaño 0.0 GB, por lo que la descarga de pesos debe verificarse; las métricas publicadas son agregadas (`overall`) y no hay desglose por subgrupos de pacientes.
- No es un dispositivo médico: los pronósticos no deben usarse como única base para decisiones de dosificación de insulina sin supervisión clínica.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/glumind-global-h12
- Repositorio de entrenamiento: https://github.com/GlucoseDAO/glucose-forecasting
