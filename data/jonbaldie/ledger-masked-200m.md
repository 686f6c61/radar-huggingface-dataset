# jonbaldie/ledger-masked-200m

## Resumen

Ledger Masked-200M es un modelo de imputacion de datos tabulares financieros desarrollado por jonbaldie. Su proposito es rellenar huecos en los informes trimestrales de bancos estadounidenses correspondientes a un ano natural, preservando todas las cantidades ya aportadas por el usuario. Se trata de una red densa de 200 millones de pesos que corrige una estimacion lineal utilizando los importes visibles y sus posiciones dentro del registro.

El modelo opera sobre filas CSV sin cabecera de 128 entradas: 32 campos del formulario FDIC (RIS) repetidos para los cuatro trimestres (marzo, junio, septiembre y diciembre), expresados en miles de dolares estadounidenses, con ingresos y gastos acumulados en el ano. La entrada admite `?` para valores desconocidos y `0` para ceros reportados, y requiere al menos un importe presente.

Su relevancia radica en que aborda un problema real de calidad de datos en el sector bancario regulatorio: los informes financieros trimestrales suelen contener omisiones, y disponer de una estimacion rapida con intervalos de confianza nominales del 90 % resulta util para analisis de riesgo y validacion de datos. El modelo se distribuye con codigo de inferencia en C11 y pesos en un fichero binario propio (`masked.bin`), sin dependencias de frameworks de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (feedforward) con 200 millones de pesos |
| Parametros totales | 200 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 128 entradas tabulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, sin procesamiento de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | fichero binario propio (`masked.bin`), consumido por el binario C11 `ledger` |

## Arquitectura y entrenamiento

El modelo es una red densa de 200 millones de pesos que recibe los 128 campos de un ano bancario (32 campos FDIC x 4 trimestres) y produce una correccion sobre una estimacion lineal base. La inferencia se realiza mediante un programa en C11 (`ledger.c`) que se compila con `cc -O3 -std=c11 ledger.c -lm -o ledger` y expone dos modos: `impute`, que devuelve los 128 importes completados, e `intervals`, que anade 128 cotas inferiores y 128 cotas superiores correspondientes a rangos nominales del 90 % para cada importe ausente de forma individual.

Los datos de entrenamiento proceden de FDIC BankFind: 65.586 anos-banco completos de 6.179 bancos estadounidenses entre 2010 y 2023. Durante el entrenamiento se ocultan entradas seleccionadas de forma simulada. Los informes de 2024 se reservan como grupos separados de seleccion de modelo y calibracion. No se especifica en la informacion disponible el numero de tokens (no aplica al tratarse de datos tabulares), la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Imputacion de valores ausentes en registros tabulares de 128 entradas correspondientes a un ano de informes trimestrales bancarios (32 campos FDIC x 4 trimestres).
- Preservacion de todos los importes aportados por el usuario: el modelo solo completa las entradas marcadas como desconocidas (`?`).
- Estimacion puntual de los importes ausentes mediante el modo `impute`.
- Cuantificacion de incertidumbre mediante el modo `intervals`, que devuelve cotas inferiores y superiores con rangos nominales del 90 % para cada importe ausente individual.
- Tratamiento diferenciado de ceros reportados (`0`) frente a valores desconocidos (`?`).
- Inferencia en C11 sin dependencias de frameworks de aprendizaje profundo, con compilacion directa mediante `cc`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues, al ser un modelo puramente numerico y tabular.

## Casos de uso

- Validacion de informes regulatorios FDIC: el modelo permite completar campos ausentes en los formularios RIS trimestrales de un banco antes de enviarlos o auditarlos, preservando los importes ya reportados y ofreciendo rangos del 90 % para cada hueco.
- Analisis de riesgo de credito con datos incompletos: un analista puede imputar activos, depositos o patrimonio ausentes en el cuarto trimestre para calcular ratios de solvencia o liquidez sin descartar el registro completo.
- Deteccion de anomalias en series financieras: comparar los valores imputados por el modelo con los reportados permite senalar posibles errores de transcripcion o incoherencias contables.
- Construccion de paneles de datos para investigacion economica: los investigadores que trabajan con series de 6.179 bancos estadounidenses entre 2010 y 2023 pueden rellenar huecos en los registros historicos antes de aplicar modelos econometricos.
- Integracion en pipelines de ingesta ETL: el binario C11 `ledger` puede invocarse desde scripts de procesamiento para completar lotes de filas CSV sin cabecera antes de cargarlos en un almacen de datos.
- Sistemas de alerta temprana en supervision bancaria: la combinacion de estimacion puntual e intervalos del 90 % permite priorizar revisiones manuales sobre los campos con mayor incertidumbre.
- Prototipado rapido en entornos con recursos limitados: al compilarse como binario nativo C11 y no requerir GPU ni frameworks pesados, puede desplegarse en servidores modestos o contenedores ligeros.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la finalizacion sobre 432 bancos reservados de 2025. Las puntuaciones son errores cuadraticos medios sobre importes ocultos, transformados y estandarizados. El baseline lineal omite la correccion neuronal. Menor es mejor.

| Importes visibles | Lineal | Masked-200M |
|---|---:|---:|
| Diciembre: activos, depositos y patrimonio | 0,42934 | 0,39040 |
| Todas las entradas hasta septiembre | 0,04928 | 0,04953 |

En el primer escenario, con solo tres campos visibles en diciembre, la correccion neuronal reduce el error cuadratico medio de 0,42934 a 0,39040. En el segundo escenario, con todas las entradas hasta septiembre visibles, el modelo neuronal obtiene 0,04953 frente a 0,04928 del baseline lineal, es decir, ligeramente peor. El autor advierte de que las omisiones reales pueden diferir de los huecos simulados, que las estimaciones pueden violar identidades contables y que la evaluacion cubre un unico ano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye como binario C11 con pesos en fichero binario propio; no se indica si la inferencia se ejecuta en CPU, GPU o ambos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: compilacion nativa en C11 con `cc -O3 -std=c11 ledger.c -lm -o ledger`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El modelo es especifico para imputacion de campos FDIC en registros tabulares de 128 entradas y se distribuye como binario C11 con pesos propios, sin que la model card cite alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger Masked-200M | 200 M | no disponible | MSE 0,39040 / 0,04953 en 432 bancos de 2025 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las omisiones reales en informes financieros pueden diferir de los huecos simulados durante el entrenamiento, por lo que el rendimiento en produccion puede degradarse respecto a la evaluacion publicada.
- Las estimaciones pueden violar identidades contables (por ejemplo, que activos igualen pasivos mas patrimonio), segun advierte el propio autor.
- La evaluacion cubre un unico ano (2025) y 432 bancos reservados, lo que limita la generalizacion a otros periodos o jurisdicciones.
- Los intervalos del 90 % son nominales y se aplican a cada importe ausente de forma individual, no conjuntamente a toda la fila.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El modelo esta entrenado exclusivamente con datos de bancos estadounidenses (FDIC) y campos RIS; no es aplicable a otros dominios tabulares ni a otros sistemas regulatorios.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplica en sentido estricto al ser un modelo numerico) ni sobre el tratamiento de valores atipicos.
- La entrada requiere al menos un importe presente y exactamente 128 entradas en una fila CSV sin cabecera; no se documentan mecanismos de validacion de formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonbaldie/ledger-masked-200m
- Codigo fuente e instrucciones de entrenamiento: https://github.com/jonbaldie/ledger200/blob/main/USAGE.md
- Documentacion de campos FDIC RIS: https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind, informes financieros: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
