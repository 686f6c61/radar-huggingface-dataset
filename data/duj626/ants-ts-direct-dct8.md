# duj626/ants-ts-direct-dct8

## Resumen

Ants TS Direct DCT8 es un artefacto de investigacion publicado por el usuario duj626 que agrupa trece checkpoints MLP especificos por dataset para pronostico de series temporales. Cada checkpoint mapea una ventana de 16 observaciones a un horizonte de 96 pasos mediante una cabeza de salida DCT-II ortonormal de rango 8, con una representacion center-delta y un MLP compartido por canal de anchura 8 con activacion tanh. El paquete se distribuye en formato NumPy (no safetensors ni GGUF) y esta pensado para reproducir un estudio comparativo, no para uso en produccion como predictor zero-shot.

El modelo forma parte del archivo Ants, que continua trabajos previos como Periodic y Tiny AR. La relevancia es acotada: se trata de un artefacto de investigacion que conserva estados ajustados, preprocesado y controles recursivos emparejados para auditar el proceso experimental. No es un modelo de lenguaje ni un transformer: es un conjunto de MLPs ligeros (208 valores entrenables por checkpoint) ajustados con 9.600 pasos de SGD sobre datasets concretos (ETTh1, ETTm1, Weather, Exchange, ETTh2, ETTm2, ILI, Solar y AirQuality).

La model card advierte explicitamente de que las comparativas estacionales naive de la cohorte E45g se retiraron tras una auditoria de fuga de datos, y que los checkpoints estan ligados al orden de canales y a la normalizacion ajustada de cada dataset. No hay evaluacion nueva publicada en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP compartido por canal, anchura 8, activacion tanh, representacion center-delta, cabeza DCT-II ortonormal de rango 8 |
| Parametros totales | 208 valores entrenables por checkpoint; 270-300 valores numericos guardados incluyendo preprocesado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 observaciones de entrada |
| Horizonte de salida | 96 pasos de pronostico |
| Tipos de cuantizacion | no disponible (pesos en NumPy de precision nativa) |
| Idiomas soportados | ingles (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | NumPy (estados serializados en el repositorio, no safetensors ni GGUF) |
| Libreria | numpy |
| Tamano del repositorio | 0.0 GB (artefacto muy pequeno) |
| Pipeline | time-series-forecasting |
| Checkpoints incluidos | 13 directos + 13 controles recursivos emparejados |

## Arquitectura y entrenamiento

La arquitectura es un MLP pequeno compartido entre canales con anchura 8 y activacion tanh, que transforma una representacion center-delta de 16 observaciones en coeficientes de una cabeza DCT-II ortonormal de rango 8, los cuales se reconstruyen en 96 pasos de pronostico en las unidades originales del canal. Cada checkpoint esta especializado en un dataset concreto y conserva su estado de preprocesado (normalizacion ajustada sobre el prefijo de entrenamiento) y su orden de canales. Los modelos directos se acompanan de controles recursivos emparejados con la misma semilla para permitir comparaciones trazables.

El entrenamiento se realizo en un servidor original con 9.600 pasos de SGD por endpoint. La cohorte E45f-r1 cubre cuatro datasets de desarrollo (ETTh1, ETTm1, Weather, Exchange) con semillas 1101-1148; la cohorte E45g cubre ETTh2, ETTm2, ILI, Solar y AirQuality con semillas 1301-1348. En E45f-r1 se seleccionan dos checkpoints por dataset (mejor MSE de desarrollo H96 y rango 24 de 48); en E45g se conserva la semilla 1301 por cobertura, sin criterio de puntuacion. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Pronostico univariado y multivariado de series temporales con ventana fija de 16 observaciones y horizonte de 96 pasos.
- Salida en unidades originales del canal gracias a la cabeza DCT-II de rango 8 y a la representacion center-delta.
- Modelos especializados por dataset (ETTh1, ETTm1, Weather, Exchange, ETTh2, ETTm2, ILI, Solar, AirQuality).
- Controles recursivos emparejados para comparar estrategias directa y recursiva bajo la misma semilla.
- Inspeccion independiente de estados ajustados, preprocesado e inventarios sin depender de afirmaciones sobre benchmarks historicos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidad multilingue: no aplica (no procesa lenguaje natural).

## Casos de uso

- Reproduccion de experimentos de pronostico: cargar los checkpoints con la revision fijada del Hub (`92e255c035ca49494ae9f4870862cd9339f0a13a`) y ejecutar las funciones NumPy originales para verificar los resultados del estudio E45f-r1 y E45g.
- Auditoria metodologica: comparar el modelo directo con su control recursivo emparejado para evaluar el efecto de la cabeza DCT-II frente a la prediccion recursiva en el mismo dataset y semilla.
- Linea base ligera en pipelines de investigacion: usar los MLP de 208 parametros como referencia minima frente a modelos mas grandes en tareas de pronostico con ventana corta (16 pasos) y horizonte medio (96 pasos).
- Estudio de representaciones DCT: analizar como una cabeza DCT-II de rango 8 comprime la salida de 96 pasos y que frecuencias captura en series como ETTh1 o Weather.
- Docencia y formacion: ilustrar el flujo completo de un experimento de forecasting (preprocesado, ajuste SGD, seleccion por semilla, evaluacion H96) con un artefacto pequeno y trazable.
- Analisis de fuga de datos: examinar el caso E45g, donde las comparativas estacionales naive se retiraron tras la auditoria, como ejemplo practico de control de calidad experimental.

## Benchmarks y rendimiento

Resultados de desarrollo E45f-r1 (MSE normalizado H96 frente a last value, segun la model card):

| Accession | Dataset | Rol | Semilla | MSE H96 / last value |
|---|---|---|---:|---:|
| Ants-TS-0009 | etth1 | Menor MSE de desarrollo | 1111 | 0.790692 |
| Ants-TS-0010 | etth1 | Rango medio-bajo | 1147 | 0.812146 |
| Ants-TS-0011 | ettm1 | Menor MSE de desarrollo | 1110 | 0.705559 |
| Ants-TS-0012 | ettm1 | Rango medio-bajo | 1105 | 0.738484 |
| Ants-TS-0013 | weather | Menor MSE de desarrollo | 1144 | 0.876923 |
| Ants-TS-0014 | weather | Rango medio-bajo | 1123 | 0.940187 |
| Ants-TS-0015 | exchange | Menor MSE de desarrollo | 1144 | 0.969237 |
| Ants-TS-0016 | exchange | Rango medio-bajo | 1134 | 1.005044 |

Para la cohorte E45g (ETTh2, ETTm2, ILI, Solar, AirQuality) la model card indica que las comparativas estacionales naive se retiraron tras la auditoria de fuga y que las puntuaciones restantes son salidas descriptivas sin recomputacion independiente. No se publican cifras numericas de benchmarks E45g en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB por checkpoint (208 valores entrenables y 270-300 valores guardados en NumPy); no requiere GPU.
- GPU recomendadas: no aplica; ejecucion en CPU con NumPy es suficiente.
- Cabe en cualquier GPU consumer y en CPU sin restricciones practicas.
- Opciones de despliegue: NumPy con `huggingface_hub.snapshot_download` y las funciones de inferencia originales del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera ejecucion en microsegundos a milisegundos por ventana en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ants TS Direct DCT8 | 208 entrenables por checkpoint | 16 obs. / 96 pasos | no disponible | Hugging Face (duj626) |
| Ants TS Periodic | no disponible | no disponible | no disponible | Hugging Face (duj626) |
| Ants TS Tiny AR | no disponible (incluye MLP previos) | no disponible | no disponible | Hugging Face (duj626) |

No se dispone de datos comparativos frente a modelos externos de forecasting (por ejemplo, arquitecturas transformer para series temporales) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelos especificos por dataset: cada checkpoint esta ligado al orden de canales, al indice original y a la normalizacion ajustada; no son predictores zero-shot.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y la etiqueta de idioma "en" es meramente administrativa.
- Ventana de entrada fija de 16 observaciones y horizonte fijo de 96 pasos; no hay flexibilidad documentada.
- Las comparativas estacionales naive de E45g se retiraron tras una auditoria de fuga de datos; los JSON congelados y las metricas aun contienen el campo historico marcado como invalido.
- Las puntuaciones E45g restantes son salidas descriptivas sin recomputacion independiente de las puntuaciones brutas.
- La seleccion de checkpoints E45f-r1 se hizo tras observar resultados de desarrollo, lo que introduce sesgo de seleccion; los representantes E45g se eligieron por semilla, no por rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si el riesgo de extrapolar resultados de desarrollo a produccion sin validacion propia.
- El repositorio figura con tamano 0.0 GB, lo que sugiere que los pesos pueden estar en ficheros muy pequenos o referenciados; conviene fijar la revision del Hub para uso repetible.

## Enlaces

- Hugging Face: https://huggingface.co/duj626/ants-ts-direct-dct8
- Repositorio Ants: https://github.com/p-to-q/ants
- Release previa Periodic: https://huggingface.co/duj626/ants-ts-periodic
- Release previa Tiny AR: https://huggingface.co/duj626/ants-ts-tiny-ar
- Dataset del experimento: https://huggingface.co/datasets/duj626/ants-forecasting-experiment-results
- Ficheros citados en la model card: `models.json`, `SELECTION.json`, `E45G_SELECTION.json`, `selection_candidates.csv`, `e45g_endpoints.csv`, `SOURCE.json`, `E45G_ARCHIVE_NOTE.md`, `E45G_EVIDENCE_STATUS.json` (dentro del repositorio de Hugging Face).
