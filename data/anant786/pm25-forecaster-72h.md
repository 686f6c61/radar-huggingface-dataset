# ANANT786/pm25-forecaster-72h

## Resumen

pm25-forecaster-72h es un modelo de series temporales publicado por el usuario ANANT786 en Hugging Face, orientado a la predicción probabilística de la concentración de PM2.5 (µg/m³) con un horizonte de 72 horas. Cubre ocho ciudades (Delhi, Bangkok, Tokio, Hong Kong, Taipéi, Londres, Los Ángeles y Bogotá) y devuelve tres cuantiles por hora (percentiles 10, 50 y 90), lo que equivale a una banda de incertidumbre del 80%.

Se trata de un encoder-decoder basado en GRU compartido entre ciudades, con una embedding aprendida de 16 dimensiones por ciudad, 2 capas y 128 unidades ocultas. El modelo consume 7 días de historial de PM2.5 y variables meteorológicas y genera las 72 horas siguientes condicionadas por el pronóstico meteorológico. Con 322.307 parámetros (aproximadamente 1,3 MB en pesos safetensors), es un modelo muy ligero que puede ejecutarse en CPU.

Su relevancia radica en que ofrece predicciones calibradas con incertidumbre en lugar de una única estimación puntual, superando a la persistencia en las ocho ciudades y a un modelo de gradient boosting en siete de ocho en el backtest sobre un año reservado (diciembre de 2025 a noviembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder GRU con embedding de ciudad (2 capas, 128 unidades ocultas, embedding de 16 dimensiones) |
| Parámetros totales | 322.307 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 7 días (168 horas) de historial de entrada; horizonte de salida de 72 horas |
| Tipos de cuantización | no disponible (pesos en safetensors de 1,3 MB; el tamaño permite ejecución en CPU sin cuantizar) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder recurrente con celdas GRU compartidas entre todas las ciudades y una embedding aprendida de 16 dimensiones que identifica cada una. El encoder procesa 7 días de PM2.5 (escalado logarítmicamente y normalizado por ciudad) junto con variables meteorológicas; el decoder recibe las 72 horas siguientes de meteorología y emite tres cuantiles por hora. La predicción se formula como el cambio respecto a la última lectura observada, de modo que el punto de partida es "sin cambio". El entrenamiento emplea pérdida pinball (regresión por cuantiles), lo que produce directamente la banda del 80% (percentiles 10, 50 y 90).

Las variables de entrada incluyen temperatura, humedad, precipitación, presión, velocidad y dirección del viento, altura de la capa límite, además de codificaciones seno/coseno de la hora solar, el día del año y el día de la semana. La partición temporal es estricta: entrenamiento hasta agosto de 2025, validación de septiembre a noviembre de 2025 y test desde diciembre de 2025, de modo que el modelo nunca ve el futuro. Los datos de entrenamiento y evaluación proceden de mediciones horarias de PM2.5 de OpenAQ.

## Capacidades

- Predicción probabilística de PM2.5 a 72 horas con tres cuantiles por hora (10, 50 y 90), formando una banda de confianza del 80%.
- Pronóstico multi-ciudad con un único modelo compartido: ocho ciudades cubiertas (Delhi, Bangkok, Tokio, Hong Kong, Taipéi, Londres, Los Ángeles y Bogotá).
- Condicionamiento meteorológico: utiliza pronóstico de temperatura, humedad, precipitación, presión, viento y altura de la capa límite.
- Predicción del cambio respecto a la última lectura, lo que estabiliza la salida en horizontes cortos.
- Inferencia muy ligera (322.307 parámetros) apta para CPU y despliegue en entornos con recursos limitados.
- No dispone de tool calling, razonamiento multi-paso, capacidades multimodales ni generación de texto.

## Casos de uso

- Sistemas de alerta de calidad del aire municipal: el modelo emite cada 6 horas la banda del 80% para las siguientes 72 horas en ocho ciudades, lo que permite activar avisos cuando el percentil 90 supera umbrales regulatorios de PM2.5.
- Planificación de actividad al aire libre: aplicaciones móviles o paneles públicos que consultan el percentil 50 y el 90 para recomendar ventanas horarias con menor exposición, aprovechando que el modelo predice el cambio desde la lectura actual.
- Integración en redes de sensores de bajo coste: al requerir solo 322.307 parámetros y 1,3 MB de pesos, puede desplegarse en un servidor modesto o en el borde junto a estaciones de monitorización para generar pronósticos locales.
- Investigación en contaminación atmosférica: los cuantiles permiten cuantificar la incertidumbre del pronóstico por hora y comparar con la persistencia (MAE medio de 6,44 µg/m³ frente a 9,42 µg/m³ de la persistencia en el backtest).
- Evaluación de políticas públicas: simulaciones con datos meteorológicos pronosticados para estimar episodios de contaminación en los próximos tres días y planificar medidas de tráfico o restricciones industriales.
- Benchmarking de modelos de series temporales: el modelo proporciona una línea base reproducible (código en GitHub) frente a persistencia y gradient boosting, útil para comparar nuevas aproximaciones en el mismo conjunto de datos de OpenAQ.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en un backtest sobre un año reservado (diciembre de 2025 a noviembre de 2026) con emisiones cada 6 horas. MAE en µg/m³, menor es mejor.

| Ciudad | Pronósticos | PM2.5 media | Persistencia | Gradient boosting | Este modelo | Mejora vs persistencia | Cobertura banda 80% |
|---|---|---|---|---|---|---|---|
| Delhi | 1447 | 83,5 | 38,46 | 26,28 | 25,54 | 34% | 75% |
| Bangkok | 1448 | 20,9 | 4,69 | 4,23 | 3,45 | 26% | 82% |
| Tokio | 1380 | 8,7 | 4,65 | 3,07 | 2,85 | 39% | 75% |
| Hong Kong | 1178 | 19,5 | 7,21 | 5,06 | 4,99 | 31% | 80% |
| Taipéi | 1411 | 11,5 | 5,19 | 3,78 | 3,80 | 27% | 76% |
| Londres | 1448 | 10,1 | 4,82 | 3,36 | 3,05 | 37% | 80% |
| Los Ángeles | 737 | 11,9 | 5,52 | 4,58 | 4,07 | 26% | 70% |
| Bogotá | 997 | 11,8 | 4,82 | 4,00 | 3,77 | 22% | 74% |
| Media | no disponible | 22,2 | 9,42 | 6,79 | 6,44 | 32% | 77% |

El modelo supera a la persistencia en las ocho ciudades y al gradient boosting en siete de ocho (en Taipéi es 0,02 µg/m³ peor). La cobertura media de la banda del 80% es del 76,6% (0.766) según los metadatos del model-index, lo que indica una calibración ligeramente por debajo de la nominal.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (1,3 MB en safetensors); la memoria real depende del framework (PyTorch) y del tamaño de lote, pero el modelo cabe holgadamente en cualquier equipo.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada. También funciona en CPU de forma eficiente.
- Cabe en GPU consumer: sí, en todas las GPU actuales e incluso en dispositivos embebidos con Python y PyTorch.
- Opciones de despliegue: PyTorch nativo; no se documentan soportes específicos para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo GRU de series temporales).
- Latencia y throughput: no disponibles en la información proporcionada; dado el tamaño, se espera una inferencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pm25-forecaster-72h | GRU encoder-decoder | 322.307 | 7 días de entrada, 72 h de salida | Probabilístico (cuantiles) | MIT | Hugging Face |
| Persistencia (línea base) | Sin modelo | 0 | No aplica | Puntual | No aplica | Línea base del backtest |
| Gradient boosting (línea base) | Árboles | no disponible | No aplica | Puntual | No disponible | Línea base del backtest |
| Otros modelos de pronóstico de PM2.5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Como alternativas comparables solo se dispone de las líneas base del propio backtest (persistencia y gradient boosting), que son modelos puntuales sin banda de incertidumbre. No se identifican en la información proporcionada otros modelos públicos de pronóstico de PM2.5 comparables.

## Limitaciones y advertencias

- Sesgos y cobertura: la cobertura media de la banda del 80% es del 76,6%, ligeramente inferior a la nominal; en Los Ángeles baja al 70%, lo que indica subestimación de la incertidumbre en esa ciudad.
- Alcance geográfico restringido: solo cubre las ocho ciudades incluidas en el entrenamiento; no generaliza a otras ubicaciones sin reentrenamiento.
- Dependencia de datos meteorológicos: el pronóstico requiere las 72 horas de meteorología futura como entrada; la calidad del pronóstico depende de la fuente meteorológica externa.
- Rendimiento desigual: el error en Delhi (MAE de 25,54 µg/m³) es mucho mayor que en el resto debido a sus niveles medios de PM2.5 (83,5 µg/m³); las métricas absolutas no son directamente comparables entre ciudades.
- En Taipéi el modelo es ligeramente peor que el gradient boosting (3,80 frente a 3,78 µg/m³), por lo que la elección de modelo debe validarse por ciudad.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y proceden del propio autor; no hay publicación revisada por pares ni datos de terceros.
- Riesgo de deriva: el backtest cubre un único año reservado; el rendimiento en años con condiciones meteorológicas o episodios de contaminación atípicos no está documentado.
- Licencia MIT: permite uso comercial y modificación sin restricciones, siempre que se incluya el aviso de copyright.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es limitado y la documentación depende del README y del repositorio de GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ANANT786/pm25-forecaster-72h
- Código, pipeline de datos y entrenamiento: https://github.com/Anant-srivastav/air-quality-forecaster
- Demo (explorador de pronósticos): https://huggingface.co/spaces/ANANT786/pm25-forecast-explorer
- Fuente de datos: OpenAQ (mediciones horarias de PM2.5)
