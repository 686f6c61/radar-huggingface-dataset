# 0xdeadf1sh/gp-metabonet

## Resumen

Sparse GP - MetaboNet es un modelo de predicción de glucemia para diabetes tipo 1 desarrollado por 0xdeadf1sh, publicado bajo licencia MIT y empaquetado en formato ExecuTorch con backend XNNPACK en fp32. A diferencia de los modelos habituales del ecosistema Hugging Face, no es un transformer de lenguaje: es un proceso gaussiano disperso (sparse Gaussian Process) clásico con 1000 puntos inductores, diseñado para pronosticar la glucosa sanguínea en mg/dL cada 5 minutos durante los siguientes 120 minutos. Forma parte del zoo T1DMAI y está pensado para ejecutarse en Android dentro de la aplicación T1DMDROID.

El modelo se distribuye en dos variantes: `zoo-gp`, que recibe las dosis de insulina y carbohidratos posteriores al origen del pronóstico, y `zoo-gp-causal`, que solo ve las dosis anteriores al origen (las posteriores se ponen a cero). Ambas comparten una ventana de contexto de 72 pasos de 5 minutos (6 horas) y producen una mediana junto con una banda de cuantiles en los niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95, construida mediante desplazamientos fijos por paso alrededor de la mediana.

Es relevante ahora porque aborda un problema clínico concreto (la previsión de excursiones hipo e hiperglucémicas) con un modelo ligero, cuantificado y desplegable en dispositivos móviles, y porque publica una evaluación detallada en el leaderboard en vivo de MetaboNet con métricas de error, consenso clínico (Clarke, DTS, CG-EGA), detección de excursiones y calibración de bandas. La model card advierte explícitamente que es de uso exclusivamente investigador y que no es un dispositivo médico ni está validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proceso gaussiano disperso (sparse GP) con 1000 puntos inductores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |
| Horizonte de prediccion | 120 minutos, paso de 5 minutos |
| Salida | Mediana y cuantiles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95 en mg/dL |
| Variantes | `zoo-gp` (dosis dadas) y `zoo-gp-causal` (solo dosis pasadas) |

## Arquitectura y entrenamiento

La arquitectura es un proceso gaussiano disperso clásico, no una red neuronal profunda. Emplea 1000 puntos inductores para aproximar la función de covarianza sobre la serie temporal de glucosa y las entradas de dosis (insulina y carbohidratos). La salida es una distribución predictiva por paso: una mediana y una banda de cuantiles generada mediante desplazamientos fijos por paso (per-step offsets) alrededor de la mediana, en lugar de un cabezal de cuantiles aprendido de forma independiente. El modelo se exporta a ExecuTorch con backend XNNPACK en fp32 para inferencia en Android.

El entrenamiento se realizó sobre el split de entrenamiento de MetaboNet y sobre DiaData. La model card no detalla el número de tokens ni la composición exacta del dataset, ni indica si hubo ajuste fino con RLHF o DPO (no aplica a este tipo de modelo). La innovación destacable es la separación en dos variantes (dosis dadas frente a causal) y la evaluación sistemática de la calibración de las bandas, con coberturas nominales del 50 % y 90 % verificadas empíricamente.

## Capacidades

- Pronóstico de glucosa en mg/dL cada 5 minutos hasta 120 minutos de horizonte.
- Salida probabilística: mediana más banda de cuantiles en 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Dos modos de entrada: con dosis de insulina y carbohidratos posteriores al origen (`zoo-gp`) o solo con dosis pasadas (`zoo-gp-causal`).
- Detección de excursiones: las aristas de la banda (q25 y q75) sirven como umbrales de alarma de hipoglucemia (<70 mg/dL) e hiperglucemia (>180 mg/dL).
- Ejecución en dispositivo Android vía ExecuTorch y XNNPACK en fp32.
- Integración con el zoo T1DMAI y la app T1DMDROID.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de series temporales.

## Casos de uso

- Predicción de glucemia en el móvil: el modelo se ejecuta en Android con ExecuTorch y XNNPACK, permitiendo pronósticos de 120 minutos sin conexión a la nube, adecuado para escenarios de privacidad y baja latencia.
- Alertas tempranas de hipoglucemia: usando la arista q25 de la banda como umbral, el modelo ofrece una sensibilidad de 0.66 y un MCC de 0.48 en el horizonte de 30 minutos con la variante de dosis dadas.
- Alertas de hiperglucemia: la arista q75 supera los 180 mg/dL con sensibilidad 0.91 y MCC 0.80 en el horizonte de 30 minutos.
- Investigación clínica retrospectiva: evaluar estrategias de dosificación comparando las variantes causal y con dosis dadas sobre registros de CGM.
- Análisis de calibración de bandas: las coberturas empíricas (57,5 % para la banda 25-75 y 93,3 % para la 5-95 con dosis dadas a 30 minutos) permiten estudiar la fiabilidad de las incertidumbres en estudios de series temporales clínicas.
- Benchmarking de modelos de pronóstico de glucosa: el modelo sirve como referencia clásica frente a aproximaciones neuronales en el leaderboard de MetaboNet.
- Integración en pipelines de investigación del zoo T1DMAI: el formato descriptor `t1dm-zoo-1` facilita el intercambio y la comparación reproducible entre modelos del zoo.

## Benchmarks y rendimiento

Resultados a 30 minutos de horizonte (extracto de la model card; los datos a 60 minutos están parcialmente truncados en la información disponible).

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 18.8 | 13.0 | 9.9 | 87.8 | 98.3 | 87.5 | 99.6 |
| Insulin + carbs, band 25-75 | 12.8 | 5.7 | 4.1 | 94.9 | 99.2 | 94.8 | 99.8 |
| Insulin only, median | 19.8 | 13.8 | 10.6 | 85.8 | 98.3 | 85.6 | 99.5 |
| Carbs only, median | 21.0 | 14.8 | 11.4 | 84.3 | 97.9 | 84.1 | 99.4 |
| No doses, median | 20.9 | 14.6 | 11.3 | 84.6 | 97.9 | 84.3 | 99.4 |
| Past doses only, median | 20.4 | 14.2 | 10.9 | 85.5 | 97.8 | 85.2 | 99.4 |

Detección de excursiones a 30 minutos (aristas de banda):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, band 25-75 | 0.66 | 0.38 | 0.48 | 0.91 | 0.78 | 0.80 |
| Past doses only, band 25-75 | 0.58 | 0.37 | 0.45 | 0.90 | 0.77 | 0.78 |

Calibración de bandas a 30 minutos:

| Doses | 25-75 coverage % | 5-95 coverage % | 25-75 width | 5-95 width | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulin + carbs | 57.5 | 93.3 | 21.3 | 71.2 | 4.15 |
| Past doses only | 55.4 | 92.6 | 22.3 | 74.5 | 4.51 |

## Requisitos de hardware

- Inferencia en Android mediante ExecuTorch y XNNPACK en fp32; el tamaño del repo es de 0,0 GB, lo que sugiere un artefacto muy ligero.
- VRAM estimada: no disponible; el modelo está orientado a ejecución en CPU móvil, no a GPU de servidor.
- GPU recomendadas: no aplica para el despliegue previsto; no se documentan requisitos de GPU.
- Cabe en cualquier dispositivo Android compatible con ExecuTorch; no requiere GPU de consumo.
- Opciones de despliegue: ExecuTorch con backend XNNPACK; integración en la app T1DMDROID.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo se posiciona dentro del zoo T1DMAI, pero la model card no incluye comparaciones directas con otros modelos del zoo ni con alternativas externas en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento o dosificación de insulina.
- Riesgo de falsos negativos en hipoglucemia: la sensibilidad de la mediana es de solo 0.31 a 30 minutos, y la PPV de la banda es de 0.38, por lo que las alarmas pueden ser poco fiables.
- La banda 25-75 está sobredimensionada en cobertura (57,5 % frente al 50 % nominal) y la 5-95 también supera el nominal (93,3 % frente al 90 %), lo que indica una calibración imperfecta.
- El rendimiento depende de la calidad y frecuencia de las entradas de CGM y de las dosis registradas; entradas ausentes o mal registradas degradan el pronóstico.
- El horizonte máximo es de 120 minutos y el contexto de 72 pasos; no cubre escenarios de mayor antelación.
- Solo se publica en fp32 para ExecuTorch/XNNPACK; no hay variantes GGUF, safetensors ni cuantizaciones alternativas.
- No soporta texto, visión, audio ni interacción conversacional; no es aplicable a tareas de lenguaje.
- Licencia MIT: permite uso comercial, pero la advertencia de uso investigador y la ausencia de validación clínica limitan su uso en producción sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/gp-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
