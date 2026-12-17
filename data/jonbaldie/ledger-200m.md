# jonbaldie/ledger-200m

## Resumen

Ledger-200M es un autoencoder denso de 200 millones de pesos desarrollado por jonbaldie que comprime los datos financieros trimestrales de un banco estadounidense en un vector latente de 64 numeros. El modelo toma 128 importes (32 campos FDIC repetidos para los cuatro trimestres de un ano natural) y aprende una reconstruccion que corrige la salida de un PCA de rango 64. No es un modelo de lenguaje: es una herramienta de reduccion de dimensionalidad especializada en datos contables tabulares.

Su relevancia practica radica en que supera a la linea base lineal (PCA) en un 28,64 % de error cuadratico medio sobre 432 bancos no vistos de 2025, y se distribuye como codigo C11 minimo que se compila con `cc` y enlaza solo con `libm`, sin dependencias de Python ni de frameworks de aprendizaje profundo. El entrenamiento se realizo sobre 65.586 anos-banco completos procedentes de 6.179 bancos estadounidenses entre 2010 y 2023, extraidos de FDIC BankFind.

El modelo esta orientado a analisis financiero, deteccion de anomalias y almacenamiento comprimido de series contables, no a generacion de texto ni a tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder denso (correccion de reconstruccion sobre PCA de rango 64) |
| Parametros totales | 200 millones de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada fija de 128 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (sin componente de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | binario propio (`model.bin`) consumido por el binario C11 `ledger` |
| Entrada | 1 fila CSV sin cabecera con 128 importes (32 campos FDIC x 4 trimestres) |
| Salida | codigo latente de 64 numeros (`encode`) o 128 estimaciones (`reconstruct`) |
| Codigo de inferencia | C11, compilacion con `cc -O3 -std=c11 ledger.c -lm` |

## Arquitectura y entrenamiento

La arquitectura es un autoencoder denso con 200 millones de pesos que actua como refinamiento de una proyeccion PCA de rango 64. La entrada son 128 importes estandarizados y transformados correspondientes a 32 campos del formulario RIS de la FDIC (ASSET, CHBAL, SC, LNLSNET, LNATRES, BKPREM, INTAN, ORE, LNRE, LNCI, LNCON, LNAG, LNRECONS, LNRERES, LNREMULT, LNRENRES, DEP, DEPNIDOM, EQ, LIAB, COREDEP, NALNLS, P3LNLS, P9LNLS, INTINC, EINTEXP, NIM, NONII, NONIX, ELNATR, ITAX, NETINC) repetidos para marzo, junio, septiembre y diciembre. Los importes estan en miles de dolares estadounidenses y las partidas de ingresos y gastos son acumuladas del ano (year to date).

El entrenamiento utilizo 65.586 anos-banco completos de 6.179 bancos estadounidenses entre 2010 y 2023, obtenidos de FDIC BankFind. El autoencoder denso se entreno durante cuatro pasadas (epochs) sobre ese conjunto. No se documentan en la informacion disponible detalles sobre funcion de perdida, optimizador, tasa de aprendizaje, composicion exacta del split de validacion ni tecnicas de regularizacion. Tampoco se menciona RLHF, DPO ni ningun proceso de ajuste por preferencias, algo esperable en un modelo tabular de este tipo.

## Capacidades

- Compresion de los 128 importes trimestrales de un banco y ano en un codigo latente de 64 numeros (`encode`).
- Reconstruccion de los 128 importes originales a partir del codigo latente (`decode`).
- Reconstruccion directa desde la entrada original (`reconstruct`), devolviendo 128 estimaciones en el mismo orden que la entrada.
- Reduccion de dimensionalidad no lineal que mejora sobre PCA de rango 64 en un 28,64 % de MSE en el conjunto de prueba.
- Inferencia en C11 sin dependencias externas mas alla de `libm`, ejecutable en entornos sin Python ni GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de anomalias contables en supervision bancaria: el modelo reconstruye los 128 importes de un banco y ano; las discrepancias grandes entre original y reconstruccion pueden senalar errores de reporte o comportamientos atipicos. Es adecuado porque el error de reconstruccion es bajo (MSE 0,00104 sobre datos estandarizados) y el codigo latente de 64 numeros captura la estructura contable subyacente.
- Almacenamiento comprimido de series historicas de la FDIC: codificar 65.586 anos-banco en vectores de 64 numeros reduce el espacio de almacenamiento frente a los 128 importes originales, manteniendo la posibilidad de reconstruir aproximaciones utiles para analisis exploratorio.
- Analisis de clusters de entidades bancarias: usar el codigo latente de 64 dimensiones como representacion para agrupar bancos por perfil financiero (tamano de balance, composicion de cartera, rentabilidad) sin necesidad de ingenieria de caracteristicas manual.
- Modelos predictivos aguas abajo: alimentar clasificadores o regresores de riesgo con el codigo latente de 64 numeros en lugar de los 128 importes crudos, reduciendo dimensionalidad y ruido antes de entrenar modelos de scoring.
- Auditoria de calidad de datos en pipelines regulatorios: ejecutar `reconstruct` sobre los reportes entrantes y marcar como sospechosos aquellos registros cuyo error de reconstruccion supera un umbral, como control previo a la carga en el data warehouse.
- Investigacion academica en finanzas empiricas: disponer de una representacion latente reproducible y de codigo abierto en C para estudiar la estructura factorial de los estados financieros bancarios sin depender de librerias de deep learning.
- Integracion en sistemas embebidos o entornos restringidos: al compilarse con `cc` y solo `libm`, el binario `ledger` puede desplegarse en servidores sin Python, contenedores minimos o entornos con requisitos estrictos de dependencias.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de reconstruccion sobre 432 bancos no vistos de 2025:

| Metrica | Ledger-200M | PCA rango 64 | Mejora |
|---|---|---|---|
| MSE (128 importes transformados y estandarizados) | 0,00104027 | 0,00145769 | 28,64 % menos error |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo coherente con la naturaleza tabular del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 200 millones de pesos en precision de 32 bits serian aproximadamente 800 MB, y en 16 bits unos 400 MB, pero la informacion proporcionada no especifica el tipo de dato de los pesos ni el formato exacto de `model.bin`.
- GPU recomendadas: no disponible. El modelo se distribuye como binario C11 que no menciona aceleracion por GPU; la inferencia descrita es en CPU.
- Cabe en consumer GPU: no disponible como dato confirmado; por tamano de parametros seria viable en cualquier GPU consumer con al menos 1 GB de VRAM si se portara a un runtime con soporte GPU, pero no se documenta esa ruta.
- Opciones de despliegue: binario C11 `ledger` compilado con `cc -O3 -std=c11 ledger.c -lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ledger-200M | Autoencoder tabular | 200 M | 128 importes fijos | MSE 0,00104027 en 432 bancos de 2025 | no disponible | Hugging Face + GitHub |
| PCA rango 64 | Metodo lineal | no aplica | 128 importes fijos | MSE 0,00145769 en el mismo conjunto | no aplica | Libreria estandar |
| Otros autoencoders tabulares | Autoencoder | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La unica comparacion cuantitativa publicada es frente a PCA de rango 64, que es la linea base que el modelo corrige.

## Limitaciones y advertencias

- La compresion pierde informacion: los importes decodificados pueden cambiar de signo o violar identidades contables. Los informes originales de la FDIC siguen siendo la fuente autoritativa.
- Decodificar con un checkpoint distinto del usado para codificar puede alterar los importes de forma silenciosa, sin aviso ni error.
- El modelo esta entrenado exclusivamente con datos de bancos estadounidenses reportados a la FDIC entre 2010 y 2023; su comportamiento fuera de ese dominio (otras jurisdicciones, otras normas contables, otros periodos) no esta documentado.
- No se especifica la licencia, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- No se documentan sesgos conocidos, pero al derivar de datos regulatorios reales el modelo puede heredar sesgos de representacion de la poblacion de bancos incluida (por ejemplo, infrarrepresentacion de entidades muy pequenas o de reciente creacion).
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero si existe riesgo de reconstrucciones plausibles pero incorrectas que no respeten identidades contables.
- No hay informacion sobre cuantizacion, precision de los pesos ni requisitos minimos de hardware, lo que dificulta planificar el despliegue.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jonbaldie/ledger-200m
- Codigo fuente e instrucciones de entrenamiento: https://github.com/jonbaldie/ledger200/blob/main/USAGE.md
- Documentacion de campos FDIC RIS: https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind Financial Reporting: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
