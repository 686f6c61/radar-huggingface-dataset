# aerostratospheric/uogw-tornado-trends

## Resumen

UOGW Tornado Trends Suite es un paquete de modelos tabulares de scikit-learn publicados por Aerostratospheric (Midwest Stratospheric Data Systems), una organizacion sin animo de lucro de Illinois, para investigacion climatologica de tornados y cribado de tendencias en el Medio Oeste de Estados Unidos. Se distribuye como tres cabezas de clasificacion/regresion entrenadas sobre el Severe Weather Database de NOAA/SPC (1950-2024, aproximadamente 71.800 filas): conteo esperado de tornados por estado, mes y ano, clasificacion de severidad EF (bins 0-5) a partir de geometria de trayectoria y una tendencia lineal anual de conteos en el Medio Oeste.

No es un modelo de lenguaje ni una red neuronal profunda: son estimadores clasicos de scikit-learn serializados con `joblib` que consumen caracteristicas tabulares como identificador de estado, mes, transformaciones seno/coseno del mes y ano. El paquete se publica como capa de investigacion abierta (CC BY 4.0) junto a los datasets `aerostratospheric/uogw` y `aerostratospheric/spc-tornado-history`.

Es relevante como ejemplo de empaquetado reproducible de modelos climatologicos abiertos en el Hub, con trazabilidad de datos, metricas de holdout y advertencias explicitas de que no constituye un servicio de avisos meteorologicos ni soporte unico para decisiones de seguridad vital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimadores tabulares de scikit-learn (cabezas independientes serializadas con joblib) |
| Parametros totales | No disponible (no se publica numero de parametros ni coeficientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (formato joblib, sin cuantizacion) |
| Idiomas soportados | Ingles (metadatos y documentacion) |
| Licencia | CC BY 4.0 |
| Formato de pesos | joblib (`.joblib`) |

Cabezas incluidas:

| Cabeza | Fichero | Funcion |
|---|---|---|
| `state_month_count` | `models/state_month_count.joblib` | Conteo esperado de tornados por estado de EE. UU. x mes x ano |
| `ef_severity` | `models/ef_severity.joblib` | Proxies de geometria de trayectoria a bin EF/mag (0-5) |
| `midwest_annual_trend` | `models/midwest_annual_trend.joblib` | Tendencia lineal de conteo anual a largo plazo en el Medio Oeste |

Artefactos auxiliares: `state_id_map.json`, `config.json`, `metrics.json`, `FRESHNESS.md`.

## Arquitectura y entrenamiento

El paquete no emplea transformers, MoE ni modelos secuenciales. Cada cabeza es un estimador de scikit-learn entrenado sobre caracteristicas tabulares derivadas del Severe Weather Database de NOAA/SPC: identificador de estado (`st_id`), mes (`mo`), codificaciones ciclicas seno/coseno del mes (`sin_m`, `cos_m`) y ano (`yr`), junto a proxies geometricos de la trayectoria para la cabeza de severidad. La carga se realiza con `joblib.load` y la configuracion se lee de `config.json` y `state_id_map.json`.

El entrenamiento se realizo el 2026-09-18 a las 15:34:31 UTC sobre aproximadamente 71.800 filas del SPC. El re-toque del Hub el 2026-09-23 no reentreno los pesos. Existen metricas de holdout en `metrics.json`. Una cabeza de investigacion pre-tornado para el condado de Clark aparece en el historial de metricas con `n_days: 0` en esta build, por lo que no se distribuye `clark_pre_tornado_research.joblib` hasta disponer de historial. No se documentan datos de composicion del dataset, tecnicas de regularizacion, RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Prediccion de conteos esperados de tornados por estado, mes y ano (cabeza `state_month_count`).
- Clasificacion de severidad EF/magnitud (bins 0-5) a partir de proxies de geometria de trayectoria (cabeza `ef_severity`).
- Estimacion de tendencia lineal anual de conteos en el Medio Oeste (cabeza `midwest_annual_trend`).
- Consumo de caracteristicas tabulares con encodes ciclicos del mes.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Sin generacion de texto libre ni capacidades multilingues; la unica lengua documentada es el ingles.
- Paquete orientado a investigacion climatologica abierta, no a nowcasting ni a avisos en tiempo real.

## Casos de uso

- Analisis climatologico de estacionalidad: usar `state_month_count` para estimar conteos esperados de tornados en un estado y mes concretos y comparar con series historicas del SPC.
- Cribado de tendencias regionales: aplicar `midwest_annual_trend` para caracterizar la evolucion lineal de conteos anuales en el Medio Oeste y generar graficos de tendencia reproducibles.
- Clasificacion de severidad retrospectiva: usar `ef_severity` para asignar bins EF a partir de geometria de trayectoria en analisis de bases historicas del SPC.
- Formacion de observadores de tormentas: emplear los conteos esperados por estado y mes como material didactico en aulas y programas de formacion de spotters.
- Reproducibilidad cientifica: integrar el paquete junto con los datasets `aerostratospheric/uogw` y `aerostratospheric/spc-tornado-history` para replicar analisis climatologicos en notebooks con dependencias minimas (`scikit-learn`, `joblib`, `huggingface_hub`).
- Evaluacion de frescura de datos: consultar `FRESHNESS.md` y el historial de sincronizacion del dataset UOGW para auditar la latencia entre la fuente primaria (SPC) y los artefactos publicados.
- Integracion en paneles meteorologicos abiertos: cargar las cabezas desde `snapshot_download` y exponer predicciones tabulares en dashboards de investigacion no operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `metrics.json` con metricas de holdout, pero no se incluyen valores concretos en la documentacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; los modelos son estimadores tabulares serializados con `joblib`, sin necesidad de GPU.
- GPU: ninguna requerida; la inferencia es CPU pura.
- Consumer GPU: no aplica.
- Despliegue: carga directa con `joblib.load` en Python; compatible con entornos con `scikit-learn`, `joblib` y `huggingface_hub`.
- Latencia y throughput: no disponibles; no se publican valores de rendimiento ni tamanos de fichero (el repo aparece con 0,0 GB).
- Almacenamiento: el tamano del repositorio figura como 0,0 GB, por debajo del umbral de redondeo del informe del Hub.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aerostratospheric/uogw-tornado-trends | Paquete tabular scikit-learn (3 cabezas) | No disponible | No aplica | CC BY 4.0 | Hub de Hugging Face |
| aerostratospheric/uogw-scientific-suite | Suite cientifica UOGW | No disponible | No aplica | No disponible | Hub de Hugging Face |
| aerostratospheric/uogw-weather-forecast | Suite de pronostico meteorologico UOGW | No disponible | No disponible | No disponible | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas suites ni de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No constituye un servicio de avisos, vigilancia ni pronostico oficial: la propia model card lo describe como investigacion climatologica y educacion, no como soporte unico de decisiones de seguridad vital.
- No realiza nowcasting con radar en tiempo real y no debe usarse para alertas operativas.
- La cabeza `clark_pre_tornado_research.joblib` no se distribuye en esta build (`n_days: 0`); no debe asumirse su existencia.
- Datos de entrenamiento: aproximadamente 71.800 filas del SPC 1950-2024; no se detalla composicion, sesgos conocidos ni cobertura geografica mas alla del foco en el Medio Oeste y el condado de Clark.
- La frescura de algunos artefactos UOGW es limitada: el "radiation tip" data del 2026-09-16 y el dataset UOGW se sincronizo el 2026-09-23, aunque la climatologia SPC no depende directamente de esas fuentes.
- Licencia CC BY 4.0: permite uso comercial con atribucion; debe citarse NOAA/SPC como sistema de referencia para informes de tormentas y la publicacion de Aerostratospheric.
- No se publican metricas de holdout numericas en la documentacion preliminar; cualquier evaluacion de precision requiere consultar `metrics.json` del propio repositorio.
- No existen garantias de calibracion estadistica de los conteos ni de la asignacion de bins EF en dominios fuera del periodo 1950-2024 o geografias no cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/uogw-tornado-trends
- Dataset SPC companion: https://huggingface.co/datasets/aerostratospheric/spc-tornado-history
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Suite cientifica UOGW: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Suite de pronostico meteorologico: https://huggingface.co/aerostratospheric/uogw-weather-forecast
- Indice de modelos abiertos: https://huggingface.co/aerostratospheric/msds-open-models
- Sitio web: https://www.aerostratospheric.com
- Panel xDataHub: https://www.aerostratospheric.com/msds-data-hub.html
- Documentacion de la API: https://www.aerostratospheric.com/data/v1/api.html
- Contacto (introduccion de 15 minutos): https://calendly.com/aerostratospheric/15min
