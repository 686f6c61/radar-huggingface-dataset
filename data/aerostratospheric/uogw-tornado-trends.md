# aerostratospheric/uogw-tornado-trends

## Resumen

UOGW Tornado Trends Suite es un paquete de investigación de climatología de tornados publicado por Aerostratospheric (Midwest Stratospheric Data Systems), una organización sin ánimo de lucro de Illinois. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de tres clasificadores/regresores de scikit-learn serializados en formato `.joblib` que trabajan sobre características tabulares derivadas del SPC Severe Weather Database (1950-2024) de NOAA/SPC, con unos 71.800 registros de entrenamiento.

El paquete resuelve tres tareas concretas de análisis climatológico: estimar recuentos esperados de tornados por estado, mes y año; clasificar la severidad EF (bins 0-5) a partir de proxies geométricos de la trayectoria; y ajustar una tendencia lineal anual de recuentos para el Medio Oeste estadounidense. Su relevancia es acotada pero clara para investigación abierta: ofrece una línea base reproducible y de licencia permisiva (CC BY 4.0) para screening de tendencias, sin depender de infraestructura de GPU ni de pesos propietarios.

Conviene subrayar que el autor declara explícitamente que el paquete no es un servicio de avisos ni de nowcasting radar en tiempo real, y que la fuente de verdad para informes de tormenta es siempre NOAA/SPC. El repositorio ocupa 0,0 GB, lo que confirma que son artefactos ligeros de scikit-learn, no pesos de un transformer.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de scikit-learn (tres "heads" independientes serializados con joblib); no es un transformer ni una red neuronal profunda |
| Parametros totales | No disponible (no se publica recuento de parámetros; son estimadores clásicos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular por filas; features como `st_id`, `mo`, `sin_m`, `cos_m`, `yr`) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Inglés (`en`); el dominio es climatología de EE. UU. |
| Licencia | CC BY 4.0 (empaquetado) |
| Formato de pesos | `.joblib` (scikit-learn), más `config.json` y `state_id_map.json` |

## Arquitectura y entrenamiento

El paquete se compone de tres cabezas entrenadas por separado: `state_month_count` (recuento esperado de tornados por estado × mes × año), `ef_severity` (clasificación en bins de magnitud/EF de 0 a 5 a partir de proxies de geometría de trayectoria) y `midwest_annual_trend` (regresión lineal de tendencia anual de recuentos en el Medio Oeste). La entrada es tabular; en el ejemplo de la model card para `state_month_count` se citan las features `st_id`, `mo`, `sin_m`, `cos_m` y `yr`, lo que sugiere codificación cíclica del mes mediante seno y coseno junto con identificadores categóricos de estado.

El entrenamiento se realizó el 2026-09-18T15:34:31Z sobre aproximadamente 71.800 filas del SPC Severe Weather Database, con datos complementarios de productos de escritorio UOGW `pre-tornado-clark` como contexto. El Hub se re-tocó el 2026-09-23 sin reentrenar los pesos; el autor indica un reentrenamiento previsto alrededor de las 12:30 UTC. Las métricas de holdout están en `metrics.json`. La model card advierte que existe un ajuste de investigación pre-tornado para el condado de Clark con `n_days: 0` en el historial de métricas y que no se publica el `.joblib` correspondiente hasta que haya historial suficiente, por lo que no debe asumirse su existencia.

## Capacidades

- Predicción de recuentos esperados de tornados por estado, mes y año (`state_month_count`).
- Clasificación de severidad EF/magnitud en bins de 0 a 5 a partir de proxies geométricos de trayectoria (`ef_severity`).
- Estimación de tendencia lineal anual de recuentos para el Medio Oeste (`midwest_annual_trend`).
- Screening climatológico de tendencias a partir del histórico SPC 1950-2024.
- Carga sencilla vía `huggingface_hub.snapshot_download` y `joblib.load`, con mapa de estados en `state_id_map.json`/`config.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo generativo.
- Sin capacidades multimodales (ni visión, ni audio); entrada exclusivamente tabular.
- Capacidad multilingüe: no disponible (solo inglés y dominio estadounidense).

## Casos de uso

- Screening de tendencias climatológicas: usar `midwest_annual_trend` para obtener una pendiente lineal de recuentos anuales en el Medio Oeste y contrastarla con series propias antes de aplicar métodos más costosos.
- Docencia y formación de observadores: emplear `state_month_count` para mostrar la estacionalidad mensual esperada por estado con codificación cíclica (`sin_m`, `cos_m`), como ejercicio introductorio de climatología cuantitativa.
- Validación de pipelines de datos: servir de línea base reproducible para comprobar que un pipeline propio de ingesta SPC produce recuentos coherentes con un modelo ya entrenado.
- Análisis exploratorio de severidad: aplicar `ef_severity` sobre proxies de geometría de trayectoria para agrupar eventos por bins de magnitud cuando no se dispone de la clasificación EF completa.
- Reproducibilidad en investigación abierta: al ser artefactos `.joblib` pequeños con licencia CC BY 4.0, se pueden versionar y redistribuir en cuadernos de investigación sin infraestructura de GPU.
- Comunicación de riesgo a público general: usar los recuentos esperados por estado y mes como material educativo contextual, nunca como aviso operativo.
- Integración en dashboards de datos abiertos: cargar las cabezas en un servicio Python ligero para acompañar visualizaciones del histórico SPC junto a otras capas atmosféricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `metrics.json` para las métricas de holdout, pero no se incluyen sus valores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; son estimadores de scikit-learn que se ejecutan en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y la inferencia es en CPU con `scikit-learn` y `joblib`.
- Opciones de despliegue: script Python con `joblib.load`, servicio ligero (por ejemplo, un endpoint FastAPI que cargue las cabezas), o cuadernos Jupyter; no aplican vLLM, llama.cpp, Ollama ni TGI al no haber pesos neuronales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza de los estimadores tabulares, se espera latencia de microsegundos a milisegundos por fila, pero no se confirma con datos publicados.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (paquetes tabulares de climatología de tornados) con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un servicio de avisos, vigilancia ni pronóstico oficial; el autor lo declara explícitamente y remite a NOAA/SPC como sistema de registro.
- No realiza nowcasting radar en tiempo real; su ámbito es climatológico y de screening de tendencias.
- No debe usarse como único soporte para decisiones de seguridad vital.
- Riesgo de interpretación errónea de la tendencia lineal: una pendiente ajustada sobre recuentos anuales no implica causalidad ni proyecta necesariamente el futuro.
- Cobertura geográfica limitada a EE. UU. (SPC), con foco en el Medio Oeste; no es aplicable a otras regiones sin reentrenamiento.
- Idioma y dominio restringidos al inglés y a la nomenclatura estadounidense de estados y condados.
- La cabeza de investigación pre-tornado del condado de Clark no se publica en esta versión (`n_days: 0`); no debe asumirse su disponibilidad.
- Los pesos no se reentrenaron en la actualización del Hub del 2026-09-23; la frescura de los datos subyacentes debe comprobarse en `FRESHNESS.md`.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar a Aerostratospheric y a NOAA/SPC.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos propios del registro histórico SPC (cambios de metodología y de cobertura de reportes a lo largo de 1950-2024).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/uogw-tornado-trends
- Dataset complementario SPC: https://huggingface.co/datasets/aerostratospheric/spc-tornado-history
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Suite científica UOGW: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Suite de pronóstico meteorológico: https://huggingface.co/aerostratospheric/uogw-weather-forecast
- Índice de modelos abiertos: https://huggingface.co/aerostratospheric/msds-open-models
- Sitio del autor: https://midwestsds.com
- Dashboard de datos abiertos xDataHub: https://www.midwestsds.com/msds-data-hub.html
- Documentación de API: https://www.midwestsds.com/data/v1/api.html
- Contacto para colaboración: https://calendly.com/aerostratospheric/15min
