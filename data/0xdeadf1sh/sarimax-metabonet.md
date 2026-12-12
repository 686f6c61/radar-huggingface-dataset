# 0xdeadf1sh/sarimax-metabonet

## Resumen

SARIMAX - MetaboNet es un modelo de previsión de series temporales especializado en la predicción de glucosa en sangre para pacientes con diabetes tipo 1 (T1DM). Lo desarrolla el autor independiente 0xdeadf1sh como parte del zoo de modelos T1DMAI, y se distribuye empaquetado en formato ExecuTorch con backend XNNPACK en fp32, lo que permite su ejecución en dispositivos Android dentro de la aplicación T1DMDROID. El modelo genera una previsión cada 5 minutos para los siguientes 120 minutos en mg/dL, ofreciendo una mediana y una banda de cuantiles en los niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.

A diferencia de los modelos neuronales habituales, se trata de un modelo estadístico clásico (SARIMAX) que incorpora variables exógenas: dosis de insulina e ingesta de carbohidratos. Se ofrecen dos variantes: una que recibe las dosis posteriores al origen de la previsión y otra causal que solo ve las dosis anteriores al origen. El contexto de entrada es de 96 pasos de 5 minutos (8 horas). El modelo se entrenó con el split de entrenamiento de MetaboNet y con DiaData.

Es relevante porque demuestra que un modelo estadístico clásico con variables exógenas puede ofrecer previsiones probabilísticas calibradas y ejecutarse en un móvil, compitiendo en la tarea concreta de previsión glucémica con modelos más pesados. La licencia es MIT, aunque el autor restringe explícitamente el uso a investigación y prohíbe su uso para decisiones de tratamiento o dosificación de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SARIMAX (modelo estadistico de series temporales con variables exogenas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 pasos de 5 minutos (8 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (no aplica, salida numerica) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, mas descriptor JSON (`t1dm-zoo-1`) |

## Arquitectura y entrenamiento

El modelo es un SARIMAX, es decir, una regresión autorregresiva integrada de media móvil estacional con variables exógenas. La salida no es una única serie, sino una mediana mas una banda de cuantiles construida mediante desplazamientos fijos por paso sobre la mediana. La entrada son 96 pasos de 5 minutos de contexto (8 horas) y las variables exógenas de insulina y carbohidratos. Existen dos variantes: `zoo-sarimax`, que recibe las dosis dadas después del origen de la previsión, y `zoo-sarimax-causal`, que solo ve las dosis anteriores al origen (las posteriores se ponen a cero).

El entrenamiento se realizó sobre el split de entrenamiento de MetaboNet y sobre DiaData. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo ajuste por RLHF o DPO (no aplica en un modelo estadístico de este tipo). La innovación principal es el empaquetado en ExecuTorch con XNNPACK para inferencia en Android y el formato de descriptor `t1dm-zoo-1` que estandariza la integración en el zoo T1DMAI. La evaluación se realiza sobre el leaderboard en vivo de MetaboNet, puntuando cada previsión dos veces: la mediana y la proyección de banda (el punto de la banda 25-75 más cercano al valor de CGM).

## Capacidades

- Previsión de glucosa en sangre cada 5 minutos para un horizonte de hasta 120 minutos, en mg/dL.
- Salida probabilística: mediana y banda de cuantiles en 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Incorporación de variables exógenas: dosis de insulina e ingesta de carbohidratos.
- Dos modos de operación: con dosis posteriores al origen (given) y causal (solo dosis pasadas).
- Detección de excursiones: alarmas de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda (q25 y q75).
- Ejecución en dispositivo Android mediante ExecuTorch y XNNPACK en fp32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; su ámbito es exclusivamente la previsión numérica de series temporales.

## Casos de uso

- Investigación en previsión glucémica: el modelo sirve como línea base clásica frente a modelos neuronales en el leaderboard de MetaboNet, permitiendo comparar el rendimiento de un SARIMAX con variables exógenas frente a arquitecturas más complejas.
- Aplicaciones móviles de monitorización para pacientes con T1DM: al ejecutarse en Android vía ExecuTorch, puede integrarse en apps que muestran una previsión de 120 minutos y una banda de incertidumbre sin enviar datos a la nube.
- Evaluación de estrategias de dosificación en simulación: la variante con dosis dadas permite estudiar cómo cambia la previsión al alimentar el modelo con distintas pautas de insulina y carbohidratos, siempre en contexto de investigación.
- Análisis de sensibilidad a las entradas exógenas: comparando las variantes insulin+carbs, insulin only, carbs only y no doses se puede cuantificar cuánto aporta cada variable a la previsión.
- Detección temprana de excursiones glucémicas: las alarmas basadas en los bordes q25/q75 permiten generar avisos de hipo o hiperglucemia con una sensibilidad de 0,78-0,91 según el horizonte y el tipo de excursión.
- Estudio de calibración de bandas de predicción: el modelo publica cobertura de banda a niveles nominales del 50 % y 90 %, útil para investigar la fiabilidad de intervalos en series fisiológicas.
- Docencia y reproducción de pipelines: el formato descriptor `t1dm-zoo-1` y el zoo T1DMAI facilitan reproducir la integración de un modelo estadístico en un pipeline de despliegue en dispositivo.

## Benchmarks y rendimiento

Resultados a 30 minutos (metabonet live leaderboard), en mg/dL y porcentaje en zona:

| Prevision | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, mediana | 22,0 | 15,3 | 11,5 | +0,8 | 24,3 | 84,2 | 98,7 | 83,9 | 99,1 |
| Insulin + carbs, banda 25-75 | 15,5 | 7,1 | 5,0 | -0,7 | 17,3 | 92,8 | 99,4 | 92,7 | 99,6 |
| Insulin only, mediana | 22,5 | 15,6 | 11,7 | +0,7 | 24,8 | 83,5 | 98,6 | 83,2 | 99,1 |
| Insulin only, banda 25-75 | 15,8 | 7,3 | 5,2 | -0,9 | 17,8 | 92,5 | 99,4 | 92,4 | 99,6 |
| Carbs only, mediana | 22,2 | 15,3 | 11,5 | +0,2 | 24,4 | 84,2 | 98,8 | 83,9 | 99,1 |
| Carbs only, banda 25-75 | 15,7 | 7,2 | 5,1 | -0,8 | 17,5 | 92,7 | 99,4 | 92,5 | 99,6 |
| No doses, mediana | 22,3 | 15,4 | 11,5 | +0,1 | 24,6 | 84,0 | 98,7 | 83,7 | 99,1 |
| No doses, banda 25-75 | 15,8 | 7,2 | 5,1 | -1,0 | 17,7 | 92,6 | 99,4 | 92,5 | 99,6 |
| Past doses only, mediana | 22,1 | 15,3 | 11,5 | +0,8 | 24,3 | 84,2 | 98,7 | 83,9 | 99,1 |
| Past doses only, banda 25-75 | 15,5 | 7,1 | 5,0 | -0,7 | 17,4 | 92,8 | 99,4 | 92,7 | 99,6 |

Resultados a 60 minutos (parciales, datos disponibles en la informacion proporcionada):

| Prevision | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, mediana | 37,9 | 27,1 | 20,5 | +1,9 | 43,4 | 63,4 | 96,2 | 63,2 | 95,5 |

CG-EGA a 30 minutos (% de previsiones en cada region):

| Prevision | AP hypo | BE hypo | EP hypo | AP eu | BE eu | EP eu | AP hyper | BE hyper | EP hyper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, mediana | 70,0 | 0,0 | 30,0 | 98,4 | 1,6 | 0,1 | 95,5 | 4,2 | 0,3 |
| Insulin + carbs, banda 25-75 | 91,4 | 0,0 | 8,6 | 99,3 | 0,7 | 0,0 | 97,8 | 2,0 | 0,2 |
| Past doses only, mediana | 70,3 | 0,0 | 29,7 | 98,4 | 1,6 | 0,1 | 95,5 | 4,2 | 0,3 |
| Past doses only, banda 25-75 | 91,5 | 0,0 | 8,5 | 99,3 | 0,7 | 0,0 | 97,8 | 2,0 | 0,2 |

Deteccion de excursiones a 30 minutos:

| Prevision | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, mediana | 0,47 | 0,40 | 0,41 | 0,85 | 0,82 | 0,79 |
| Insulin + carbs, banda 25-75 | 0,78 | 0,26 | 0,42 | 0,91 | 0,73 | 0,75 |
| Past doses only, mediana | 0,47 | 0,40 | 0,41 | 0,85 | 0,82 | 0,79 |
| Past doses only, banda 25-75 | 0,78 | 0,25 | 0,42 | 0,91 | 0,73 | 0,75 |

Cobertura de banda a 30 minutos:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulin + carbs | 54,9 | 92,4 | 23,3 | 79,6 | 4,85 |
| Insulin only | 53,9 | 92,1 | 23,3 | 79,5 | 4,94 |
| Carbs only | 55,1 | 92,3 | 23,3 | 79,5 | 4,88 |
| No doses | 54,9 | 92,2 | 23,3 | 79,5 | 4,91 |
| Past doses only | 55,0 | 92,4 | 23,3 | 79,5 | 4,86 |

Los datos completos por horizonte están en `metrics.json` del repositorio. No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- El modelo se distribuye en fp32 como `.pte` de ExecuTorch con XNNPACK; el tamaño del repositorio es de 0,0 GB (inferior a 0,1 GB), por lo que la huella de memoria es muy reducida.
- Diseñado para ejecución en Android mediante ExecuTorch, no requiere GPU de servidor.
- No requiere A100, H100 ni RTX 4090; cabe en dispositivos móviles y en cualquier GPU consumer por su tamaño mínimo.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato nativo publicado); no se distribuyen pesos en GGUF, safetensors ni otros formatos, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de previsión glucémica (por ejemplo, otros modelos del zoo T1DMAI u otras líneas base del leaderboard de MetaboNet) con parámetros, contexto, rendimiento y licencia verificables. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SARIMAX - MetaboNet | no disponible (estadistico) | 96 pasos de 5 min | ver benchmarks | MIT | Hugging Face, ExecuTorch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor declara explícitamente que no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento ni de dosificación de insulina.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de previsión errónea: a 60 minutos el RMSE de la mediana sube a 37,9 mg/dL y el Clarke A cae a 63,4, lo que indica degradación notable con el horizonte.
- Detección de hipoglucemia limitada: la sensibilidad con la mediana es de 0,47 y el PPV de 0,40, con un MCC de 0,41; solo la banda 25-75 mejora la sensibilidad a 0,78 a costa de un PPV de 0,26.
- Bandas ligeramente sobrecubiertas: la cobertura 25-75 es del 54,9 % frente al 50 % nominal y la 5-95 del 92,4 % frente al 90 % nominal, lo que indica intervalos algo conservadores.
- El rendimiento depende de la calidad y disponibilidad de las variables exógenas (insulina y carbohidratos); la variante causal no ve dosis posteriores al origen.
- Contexto fijo de 96 pasos de 5 minutos; no admite ventanas arbitrarias ni otros intervalos de muestreo sin reentrenamiento.
- Sin capacidades de texto, multilingües, tool calling ni agentes; su ámbito es estrictamente numérico.
- Licencia MIT permite uso comercial según los términos de la licencia, pero la advertencia del autor restringe el uso clínico y de dosificación con independencia de la licencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/sarimax-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
