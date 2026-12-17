# jonbaldie/ledger-forecast-3b

## Resumen

Ledger Forecast-3B es un modelo de predicción de series temporales especializado en estados financieros de bancos estadounidenses. Desarrollado por el usuario jonbaldie, estima los próximos cuatro informes trimestrales (un año calendario completo) de una entidad bancaria de EE. UU. a partir de datos históricos tabulares procedentes de la FDIC. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 15 expertos que suman 3.000 millones de parámetros en total y un router que activa un único experto de 200 millones de parámetros por inferencia.

El problema que aborda es la reconstrucción y proyección de informes regulatorios bancarios (call reports) cuando faltan datos o se desea simular escenarios. Cada entrada consiste en una fila CSV sin cabecera de 256 valores numéricos que cubren dos años calendario consecutivos, con 32 campos FDIC repetidos para marzo, junio, septiembre y diciembre. La relevancia actual radica en su enfoque poco habitual: un MoE tabular de dominio muy específico, con inferencia en C11 puro y sin dependencias de frameworks de deep learning, orientado a un caso de uso regulado como es la supervisión bancaria.

La información pública disponible es muy limitada: el repositorio de Hugging Face no declara licencia, idiomas ni formato de pesos estándar, y el único material técnico es la model card y el repositorio GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tabular; 15 expertos, router que selecciona 1 experto por inferencia |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | 200 millones (200M) por inferencia |
| Longitud de contexto | No disponible (entrada fija de 256 valores numéricos; salida de 128 estimaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico/tabular, sin procesamiento de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | Binario propietario `forecast3b.bin` (12 GB); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE tabular con 15 expertos que acumulan 3.000 millones de pesos. En cada inferencia, un router combina los campos disponibles de la entrada con una puntuación de componente principal (PCA) para seleccionar un único experto de 200 millones de parámetros. La entrada es una fila CSV sin cabecera de 256 entradas correspondientes a dos años calendario consecutivos (año más antiguo primero), con 32 campos FDIC repetidos para marzo, junio, septiembre y diciembre. Los importes se expresan en miles de dólares estadounidenses y las partidas de ingresos y gastos son acumuladas del año (year to date). El símbolo `?` indica valor desconocido y `0` indica cero reportado.

El entrenamiento utilizó 53.482 ejemplos de tres años procedentes de 5.699 bancos estadounidenses, con objetivos que abarcan de 2012 a 2023, según datos de FDIC BankFind. Cada experto parte de Ledger Forecast-200M y se entrena sobre un subconjunto de ejemplos con objetivos de 2023. La selección de experto y la calibración se realizaron con bancos separados de 2024. La inferencia se ejecuta mediante un programa en C11 (`ledger.c`) compilado con `cc -O3 -std=c11 ledger.c -lm`, que requiere offsets de 64 bits y un `long` de 64 bits para manejar el archivo de 12 GB. El modo `forecast` devuelve 128 estimaciones para el siguiente año calendario; `forecast-intervals` añade 128 límites inferiores y 128 superiores con rangos nominales del 90 % para importes individuales.

## Capacidades

- Predicción de los próximos cuatro informes trimestrales (128 valores) de un banco estadounidense a partir de dos años de historial.
- Manejo de entradas incompletas: acepta valores desconocidos (`?`) y requiere al menos un importe presente.
- Generación de intervalos de predicción calibrados (rangos nominales del 90 % por importe individual).
- Selección dinámica de experto mediante router basado en campos disponibles y puntuación de componente principal.
- Procesamiento de 32 campos FDIC por trimestre (activos, depósitos, préstamos, ingresos, gastos, impuestos, beneficio neto, etc.).
- Inferencia en C11 sin dependencias de frameworks de aprendizaje profundo.
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso; es un modelo puramente numérico-tabular.

## Casos de uso

- Reconstrucción de informes regulatorios faltantes: el modelo puede simular los cuatro trimestres de un año cuando falta el call report completo, como demuestra el escenario de prueba con huecos en informes completos durante un año.
- Supervisión bancaria y análisis de riesgo: los reguladores pueden proyectar la evolución de activos, depósitos y patrimonio de entidades con historial parcial para detectar deterioros incipientes.
- Simulación de escenarios de estrés: dado un historial de dos años, el modelo genera trayectorias plausibles de las principales magnitudes contables para evaluar sensibilidad.
- Validación de calidad de datos: comparar las predicciones con informes reales permite detectar anomalías o errores de reporte en entidades concretas.
- Análisis de fusiones y adquisiciones: proyectar la situación financiera futura de un banco objetivo a partir de sus datos históricos públicos de la FDIC.
- Investigación académica en series temporales financieras: el modelo sirve como referencia de un MoE tabular de dominio específico con intervalos calibrados y código de inferencia reproducible en C11.
- Planificación de liquidez y capital: los intervalos del 90 % permiten acotar escenarios de depósitos y patrimonio para pruebas internas de solvencia.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 431 bancos reservados de 2025. La métrica es el error cuadrático medio (MSE) sobre 128 importes transformados y estandarizados por banco; menor es mejor.

| Historial visible | Original 200M | Forecast-3B |
|---|---:|---:|
| 1 a 16 importes aleatorios por año | 0,246735 | 0,246016 |
| Activos, depósitos y patrimonio de diciembre en ambos años | 0,386115 | 0,381370 |
| Ambos años completos | 0,089472 | 0,092030 |

Con 1 a 16 importes por año, el intervalo de confianza del 95 % para la reducción de error abarcó de −0,04 % a 0,61 %. En el escenario de años completos, Forecast-3B obtiene un MSE ligeramente superior al modelo original de 200M (0,092030 frente a 0,089472), por lo que la mejora no es uniforme entre escenarios. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 12 GB, por lo que se requiere al menos esa cantidad de memoria o mapeo en disco con offsets de 64 bits.
- GPU recomendadas: no disponibles; la inferencia se documenta en C11 sobre CPU, sin requisitos de GPU declarados.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de 12 GB encajaría en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 5080), pero no se documenta soporte GPU.
- Opciones de despliegue: binario C11 (`ledger`) compilado con `cc -O3 -std=c11 ledger.c -lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (MSE, 1-16 importes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger Forecast-3B | 3B totales / 200M activos | 256 valores numéricos | 0,246016 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Ledger Forecast-200M | 200M | 256 valores numéricos | 0,246735 | No disponible | Referenciado en la model card |
| Otros modelos de forecasting tabular financiero | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a Ledger Forecast-200M, su modelo base. No se dispone de datos sobre alternativas de la misma categoría (MoE tabular para informes bancarios) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a bancos estadounidenses con datos FDIC de 2012 a 2023; el comportamiento fuera de ese dominio o periodo no está validado.
- Riesgo de alucinación numérica: el propio autor advierte que las predicciones pueden no capturar cambios abruptos y pueden violar identidades contables (por ejemplo, activos = pasivos + patrimonio).
- Limitaciones de contexto: la entrada es fija (256 valores, dos años, 32 campos FDIC por trimestre); no admite historiales más largos ni campos adicionales.
- Rendimiento no uniforme: en el escenario de años completos, Forecast-3B empeora ligeramente respecto al modelo de 200M (0,092030 frente a 0,089472), y la mejora con historial escaso tiene un intervalo de confianza que incluye el cero (−0,04 % a 0,61 %).
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Caveats para producción: el modelo no declara idiomas, cuantizaciones ni formatos de pesos estándar; el binario de 12 GB requiere offsets de 64 bits y un `long` de 64 bits, lo que limita la portabilidad a plataformas de 64 bits.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Los intervalos del 90 % son nominales y aplican a importes individuales, no a la coherencia conjunta de todo el informe.

## Enlaces

- Hugging Face: https://huggingface.co/jonbaldie/ledger-forecast-3b
- Código fuente e instrucciones de entrenamiento: https://github.com/jonbaldie/ledger200/blob/main/USAGE.md
- Documentación de campos FDIC (risview_properties.yaml): https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind, informes financieros: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
