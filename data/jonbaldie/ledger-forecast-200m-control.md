# jonbaldie/ledger-forecast-200m-control

## Resumen

Ledger Forecast-200M control es un modelo denso de 200 millones de parametros desarrollado por jonbaldie para pronosticar el ejercicio siguiente de un banco estadounidense a partir de datos contables tabulares del sector bancario. El modelo toma una fila CSV sin cabecera con 256 entradas correspondientes a dos anos naturales consecutivos (el mas antiguo primero) y devuelve 128 estimaciones para el ano siguiente, con opcion de intervalos de prediccion nominales al 90 %.

Se trata de un checkpoint de control disenado para medir el efecto de entrenamiento adicional manteniendo fija la arquitectura de 200 millones de parametros: parte de Ledger Forecast-200M y realiza dos pasadas adicionales sobre los mismos ejemplos que Forecast-3B (29.424 ejemplos por pasada), con seleccion y calibracion sobre bancos separados de 2024. Los datos provienen de FDIC BankFind y cubren 53.482 ejemplos trienales de 5.699 bancos estadounidenses, con objetivos de entrenamiento entre 2012 y 2023.

Su relevancia radica en que expone de forma reproducible (codigo C11 y pesos binarios) una tarea de pronostico financiero tabular con benchmarks publicados frente al modelo base, y en que documenta explicitamente sus limitaciones: no captura cambios abruptos y puede violar identidades contables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso (detalles de capas no disponibles) |
| Parametros totales | 200 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible; entrada fija de 256 valores (32 campos FDIC x 4 trimestres x 2 anos) |
| Tipos de cuantizacion | No disponible; pesos en formato binario propio (`forecast_control.bin`) |
| Idiomas soportados | No disponible (entrada numerica tabular, sin texto) |
| Licencia | No disponible |
| Formato de pesos | Binario propietario consumido por el ejecutable C11 `ledger` |

## Arquitectura y entrenamiento

El modelo es denso, con 200 millones de parametros, y opera sobre una representacion tabular fija: 256 entradas numericas que corresponden a 32 campos FDIC (ASSET, CHBAL, SC, LNLSNET, LNATRES, BKPREM, INTAN, ORE, LNRE, LNCI, LNCON, LNAG, LNRECONS, LNRERES, LNREMULT, LNRENRES, DEP, DEPNIDOM, EQ, LIAB, COREDEP, NALNLS, P3LNLS, P9LNLS, INTINC, EINTEXP, NIM, NONII, NONIX, ELNATR, ITAX, NETINC) repetidos para marzo, junio, septiembre y diciembre de dos anos consecutivos. Los importes estan en miles de dolares estadounidenses, los ingresos y gastos son acumulados del ano (year to date), `?` indica valor desconocido y `0` indica cero reportado. La salida son 128 estimaciones del ano siguiente, mas 128 limites inferiores y 128 superiores en modo `forecast-intervals`.

El entrenamiento parte del checkpoint Ledger Forecast-200M y aplica dos pasadas adicionales sobre los mismos ejemplos usados por Forecast-3B, con 29.424 ejemplos por pasada. El conjunto de entrenamiento comprende 53.482 ejemplos trienales de 5.699 bancos estadounidenses obtenidos de FDIC BankFind, con objetivos entre 2012 y 2023. La seleccion de checkpoint y la calibracion de intervalos se realizaron sobre bancos separados de 2024. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Pronostico de series temporales tabulares: genera 128 estimaciones estandarizadas y transformadas para el ano siguiente a partir de dos anos de historial contable.
- Cuantificacion de incertidumbre: el modo `forecast-intervals` devuelve intervalos nominales al 90 % para cada importe individual.
- Manejo de datos incompletos: acepta valores desconocidos marcados con `?` y distingue explicitamente entre desconocido y cero reportado.
- Robustez a huecos: el test simula ausencias en informes completos de un ano.
- Inferencia en C11 sin dependencias de Python: compilacion con `cc -O3 -std=c11 ledger.c -lm`.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso, al ser un modelo puramente numerico de pronostico.

## Casos de uso

- Supervision bancaria y analisis de riesgo: el modelo permite proyectar el ejercicio siguiente de una entidad a partir de dos anos de datos FDIC, util para detectar deterioros en activos, depositos o patrimonio antes de que se materialicen en informes trimestrales.
- Planificacion de capital y liquidez en entidades pequenas: con 128 estimaciones y intervalos al 90 %, un departamento financiero puede construir escenarios de stress sobre patrimonio (EQ) y depositos (DEP) usando solo los campos publicos del formulario FDIC.
- Validacion de modelos internos: al ser un checkpoint de control con benchmarks publicados frente al modelo base, sirve como referencia reproducible para comparar el efecto de entrenamiento adicional en tareas de pronostico tabular.
- Investigacion academica en pronostico financiero: el codigo C11 y los pesos binarios permiten reproducir experimentos sin infraestructura de Python, facilitando estudios sobre generalizacion entre bancos (entrenamiento 2012-2023, seleccion 2024, test 2025 sobre 431 bancos).
- Deteccion de anomalias contables: comparar las predicciones con los valores reportados reales puede senalar desviaciones en identidades contables o cambios abruptos no explicados por el historial.
- Integracion en pipelines de datos regulatorios: el ejecutable `ledger` se puede invocar desde scripts de shell sobre filas CSV sin cabecera, encajando en procesos batch de extraccion y analisis de informes FDIC.

## Benchmarks y rendimiento

Los resultados publicados corresponden al error cuadratico medio (MSE) sobre 128 importes transformados y estandarizados por banco, evaluados en 431 bancos no vistos en 2025. Menor es mejor.

| Historial visible | Original 200M | Control |
|---|---:|---:|
| 1 a 16 importes aleatorios por ano | 0,246735 | 0,244446 |
| Activos, depositos y patrimonio de diciembre en ambos anos | 0,386115 | 0,387441 |
| Ambos anos completos | 0,089472 | 0,090843 |

El control mejora ligeramente al modelo original en el escenario de historial disperso (1 a 16 importes aleatorios por ano) y empeora ligeramente en los escenarios de historial estructurado y completo. El autor advierte que el control y Forecast-3B usan numeros distintos de actualizaciones del optimizador, por lo que su comparacion no aislar el efecto del tamano del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 200 millones de parametros, la huella en memoria de los pesos seria del orden de cientos de megabytes en precision completa, pero el formato binario y la implementacion C11 no documentan requisitos.
- GPU recomendadas: no disponible. La inferencia documentada se realiza en CPU mediante el ejecutable C11 `ledger`.
- Cabe en GPU de consumo: no disponible; la via de ejecucion publicada es CPU.
- Opciones de despliegue: compilacion nativa con `cc -O3 -std=c11 ledger.c -lm -o ledger`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (MSE, historial completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger Forecast-200M control | 200 M | 256 valores fijos | 0,090843 | No disponible | Hugging Face + GitHub |
| Ledger Forecast-200M original | 200 M | 256 valores fijos | 0,089472 | No disponible | Referenciado como checkpoint base |
| Ledger Forecast-3B | No disponible (nombre sugiere 3.000 M) | 256 valores fijos | No disponible en la informacion | No disponible | Referenciado en la model card |

No se dispone de informacion sobre otros modelos comparables de pronostico financiero tabular en la documentacion proporcionada.

## Limitaciones y advertencias

- Los pronosticos pueden no capturar cambios abruptos en la situacion del banco.
- Las predicciones pueden violar identidades contables, por lo que no deben usarse como sustituto de estados financieros auditados.
- Los intervalos del 90 % son nominales y aplican a importes individuales, no a agregados ni a probabilidades conjuntas.
- La comparacion con Forecast-3B no aislar el efecto del tamano del modelo porque difieren en numero de actualizaciones del optimizador.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial permitido.
- No se documentan sesgos conocidos ni cobertura geografica mas alla de bancos estadounidenses reportados a la FDIC.
- El modelo esta entrenado con datos hasta 2023 y calibrado con bancos de 2024; su comportamiento fuera de ese regimen temporal no esta validado.
- La entrada es estrictamente numerica y de formato fijo (256 valores, CSV sin cabecera); no admite texto ni otros esquemas de datos.

## Enlaces

- Hugging Face: https://huggingface.co/jonbaldie/ledger-forecast-200m-control
- Codigo fuente e instrucciones de entrenamiento: https://github.com/jonbaldie/ledger200/blob/main/USAGE.md
- Documentacion de campos FDIC (Risview): https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind (informes financieros): https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
