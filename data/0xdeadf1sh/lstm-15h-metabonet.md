# 0xdeadf1sh/lstm-15h-metabonet

## Resumen

MetaboNet LSTM (15 h) es un modelo de series temporales especializado en la predicción de glucosa en sangre para pacientes con diabetes tipo 1. Lo desarrolla el autor independiente 0xdeadf1sh como parte del zoo T1DMAI, un conjunto de modelos orientados a dispositivos móviles mediante ExecuTorch y el backend XNNPACK. El modelo resuelve un problema concreto: anticipar la evolución de la glucosa capilar intersticial (CGM) a partir de las últimas 15 horas de lecturas y de las dosis de insulina y carbohidratos administradas.

La arquitectura es una red LSTM de dos capas con 128 unidades ocultas por capa, con una ventana de contexto de 180 pasos de 5 minutos (15 horas). Genera predicciones cada 5 minutos para los próximos 120 minutos en mg/dL, incluyendo una mediana y una banda de cuantiles fijos (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida mediante desplazamientos por paso. Se distribuye en formato ExecuTorch (`.pte`) con precisión fp32, pensado para ejecutarse en Android dentro de la aplicación T1DMDROID.

Su relevancia radica en que es un ejemplo de modelo predictivo ligero, empaquetado para inferencia en el borde (edge) y con una evaluación pública en el leaderboard en vivo de MetaboNet. No obstante, el propio autor lo marca explícitamente como material de investigación, no validado clínicamente y no apto para decisiones de dosificación de insulina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas con 128 unidades ocultas por capa |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 180 pasos de 5 minutos (15 horas) |
| Tipos de cuantización | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |
| Horizonte de predicción | 120 minutos, paso de 5 minutos (24 pasos) |
| Entradas | Lecturas CGM, dosis de insulina y carbohidratos |
| Salidas | Mediana y banda de cuantiles (0,05; 0,1; 0,25; 0,5; 0,75; 0,9; 0,95) en mg/dL |
| Variantes | `zoo-lstm-15h` (dosis dadas) y `zoo-lstm-15h-causal` (dosis posteriores al origen puestas a cero) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente LSTM de dos capas apiladas con 128 unidades ocultas cada una. Procesa una secuencia de 180 pasos temporales (15 horas a resolución de 5 minutos) que combina lecturas de CGM, dosis de insulina y aporte de carbohidratos. La salida es una predicción multi-paso de 24 valores (120 minutos) que representa la mediana, más una banda de cuantiles generada mediante desplazamientos fijos por paso respecto a la mediana; es decir, la incertidumbre no se modela con una cabeza probabilística entrenada de forma independiente, sino con offsets calibrados por horizonte.

Se ha entrenado sobre el split de entrenamiento de MetaboNet y sobre DiaData según indica la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste fino como RLHF o DPO (no aplicables habitualmente a series temporales). Existen dos variantes: una que recibe las dosis de insulina y carbohidratos dadas tras el origen de la predicción, y otra causal que solo ve las dosis anteriores al origen. El empaquetado se realiza con ExecuTorch y el delegado XNNPACK en fp32, lo que permite ejecución en Android.

## Capacidades

- Predicción de glucosa en sangre a 120 minutos vista, con resolución de 5 minutos.
- Generación de intervalos de predicción mediante banda de cuantiles fijos (0,05 a 0,95).
- Detección de excursiones hipoglucémicas (por debajo de 70 mg/dL) e hiperglucémicas (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Dos modos de operación: con dosis futuras conocidas (given) y causal (solo dosis pasadas).
- Ejecución en dispositivo móvil Android mediante ExecuTorch y XNNPACK.
- Integración con el ecosistema T1DMAI y la aplicación T1DMDROID.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto: es un modelo numérico de forecasting.

## Casos de uso

- Predicción de glucosa en aplicaciones móviles de monitorización: el modelo se integra en T1DMDROID para mostrar al usuario una previsión a 2 horas con banda de incertidumbre, aprovechando su formato ExecuTorch para ejecutarse localmente en Android sin conexión.
- Investigación en algoritmos de control de la diabetes tipo 1: sirve como componente de predicción dentro de simuladores o pipelines de investigación que evalúan estrategias de control, dado que su evaluación está publicada en el leaderboard de MetaboNet.
- Detección temprana de hipoglucemias: usando los bordes q25 de la banda como alarma, el modelo alcanza una sensibilidad de 0,72 y un MCC de 0,45 a 30 minutos en la configuración con insulina y carbohidratos, lo que permite generar avisos preventivos en estudios observacionales.
- Análisis retrospectivo de datos CGM: procesar históricos de pacientes para estudiar la evolución de la glucosa y comparar escenarios con y sin dosis registradas, gracias a las variantes given y causal.
- Benchmarking de modelos de forecasting metabólico: al publicar métricas por horizonte (RMSE, MAE, MARD, Clarke, DTS, CG-EGA, cobertura de banda) en `metrics.json`, sirve como línea base reproducible para comparar nuevas arquitecturas.
- Evaluación de estrategias de dosificación en simulación: la variante given permite estudiar cómo cambiaría la predicción bajo distintas pautas de insulina y carbohidratos, siempre en contexto de investigación y nunca para decisiones clínicas.
- Prototipado de sistemas de alerta en el borde: su tamaño reducido y su empaquetado fp32 para XNNPACK permiten desplegar alertas en dispositivos de bajo consumo sin depender de la nube.

## Benchmarks y rendimiento

Resultados a 30 minutos publicados en la model card (MetaboNet live leaderboard). Se muestran las configuraciones con insulina y carbohidratos (given) y causal (past doses only).

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 19,4 | 13,4 | 10,2 | +0,1 | 22,0 | 87,2 | 98,6 | 86,9 | 99,5 |
| Insulin + carbs, band 25-75 | 13,3 | 5,9 | 4,3 | -0,6 | 15,5 | 94,4 | 99,3 | 94,3 | 99,8 |
| Past doses only, median | 21,8 | 15,3 | 11,6 | +0,1 | 25,0 | 83,8 | 98,2 | 83,6 | 99,2 |
| Past doses only, band 25-75 | 15,0 | 6,9 | 4,9 | -1,0 | 17,5 | 93,2 | 99,2 | 93,0 | 99,7 |

Detección de excursiones a 30 minutos:

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 0,45 | 0,50 | 0,46 | 0,84 | 0,86 | 0,81 |
| Insulin + carbs, band 25-75 | 0,72 | 0,31 | 0,45 | 0,91 | 0,76 | 0,79 |
| Past doses only, median | 0,33 | 0,44 | 0,36 | 0,83 | 0,83 | 0,78 |
| Past doses only, band 25-75 | 0,68 | 0,27 | 0,40 | 0,90 | 0,73 | 0,75 |

Cobertura de banda a 30 minutos:

| Doses | 25-75 coverage % | 5-95 coverage % | 25-75 width | 5-95 width | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulin + carbs | 57,4 | 93,3 | 21,8 | 73,8 | 4,29 |
| Past doses only | 55,4 | 92,6 | 24,1 | 79,3 | 4,83 |

A 60 minutos, la configuración con insulina y carbohidratos (mediana) obtiene RMSE 29,4, MAE 20,8, MARD 15,9 %, Clarke A 73,7 y DTS A 73,4. Los valores por horizonte completos están en `metrics.json` del repositorio. No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en fp32 y está pensado para ejecución en CPU móvil mediante XNNPACK.
- GPU recomendadas: no aplica para el caso de uso principal (Android); para inferencia en servidor se puede ejecutar en CPU sin requisitos especiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna, aunque el despliegue objetivo es móvil.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato nativo), integración en T1DMDROID; no se publican artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo forma parte del zoo T1DMAI, pero no se detallan en la ficha las características de otras entradas del zoo ni de alternativas externas de forecasting de glucosa. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico, no está validado clínicamente y no debe usarse para decisiones de tratamiento ni de dosificación de insulina.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones erróneas fuera de distribución (pacientes, sensores o pautas no representados en MetaboNet o DiaData).
- La banda de cuantiles se construye con desplazamientos fijos por paso, no con una cabeza probabilística calibrada; la cobertura empírica a 30 minutos es del 57,4 % para el intervalo nominal del 50 % y del 93,3 % para el del 90 %, lo que indica una calibración imperfecta.
- El rendimiento en hipoglucemia es limitado: sensibilidad de 0,45 con la mediana y PPV de 0,31 con el borde de banda en la mejor configuración, lo que implica falsos positivos y negativos frecuentes.
- Solo se publica en fp32 para ExecuTorch/XNNPACK; no hay versiones cuantizadas ni formatos alternativos.
- No se especifican idiomas ni datos demográficos de entrenamiento, por lo que se desconoce su comportamiento en poblaciones distintas a las del dataset.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero la advertencia de uso exclusivo en investigación prevalece para cualquier aplicación clínica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/lstm-15h-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
