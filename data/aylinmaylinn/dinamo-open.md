# AylinMaylinn/Dinamo-Open

## Resumen

Dinamo Open es un modelo orientado a clasificación tabular y evaluación de riesgo financiero, publicado por el usuario AylinMaylinn en Hugging Face. No es un modelo de lenguaje generativo: combina ensambles de XGBoost para estimar probabilidades de deterioro financiero a partir de datos de filings (SEC company facts), un componente de análisis de titulares basado en el modelo de embeddings intfloat/multilingual-e5-small, y un módulo de simulación de precios con modelos de volatilidad para calcular probabilidades de drawdown.

El modelo resuelve un problema concreto: anticipar si el próximo informe trimestral de una empresa mostrará caída de ingresos o de margen operativo, y si esa debilidad puede coincidir con una caída significativa del precio. Se distribuye como un paquete de código Python con pesos safetensors y scripts de inferencia en CPU, con un tamaño de repositorio de 0,5 GB.

Es relevante porque propone una arquitectura híbrida (árboles + embeddings multilingües + simulación estocástica) ejecutable localmente sin GPU, con protocolo de evaluación histórica documentado. El autor declara explícitamente que el rendimiento en vivo no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: ensambles XGBoost (estándar y estacional) + embeddings multilingual-e5-small + modelo de volatilidad para simulación de precios |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; acepta hasta 48 titulares en 112 días y series de al menos 127-181 cierres) |
| Tipos de cuantizacion | no disponible (inferencia en CPU con pesos safetensors) |
| Idiomas soportados | Multilingüe en el componente de titulares (ejemplo con turco, inglés y alemán); el resto de tareas es numérico |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo combina tres componentes diferenciados. Para filings financieros, emplea ensambles XGBoost estándar y estacional entrenados con datos de SEC company facts y fechas de publicación; estima intervalos, detecta cambios de unidad y marca el primer signo de deterioro tras un trimestre estable. Para titulares, usa multilingual-e5-small para comparar cada titular con 72 ejemplos originales, elimina repeticiones y pondera más los titulares recientes; la métrica de tono se declara exploratoria y sin efecto directo sobre las estimaciones de precio. Para precios, combina trayectorias históricas con un modelo de volatilidad y multiplica el riesgo resultante por la probabilidad estimada de resultados débiles, asumiendo independencia; la tarea cripto devuelve 16 combinaciones de horizonte y umbral de pérdida.

Los datos de entrenamiento concretos (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El autor documenta que la evaluación cubre decisiones históricas resueltas de 2025-2026 y advierte que varios periodos semanales pueden referirse al mismo emisor y resultado, por lo que se examinaron repetidamente durante el desarrollo.

## Capacidades

- Clasificación tabular de riesgo financiero: probabilidad de caída de ingresos, de caída de margen operativo de al menos 2 puntos, y probabilidad combinada de cualquiera de los dos eventos (permite solapamiento).
- Estimación de intervalos y detección de cambios de unidad en series de filings.
- Análisis de titulares multilingüe: conteo de titulares distintos, días con cobertura y tono en rango −1 a +1, con ponderación temporal.
- Simulación de drawdown sobre series de precios: probabilidades de caída del 5% en 21 sesiones o del 10% en 63 sesiones, y 16 combinaciones horizonte/umbral para pares cripto.
- Comparación de cartera: ejecución sobre múltiples instrumentos con salida CSV (`portfolio.py`).
- Ejecución en CPU sin GPU, con verificación de integridad (`verify.py`) y comprobación de dependencias (`predict.py --check`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Vigilancia de riesgo de emisores cotizados: ejecutar `python predict.py stock fiscal.json` con cifras trimestrales comparables (ventas, ingreso operativo y fechas de divulgación) para obtener probabilidad de caída de ingresos o margen antes del próximo informe.
- Monitorización de titulares para detectar deterioro narrativo: procesar hasta 48 titulares de un emisor en 112 días con `python predict.py chain headlines.json` y comparar tono y frecuencia entre el periodo previo y la semana actual.
- Evaluación combinada de riesgo financiero y de precio: usar `python predict.py raw stock_raw.json` con cifras públicas y al menos 127 cierres para estimar si resultados débiles pueden coincidir con un drawdown.
- Análisis de riesgo en pares cripto: ejecutar `python predict.py crypto prices.json` con al menos 181 cierres diarios (182 para comparación) para obtener 16 combinaciones de horizonte y umbral de pérdida.
- Comparación de cartera multi-instrumento: `python portfolio.py portfolio.jsonl --csv` para priorizar emisores según exposición estimada.
- Sistemas de alerta temprana en CPU: integrar el paquete en pipelines locales sin GPU, con umbral de alerta del 50% sobre la probabilidad combinada, para equipos de análisis fundamental o gestión de riesgo.
- Auditoría reproducible: usar `verify.py` y los ficheros de evaluación (`validation.json`, `GUIDE.md`) para reproducir decisiones históricas con fecha de corte fija.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre decisiones históricas resueltas de 2025-2026, comparados con un modelo de referencia que nunca alerta ("always quiet"):

| Resultado | Decisiones | Precision | Recall | Accuracy | Always quiet |
|---|---:|---:|---:|---:|---:|
| Ingresos por debajo del año anterior | 19.485 | 74,02% | 76,05% | 83,48% | 67,39% |
| Margen con caída de al menos 2 puntos | 19.485 | 67,55% | 59,78% | 78,05% | 68,17% |
| Cualquiera de los dos resultados | 19.485 | 74,78% | 77,89% | 77,43% | 53,36% |
| Drawdown del 5% en 21 sesiones y estrés financiero | 153.348 | 55,49% | 36,55% | 79,09% | 77,46% |
| Drawdown del 10% en 63 sesiones y deterioro severo | 142.990 | 56,33% | 32,75% | 83,53% | 82,22% |

En el test de 63 sesiones, deterioro severo significa caída de ingresos de al menos el 5% o de margen operativo de al menos 3 puntos porcentuales; 8.325 de 14.778 alertas fueron correctas y el modelo omitió 17.094 eventos, con una ventaja de precisión frente a no alertar de 1,31 puntos porcentuales. El autor advierte que la tabla no mide rendimiento cripto, precisión de titulares ni retornos de trading.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse localmente sin GPU; el repositorio ocupa 0,5 GB.
- VRAM estimada: no disponible (no requiere GPU).
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier equipo consumer con Python 3.12 y espacio en disco suficiente (0,5 GB de pesos más dependencias).
- Opciones de despliegue: ejecución directa con Python (`predict.py`, `portfolio.py`) tras instalar dependencias con `requirements.txt`; descarga mediante `huggingface_hub` (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dinamo Open | Híbrido XGBoost + embeddings + simulación | no disponible | no aplica | Ver tabla de benchmarks | no disponible | Hugging Face, CPU |
| intfloat/multilingual-e5-small | Modelo de embeddings multilingüe | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelo "always quiet" (referencia del autor) | Baseline trivial | no aplica | no aplica | Accuracy 53,36%-82,22% según tarea | no aplica | Referencia interna |

No se dispone de comparativas con otros modelos de riesgo financiero tabular en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse antes de producción.
- Rendimiento en vivo no verificado: el autor indica que los periodos de evaluación se examinaron repetidamente durante el desarrollo y que varios periodos semanales pueden referirse al mismo emisor y resultado.
- Recall bajo en las tareas de drawdown (36,55% y 32,75%): el modelo omite una proporción alta de eventos reales en esos escenarios.
- La métrica de tono de titulares es exploratoria y no influye directamente en las estimaciones de precio.
- Los ejemplos de precios son simulados; la tabla de benchmarks no mide rendimiento cripto, precisión de titulares ni retornos de trading.
- La combinación de riesgo financiero y de precio asume independencia entre ambos, supuesto que puede no cumplirse en la práctica.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las estimaciones dependen de la calidad y comparabilidad de las cifras aportadas (cambios de unidad, datos no públicos en la fecha de decisión).
- Deben suministrarse solo cifras públicas en la fecha de decisión; si solo se conocen fechas de publicación, cada historia es usable al día siguiente (`line_dates: published`).
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/AylinMaylinn/Dinamo-Open
- Space de demostración: https://huggingface.co/spaces/AylinMaylinn/Dinamo-Open
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- API de SEC company facts: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- Referencia de entrada (GUIDE.md) y recuentos de evaluación (validation.json): incluidos en el repositorio del modelo.
