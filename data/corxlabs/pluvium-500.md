# CorxLabs/Pluvium-500

## Resumen

Pluvium-500 es un modelo de predicción de precipitación desarrollado por Corx Labs, diseñado para pronosticar lluvia a resolución horaria y a escala local (parroquias, municipios y ciudades). El modelo forma parte del ecosistema Pluvium, un sistema híbrido que combina un ensemble multi-modelo de pronósticos meteorológicos globales (ECMWF ENS, HRES, AIFS, GEFS, GFS y GraphCast) con un modelo propio entrenado sobre datos de precipitación satelital. Pluvium-500 es la pieza que aporta la resolución temporal fina (hora a hora), mientras que el resto del sistema proporciona el pronóstico a 14 días.

El modelo se apoya en la arquitectura NatureV1 con extensiones propias y está pensado para operar en cualquier país entre 60° de latitud sur y 60° norte, con un enfoque inicial en el Caribe (Jamaica). Su relevancia radica en la combinación de pronóstico probabilístico de precipitación, detección de lluvia extrema y seguimiento de ciclones tropicales, con un sistema de post-procesado que aprende de forma online qué modelos globales son más fiables en cada región.

El proyecto se distribuye bajo licencia Apache 2.0, con un repositorio de 195,7 GB, y se encuentra en estado de desarrollo: el entrenamiento de Pluvium-500 no se ha completado (la primera ejecución se detuvo a los 138 minutos) y el pronóstico horario aún no está publicado. La parte operativa disponible hoy es el ensemble de post-procesado, que funciona sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NatureV1 con extensiones propias (modelo de series temporales geoespaciales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 195,7 GB; librería `pluvium`) |

## Arquitectura y entrenamiento

Pluvium-500 emplea la arquitectura NatureV1 con características extendidas, orientada a la predicción de series temporales geoespaciales de precipitación. El modelo se entrena sobre datos de precipitación satelital por país (aproximadamente un año de datos para el ajuste del ensemble) y está diseñado para ejecutarse en GPU durante el entrenamiento, aunque la inferencia del sistema de ensemble no requiere GPU. El entrenamiento de Pluvium-500 se realizó (parcialmente) en una RTX 6000 Blackwell de 96 GB, consumiendo el 95 % de la memoria de la tarjeta en cada paso; la primera ejecución se detuvo a los 138 minutos y no se ha completado.

El sistema completo combina seis fuentes de pronóstico global (ENS y HRES de ECMWF, AIFS de ECMWF, GEFS y GFS de NOAA, y GraphCast/AIGFS de NOAA) mediante un esquema de post-procesado que pondera cada fuente según su acierto histórico en la región, evaluado contra un año de precipitación satelital. Este post-procesado constituye la innovación principal: un ensemble adaptativo con aprendizaje online de los pesos por región, que no requiere GPU. La resolución espacial es de cuadrículas de aproximadamente 28 km.

## Capacidades

- Predicción probabilística de precipitación (lluvia/no lluvia) con horizontes de 1 a 14 días.
- Pronóstico por franjas de 6 horas para los primeros 3 días (7:00-13:00, 13:00-19:00, 19:00-01:00, 01:00-07:00 en Jamaica).
- Pronóstico horario (hora exacta) previsto para Pluvium-500, pendiente de entrenamiento completo y publicación.
- Detección de lluvia extrema (umbral de 50 mm) y probabilidades asociadas.
- Seguimiento de ciclones tropicales y huracanes (trayectorias), con menor error que ECMWF HRES y NOAA GFS en el Pacífico Este 2025 según la model card.
- Post-procesado multi-modelo con ponderación adaptativa por región.
- Cobertura geográfica para cualquier país entre 60° S y 60° N mediante código de país.
- Interfaz de línea de comandos (`pluvium now`) para consultas por país, lugar, parroquia y estado de tormentas.
- Capacidades multilingües: solo inglés.
- No dispone de tool calling, function calling ni capacidades de agente en el sentido de LLM; es un modelo de series temporales.

## Casos de uso

- **Pronóstico local de lluvia para municipios y parroquias**: el sistema permite consultar la probabilidad de lluvia por localidad (`--place "Port Antonio"`) y por parroquia (`--parishes`), adecuado para ayuntamientos, protección civil y planificación agrícola a escala local.
- **Alertas tempranas de lluvia extrema**: con umbrales de 50 mm y probabilidades por franja horaria, útil para sistemas de alerta ante inundaciones en el Caribe, aunque la model card advierte que los eventos de 50 mm son difíciles para todos los sistemas evaluados.
- **Seguimiento de ciclones tropicales**: el comando `--storms` muestra huracanes activos y el modelo ofrece trayectorias con menor error que HRES y GFS en el Pacífico Este 2025, útil para monitorización operativa.
- **Planificación de actividades al aire libre y logística**: la consulta por franjas de 6 horas en los primeros 3 días permite decidir ventanas horarias para eventos, obras o transporte.
- **Agricultura y gestión de recursos hídricos**: la predicción probabilística a 14 días y por regiones ayuda a planificar riego y cosechas, con la cautela de que más allá del día 10 la mejora sobre la climatología es limitada.
- **Investigación en post-procesado meteorológico**: el esquema de ponderación adaptativa de ensembles (ECMWF, NOAA, GraphCast) sirve como referencia para estudiar combinación de modelos físicos y de IA en precipitación.
- **Evaluación comparativa de modelos globales**: el sistema permite comparar el acierto de ENS, HRES, AIFS, GEFS, GFS y GraphCast por región y horizonte, útil para grupos de investigación en meteorología.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren al sistema Pluvium (ensemble), no a Pluvium-500 de forma aislada:

| Prueba | Resultado |
|---|---|
| Lluvia/no lluvia, días 1-10, seis regiones, un año | mejor de todos los sistemas en 6 de 6 regiones |
| Lluvia/no lluvia, días 11-14 | mejor en 5 de 6 regiones |
| Frente a cada sistema por separado, días 1-7 | mejor en 72 de 72 comparaciones (95 % confianza) |
| Días de 50 mm, versión 0.3, siete lugares | por delante de todos los sistemas en 15 de 28 casos |
| Invierno, días 1-3 | por delante solo en 2 de 6 regiones |
| Huracán Melissa (Jamaica), 2 días antes | peor: 66 % para 50 mm frente a 83-100 % de los sistemas crudos |
| Parte del día, Jamaica, días húmedos | 7,8 % mejor que el patrón habitual |
| Parte del día, elección del más húmedo | sin mejora: 66,7 % frente a 66,5 % |
| Trayectorias de huracanes, Pacífico Este 2025, 18 tormentas | menor error que ECMWF HRES y NOAA GFS en los 8 plazos |
| Trayectorias frente al pronóstico oficial del NHC | por detrás en todos los plazos: 125 frente a 100 millas náuticas a 5 días |

No se han publicado resultados de benchmarks específicos de Pluvium-500 en la información disponible.

## Requisitos de hardware

- **Inferencia del ensemble (parte operativa actual)**: no requiere GPU; funciona en cualquier ordenador convencional.
- **Entrenamiento de Pluvium-500**: requiere GPU de gran capacidad; la model card indica una RTX 6000 Blackwell de 96 GB, con uso del 95 % de la memoria por paso.
- **VRAM estimada para inferencia de Pluvium-500**: no disponible.
- **GPU recomendadas**: RTX 6000 Blackwell (96 GB) para entrenamiento; no se especifican requisitos para inferencia del modelo standalone.
- **¿Cabe en GPU de consumo?**: no disponible para Pluvium-500; el ensemble sí funciona sin GPU.
- **Opciones de despliegue**: paquete Python `pluvium` (`pip install pluvium`), con CLI `pluvium now`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluvium-500 | Series temporales geoespaciales (NatureV1) | ~28 km, horaria (pendiente) | 14 días (ensemble); horaria no publicada | Apache 2.0 | Repositorio HF, entrenamiento incompleto |
| GraphCast (NOAA AIGFS) | Modelo de IA meteorológico global | Global | 10 días | No disponible en la información | Usado como fuente del ensemble |
| ECMWF AIFS | Modelo de IA meteorológico global | Global | No disponible | No disponible en la información | Usado como fuente del ensemble |
| ECMWF HRES / ENS | Modelo físico global | Global | 15 días | No disponible en la información | Usado como fuente del ensemble |

No se dispone de datos comparativos de parámetros, contexto o rendimiento de Pluvium-500 frente a alternativas de su misma categoría (modelos de nowcasting de precipitación) en la información proporcionada.

## Limitaciones y advertencias

- **Entrenamiento incompleto**: Pluvium-500 no ha terminado su entrenamiento (primera ejecución detenida a los 138 minutos); el pronóstico horario no está publicado.
- **Resolución temporal limitada**: solo franjas de 6 horas en los primeros 3 días; la hora exacta depende de Pluvium-500, aún no disponible.
- **Resolución espacial de ~28 km**: localidades más cercanas que esa distancia comparten el mismo pronóstico.
- **Validación solo con satélite**: no se ha contrastado con pluviómetros, lo que puede introducir sesgos frente a mediciones en superficie.
- **Aprendizaje online limitado**: los datos de precipitación satelital se publican con 4,5 meses de retraso, por lo que el sistema no aprende de la última semana.
- **Horizonte más allá del día 10**: la mejora sobre la climatología es escasa.
- **Eventos extremos de 50 mm**: difíciles para todos los sistemas evaluados; en el huracán Melissa el sistema quedó por debajo de los modelos crudos.
- **Trayectorias de huracanes**: por detrás del pronóstico oficial del NHC (125 frente a 100 millas náuticas a 5 días).
- **Idioma**: solo inglés.
- **Licencia**: Apache 2.0 permite uso comercial, pero el estado incompleto del modelo y la ausencia de validación con pluviómetros desaconsejan su uso operativo crítico sin evaluación adicional.
- **Riesgo de alucinación**: no aplica en el sentido de LLM, pero existe riesgo de pronósticos poco fiables en eventos extremos y en horizontes largos.

## Enlaces

- Hugging Face: https://huggingface.co/CorxLabs/Pluvium-500
- Documentación larga: docs/GUIDE.md (en el repositorio)
- Instrucciones de entrenamiento: docs/TRAINING.md (en el repositorio)
- Registro de cambios: CHANGELOG.md (en el repositorio)
- Notebook de entrenamiento: notebooks/pluvium_everything.py (en el repositorio)
