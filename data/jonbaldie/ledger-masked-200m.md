# jonbaldie/ledger-masked-200m

## Resumen

Ledger Masked-200M es un modelo de imputacion de datos tabulares desarrollado por jonbaldie, orientado a rellenar importes faltantes en informes trimestrales de bancos estadounidenses. Se trata de una red densa con 200 millones de pesos que corrige una estimacion lineal previa utilizando las cantidades visibles y sus posiciones dentro del registro. El modelo no genera texto ni codigo: su tarea concreta es completar valores ausentes en una fila de 128 entradas (32 campos de la FDIC repetidos para los cuatro trimestres) correspondientes a un banco y un ano natural, en miles de dolares.

La relevancia del modelo radica en su enfoque especializado y liviano frente a los grandes modelos generativos: trabaja sobre un formato tabular cerrado, garantiza que las cantidades suministradas se preserven intactas y ofrece intervalos nominales del 90 por ciento para cada importe imputado. Fue entrenado con 65.586 registros banco-ano completos de 6.179 bancos estadounidenses entre 2010 y 2023, con grupos separados de 2024 para seleccion y calibracion. Su distribucion incluye una implementacion minima en C (ledger.c) para ejecucion local sin dependencias pesadas.

El modelo se publica en Hugging Face con un tamano de repositorio de 0,8 GB y pesos en un fichero binario propio (masked.bin), no en formatos estandar como safetensors o GGUF. La documentacion del autor advierte que el rendimiento solo supera a la linea base lineal cuando la informacion visible es escasa (por ejemplo, solo cifras de diciembre), y que con el trimestre completo hasta septiembre la estimacion lineal es ligeramente mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (correccion no lineal sobre una estimacion lineal) |
| Parametros totales | 200 millones de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 128 entradas tabulares: 32 campos de la FDIC x 4 trimestres) |
| Tipos de cuantizacion | no disponible (pesos en binario propio, 800 MB) |
| Idiomas soportados | no disponibles (modelo numerico/tabular, sin procesamiento de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | Binario propio (masked.bin), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una red densa de 200 millones de pesos que actua como corrector no lineal: parte de una estimacion lineal calculada a partir de las cantidades visibles y aplica una correccion basada en dichos valores y en sus posiciones dentro del vector de entrada. La entrada consiste en una fila CSV sin cabecera de 128 entradas que representa un banco y un ano natural; cada uno de los 32 campos de la FDIC se repite para marzo, junio, septiembre y diciembre. Los importes se expresan en miles de dolares estadounidenses y las partidas de ingresos y gastos son acumuladas del ano (year to date). El valor `?` indica desconocido y `0` un cero reportado. La salida de la orden `impute` devuelve 128 importes; la orden `intervals` anade 128 limites inferiores y 128 superiores con rangos nominales del 90 por ciento para cada importe ausente.

El entrenamiento se realizo con datos de FDIC BankFind: 65.586 registros banco-ano completos de 6.179 bancos estadounidenses desde 2010 hasta 2023, ocultando entradas seleccionadas de forma simulada. Los informes de 2024 se reservaron como grupos separados para seleccion del modelo y calibracion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; el modelo no es de lenguaje, por lo que no aplican. La evaluacion se llevo a cabo sobre 432 bancos mantenidos fuera del entrenamiento en 2025.

## Capacidades

- Imputacion de importes faltantes en filas tabulares de 128 entradas (32 campos de la FDIC por trimestre).
- Preservacion intacta de todas las cantidades suministradas por el usuario; solo se estiman los valores marcados como desconocidos (`?`).
- Estimacion de intervalos nominales del 90 por ciento para cada importe ausente mediante la orden `intervals`.
- Soporte de entrada desde CSV sin cabecera por entrada estandar (`stdin`).
- Ejecucion local mediante una implementacion minima en C compilada con `cc -O3 -std=c11 -lm`.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agentes, vision, audio ni generacion de texto: es un modelo puramente numerico.

## Casos de uso

- Cumplimentacion de informes regulatorios bancarios: cuando un banco o un analista tiene huecos en los 32 campos trimestrales de la FDIC de un ano natural, el modelo rellena los importes ausentes conservando los presentes y devuelve intervalos al 90 por ciento para valorar la incertidumbre de cada estimacion.
- Analisis financiero historico: para series de tiempo en las que faltan trimestres concretos (por ejemplo, solo cifras de diciembre disponibles), el modelo aporta una correccion no lineal sobre la interpolacion lineal que reduce el error cuadratico medio de 0,42934 a 0,39040 en los bancos de validacion.
- Modelizacion de riesgo y provisiones: en la construccion de paneles de datos para modelos de scoring o stress testing, la imputacion permite completar bancos con declaraciones parciales sin descartar el registro ni introducir valores arbitrarios.
- Investigacion academica sobre datos bancarios: los investigadores que trabajan con extractos de FDIC BankFind pueden reconstruir anos incompletos respetando las cifras oficiales reportadas y midiendo la incertidumbre con los intervalos nominales.
- Deteccion de inconsistencias contables: comparar los importes imputados con los reportes reales posteriores permite marcar estimaciones que violan identidades contables o que se alejan de los rangos del 90 por ciento, como senal para revision manual.
- Integracion en pipelines ligeros en produccion: al ejecutarse como un binario C sin dependencias y con 800 MB de pesos, el modelo puede incrustarse en flujos ETL o scripts de procesamiento batch en servidores sin GPU, invocando `./ledger impute masked.bin < partial.csv`.

## Benchmarks y rendimiento

Metrica: error cuadratico medio sobre importes ocultos, transformados y estandarizados. Menor es mejor. Evaluacion sobre 432 bancos mantenidos fuera del entrenamiento en 2025.

| Importes visibles | Linea base lineal | Masked-200M |
|---|---:|---:|
| Diciembre: activos, depositos y patrimonio | 0,42934 | 0,39040 |
| Todas las entradas hasta septiembre | 0,04928 | 0,04953 |

Interpretacion de los datos publicados: con solo tres cifras de diciembre visibles, el modelo supera a la linea base lineal (0,39040 frente a 0,42934, una reduccion aproximada del 9 por ciento en el error cuadratico medio). Con la informacion acumulada hasta septiembre, la linea base lineal es ligeramente mejor (0,04928 frente a 0,04953, una diferencia de aproximadamente un 0,5 por ciento). El autor advierte que las omisiones reales pueden diferir de los huecos simulados y que las estimaciones pueden violar identidades contables. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; el binario de pesos ocupa 800 MB en disco y la ejecucion de referencia se realiza en CPU mediante C, sin mencionarse requisitos de GPU.
- GPU recomendadas: no disponible; la guia publicada usa compilacion C en CPU con `cc -O3 -std=c11 -lm`.
- Cabe en GPU de consumo: no se indica en la informacion disponible; por tamano de pesos (800 MB) cabria teoricamente en cualquier GPU con 1 GB o mas de memoria, pero no hay confirmacion del autor.
- Opciones de despliegue: CLI propia en C (`./ledger impute masked.bin < partial.csv` y `./ledger intervals masked.bin < partial.csv`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al formato binario propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger Masked-200M | 200 millones (red densa, no MoE) | Entrada fija de 128 entradas tabulares | ECM 0,39040 con diciembre visible; 0,04953 hasta septiembre | no disponible | Hugging Face (puntero de 0,8 GB) |
| Linea base lineal (propia del autor) | no disponible (referencia estadistica) | misma entrada de 128 entradas | ECM 0,42934 con diciembre visible; 0,04928 hasta septiembre | no disponible | incluida a efectos de comparacion en la model card |
| Alternativas de imputacion tabular generalistas (MICE, IterativeImputer, etc.) | no aplica | dependen de la implementacion | no evaluadas en los datos proporcionados | no disponible | multiples librerias |

No se dispone de comparaciones con otros modelos neuronales de imputacion tabular en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena y evalua exclusivamente con bancos estadounidenses (FDIC BankFind); el autor indica que no se ha probado con empresas de otros paises ni sectores.
- Riesgo de alucinacion: no procede en sentido generativo, pero las estimaciones pueden violar identidades contables (por ejemplo, que activos igualen pasivo mas patrimonio) y no son valores oficiales; el autor lo advierte expresamente.
- Rendimiento degradado con mucha informacion visible: con todas las entradas hasta septiembre, la linea base lineal (0,04928) supera ligeramente al modelo (0,04953), por lo que el uso del modelo solo esta justificado cuando la informacion visible es escasa.
- Cobertura temporal: la evaluacion cubre un unico ano (2025) y 432 bancos; el comportamiento fuera de 2010-2025 no esta documentado.
- Omisiones reales frente a simuladas: el entrenamiento oculta entradas de forma simulada, por lo que los huecos reales pueden distribuirse de manera distinta y el rendimiento puede variar.
- Restricciones de licencia: la licencia no esta disponibles en la informacion del repositorio ni en la model card; debe verificarse antes de cualquier uso comercial.
- Formatos no estandar: los pesos no estan en safetensors ni GGUF, lo que impide cargarlos directamente con ecosistemas como transformers, vLLM o llama.cpp.
- Intervalos: los rangos del 90 por ciento son nominales y aplican a importes individuales ausentes; no garantizan cobertura conjunta sobre todos los campos imputados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonbaldie/ledger-masked-200m
- Pesos (masked.bin, 800 MB): https://huggingface.co/jonbaldie/ledger-masked-200m/resolve/main/masked.bin
- Codigo en C (ledger.c): https://huggingface.co/jonbaldie/ledger-masked-200m/resolve/main/ledger.c
- Ejemplo de entrada (partial.csv): https://huggingface.co/jonbaldie/ledger-masked-200m/resolve/main/partial.csv
- Suma SHA-256 (masked.sha256): https://huggingface.co/jonbaldie/ledger-masked-200m/resolve/main/masked.sha256
- Repositorio en GitHub: https://github.com/jonbaldie/ledger-200m
- Registro de evaluacion (evaluation_mask.json): https://github.com/jonbaldie/ledger-200m/blob/main/research/records/evaluation_mask.json
- Guia de CLI: https://github.com/jonbaldie/ledger-200m/blob/main/docs/USAGE.md
- Instrucciones de entrenamiento: https://github.com/jonbaldie/ledger-200m/blob/main/research/README.md
- FDIC BankFind (informes financieros): https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
- Propiedades FDIC RISVIEW: https://api.fdic.gov/banks/docs/risview_properties.yaml
