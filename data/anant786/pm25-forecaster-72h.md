# ANANT786/pm25-forecaster-72h

## Resumen

PM2.5 Forecaster 72h es un modelo de series temporales desarrollado por ANANT786 (Anant Srivastav) que predice las concentraciones horarias de PM2.5 (partículas en suspensión de diámetro inferior a 2,5 micrómetros, en µg/m³) para las 72 horas siguientes en ocho ciudades: Delhi, Bangkok, Tokio, Hong Kong, Taipéi, Londres, Los Ángeles y Bogotá. A diferencia de un regresor puntual, emite tres cuantiles por hora (percentiles 10, 50 y 90), lo que configura una banda de incertidumbre del 80 %.

El modelo resuelve un problema clásico de calidad del aire: la predicción probabilística a corto plazo con datos meteorológicos como variables exógenas. Se trata de una red GRU encoder-decoder compartida entre ciudades, con un embedding aprendido de 16 dimensiones por ciudad, 2 capas y 128 unidades ocultas. El total de parámetros es de 322.307 (aproximadamente 1,3 MB en safetensors), lo que lo convierte en un modelo extremadamente ligero y desplegable en CPU.

Su relevancia radica en la combinación de horizonte largo (72 h), salida probabilística calibrada y un backtest honesto sobre un año retenido (diciembre de 2025 a noviembre de 2026), donde supera a la persistencia en las ocho ciudades y a un modelo de gradient boosting en siete de ocho. No es un modelo de lenguaje: es un modelo numérico de forecasting especializado, y debe evaluarse como tal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU encoder-decoder (2 capas, 128 unidades ocultas) con embedding de ciudad de 16 dimensiones |
| Parametros totales | 322.307 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 168 horas de entrada (7 días) + 72 horas de meteorología futura |
| Tipos de cuantizacion | no disponible (modelo de 1,3 MB; la cuantización no aporta ventaja práctica) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 1,3 MB) + normalization.json + predict.py |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder recurrente de tipo GRU. El encoder consume 7 días (168 horas) de PM2.5 en escala logarítmica y normalizada por ciudad, junto con variables meteorológicas; el decoder recibe las 72 horas siguientes de meteorología y emite tres cuantiles por hora. La predicción se formula como el cambio respecto a la última lectura observada, de modo que la hipótesis de "sin cambio" (persistencia) es el punto de partida del modelo. Las variables meteorológicas incluyen temperatura, humedad, precipitación, presión, velocidad y dirección del viento, altura de la capa límite, además de hora solar, día del año y día de la semana codificados como seno/coseno.

El entrenamiento utiliza pérdida pinball (quantile loss) para los tres cuantiles. La partición es estrictamente temporal: entrenamiento hasta agosto de 2025, validación de septiembre a noviembre de 2025 y test desde diciembre de 2025. Los datos provienen del archivo público de OpenAQ (promedio de 4-5 estaciones por ciudad) y de Open-Meteo para la meteorología (CC BY 4.0), cubriendo de enero de 2024 a noviembre de 2026. No se documenta uso de RLHF ni de ajuste por preferencias, lo cual es esperable en un modelo numérico.

## Capacidades

- Predicción probabilística de PM2.5 horaria a 72 horas vista, con cuantiles p10, p50 y p90.
- Modelado multi-ciudad mediante embedding aprendido compartido entre las ocho urbes soportadas.
- Incorporación de variables meteorológicas exógenas (temperatura, humedad, precipitación, presión, viento, altura de capa límite).
- Codificación de estacionalidad y ciclos temporales (hora solar, día del año, día de la semana).
- Inferencia autocontenida mediante `predict.py`, que solo requiere torch, pandas, numpy y safetensors.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo puramente numérico.

## Casos de uso

- Alertas de calidad del aire urbano: el modelo emite bandas p10-p90 por hora, lo que permite a un ayuntamiento activar avisos cuando el percentil 90 supera un umbral regulatorio con 72 horas de antelación.
- Planificación de actividad física al aire libre: una aplicación móvil podría mostrar ventanas horarias de menor exposición usando el cuantil 50 y la dispersión de la banda como indicador de fiabilidad.
- Gestión de episodios de contaminación en Delhi: con un error absoluto medio de 25,54 µg/m³ frente a los 38,46 de la persistencia, sirve para dimensionar restricciones de tráfico o escolares con antelación.
- Investigación epidemiológica: la salida probabilística alimenta modelos de exposición que necesitan distribuciones, no valores puntuales, para estimar intervalos de confianza en estudios de salud.
- Integración en sistemas de alerta temprana para colegios y residencias: el modelo es tan ligero (1,3 MB) que puede ejecutarse en CPU dentro de un servicio de bajo coste con actualizaciones cada 6 horas.
- Evaluación comparativa de políticas ambientales: al tener un backtest reproducible sobre un año retenido, permite contrastar escenarios contrafactuales de meteorología o de emisiones.
- Despliegue en edge o en dispositivos con recursos limitados: la inferencia no requiere GPU y cabe en cualquier contenedor.

## Benchmarks y rendimiento

Backtest sobre año retenido (diciembre de 2025 a noviembre de 2026), error absoluto medio en µg/m³ (menor es mejor):

| Ciudad | Media PM2.5 | Persistencia | Gradient boosting | Este modelo | Cobertura banda 80% |
|---|---|---|---|---|---|
| Delhi | 83,5 | 38,46 | 26,28 | 25,54 | 75% |
| Bangkok | 20,9 | 4,69 | 4,23 | 3,45 | 82% |
| Tokio | 8,7 | 4,65 | 3,07 | 2,85 | 75% |
| Hong Kong | 19,5 | 7,21 | 5,06 | 4,99 | 80% |
| Taipéi | 11,5 | 5,19 | 3,78 | 3,80 | 76% |
| Londres | 10,1 | 4,82 | 3,36 | 3,05 | 80% |
| Los Ángeles | 11,9 | 5,52 | 4,58 | 4,07 | 70% |
| Bogotá | 11,8 | 4,82 | 4,00 | 3,77 | 74% |
| **Promedio** | 22,2 | 9,42 | 6,79 | **6,44** | 77% |

El modelo supera a la persistencia en todas las ciudades (mejora media del 32 %) y al gradient boosting en siete de ocho (en Taipéi pierde por 0,02 µg/m³). La cobertura de la banda del 80 % es del 77 % de media, con el peor caso en Los Ángeles (70 %), lo que indica una banda ligeramente estrecha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el modelo completo pesa 1,3 MB.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos embebidos.
- Opciones de despliegue: inferencia directa con PyTorch mediante `predict.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño (322.307 parámetros) se espera una latencia de milisegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| PM2.5 Forecaster 72h | GRU encoder-decoder | 322.307 | 168 h entrada + 72 h salida | Probabilístico (3 cuantiles) | no disponible |
| Persistencia (baseline) | Regla | 0 | no aplica | Puntual | no aplica |
| Gradient boosting (baseline del autor) | Árboles | no disponible | misma ventana | Puntual | no disponible |

No se dispone de comparación con otros modelos públicos de forecasting de PM2.5 en la información proporcionada. Los dos baselines incluidos en la model card son la referencia directa.

## Limitaciones y advertencias

- Las entradas meteorológicas del backtest son reanálisis (lo que realmente ocurrió), no pronósticos. En uso real se alimentará con pronóstico meteorológico, por lo que los errores en producción serán mayores que los reportados.
- La banda del 80 % es ligeramente estrecha: contiene el 77 % de las lecturas de media y solo el 70 % en Los Ángeles. No debe interpretarse como una garantía de cobertura.
- Solo cubre ocho ciudades; el embedding de ciudad no se transfiere a ubicaciones nuevas.
- Delhi 2024 corresponde a una única estación; las estaciones gubernamentales entran en el archivo en 2025, lo que puede introducir inhomogeneidad en la serie.
- Huecos en los datos: Bogotá no tiene lecturas de abril a junio de 2026; Los Ángeles y Taipéi tienen trimestres parciales.
- La licencia no está declarada en la model card, lo que impide confirmar si el uso comercial está permitido. Conviene contactar con el autor antes de integrarlo en producción.
- Al ser un modelo numérico, no genera texto ni razonamiento: cualquier uso que requiera explicaciones o interacción conversacional necesita un componente adicional.
- No se han documentado sesgos específicos más allá de la cobertura geográfica y la dependencia de la calidad de los datos de OpenAQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/pm25-forecaster-72h
- Repositorio de código, pipeline y entrenamiento: https://github.com/Anant-srivastav/air-quality-forecaster
- OpenAQ (datos de calidad del aire): https://openaq.org
- Open-Meteo (datos meteorológicos, CC BY 4.0): https://open-meteo.com
