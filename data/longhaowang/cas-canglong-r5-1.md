# LonghaoWang/CAS-Canglong-R5.1

## Resumen

CAS-Canglong R5.1 es un sistema de predicción meteorológica subestacional (S2S, *subseasonal to seasonal*) de ámbito global desarrollado por LonghaoWang y publicado en Hugging Face bajo licencia MIT. Modela las variables atmosféricas con paso diario hasta 42 días (6 semanas), mediante cuatro redes neuronales en conjunto (*ensemble*) de 50 miembros cada una (200 miembros totales) sobre una rejilla de 1,5° y 41 campos.

El sistema se completa con dos componentes de aumento de detalle: T7b, un modelo de difusión de 23 M de parámetros que genera la textura de la precipitación semanal y de la radiación de onda larga saliente (OLR), y R5.1-SR, paso de superresolución que lleva los 41 campos semanales a 0,25° conservando la media de cada celda de 1,5°. Los pesos se distribuyen en formato safetensors con un total de 2,6 GB en el repositorio, y el código de inferencia está en el paquete WeatherPre (`weatherpre.canglong.r51`).

La relevancia del modelo radica en su validación en un periodo independiente (2020–2021, 510 casos de inicio y plazo) con métricas de correlación de anomalías (ACC) globales publicadas, lo que lo convierte en una alternativa reproducible y de código abierto frente a sistemas operativos cerrados de predicción subestacional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales en conjunto (4 redes diarias) más modelo de difusión de textura (T7b) y superresolución (R5.1-SR) |
| Parametros totales | Redes E1e/S3e: 55 M cada una; redes E2c/E3c: 142 M cada una; T7b: 23 M; total de los pesos no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; horizonte de predicción de 42 días (6 semanas) con paso diario, rejilla global de 1,5° y salida superresuelta a 0,25° |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de variables atmosféricas, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (redes diarias `E1e`, `S3e`, `E2c`, `E3c`; T7b; `superres`), más `inputs.safetensors`, `superres.json` y `config.json` |

## Arquitectura y entrenamiento

El componente principal son cuatro redes neuronales operadas como conjunto: E1e y S3e con 55 M de parámetros cada una, y E2c y E3c con 142 M de parámetros cada una. Cada red genera 50 miembros, sumando 200 miembros en total. La salida son 41 campos globales a 1,5° de resolución y con paso diario durante 6 semanas (42 días), con la particularidad de que la semana 1 comienza el día siguiente a la fecha de inicio. La entrada son las medias diarias del día de inicio y del día anterior en la rejilla 1,5° (90°N…88,5°S, 0…358,5°E), con precipitación en mm/día y flujo neto de onda larga superior negativo; los huecos de SST se rellenan con 271,46 K y los de hielo marino con 0.

Los dos módulos de detalle añaden granularidad espacial. T7b es un modelo de difusión de 23 M de parámetros que modela la textura de la precipitación semanal y la OLR, y R5.1-SR es un paso de superresolución que combina detalle estacional, pendientes locales, respuesta del viento sobre el terreno y residuales históricos emparejados, conservando la media de cada celda de 1,5° al pasar a 0,25°.

En cuanto a los datos, las redes diarias se entrenaron con ERA5 de 1979 a 2016. Los puntos de control y los mapas de sesgo usan 2017–2018 y las decisiones de diseño, 2019. El periodo 2020–2021 se abrió una sola vez, tras congelar el sistema, como test independiente. R5.1-SR se ajustó con 102 semanas de 2000–2016 y sus ajustes se eligieron con 12 semanas de 2017–2019. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo físico de regresión numérica, no de un modelo de lenguaje.

## Capacidades

- Predicción meteorológica subestacional: 42 días (6 semanas) con paso diario de 41 campos atmosféricos globales a 1,5°.
- Generación de conjuntos: 200 miembros (4 redes × 50 miembros), con salida de media y dispersión (`mean` y `spread`).
- Semanas de salida: 6 semanas × 13 campos en la salida del método `run`, con la semana 1 comenzando el día siguiente al inicio.
- Superresolución a 0,25°: R5.1-SR lleva los 41 campos semanales a 0,25° conservando la media de cada celda de 1,5°.
- Generación de textura: T7b produce textura plausible de precipitación semanal y OLR en miembros individuales (`refine=4` genera 16 miembros representativos con textura de T7b).
- Inferencia sin GPU sobre hindcasts publicados: `wp.forecast("canglong-r5.1", ...)` permite consultar hindcasts publicados sin GPU.
- Inferencia con cualquier fecha sobre GPU CUDA mediante la clase `CanglongR51`.
- Campos de entrada: media diaria de 41 variables; la documentación menciona explícitamente `t2m`, `z500` y `tp`.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni agentes; es un modelo numérico de predicción meteorológica.

## Casos de uso

- Predicción subestacional de temperatura a 2 m y altura geopotencial de 500 hPa: el modelo genera 6 semanas de pronóstico con ACC independiente de 0,919 (semana 1), 0,626 (semana 2) y 0,381 (semanas 3–6) en temperatura a 2 m, lo que permite planificación energética y de demanda estacional con antelación de semanas.
- Planificación agrícola y de recursos hídricos: la predicción de precipitación semanal con ACC de 0,627 (semana 1) y 0,401 (semana 2) sirve para decisiones de riego y siembra con horizonte de hasta 6 semanas.
- Investigación en ciencias del clima y S2S: el código abierto (paquete WeatherPre) y los pesos MIT permiten reproducir hindcasts, evaluar nuevas métricas y comparar con modelos operativos sin restricciones de licencia.
- Generación de campos de alta resolución para estudios de impacto local: R5.1-SR reduce el error a 0,25° frente a interpolación bilineal en los 41 campos (T2m −64 %, SST −77 %, precipitación −11 % con campos observados), útil para análisis regionales y de terreno.
- Evaluación probabilística de eventos extremos de lluvia: el conjunto de 200 miembros permite estimar probabilidades de precipitación semanal superior a 50 mm/día, con utilidad documentada únicamente en la semana 1.
- Desarrollo de sistemas de alerta temprana como componente de investigación: el modelo no sustituye avisos oficiales, pero su salida de conjunto puede alimentar prototipos de sistemas de alerta en entornos de I+D.
- Benchmarking de métodos de superresolución meteorológica: el par de módulos T7b y R5.1-SR, junto con los residuales históricos emparejados, sirve como referencia reproducible para comparar técnicas de downscaling.

## Benchmarks y rendimiento

Test independiente 2020–2021, media de 200 miembros, 510 casos de inicio y plazo, ACC global de anomalías a 1,5°:

| Variable | Semana 1 | Semana 2 | Semanas 3–6 |
|---|---|---|---|
| Precipitación | 0,627 | 0,401 | 0,220 |
| Temperatura a 2 m | 0,919 | 0,626 | 0,381 |
| Altura de 500 hPa | 0,953 | 0,637 | 0,324 |
| OLR | 0,856 | 0,600 | 0,346 |

Un criterio de aceptación no se cumplió: el área con precipitación semanal superior a 50 mm/día resultó un 10,9 % demasiado grande (límite del 10 %).

Rendimiento de R5.1-SR: con campos gruesos *observados* (16 semanas reservadas, 2022–2023) reduce el error a 0,25° frente a interpolación bilineal en los 41 campos (T2m −64 %, SST −77 %, precipitación −11 %). Con campos *pronosticados* la ganancia es mucho menor, porque domina el error de pronóstico: T2m −5,5 % y precipitación −1,1 % en las semanas 1–6 (8 semanas objetivo, 2020–2021).

La sección de comparación de la model card indica que los resultados están siendo calculados y se añadirán; no hay datos comparativos publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 2,6 GB en safetensors; las redes suman 394 M de parámetros (2 × 55 M + 2 × 142 M) más 23 M de T7b, lo que sitúa la inferencia en el rango de pocos GB en precisión completa, aunque el dato exacto no está publicado.
- GPU recomendadas: el código de inferencia con cualquier fecha requiere GPU CUDA (`CanglongR51.from_pretrained()`); no se especifican modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: no disponible. Los hindcasts publicados pueden consultarse sin GPU mediante `wp.forecast`.
- Opciones de despliegue: paquete Python WeatherPre instalado desde el repositorio GitHub (`pip install "weatherpre[canglong] @ git+https://github.com/GISWLH/WeatherPre.git"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia con el conjunto completo implica 200 miembros en 4 redes; el parámetro `refine=4` añade 16 miembros representativos con textura de T7b.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAS-Canglong R5.1 | Conjunto diario + difusión de textura + superresolución | 1,5° (0,25° tras R5.1-SR) | 42 días (paso diario) | MIT | Hugging Face + GitHub (WeatherPre) |
| CAS-Canglong V6 | Modelo hermano, pasos semanales | 0,25° | No disponible en la información | No disponible en la información | Hugging Face (LonghaoWang/CAS-Canglong-V6) |
| Otros modelos S2S de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que la comparación con otros sistemas está pendiente de cálculo; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Evaluado desde arranques ERA5: una ejecución en tiempo real necesita un análisis del mismo día, que no se proporciona.
- Las probabilidades de precipitación semanal superior a 50 mm/día solo son útiles en la semana 1.
- Los mapas de sesgo cubren 13 campos; los otros 28 son salida bruta del modelo sin corrección.
- La rejilla de la red no tiene fila en 90°S.
- El detalle muestreado en miembros individuales es plausible, no predicho: los errores de posición pueden crecer aunque la estructura parezca mejor.
- Un criterio de aceptación falló: el área con precipitación semanal superior a 50 mm/día fue un 10,9 % excesiva frente al límite del 10 %.
- La ganancia de R5.1-SR con pronósticos es pequeña (T2m −5,5 %, precipitación −1,1 % en semanas 1–6): añade detalle local, no habilidad de pronóstico.
- No es un sustituto de los avisos meteorológicos oficiales.
- Contiene información modificada del Copernicus Climate Change Service (ERA5); ni la Comisión Europea ni ECMWF son responsables de su uso.
- Sesgos conocidos más allá de los mapas de sesgo de 13 campos: no disponibles.
- Riesgo de alucinación: no procede (modelo numérico); los riesgos son de error de predicción y de textura plausible no predictiva.
- Restricciones de licencia: MIT para los pesos y el código de este repositorio; sin restricciones comerciales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/LonghaoWang/CAS-Canglong-R5.1
- Modelo hermano CAS-Canglong V6: https://huggingface.co/LonghaoWang/CAS-Canglong-V6
- Repositorio WeatherPre: https://github.com/GISWLH/WeatherPre
- Código del modelo (weatherpre.canglong.r51): https://github.com/GISWLH/WeatherPre/tree/main/weatherpre/canglong/r51
- Paper: no disponible en la información proporcionada.
- Blog o demo: no disponibles en la información proporcionada.
