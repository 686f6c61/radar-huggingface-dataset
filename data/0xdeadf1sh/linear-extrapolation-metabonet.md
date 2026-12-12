# 0xdeadf1sh/linear-extrapolation-metabonet

## Resumen

Linear extrapolation - MetaboNet es un modelo de pronóstico de series temporales especializado en glucemia capilar continua (CGM) para pacientes con diabetes tipo 1. Lo desarrolla el autor independiente 0xdeadf1sh y se publica como parte del zoo T1DMAI, un conjunto de modelos orientados a la predicción de glucosa en sangre. Su función es proyectar los valores de glucosa cada 5 minutos hasta un horizonte de 120 minutos, devolviendo una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida mediante desplazamientos fijos por paso.

Se trata de un modelo base (baseline) deliberadamente simple: una extrapolación lineal a partir de las últimas lecturas, empaquetada en formato ExecuTorch con backend XNNPACK en fp32 para su ejecución en dispositivos Android dentro de la aplicación T1DMDROID. No es una red neuronal profunda ni un transformer; su interés es servir como referencia mínima contra la que comparar modelos más complejos del zoo.

El modelo se distribuye bajo licencia MIT, con uso exclusivamente de investigación, y no está validado clínicamente ni debe emplearse para decisiones de tratamiento o dosificación de insulina. Su contexto es de 6 pasos de 5 minutos (30 minutos de historial) y solo consume lecturas de glucosa, ignorando dosis de insulina u otras variables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extrapolación lineal (baseline, no red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | 6 pasos de 5 minutos (30 minutos de historial) |
| Tipos de cuantizacion | fp32 |
| Idiomas soportados | no disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal. Es una extrapolación lineal: ajusta una recta a las últimas lecturas de glucosa y la proyecta hacia delante en pasos de 5 minutos hasta 120 minutos. La banda de cuantiles se genera colocando desplazamientos fijos por paso alrededor de la mediana, con niveles 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95. El artefacto se empaqueta en ExecuTorch con backend XNNPACK en fp32 y se describe mediante el formato `t1dm-zoo-1` definido en el repositorio T1DMCOMMON.

El autor indica que fue entrenado sobre el split de entrenamiento de MetaboNet y DiaData, aunque al tratarse de una extrapolación lineal el ajuste efectivo es mínimo. Se publican dos variantes: `zoo-linear-extrapolation` (con las dosis posteriores al origen del pronóstico tal como se dan) y `zoo-linear-extrapolation-causal` (con las dosis puestas a cero). Como el modelo solo lee glucosa, ambas variantes producen el mismo pronóstico, según la model card. No se documentan innovaciones técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Pronóstico de glucemia a 30, 60, 90 y 120 minutos en mg/dL, con mediana y banda de cuantiles.
- Generación de alarmas de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda (q25 para hipo, q75 para hiper).
- Ejecución en dispositivo Android mediante ExecuTorch y XNNPACK, sin dependencia de servidor.
- Entrada exclusiva de glucosa: no consume dosis de insulina, carbohidratos ni otras covariables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Referencia base en investigación: sirve como línea de comparación mínima para evaluar modelos más complejos del zoo T1DMAI en el leaderboard de MetaboNet, ya que cualquier modelo predictivo debería superar esta extrapolación lineal.
- Detección temprana de hipoglucemia en investigación: la banda q25 permite generar alarmas con sensibilidad del 0,87 a 30 minutos, útil para estudiar umbrales de alerta en entornos controlados.
- Detección de hiperglucemia: la banda q75 ofrece una sensibilidad de 0,92 a 30 minutos, adecuada para prototipos de aviso en estudios observacionales.
- Validación de pipelines de despliegue móvil: al ser un artefacto ExecuTorch/XNNPACK ligero, permite probar la cadena de inferencia en Android (T1DMDROID) antes de integrar modelos más pesados.
- Análisis de cobertura de bandas: con coberturas del 53,5 % (nominal 50 %) y 91,7 % (nominal 90 %) a 30 minutos, sirve para calibrar métricas de intervalos de predicción en series de CGM.
- Estudio de degradación por horizonte: sus métricas por horizonte (RMSE de 30,7 a 30 min y 81,7 a 90 min) permiten caracterizar cómo decae la precisión de un baseline conforme crece el horizonte de predicción.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en el leaderboard de MetaboNet, solo glucosa). Se muestran a 30 y 60 minutos; a 90 minutos se incluyen las métricas principales.

| Horizonte | Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 30 min | Mediana | 30,7 | 20,7 | 15,6 | 75,5 | 98,6 | 74,8 | 97,3 |
| 30 min | Banda 25-75 | 22,5 | 10,5 | 7,6 | 87,6 | 99,3 | 87,3 | 98,5 |
| 60 min | Mediana | 59,2 | 41,7 | 31,4 | 49,4 | 92,3 | 48,6 | 86,9 |
| 60 min | Banda 25-75 | 41,2 | 20,2 | 14,5 | 76,3 | 96,1 | 76,0 | 93,5 |
| 90 min | Mediana | 81,7 | 59,9 | 45,3 | 35,4 | 84,6 | 34,6 | 75,9 |
| 90 min | Banda 25-75 | 52,9 | 26,6 | 19,3 | 71,0 | 92,9 | 70,8 | 89,2 |

Detección de excursiones (30 min):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Mediana | 0,72 | 0,26 | 0,40 | 0,85 | 0,76 | 0,75 |
| Banda 25-75 | 0,87 | 0,17 | 0,35 | 0,92 | 0,65 | 0,70 |

Cobertura de banda (30 min): 25-75 = 53,5 % (ancho 29,2), 5-95 = 91,7 % (ancho 107,7), pinball 6,72. A 60 min: 53,0 % y 92,5 %, pinball 12,94.

## Requisitos de hardware

- Inferencia en fp32 con ExecuTorch y XNNPACK; el tamaño del repositorio es de 0,0 GB, por lo que el artefacto es muy ligero.
- Diseñado para ejecución en Android (T1DMDROID); no requiere GPU dedicada.
- Cabe en cualquier dispositivo móvil moderno con soporte ExecuTorch; no necesita A100, H100 ni RTX 4090.
- Despliegue mediante el runtime ExecuTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo numérico).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos del zoo T1DMAI ni de alternativas comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Linear extrapolation - MetaboNet | no aplica (baseline lineal) | 6 pasos (30 min) | MIT | Hugging Face (ExecuTorch) |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para tratamiento ni para decisiones de dosificación de insulina.
- Al ser una extrapolación lineal, la precisión decae rápidamente con el horizonte: MARD del 15,6 % a 30 min frente al 45,3 % a 90 min en la mediana.
- El PPV de hipoglucemia es bajo (0,26 en mediana y 0,17 en banda a 30 min), lo que implica un riesgo elevado de falsos positivos en alarmas.
- Solo consume glucosa; ignora dosis de insulina, carbohidratos, actividad física y otras covariables, por lo que no captura la dinámica real de la glucemia.
- Contexto muy corto (30 minutos de historial), insuficiente para tendencias lentas o eventos prolongados.
- Sin soporte multilingüe ni de texto; no aplica a tareas de lenguaje.
- La licencia MIT permite uso comercial, pero la advertencia de uso solo para investigación prevalece sobre las decisiones clínicas.
- No se han documentado sesgos de población; la evaluación se limita al leaderboard de MetaboNet y DiaData.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/linear-extrapolation-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
