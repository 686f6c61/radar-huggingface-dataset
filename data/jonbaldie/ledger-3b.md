# jonbaldie/ledger-3b

## Resumen

Ledger-3B es un modelo de compresión tabular desarrollado por jonbaldie que reduce cuatro informes trimestrales de un banco estadounidense a un vector de 64 números. Está formado por una mezcla de 15 autoencoders que suman aproximadamente 3.000 millones de pesos, donde el primer componente principal selecciona el experto activo. La codificación utiliza unos 100 millones de pesos y la decodificación otros 100 millones.

El modelo está especializado exclusivamente en datos financieros de la FDIC: 32 campos contables (activos, depósitos, préstamos, ingresos, gastos, etc.) repetidos para marzo, junio, septiembre y diciembre, lo que da 128 valores de entrada por banco y año natural. Frente a Ledger-200M, reduce el error cuadrático medio de reconstrucción un 1,05 % en 432 bancos de 2025 no vistos durante el entrenamiento, aunque el coste es un archivo de 12 GB y un empeoramiento leve en el error porcentual absoluto mediano de activos e ingresos netos.

Es relevante ahora por su enfoque poco habitual: en lugar de un modelo generativo de lenguaje, es un autoencoder de reducción de dimensionalidad con mezcla de expertos orientado a comprimir series contables regulatorias. No obstante, su adopción es muy limitada (0 descargas, 0 likes en el momento de la consulta) y la información pública sobre licencia, idiomas y despliegue estándar es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de 15 autoencoders (MoE); el primer componente principal selecciona el experto |
| Parámetros totales | ~3.000 millones (3B) |
| Parámetros activos | ~100 millones en codificación y ~100 millones en decodificación (según model card) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); entrada fija de 128 valores por fila |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Binario propietario `model3b.bin` (12 GB) con sumas de verificación SHA-256; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de 15 autoencoders. Cada experto se inicializa desde Ledger-200M y se entrena durante tres pasadas adicionales sobre las filas asignadas a ese experto. El enrutamiento es determinista: el primer componente principal del vector de entrada decide qué experto se activa, tanto en codificación como en decodificación. La codificación produce un código de 64 números y la decodificación devuelve 128 estimaciones en el orden original de las variables contables.

Los datos provienen de FDIC BankFind, con 65.586 años-banco completos de 6.179 bancos estadounidenses entre 2010 y 2023. Cada registro contiene los 32 campos contables de la FDIC (ASSET, CHBAL, SC, LNLSNET, entre otros) para los cuatro trimestres del año, con importes en miles de dólares y magnitudes de ingresos y gastos acumuladas en el año. No se menciona el uso de RLHF, DPO ni técnicas de alineación, pues el modelo no es generativo de texto. Tampoco se indica el número total de tokens ni la composición detallada del dataset más allá de la fuente FDIC.

## Capacidades

- Compresión de 128 valores contables (32 campos × 4 trimestres) a un código de 64 números.
- Reconstrucción de las 128 estimaciones a partir del código, siempre que se use el mismo checkpoint.
- Selección automática de experto mediante el primer componente principal, sin intervención manual.
- Evaluación sobre bancos estadounidenses de 2025 ajenos al entrenamiento (432 bancos retenidos).
- Interfaz de línea de comandos en C11 con operaciones `encode`, `decode` y `reconstruct`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión de paneles regulatorios FDIC: transformar los informes trimestrales de un banco en un vector de 64 números para almacenar o transmitir series históricas con menor coste, usando los comandos `encode` y `decode`.
- Detección de anomalías contables: reconstruir las 128 magnitudes y comparar con los valores originales; desviaciones grandes en el error por campo pueden señalar informes atípicos o errores.
- Agrupación y clustering de bancos: trabajar con vectores de 64 dimensiones en lugar de 128 para segmentar entidades por perfil financiero en pipelines de análisis.
- Análisis exploratorio de balances: proyectar las 128 variables a un espacio latente de 64 componentes para estudios de correlación entre bancos y años.
- Prototipado de modelos predictivos aguas abajo: utilizar el código latente como entrada compacta en modelos de riesgo o clasificación, reduciendo dimensionalidad antes del entrenamiento.
- Auditoría de identidades contables: comprobar tras la reconstrucción si los valores decodificados respetan identidades básicas (por ejemplo, activos frente a pasivos más patrimonio) y marcar los casos que las violan, con la advertencia de que el modelo puede cambiarlas de signo.

## Benchmarks y rendimiento

| Modelo | MSE en 432 bancos de 2025 | Mejora frente a Ledger-200M |
|---|---|---|
| Ledger-200M | 0,00104027 | — |
| Ledger-3B (`model3b.bin`) | 0,00102936 | 1,05 % |

La métrica se calcula sobre 128 magnitudes transformadas y estandarizadas por banco. El 1,05 % de mejora incluye el efecto del entrenamiento adicional de los expertos. La model card indica además que el error porcentual absoluto mediano de activos e ingresos netos empeoró ligeramente respecto a Ledger-200M. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no son aplicables a un modelo tabular.

## Requisitos de hardware

- Tamaño de checkpoint: 12 GB en disco (`model3b.bin`), lo que condiciona el almacenamiento y la transferencia.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el ejecutable es un binario C11 que carga el checkpoint completo, por lo que previsiblemente requiere memoria suficiente para los ~3.000 millones de pesos, aunque no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compilador C11 con `long` de 64 bits y offsets de archivo de 64 bits (`cc -O3 -std=c11 ledger.c -lm -o ledger`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | MSE (2025) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger-3B | ~3.000 M | 128 valores fijos | 0,00102936 | No disponible | Hugging Face + repo GitHub |
| Ledger-200M | ~200 M | 128 valores fijos | 0,00104027 | No disponible | Repo GitHub (referenciado) |
| Otros autoencoders tabulares (PCA, AE denso) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas frente a otros modelos de la misma categoría en la información proporcionada. La model card solo compara con Ledger-200M, del mismo autor.

## Limitaciones y advertencias

- Solo validado en bancos estadounidenses; el autor indica que no se ha probado con otro tipo de empresa.
- La compresión pierde información: los valores decodificados pueden cambiar de signo o violar identidades contables, y el informe original de la FDIC sigue siendo la fuente autoritativa.
- Redondear el primer valor del código puede cambiar de experto y, por tanto, de reconstrucción.
- Decodificación requiere exactamente el mismo checkpoint que la codificación.
- El error porcentual absoluto mediano de activos e ingresos netos empeora ligeramente frente a Ledger-200M.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no aplicables: es un modelo tabular sin capacidades lingüísticas.
- Resistencia y adopción muy bajas (0 descargas, 0 likes al consultar), lo que implica poca validación comunitaria y escaso soporte.
- No hay información sobre sesgos, riesgo de alucinación (no es generativo) ni latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jonbaldie/ledger-3b
- Checkpoint: https://huggingface.co/jonbaldie/ledger-3b/resolve/main/model3b.bin
- Código C: https://huggingface.co/jonbaldie/ledger-3b/resolve/main/ledger.c
- Ejemplo CSV: https://huggingface.co/jonbaldie/ledger-3b/resolve/main/example.csv
- Suma SHA-256: https://huggingface.co/jonbaldie/ledger-3b/resolve/main/model3b.sha256
- Registro de evaluación: https://github.com/jonbaldie/ledger-200m/blob/main/research/records/evaluation3b.json
- Guía de CLI: https://github.com/jonbaldie/ledger-200m/blob/main/docs/USAGE.md
- Instrucciones de entrenamiento: https://github.com/jonbaldie/ledger-200m/blob/main/research/README.md
- Campos FDIC (RISVIEW): https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
