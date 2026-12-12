# 0xdeadf1sh/persistence-metabonet

## Resumen

Persistence - MetaboNet es un modelo de predicción de series temporales aplicado a glucemia en diabetes tipo 1, publicado por el autor 0xdeadf1sh en Hugging Face. Se trata de un modelo de referencia (baseline) que implementa una estrategia de persistencia: la última lectura de glucosa se arrastra hacia adelante para pronosticar los próximos 120 minutos en pasos de 5 minutos, en mg/dL. El modelo genera una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida mediante desplazamientos fijos por paso.

El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, lo que permite su ejecución en dispositivos Android dentro de la aplicación T1DMDROID. Forma parte del zoo T1DMAI y utiliza el formato descriptor t1dm-zoo-1 definido en el repositorio T1DMCOMMON. Su relevancia radica en servir como línea base reproducible y ejecutable en móvil para comparar modelos más complejos de pronóstico de glucemia.

Es importante subrayar que el modelo es exclusivamente para investigación: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento o dosificación de insulina. El modelo solo lee glucosa, por lo que cualquier configuración de dosis produce el mismo pronóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de persistencia (última lectura arrastrada); no se especifica arquitectura de red neuronal en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1 paso de 5 minutos |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento

El modelo se describe como un baseline de persistencia: el pronóstico consiste en arrastrar la última lectura de glucosa hacia adelante. La banda de cuantiles se genera mediante desplazamientos fijos por paso alrededor de la mediana, con niveles 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95. El contexto de entrada es de un único paso de 5 minutos.

Se indica que fue entrenado sobre el split de entrenamiento de MetaboNet y DiaData, aunque al tratarse de un baseline de persistencia no se detallan hiperparámetros, número de tokens ni procesos de RLHF/DPO. Se publican dos variantes: `zoo-persistence` (dosis dadas tras el origen del pronóstico) y `zoo-persistence-causal` (dosis puestas a cero). Dado que el modelo solo lee glucosa, ambas variantes producen el mismo pronóstico. La innovación técnica destacable es su empaquetado en ExecuTorch con XNNPACK para inferencia en Android.

## Capacidades

- Pronóstico de glucemia cada 5 minutos hasta 120 minutos en mg/dL.
- Generación de una mediana y una banda de cuantiles (0,05 a 0,95) por paso.
- Detección de excursiones de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) mediante los bordes de la banda q25 y q75.
- Ejecución en dispositivo Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (modelo numérico).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Línea base en investigación de pronóstico de glucemia: se usa como referencia mínima contra la que comparar modelos más complejos en el leaderboard de MetaboNet, ya que cualquier modelo debería superar la persistencia para justificar su complejidad.
- Validación de pipelines de evaluación: al ser determinista y simple, permite verificar que las métricas (RMSE, MAE, MARD, Clarke, DTS, CG-EGA) se calculan correctamente antes de evaluar modelos reales.
- Pruebas de integración en Android: sirve para validar el formato descriptor `t1dm-zoo-1` y la inferencia ExecuTorch/XNNPACK en T1DMDROID sin depender de un modelo pesado.
- Demostración de bandas de incertidumbre: permite ilustrar cómo se construyen y evalúan bandas de cuantiles (cobertura nominal 50 % y 90 %, pinball loss) en un contexto clínico simulado.
- Evaluación de detección de excursiones: útil para probar la lógica de alarmas de hipo e hiperglucemia basadas en los bordes de la banda, aunque su sensibilidad es limitada.
- Docencia y divulgación: ejemplo didáctico de pronóstico de series temporales con cuantiles en el ámbito de la diabetes tipo 1, sin riesgo clínico al estar marcado como solo investigación.

## Benchmarks y rendimiento

Resultados a 30 minutos (mg/dL y % en zona):

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucose only, median | 25,2 | 17,6 | 13,1 | +0,2 | 28,3 | 80,1 | 98,2 | 79,7 | 98,8 |
| Glucose only, band 25-75 | 17,5 | 8,1 | 5,7 | -0,9 | 20,0 | 91,3 | 99,2 | 91,1 | 99,5 |

Resultados a 60 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucose only, median | 40,0 | 28,5 | 21,3 | +0,3 | 46,2 | 61,4 | 95,8 | 61,0 | 95,0 |
| Glucose only, band 25-75 | 26,8 | 12,7 | 8,9 | -1,1 | 32,0 | 84,4 | 97,9 | 84,2 | 98,1 |

Resultados a 90 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucose only, median | 49,3 | 35,6 | 26,6 | +0,3 | 57,8 | 51,9 | 93,8 | 51,5 | 91,5 |
| Glucose only, band 25-75 | 31,8 | 15,1 | 10,6 | -1,1 | 38,7 | 81,4 | 97,0 | 81,3 | 97,1 |

Detección de excursiones a 30 minutos:

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Glucose only, median | 0,36 | 0,37 | 0,35 | 0,80 | 0,80 | 0,75 |
| Glucose only, band 25-75 | 0,71 | 0,23 | 0,37 | 0,88 | 0,69 | 0,72 |

Cobertura de banda a 30 minutos (nominal 50 % y 90 %):

| Doses | 25-75 coverage % | 5-95 coverage % | 25-75 width | 5-95 width | Pinball |
|---|---:|---:|---:|---:|---:|
| Glucose only | 55,9 | 92,3 | 27,0 | 89,9 | 5,56 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un baseline de persistencia y no se publican parámetros.
- GPU recomendadas: no aplica; el modelo está empaquetado para ejecución en Android con ExecuTorch y XNNPACK.
- Cabe en GPU de consumo: no disponible; el despliegue previsto es en dispositivo móvil, no en GPU.
- Opciones de despliegue: ExecuTorch con backend XNNPACK en Android (aplicación T1DMDROID); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Persistence - MetaboNet | no disponible | 1 paso de 5 min | Persistencia con bandas de cuantiles | MIT | Hugging Face, ExecuTorch |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | no disponible | Repositorio T1DMAI |
| Modelos del leaderboard MetaboNet | no disponible | no disponible | Pronóstico de glucemia | no disponible | Leaderboard MetaboNet |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo para investigación: no es un dispositivo médico, no está validado clínicamente y no debe usarse para tratamiento ni dosificación de insulina.
- Al ser un baseline de persistencia, su capacidad predictiva es limitada; los errores crecen con el horizonte (RMSE de 25,2 a 30 min frente a 49,3 a 90 min).
- La sensibilidad de detección de hipoglucemia es baja con la mediana (0,36 a 30 min) y mejora con la banda (0,71), pero con PPV bajo (0,23).
- El modelo solo lee glucosa, por lo que ignora dosis de insulina y otras variables; ambas variantes de dosis producen el mismo pronóstico.
- Contexto de un único paso de 5 minutos, lo que limita la captura de tendencias.
- No se especifican sesgos demográficos ni de población, pero al entrenarse en MetaboNet y DiaData puede no generalizar a otras cohortes.
- Riesgo de alucinación no aplica en sentido generativo, pero las bandas de cuantiles son desplazamientos fijos y pueden no reflejar la incertidumbre real.
- Licencia MIT permite uso comercial, pero la advertencia de solo investigación prevalece para cualquier uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/persistence-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
