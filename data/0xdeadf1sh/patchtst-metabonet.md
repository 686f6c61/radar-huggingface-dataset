# 0xdeadf1sh/patchtst-metabonet

## Resumen

PatchTST - MetaboNet es un modelo de series temporales especializado en la predicción de glucosa en sangre para pacientes con diabetes tipo 1 (T1DM). Lo desarrolla el autor independiente 0xdeadf1sh y forma parte del zoo de modelos T1DMAI, con despliegue móvil a través de T1DMDROID en Android. El modelo pronostica los niveles de glucosa cada 5 minutos para los próximos 120 minutos, en mg/dL, devolviendo una mediana junto con una banda de cuantiles (0,05; 0,1; 0,25; 0,5; 0,75; 0,9; 0,95) generada mediante desplazamientos fijos por paso.

La arquitectura es un transformer basado en parches (PatchTST), una familia consolidada en forecasting de series temporales que divide la secuencia de entrada en parches y los procesa con atención. El modelo se ha entrenado sobre el split de entrenamiento de MetaboNet y DiaData, y se distribuye en formato ExecuTorch con backend XNNPACK en fp32, lo que permite inferencia en dispositivos móviles sin necesidad de infraestructura de servidor.

Su relevancia radica en dos aspectos: por un lado, aborda un problema clínico real como es la predicción de hipoglucemias e hiperglucemias con antelación; por otro, lo hace con un formato de despliegue orientado a dispositivos de consumo (Android), algo poco habitual en modelos de forecasting médico. Existe una variante causal que solo ve dosis anteriores al origen del pronóstico, y una variante que recibe dosis de insulina y carbohidratos posteriores al origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTST (transformer basado en parches) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo no linguistico, salida numerica) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, mas descriptor JSON (`t1dm-zoo-1`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PatchTST, un transformer diseñado para forecasting de series temporales que segmenta la serie de entrada en parches (patches) y aplica mecanismos de atención sobre ellos. La entrada es una ventana de contexto de 72 pasos temporales de 5 minutos cada uno, es decir, 6 horas de historial de monitorización continua de glucosa (CGM) junto con las dosis de insulina y carbohidratos según la variante. La salida es un pronóstico de 120 minutos (24 pasos) con una mediana y una banda de cuantiles construida mediante offsets fijos por paso, no mediante un cabezal de regresión cuantílica entrenado de forma independiente.

El entrenamiento se realizó sobre el split de entrenamiento de MetaboNet y sobre DiaData. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de forecasting numérico). Existen dos variantes: `zoo-patchtst`, que recibe las dosis de insulina y carbohidratos posteriores al origen del pronóstico, y `zoo-patchtst-causal`, que solo ve las dosis anteriores al origen. El modelo se distribuye compilado con ExecuTorch y XNNPACK en fp32, lo que sugiere una orientación clara a inferencia en dispositivo (edge).

## Capacidades

- Pronóstico de glucosa en sangre cada 5 minutos para un horizonte de 120 minutos, en mg/dL.
- Salida probabilística: mediana más banda de cuantiles en los niveles 0,05; 0,1; 0,25; 0,5; 0,75; 0,9; 0,95.
- Detección de excursiones de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) mediante los bordes de la banda (q25 para hipo, q75 para hiper).
- Dos modos de operación según el tratamiento de las dosis: con dosis futuras conocidas (insulina y carbohidratos) o causal (solo dosis pasadas).
- Inferencia en dispositivo Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de series temporales, no un modelo de lenguaje.

## Casos de uso

- Predicción de hipoglucemias nocturnas: el modelo genera una banda de cuantiles a 120 minutos que permite activar alarmas tempranas cuando el borde q25 cae por debajo de 70 mg/dL, con una sensibilidad reportada de 0,79 en el horizonte de 30 minutos para la variante con insulina y carbohidratos.
- Ajuste de dosis de insulina en investigación: la variante con dosis conocidas permite simular escenarios de dosificación y evaluar el impacto previsto en la glucosa, siempre en contexto de investigación y nunca para decisiones clínicas.
- Aplicaciones móviles de monitorización: al compilarse a ExecuTorch con XNNPACK y ocupar un repositorio de 0,0 GB, puede integrarse en apps Android que funcionen sin conexión y sin enviar datos clínicos a servidores externos.
- Análisis retrospectivo de datos CGM: el modelo puede ejecutarse sobre registros históricos para generar pronósticos y compararlos con los valores reales, evaluando la calidad del control glucémico.
- Investigación en sistemas de páncreas artificial: el pronóstico con banda de incertidumbre puede alimentar controladores predictivos (MPC) en entornos de simulación.
- Detección de hiperglucemia postprandial: la variante con carbohidratos permite anticipar picos tras comidas con una sensibilidad de 0,92 en el horizonte de 30 minutos para la banda 25-75.
- Evaluación comparativa de algoritmos de forecasting: al publicar métricas detalladas (RMSE, MAE, MARD, Clarke, DTS, CG-EGA, cobertura de banda, pinball), sirve como baseline reproducible en el leaderboard de MetaboNet.

## Benchmarks y rendimiento

Resultados a 30 minutos sobre el leaderboard de MetaboNet (mg/dL y porcentaje en zona):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 17,9 | 12,3 | 9,3 | 89,3 | 99,0 | 89,0 | 99,6 |
| Insulina + carbohidratos, banda 25-75 | 12,3 | 5,4 | 3,9 | 95,3 | 99,5 | 95,2 | 99,8 |
| Solo insulina, mediana | 19,1 | 13,2 | 10,0 | 87,2 | 98,9 | 86,9 | 99,6 |
| Solo insulina, banda 25-75 | 13,3 | 6,2 | 4,5 | 94,3 | 99,4 | 94,1 | 99,8 |
| Solo carbohidratos, mediana | 22,0 | 15,4 | 11,7 | 83,4 | 98,6 | 83,1 | 99,1 |
| Solo carbohidratos, banda 25-75 | 16,1 | 7,9 | 5,8 | 91,7 | 99,2 | 91,6 | 99,6 |
| Sin dosis, mediana | 20,9 | 14,5 | 10,9 | 85,3 | 98,5 | 85,1 | 99,3 |
| Sin dosis, banda 25-75 | 15,0 | 7,1 | 5,1 | 92,9 | 99,2 | 92,8 | 99,7 |
| Solo dosis pasadas, mediana | 20,4 | 14,2 | 10,8 | 85,8 | 98,5 | 85,6 | 99,4 |
| Solo dosis pasadas, banda 25-75 | 14,2 | 6,5 | 4,7 | 93,8 | 99,3 | 93,6 | 99,7 |

Detección de excursiones a 30 minutos (bordes de banda para las filas de banda):

| Forecast | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0,57 | 0,50 | 0,52 | 0,86 | 0,87 | 0,83 |
| Insulina + carbohidratos, banda 25-75 | 0,79 | 0,32 | 0,48 | 0,92 | 0,77 | 0,80 |
| Solo insulina, banda 25-75 | 0,77 | 0,31 | 0,46 | 0,91 | 0,77 | 0,79 |
| Solo dosis pasadas, banda 25-75 | 0,70 | 0,31 | 0,44 | 0,91 | 0,75 | 0,77 |

Cobertura de banda (nominal 50 % y 90 %) a 30 minutos:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 57,8 | 93,8 | 20,3 | 70,2 | 3,97 |
| Solo insulina | 55,0 | 92,7 | 20,3 | 70,2 | 4,21 |
| Solo carbohidratos | 48,9 | 89,9 | 20,3 | 70,2 | 4,85 |
| Sin dosis | 51,6 | 91,1 | 20,3 | 70,2 | 4,58 |
| Solo dosis pasadas | 55,4 | 92,6 | 22,1 | 74,7 | 4,51 |

Resultados a 60 minutos (parciales, según la información disponible):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 28,6 | 20,1 | 15,2 | 75,3 | 97,7 | 74,9 | 98,3 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en fp32 para ExecuTorch y no se publican recuentos de parámetros ni tamaño de pesos.
- GPU recomendadas: no aplica para el despliegue previsto; el modelo está pensado para CPU móvil vía XNNPACK.
- Cabe en GPU de consumo: sí, con total probabilidad, dado que el repositorio ocupa 0,0 GB y el despliegue objetivo es Android; no se especifican requisitos mínimos.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`), integración en T1DMDROID para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo se evalúa en el leaderboard de MetaboNet frente a otros competidores, pero no se detallan sus nombres, parámetros ni licencias. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento o dosificación de insulina. El propio autor lo advierte con una etiqueta de precaución.
- Riesgo de alucinación en sentido figurado: como modelo numérico, puede generar pronósticos plausibles pero incorrectos, especialmente en regímenes con dosis futuras desconocidas (variante causal), donde la sensibilidad de hipoglucemia cae a 0,38 en la mediana.
- Cobertura de banda imperfecta: la banda 25-75 nominal del 50 % cubre entre el 48,9 % y el 57,8 % según el escenario, y la 5-95 nominal del 90 % cubre entre el 89,9 % y el 93,8 %, lo que indica una calibración aceptable pero no perfecta.
- Dependencia de la calidad de los datos CGM: el modelo asume una monitorización continua con pasos de 5 minutos; huecos, artefactos o calibraciones deficientes pueden degradar el pronóstico.
- Limitación de contexto: 72 pasos (6 horas) de historial; eventos anteriores a esa ventana no se consideran.
- Idiomas: no aplica, pero la salida está limitada a mg/dL y a un horizonte fijo de 120 minutos.
- Licencia MIT: permite uso comercial, pero la advertencia de uso exclusivo en investigación prevalece sobre cualquier uso clínico.
- Sin métricas publicadas a 120 minutos en la información disponible; los resultados completos a 60 y 120 minutos están parcialmente truncados en la model card proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/patchtst-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
