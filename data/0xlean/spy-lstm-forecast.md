# 0xlean/spy-lstm-forecast

## Resumen

`0xlean/spy-lstm-forecast` es un experimento reproducible de prediccion de series temporales financieras publicado por el usuario 0xlean. Se trata de una red LSTM de dos capas y tamano muy reducido (50.497 parametros) que pronostica el cierre ajustado de la siguiente sesion del ETF SPY a partir de las ultimas 60 sesiones de cierres diarios. El modelo se distribuye como checkpoint congelado junto con scripts de entrenamiento, evaluacion e inferencia, todo bajo licencia MIT.

No es un modelo de lenguaje ni un transformer: es una red recurrente clásica orientada exclusivamente a forecasting de series temporales, disenada para ejecutarse en CPU. Su relevancia no reside en el rendimiento predictivo, sino en la metodologia: el autor publica un protocolo de evaluacion prospectiva, un informe de auditoria, hashes de los artefactos y resultados retrospectivos honestos que muestran que el modelo apenas supera a una regla constante simple.

El checkpoint congelado obtuvo 59 aciertos de direccion sobre 100 en un bloque retrospectivo, frente a 54 de la regla "siempre baja", con un MAE de precio de 9,84 USD frente a 5,50 USD del metodo de arrastrar el ultimo cierre. Estos resultados sugieren evidencia limitada y el propio autor advierte que los resultados prospectivos estan pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas con hidden size 64, dropout 0.2 y cabeza lineal de salida |
| Parametros totales | 50.497 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 60 sesiones de cierre diario (ventana de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | safetensors (model/model.safetensors) y config.json |

## Arquitectura y entrenamiento

La arquitectura es una red LSTM de dos capas con tamano oculto 64, dropout de 0,2 entre capas y una capa lineal final que proyecta al escalar de cierre pronosticado. La entrada son 60 cierres diarios ajustados por dividendos y splits, normalizados mediante z-score. La media y la desviacion tipica del z-score se ajustaron exclusivamente sobre el segmento de entrenamiento, con fecha de corte en 2026-07-17.

El entrenamiento se realizo sobre historia reconstruida de Yahoo Finance del SPY, con semilla 20261213, optimizador Adam a tasa 0,001, tamano de lote 32 y 10 epocas. El archivo de entrada original se perdio; el autor reconstruyo los datos y audito 3.001 sesiones solapadas contra una copia superviviente de los datos posteriores a 2015, observando una diferencia maxima absoluta de cierre de 0,000183 USD. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de forecasting. La innovacion metodologica destacable es el protocolo de evaluacion prospectiva con registro de predicciones antes del cierre objetivo y almacenamiento separado de predicciones y resultados en SQLite.

## Capacidades

- Pronostico del cierre ajustado de la siguiente sesion del ETF SPY a partir de 60 cierres diarios previos.
- Salida escalar unica (precio pronosticado), de la que se deriva la direccion (signo de la diferencia respecto al cierre de origen).
- Inferencia en CPU sin dependencia de datos de mercado en el paquete (prueba de humo sintetica incluida).
- Ejecucion de un unico pronostico mediante `code/infer_one_day.py` con entrada en Parquet, CSV o lista de cierres.
- Reproduccion del entrenamiento y de la evaluacion historica con verificacion de hashes SHA-256.
- Protocolo de evaluacion prospectiva con validacion de ventana de emision y registro con marca temporal de confianza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion metodologica en forecasting financiero: sirve como linea base reproducible para comparar tecnicas mas complejas (transformers, SSM, modelos con variables exogenas) sobre el mismo protocolo de evaluacion y el mismo bloque historico bloqueado.
- Docencia y formacion en series temporales: el tamano de 50.497 parametros y la ejecucion en CPU permiten que estudiantes reproduzcan el pipeline completo (entrenamiento, evaluacion, inferencia) en minutos y estudien el efecto del sobreajuste en datos financieros.
- Auditoria de sesgo retrospectivo: el bloqueo de la ventana 2026-07-20 a 2026-12-08 y el protocolo prospectivo permiten practicar la distincion entre evaluacion retrospectiva y prospectiva, incluyendo el registro de predicciones antes del cierre objetivo.
- Prueba de infraestructura de evaluacion: el runner con SQLite, verificacion de hashes y validacion de ventana de emision puede reutilizarse como plantilla para montar sistemas de evaluacion de modelos predictivos con trazabilidad.
- Comparacion de reglas ingenuas frente a modelos aprendidos: el propio autor contrasta el LSTM con reglas constantes ("siempre baja", "siempre sube", repetir direccion previa, arrastrar ultimo cierre), lo que constituye un ejercicio practico de escepticismo estadistico.
- Generacion de senales sinteticas para pruebas de software: la prueba de humo sintetica y la inferencia con datos arbitrarios permiten validar pipelines de ingesta y monitorizacion sin depender de datos reales de mercado.

## Benchmarks y rendimiento

Resultados retrospectivos publicados en la model card sobre un bloque bloqueado de 100 sesiones (2026-07-20 a 2026-12-08):

| Metodo | Aciertos de direccion | MAE de precio |
|---|---:|---:|
| LSTM publicado | 59/100 | 9,8391 USD |
| Siempre baja | 54/100 | no disponible |
| Siempre sube | 46/100 | no disponible |
| Repetir direccion de la sesion previa | 53/100 | no disponible |
| Arrastrar el ultimo cierre | no disponible | 5,4980 USD |

El RMSE de precio del LSTM fue de 12,5163 USD. La ventaja de 5 aciertos sobre "siempre baja" se descompone en 16 aciertos exclusivos del LSTM y 11 exclusivos de la regla. Una ejecucion anterior sin semilla fija obtuvo 61/100 sobre las mismas 100 fechas, por lo que ambas cifras cuentan como un unico periodo de evaluacion historica. No se han publicado resultados prospectivos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; con 50.497 parametros la inferencia en CPU es inmediata.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4090, integradas) e incluso en entornos sin GPU.
- Opciones de despliegue: scripts Python con PyTorch (`code/infer_one_day.py`, `code/evaluate_repro.py`, `code/train_repro.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo, la inferencia de un unico pronostico es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| 0xlean/spy-lstm-forecast | 50.497 | 60 sesiones | Forecasting SPY next-close | MIT | Hugging Face + GitHub |
| Linea base "arrastrar ultimo cierre" | 0 | 1 sesion | Forecasting SPY next-close | no aplica | Regla trivial |
| Linea base "siempre baja" | 0 | no aplica | Clasificacion de direccion | no aplica | Regla trivial |

No se dispone de informacion sobre otros modelos publicos comparables de forecasting de SPY con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El propio autor advierte que los resultados retrospectivos constituyen evidencia limitada sobre fechas nuevas; los resultados prospectivos estan pendientes.
- El LSTM tiene un MAE de precio (9,84 USD) casi el doble que el de arrastrar el ultimo cierre (5,50 USD), lo que indica escasa capacidad predictiva del nivel de precio.
- La ventaja direccional de 5 aciertos sobre "siempre baja" es pequena y podria no ser estadisticamente significativa con 100 observaciones.
- Riesgo de sobreajuste: 10 epocas sobre historia diaria desde 1993 con solo 50.497 parametros y ventana de 60 sesiones.
- El modelo usa exclusivamente precios diarios; no incorpora volumen, variables macroeconomicas ni noticias.
- No mide costes de transaccion, retornos de cartera ni rendimiento en trading real; no debe interpretarse como sistema de inversion.
- El archivo de datos original se perdio y los datos se reconstruyeron; aunque la auditoria reporta diferencias minimas (0,000183 USD maximo), revisiones del proveedor o la serializacion Parquet pueden alterar los hashes.
- El paquete no incluye datos de mercado; el usuario debe aportar el Parquet auditado o reconstruirlo con `yfinance`, con el riesgo de que los resultados numericos difieran.
- La licencia MIT cubre el codigo y la documentacion; la procedencia de los datos se documenta por separado.
- No soporta otros activos, otros idiomas ni otras tareas distintas del forecasting de SPY.

## Enlaces

- Hugging Face: https://huggingface.co/0xlean/spy-lstm-forecast
- Proyecto GitHub original: https://github.com/0xstylus-wq/huntsv2
- Script original en commit fijo: https://github.com/0xstylus-wq/huntsv2/blob/fbf5012cb329dadc57a4533f5a67c62558f23586/simple_lstm_baseline.py
- Codigo de reproduccion: `code/train_repro.py` (en el repositorio del modelo)
- Nota tecnica en castellano: `docs/LECCIONES_ES.md`
- Informe de auditoria: `docs/AUDIT_REPORT.md`
- Resultados legibles por maquina: `docs/metrics_retrospective.json`
- Protocolo prospectivo v2: `docs/PROSPECTIVE_PROTOCOL.md`
- Metadatos de reconstruccion: `docs/reconstruction_meta.json`
- Pesos: `model/model.safetensors`
- Configuracion: `model/config.json`
- Hashes de archivos: `MANIFEST.json`
