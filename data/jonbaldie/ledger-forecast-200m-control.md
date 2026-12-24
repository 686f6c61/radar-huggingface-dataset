# jonbaldie/ledger-forecast-200m-control

## Resumen

Ledger Forecast-200M control es un modelo denso de 200 millones de parámetros especializado en predicción de series temporales financieras tabulares. Lo publica el usuario jonbaldie en Hugging Face y su propósito es concreto: servir como punto de control experimental para evaluar cómo afecta el entrenamiento adicional a Ledger Forecast-200M manteniendo el mismo tamaño de 200 millones de parámetros, comparándolo con Forecast-3B.

El modelo predice el siguiente año fiscal de un banco estadounidense a partir de su historial contable: 32 campos de la FDIC (activos, depósitos, patrimonio, préstamos, ingresos, gastos, etc.) para dos años calendario consecutivos, devolviendo 128 estimaciones en miles de dólares. La entrada son 256 valores tabulares en CSV sin cabecera (marcas `?` para desconocidos y `0` para ceros reportados) y se ejecuta mediante un programa en C11 incluido en el repositorio, sin necesidad de un framework de deep learning.

Su relevancia es metodológica: documenta que el entrenamiento adicional mejora el error en historiales dispersos aleatorios (MSE 0,246735 → 0,244446) pero lo empeora en historiales completos (0,089472 → 0,090843), un comportamiento relevante para quienes diseñan modelos de previsión financiera sobre datos contables con huecos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (detalles de capas no disponibles) |
| Parámetros totales | 200 millones (aproximadamente 800 MB en el binario `forecast_control.bin`) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica; entrada tabular fija de 256 valores (32 campos FDIC × 2 años × 4 trimestres) y salida fija de 128 estimaciones |
| Tipos de cuantización | No disponible (se distribuye un único archivo binario de pesos) |
| Idiomas soportados | No disponible (modelo numérico/tabular, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | Binario propio (`forecast_control.bin`), consumido por el programa C `ledger.c` |

## Arquitectura y entrenamiento

El modelo es denso, con 200 millones de parámetros, y se describe como una continuación de Ledger Forecast-200M entrenada con dos pasadas adicionales sobre exactamente los mismos ejemplos usados al entrenar Forecast-3B (29.424 ejemplos por pasada). Los datos provienen de FDIC BankFind: 53.482 ejemplos de tres años procedentes de 5.699 bancos estadounidenses, con objetivos de entrenamiento entre 2012 y 2023. La selección y calibración se realizaron con bancos separados de 2024, y la evaluación final usa 431 bancos retenidos en 2025.

La entrada se estructura como 256 valores tabulares para dos años calendario consecutivos (columnas `ASSET`, `CHBAL`, `SC`, `LNLSNET`, `LNATRES`, `BKPREM`, `INTAN`, `ORE`, `LNRE`, `LNCI`, `LNCON`, `LNAG`, `LNRECONS`, `LNRERES`, `LNREMULT`, `LNRENRES`, `DEP`, `DEPNIDOM`, `EQ`, `LIAB`, `COREDEP`, `NALNLS`, `P3LNLS`, `P9LNLS`, `INTINC`, `EINTEXP`, `NIM`, `NONII`, `NONIX`, `ELNATR`, `ITAX`, `NETINC`; los 32 campos FDIC repetidos para marzo, junio, septiembre y diciembre). El autor advierte explícitamente que la comparación con Forecast-3B **no aísla el efecto del tamaño del modelo** porque usan distinto número de actualizaciones del optimizador. No se especifica la función de pérdida ni el tipo exacto de transformación aplicada a las salidas más allá de que las puntuaciones se calculan sobre 128 cantidades transformadas y estandarizadas.

## Capacidades

- Predicción del siguiente año fiscal de un banco estadounidense: 128 estimaciones en miles de dólares a partir de dos años de historial.
- Modo `forecast-intervals`: devuelve los 128 pronósticos seguidos de 128 cotas inferiores y 128 cotas superiores, con rangos nominales del 90 % para importes individuales.
- Manejo de datos faltantes mediante el token `?` en la entrada, lo que permite pronosticar con historiales incompletos.
- Integración entrada/salida mediante CSV sin cabecera: el programa lee `history.csv` por stdin y emite los resultados por stdout.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling ni capacidades de agente; es un modelo puramente numérico-tabular.
- Multilingüismo: no aplica.

## Casos de uso

- Supervisión regulatoria y análisis de riesgo bancario: un regulador podría ejecutar predicciones sobre 431 bancos retenidos de 2025 y comparar los importes pronosticados con los reportados para detectar anomalías contables tempranas.
- Relleno e imputación de informes financieros incompletos: el soporte de `?` permite estimar campos ausentes (por ejemplo, activos o depósitos) cuando un banco no ha reportado algún trimestre.
- Investigación experimental en previsión tabular: el checkpoint documentación que el exceso de entrenamiento degrada el error en historiales completos (MSE 0,089472 → 0,090843), lo que sirve como referencia para calibrar épocas en modelos similares.
- Planificación de capital y liquidez a nivel de banco: los campos `EQ`, `COREDEP` y `LIAB` permiten proyectar coeficientes de capital y comparar las cotas inferiores del intervalo del 90 % con umbrales regulatorios.
- Modelado de estrés sobre bancos pequeños y comunitarios: los 5.699 bancos del conjunto de entrenamiento incluyen entidades de distinto tamaño, y las 128 estimaciones por banco permiten analizar el impacto de negocios de crédito (`LNCI`, `LNCON`, `LNAG`).
- Evaluación comparativa de arquitecturas de previsión: investigadores pueden usar este checkpoint de 200M como línea base frente a modelos más grandes (Forecast-3B) sin incurrir en el coste de reentrenamiento, ejecutándose con un simple compilador C11.
- Prototipos educativos de contabilidad y finanzas: la reproducción completa del ejemplo (activos de marzo de 2025) muestra el funcionamiento extremo a extremo con un único binario y un CSV.

## Benchmarks y rendimiento

Métricas: error cuadrático medio (MSE) sobre 128 cantidades transformadas y estandarizadas por banco, en 431 bancos retenidos de 2025. Menor es mejor.

| Historial visible | Ledger Forecast-200M original | Ledger Forecast-200M control |
|---|---:|---:|
| De 1 a 16 cantidades aleatorias por año | 0,246735 | 0,244446 |
| Activos, depósitos y patrimonio de diciembre en ambos años | 0,386115 | 0,387441 |
| Ambos años completos | 0,089472 | 0,090843 |

Observaciones documentadas por el autor:

- El entrenamiento adicional mejora explícitamente el error cuando el historial tiene huecos aleatorios (MSE 0,246735 → 0,244446) pero lo empeora en historiales completos (0,089472 → 0,090843) y en el subconjunto de diciembre con tres campos (0,386115 → 0,387441).
- El modelo de control y Forecast-3B usan distinto número de actualizaciones del optimizador, por lo que la comparación entre ambos no aísla el efecto del tamaño.
- Ejemplo de reproducción: con solo activos, depósitos y patrimonio de diciembre de 2023 y 2024, la primera predicción (activos de marzo de 2025) es 150,05 millones de dólares, frente a los 156,28 millones reportados.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje natural. Fuera de los datos anteriores, no hay más métricas disponibles.

## Requisitos de hardware

- VRAM estimada: el binario de pesos ocupa 800 MB; con los buffers de ejecución cabe cómodamente en 1-2 GB de VRAM en GPU o en memoria RAM en CPU.
- GPU recomendadas: cualquier GPU con 2 GB o más (RTX 3060, RTX 4090, A100, H100). Dado el tamaño, la inferencia en CPU es viable y probablemente más sencilla mediante el CLI en C11 propuesto por el autor.
- Cabe en GPU de consumo: sí, en prácticamente todas las tarjetas con más de 2 GB; también en portátiles y máquinas sin GPU usando el ejecutable C11 con `-O3 -lm`.
- Opciones de despliegue: el método documentado es el programa `ledger.c` compilado con `cc -O3 -std=c11 ledger.c -lm -o ledger`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existe un formato de pesos estándar.
- Latencia y throughput: no disponibles. Al ser un modelo de 200M ejecutado en C, son esperables tiempos de milisegundos por banco en hardware moderno, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | MSE en bancos retenidos 2025 | Licencia |
|---|---|---|---|---|
| Ledger Forecast-200M control | 200M | 256 valores tabulares | 0,244446 (huecos) / 0,090843 (completo) | no disponible |
| Ledger Forecast-200M original | 200M | 256 valores tabulares | 0,246735 (huecos) / 0,089472 (completo) | no disponible |
| Forecast-3B | 3.000M (nombre) | no disponible | no se aportan cifras de MSE; se indica que el control comparte ejemplos de entrenamiento | no disponible |

Otras alternativas genéricas para previsión de series temporales (Chronos, TimeGPT, N-BEATS, DeepAR) no aparecen en la información proporcionada y no se comparan. De los modelos listados, Forecast-3B carece de cifras comparables en el material, por lo que la única comparación cuantitativa disponible es contra Ledger Forecast-200M original.

## Limitaciones y advertencias

- Los resultados se han validado solo con bancos estadounidenses; no se han probado otras empresas ni otros sistemas contables.
- Los pronósticos pueden fallar ante cambios abruptos y violar identidades contables (por ejemplo, sumas de componentes que no cuadran con el total).
- La mejora frente al modelo original es marginal y únicamente en historiales con huecos aleatorios; en historiales completos el error aumenta. No debe asumirse que este checkpoint sea mejor en todos los escenarios.
- El rango nominal del 90 % de `forecast-intervals` es por importe individual, no para el vector completo; no asumir cobertura conjunta.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni la redistribución en producción.
- Los campos están restringidos a 32 valores FDIC anuales y en miles de dólares; el modelo no admite entradas fuera de ese esquema ni historia adicional más allá de dos años consecutivos.
- La comparación con Forecast-3B no aísla el tamaño del modelo (distintas actualizaciones del optimizador).
- Existe riesgo de sobreajuste a patrones de los ejercicios 2012-2023 de los bancos del conjunto de entrenamiento; los 431 bancos retenidos de 2025 son el único conjunto de evaluación independiente documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonbaldie/ledger-forecast-200m-control
- Código de inferencia (`ledger.c`): https://huggingface.co/jonbaldie/ledger-forecast-200m-control/resolve/main/ledger.c
- Pesos (`forecast_control.bin`): https://huggingface.co/jonbaldie/ledger-forecast-200m-control/resolve/main/forecast_control.bin
- Datos de ejemplo (`history.csv`): https://huggingface.co/jonbaldie/ledger-forecast-200m-control/resolve/main/history.csv
- Suma de verificación (`forecast_control.sha256`): https://huggingface.co/jonbaldie/ledger-forecast-200m-control/resolve/main/forecast_control.sha256
- Registro de evaluación: https://github.com/jonbaldie/ledger-200m/blob/main/research/records/evaluation_forecast3b.json
- Guía de la CLI: https://github.com/jonbaldie/ledger-200m/blob/main/docs/USAGE.md
- Instrucciones de entrenamiento: https://github.com/jonbaldie/ledger-200m/blob/main/research/README.md
- Esquema de campos FDIC: https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
