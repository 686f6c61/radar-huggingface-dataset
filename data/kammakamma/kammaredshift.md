# kammakamma/KammaRedshift

## Resumen
KammaRedshift (KAMMA-QSO-02) es un modelo tabular de regresión desarrollado por el usuario kammakamma para estimar el desplazamiento al rojo (redshift) de cuásares sin necesidad de disponer de un espectro obtenido desde telescopios terrestres. El modelo combina colores fotométricos con el redshift y los indicadores de fiabilidad que proporciona Gaia en sus espectros de baja resolución (`qso_candidates`), y utiliza árboles con boosting de gradiente divididos por rangos de redshift.

El modelo se entrenó con cuásares con redshifts de SDSS y DESI y se evaluó sobre 33.870 objetos reservados. En ese conjunto, el error normalizado fue de 0,022 con un 26 % de objetos con desviaciones superiores a 0,1. Es relevante para estudios de grandes catálogos porque permite asignar redshifts a cuásares candidatos de forma rápida en CPU, sin acceso a espectroscopia dedicada, con una precisión sustancialmente mejor que la de los colores fotométricos aislados.

El repositorio es de pequeño tamaño (0,0 GB según Hugging Face), se distribuye bajo licencia CC BY 4.0 y su uso requiere únicamente numpy y huggingface_hub. No es un modelo de lenguaje, sino un regresor tabular específico de astronomía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles con boosting de gradiente (tabular regression) por rangos de redshift |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 (pesos y textos); código MIT |
| Formato de pesos | no disponible; no utiliza pickles |

## Arquitectura y entrenamiento
KammaRedshift emplea árboles con boosting de gradiente aplicados en función del rango de redshift. Las entradas incluyen las variables de KammaQuasar y las columnas de Gaia `qso_candidates`: `redshift_qsoc`, sus límites, `flags_qsoc`, `zscore_qsoc` y `ccfratio_qsoc`. No se trata de una red neuronal ni de un transformer.

El entrenamiento se realizó con cuásares con redshifts disponibles en SDSS y DESI, y la evaluación se llevó a cabo sobre 33.870 objetos reservados. No se indican en la información disponible el número de tokens, el algoritmo exacto de boosting ni el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades
- Regresión tabular para estimar el redshift de cuásares.
- Predicción de un valor de redshift acompañado de una puntuación de confianza.
- Integración con información de Gaia DR3 para aprovechar el redshift derivado de espectros de baja resolución.
- Funcionamiento en CPU, sin GPU.
- Soporte de inferencia mediante la librería `kamma_models` tras descargar el snapshot desde Hugging Face.
- No dispone de capacidades de generación de texto, código, visión, audio ni tool calling.

## Casos de uso
- Selección de cuásares candidatos en grandes catálogos fotométricos: el modelo permite asignar redshifts a miles de objetos sin espectroscopía, filtrando por la puntuación de confianza y descartando los casos de alta incertidumbre.
- Priorización de objetivos para espectroscopía de seguimiento: los cuásares con redshift predicho y confianza baja pueden enviarse a observatorios, mientras que los de alta confianza se validan de forma estadística en vez de individual.
- Complemento de los redshifts de Gaia: en objetos donde Gaia proporciona un `redshift_qsoc`, KammaRedshift reduce el porcentaje de desviaciones superiores a 0,1 del 36 % al 18 % en los datos citados.
- Estudios estadísticos de distribución de redshifts: la dispersión normalizada de 0,022 permite calcular funciones de luminosidad o correlaciones en grandes muestras con menor sesgo que usando solo colores.
- Pipelines de procesamiento de catálogos astronómicos: al ejecutarse en CPU y requerir solo numpy, se puede incluir en flujos automáticos de reducción de datos sin depender de inferencia acelerada.
- Validación de candidatos previamente clasificados: el aviso del autor indica que debe usarse KammaQuasar primero, por lo que encaja como etapa posterior de refinamiento del redshift una vez confirmado que el objeto es un cuásar.

## Benchmarks y rendimiento
Los resultados publicados en la model card son los siguientes:

| Conjunto de evaluación | Error normalizado | Desviación > 0,1 | Referencia |
|---|---|---|---|
| Conjunto reservado (33.870 objetos) | 0,022 | 26 % | — |
| Conjunto reservado, solo colores | 0,11 | 39 % | Comparación interna |
| Subconjunto donde Gaia da redshift (24.688) | no disponible | 18 % | Gaia: 36 % |
| Muestra de 787 con confianza > 0,9 (38 % del total) | no disponible | 2 % | — |

## Requisitos de hardware
- Inferencia en CPU; no requiere GPU.
- Memoria necesaria: no disponible en la documentación; por ser árboles con boosting de gradiente y un repositorio de 0,0 GB, el consumo esperado es reducido.
- Opciones de despliegue: carga mediante `snapshot_download` de `huggingface_hub` y la función `load("KAMMA-QSO-02", folder=...)` de `kamma_models`.
- Dependencias: numpy y huggingface_hub; no utiliza archivos pickle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han identificado modelos comparables en la información disponible. El propio autor menciona los colores como referencia interna (error normalizado 0,11 frente a 0,022) y el redshift de Gaia DR3 como alternativa en el subconjunto donde existe (36 % frente a 18 % de desviaciones > 0,1), así como KammaQuasar como modelo previo de clasificación.

| Modelo | Tipo | Redshift normalizado | Desviación > 0,1 | Licencia |
|---|---|---|---|---|
| KammaRedshift (KAMMA-QSO-02) | Árboles por rangos | 0,022 | 26 % | CC BY 4.0 |
| Colores fotométricos | Referencia interna | 0,11 | 39 % | no disponible |
| Gaia DR3 `redshift_qsoc` | Espectro baja resolución | no disponible | 36 % | no disponible |

## Limitaciones y advertencias
- Subsiste un 26 % de objetos con desviaciones superiores a 0,1 en el conjunto reservado general.
- Sin un redshift de Gaia, el modelo equivale a una estimación por colores con un 45 % de atípicos, según advierte el autor.
- Asume que el objeto es un cuásar; su uso está recomendado solo tras clasificar el candidato con KammaQuasar.
- La licencia CC BY 4.0 exige atribución; el crédito indicado por el autor es: «Found with the help of KammaRedshift v1.0 (KAMMA-QSO-02) by KammaKamma, https://github.com/KammaKamma/kamma-models».
- Los detalles sobre sesgos, dominios de validez, distribución de los datos de entrenamiento y número de objetos empleados no están disponibles.
- El modelo fue creado con ayuda de IA (Claude), según el aviso del autor.
- No se recomienda su uso fuera de datos astronómicos tabulares del tipo descrito.

## Enlaces
- Hugging Face: https://huggingface.co/kammakamma/KammaRedshift
- Repositorio de código, pruebas y lista de exclusiones: https://github.com/KammaKamma/kamma-models
- Gaia DR3 (ESA): https://www.cosmos.esa.int/web/gaia/dr3
- Sloan Digital Sky Survey: https://www.sdss.org/
- DESI Data Release 1: https://data.desi.lbl.gov/doc/acknowledgments/
- CatWISE2020 (Marocco et al. 2021): no disponible como enlace directo en la información proporcionada
- AllWISE: no disponible como enlace directo en la información proporcionada
