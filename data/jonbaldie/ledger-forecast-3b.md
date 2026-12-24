# jonbaldie/ledger-forecast-3b

## Resumen

Ledger Forecast-3B es un modelo de previsión de series temporales especializado en datos financieros de bancos estadounidenses, publicado por jonbaldie. Su objetivo es estimar los cuatro informes trimestrales del siguiente ejercicio a partir de dos años consecutivos de informes regulatorios (campos FDIC), en miles de dólares estadounidenses.

Técnicamente es un modelo de mezcla de expertos (MoE) disperso: contiene 15 expertos que totalizan 3.000 millones de parámetros, y un enrutador selecciona un único experto de 200 millones de parámetros por inferencia, usando los campos disponibles y una puntuación de componente principal. La arquitectura no es un transformer de lenguaje: se distribuye como un binario propio (`forecast3b.bin`, 12 GB) que se ejecuta con un programa en C11 (`ledger.c`), no con runtimes habituales de LLM.

Su relevancia es acotada pero específica: está pensado para historiales incompletos. Según la model card, con solo los campos de diciembre de activos, depósitos y patrimonio de ambos años obtiene un error menor que Ledger Forecast-200M (0,381370 frente a 0,386115 de MSE), mientras que con dos años completos el 200M es mejor (0,089472 frente a 0,092030).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa con enrutador; 15 expertos, 1 activo por inferencia |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | 200 millones |
| Longitud de contexto | No disponible (la entrada es una fila CSV de 256 valores correspondientes a dos años naturales) |
| Tipos de cuantizacion | No disponible (pesos en binario propio `forecast3b.bin`) |
| Idiomas soportados | No aplica; entrada y salida numericas (no disponible como modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | Binario propio (`forecast3b.bin`) ejecutado con `ledger.c` (C11); no se distribuye en safetensors ni GGUF |
| Tarea | Prevision de series temporales (`time-series-forecasting`) sobre campos FDIC |
| Entrada | CSV sin cabecera, 1 fila de 256 entradas (32 campos FDIC x 4 trimestres x 2 años, año más antiguo primero); `?` = desconocido, `0` = cero reportado |
| Salida | 128 estimaciones del siguiente año natural; con `forecast-intervals`, 128 limites inferiores + 128 superiores (intervalos nominales 90 % por importe) |
| Entrenamiento | 53.482 ejemplos de tres años de 5.699 bancos de EE. UU. (FDIC BankFind), objetivos 2012-2023; cada experto parte de Ledger Forecast-200M y entrena sobre subconjuntos con objetivos 2023 |
| Tamano del repositorio | 12,0 GB |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de 15 expertos con 3.000 millones de parámetros en total. En cada inferencia el enrutador selecciona un solo experto de 200 millones de parámetros a partir de los campos disponibles y de una puntuación de componente principal. La entrada no es texto ni tokens, sino una fila de 256 valores numéricos: 32 campos FDIC (`ASSET`, `CHBAL`, `SC`, `LNLSNET`, `LNATRES`, `BKPREM`, `INTAN`, `ORE`, `LNRE`, `LNCI`, `LNCON`, `LNAG`, `LNRECONS`, `LNRERES`, `LNREMULT`, `LNRENRES`, `DEP`, `DEPNIDOM`, `EQ`, `LIAB`, `COREDEP`, `NALNLS`, `P3LNLS`, `P9LNLS`, `INTINC`, `EINTEXP`, `NIM`, `NONII`, `NONIX`, `ELNATR`, `ITAX`, `NETINC`) repetidos para marzo, junio, septiembre y diciembre de dos años consecutivos. Los importes van en miles de dólares y las partidas de ingresos y gastos son acumuladas del año.

El entrenamiento usó 53.482 ejemplos de tres años procedentes de 5.699 bancos estadounidenses vía FDIC BankFind, con objetivos entre 2012 y 2023. Cada experto se inicializa desde Ledger Forecast-200M y se entrena sobre un subconjunto de ejemplos con objetivos de 2023. La selección de expertos y la calibración de intervalos se hicieron con bancos separados de 2024. La model card no indica detalles sobre la función de pérdida, el optimizador ni si hubo ajuste por refuerzo o preferencias.

## Capacidades

- Previsión de los cuatro informes trimestrales del siguiente ejercicio para bancos estadounidenses (128 valores transformados y estandarizados por banco).
- Previsión con intervalos de confianza nominales del 90 % por importe mediante el subcomando `forecast-intervals`.
- Funcionamiento con historiales incompletos: acepta filas con valores desconocidos (`?`) y requiere al menos un importe.
- Manejo de historiales dispersos (entre 1 y 16 importes aleatorios por año) y mínimos (solo activos, depósitos y patrimonio de diciembre de ambos años).
- Salida numérica estandarizada posteriormente reversible; no genera texto, código ni razonamiento en lenguaje natural.
- No dispone de tool calling, soporte de agentes, capacidades multilingües, visión, audio ni modo de razonamiento: la tarea es exclusivamente numérica.

## Casos de uso

- Análisis de entidades con historiales incompletos: bancos pequeños o de nueva creación que solo reportan algunos campos; el modelo tolera valores `?` y su ventaja declarada aparece precisamente con 1-16 importes por año y con el mínimo de tres campos de diciembre.
- Modelos de estrés y planificación de capital en un banco: estimar activos, depósitos, patrimonio e ingresos del próximo año para alimentar escenarios regulatorios (por ejemplo, proyección de liquidez o Solvencia) con datos trimestrales del ejercicio en curso.
- Sistemas de alerta temprana en supervisión bancaria: usar la previsión de `NETINC`, `ELNATR` o `EQ` como señal de desviación y disparar revisión manual cuando el informe real se aleje del intervalo del 90 %.
- Análisis de carteras de crédito a entidades: construir una serie futura coherente de `LNRE`, `LNCON`, `LNAG` y `LNRECONS` para valorar exposición y provisiones por sector en el siguiente ejercicio.
- Validación interna de pipelines de datos financieros: comparar previsiones generadas con subconjuntos de campos frente a los informes reales para detectar errores de carga o huecos en los datos.
- Investigación académica sobre previsiones de estados financieros: reproducir la tabla de evaluación de 431 bancos de 2025 usando el binario y el registro de evaluación públicos (SHA-256 de `forecast3b.bin` que empieza por `cebef9f52d0c`).
- Integración en una herramienta C/C++ de contabilidad o backend sin dependencias de Python: el modelo se ejecuta con `ledger.c` compilado con `-O3 -std=c11` y lee la entrada por stdin, lo que facilita su incrustación en pipelines ligeros.

## Benchmarks y rendimiento

Evaluación declarada en la model card sobre 431 bancos reservados en 2025. La métrica es el error cuadrático medio (MSE) sobre 128 importes transformados y estandarizados por banco; menor es mejor.

| Historial visible | Ledger Forecast-200M | Ledger Forecast-3B |
| --- | ---: | ---: |
| 1 a 16 importes aleatorios por año | 0,246735 | 0,246016 |
| Activos, depósitos y patrimonio de diciembre en ambos años | 0,386115 | 0,381370 |
| Ambos años completos | 0,089472 | 0,092030 |

Con 1 a 16 importes por año, el intervalo de confianza del 95 % para la reducción del error abarcó de −0,04 % a 0,61 %. En el ejemplo de la model card, con solo los campos de diciembre de 2023 y 2024, la primera previsión (activos de marzo de 2025) es de 150,01 millones de dólares frente a 156,28 millones reportados por el banco.

## Requisitos de hardware

- Almacenamiento: el peso `forecast3b.bin` ocupa 12 GB; conviene prever espacio libre adicional para el binario compilado y el CSV de entrada.
- Memoria de trabajo: no se especifica en la model card. El tamaño del binario (12 GB) sugiere que la inferencia tarda en cargar o recorrer el conjunto de expertos desde disco; no hay datos publicados de consumo de RAM.
- GPU: las instrucciones publicadas muestran compilación y ejecución de `ledger.c` con `cc -O3 -std=c11 -lm`, sin mención a CUDA, ROCm, Metal u otra GPU. Por tanto, la ejecución documentada es en CPU.
- GPU de consumo: no aplica a la ruta documentada; no hay soporte de consumo en tarjetas como RTX 4090 documentado.
- Despliegue: el único modo documentado es el CLI de C11 (`./ledger forecast forecast3b.bin < history.csv` y `forecast-intervals`). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI, ONNX ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Arquitectura | MSE disperso (1-16/año) | MSE mínimo (3 campos dic.) | MSE año completo | Licencia |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| Ledger Forecast-3B | 3,0B | 200M | MoE disperso (15 expertos) | 0,246016 | 0,381370 | 0,092030 | no disponible |
| Ledger Forecast-200M | 200M (deducido; no disponible en detalle) | no disponible | no disponible | 0,246735 | 0,386115 | 0,089472 | no disponible |
| Otras alternativas publicadas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Único comparador documentado: Ledger Forecast-200M, base de inicialización de los expertos y referencia en la propia MC. El 3B mejora en los regímenes con poco historial y en el de tres campos de diciembre, pero empeora con dos años completos (0,092030 frente a 0,089472). No hay datos comparativos con modelos genéricos de series temporales (por ejemplo, Chronos o TimeGPT) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y sesgo geográfico: los resultados cubren solo bancos estadounidenses; la model card indica explícitamente que no se ha probado con otras empresas.
- Alucinación y coherencia contable: las previsiones pueden fallar ante cambios abruptos y pueden violar identidades contables, es decir, la salida no es necesariamente autoconsistente entre campos.
- Riesgo de mal uso: la model card avisa de que el test simuló huecos en informes completos de un año; el modelo no debe interpretarse como oráculo de resultados reales.
- Limitación de contexto de entrada: la entrada tiene exactamente 256 valores (dos años consecutivos x 4 trimestres x 32 campos); no se documenta soporte para otras estructuras o años adicionales.
- Licencia no disponible: imposible confirmar permisos de uso comercial, redistribución o uso derivado.
- Idiomas: el modelo no procesa texto; no aplica la limitación lingüística, pero no hay soporte de interacción en lenguaje natural.
- Portabilidad: el formato de pesos es binario propio y el único runtime documentado es un ejecutable C11 con `cc -O3 -std=c11 -lm`; requiere compilador con offset de fichero de 64 bits y `long` de 64 bits. No funciona con toolchains estándar de LLM (vLLM, llama.cpp, Ollama, TGI).
- Rendimiento marginal en el régimen principal: la mejora frente al 200M en 1-16 importes por año tiene un intervalo del 95 % que incluye cero (−0,04 % a 0,61 %), por lo que su ventaja estadística no está establecida.
- Adopción y soporte nulos: 0 descargas y 0 «likes» en el momento de la consulta, y el repositorio se creó y actualizó el mismo día (17 de diciembre de 2026); es una publicación nueva sin mantenimiento comunitario verificado.
- Validez temporal: los datos de entrenamiento abarcan objetivos hasta 2023 y la evaluación usa 2025; no hay información sobre degradación en ejercicios posteriores ni sobre cambios en los formularios FDIC.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonbaldie/ledger-forecast-3b
- Código del ejecutable de inferencia (`ledger.c`): https://huggingface.co/jonbaldie/ledger-forecast-3b/resolve/main/ledger.c
- Pesos binarios (`forecast3b.bin`, 12 GB): https://huggingface.co/jonbaldie/ledger-forecast-3b/resolve/main/forecast3b.bin
- Ejemplo de entrada (`history.csv`): https://huggingface.co/jonbaldie/ledger-forecast-3b/resolve/main/history.csv
- Suma de verificación (`forecast3b.sha256`): https://huggingface.co/jonbaldie/ledger-forecast-3b/resolve/main/forecast3b.sha256
- Referencia de campos FDIC: https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind, informes financieros: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
- Registro de evaluación (`evaluation_forecast3b.json`): https://github.com/jonbaldie/ledger-200m/blob/main/research/records/evaluation_forecast3b.json
- Guía de CLI: https://github.com/jonbaldie/ledger-200m/blob/main/docs/USAGE.md
- Instrucciones de entrenamiento: https://github.com/jonbaldie/ledger-200m/blob/main/research/README.md
