# jagorev/aurora-models

## Resumen

Aurora forecast for Sweden: models es un repositorio de Hugging Face que agrupa una colección de modelos predictivos desarrollados como proyecto de estudiante para la asignatura KTH ID2223. Su objetivo es pronosticar el índice geomagnético Hp60 con tres horas de antelación, un indicador directamente relacionado con la actividad auroral y las tormentas geomagnéticas que afectan a Suecia. El repositorio no contiene un modelo de lenguaje, sino artefactos de machine learning clásico y series temporales.

Los modelos incluidos abarcan desde aproximaciones sencillas de persistencia y regresión lineal hasta XGBoost (con y sin densidad de viento solar) y un Temporal Fusion Transformer, además de un módulo de calibración de probabilidad de tormentas. El entrenamiento se realizó con datos del periodo 1995-2018, disponibles en el dataset enlazado aurora-data del mismo autor.

Es relevante como ejemplo docente de comparación entre técnicas de forecasting de series temporales aplicadas a datos geoespaciales, aunque no constituye un producto listo para producción ni un pronóstico oficial. El repositorio ocupa aproximadamente 0,3 GB y los pesos se distribuyen en formato `.joblib` (pickles de Python).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como LLM; coleccion de modelos de forecasting: persistencia, regresion lineal, XGBoost y Temporal Fusion Transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos `.joblib`, no cuantizables como modelos de lenguaje) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.joblib` (pickles de Python) |

## Arquitectura y entrenamiento

El repositorio reúne varios enfoques de predicción del índice Hp60 a tres horas vista: un baseline de persistencia, una regresión lineal, variantes de XGBoost con y sin la variable de densidad de viento solar, y un Temporal Fusion Transformer. Este último es una arquitectura de atención pensada específicamente para series temporales multivariantes con componentes estáticas y dinámicas, capaz de combinar variables exógenas como el viento solar.

El entrenamiento cubrió el periodo 1995-2018 con datos del dataset aurora-data alojado en Hugging Face. La model card no detalla el número de tokens (no aplica), el volumen de muestras, la composición del dataset ni si hubo procesos de calibración aparte de la mencionada calibración de probabilidad de tormentas. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Predicción del índice geomagnético Hp60 con horizonte de tres horas.
- Forecasting basado en persistencia como baseline de referencia.
- Regresión lineal sobre variables exógenas del entorno espacial.
- XGBoost con y sin la variable de densidad de viento solar.
- Temporal Fusion Transformer para series temporales multivariantes.
- Calibración de probabilidad de tormentas geomagnéticas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización auroral educativa: usar el modelo para mostrar en un cuaderno docente cómo se compara un baseline de persistencia con XGBoost y un TFT sobre la misma serie de Hp60.
- Investigación académica sobre forecasting geomagnético: reproducir los experimentos del proyecto KTH ID2223 con datos de 1995-2018 como punto de partida.
- Evaluación comparativa de técnicas de series temporales: medir la mejora que aporta incluir densidad de viento solar frente a modelos sin esa variable.
- Calibración de probabilidades de tormenta: utilizar el módulo de calibración para convertir puntuaciones en probabilidades interpretables en un contexto de divulgación.
- Integración en pipelines de datos espaciales: consumir los `.joblib` desde scripts de Python que procesen observaciones de viento solar y generen predicciones cada hora.
- Prototipado de alertas no oficiales: emplear las predicciones como señal preliminar en demostraciones o trabajos de clase, siempre etiquetadas como no oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos `.joblib` son de tamaño reducido y no requieren GPU para inferencia en la mayoría de casos, aunque no se documentan mediciones concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: los modelos de árboles y regresión pueden ejecutarse en CPU; el Temporal Fusion Transformer podría requerir GPU para reentrenamiento, sin datos publicados.
- Opciones de despliegue: carga directa con `joblib`/`pickle` en Python; no compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora forecast for Sweden: models | Forecasting (persistencia, regresion, XGBoost, TFT) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos equivalentes de forecasting geomagnetico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables de la misma categoria y mismo autor.

## Limitaciones y advertencias

- Los archivos `.joblib` son pickles de Python: deben cargarse únicamente si se confía en el repositorio, por riesgo de ejecución de código arbitrario.
- El propio autor advierte que no es un pronóstico oficial.
- Es un proyecto de estudiante de la asignatura KTH ID2223, sin proceso de revisión por pares documentado.
- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita.
- El horizonte predictivo se limita a tres horas y al índice Hp60.
- No se documentan sesgos, métricas de error ni validación fuera del periodo 1995-2018.
- El repositorio no está mantenido de forma visible (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jagorev/aurora-models
- Dataset asociado: https://huggingface.co/datasets/jagorev/aurora-data
