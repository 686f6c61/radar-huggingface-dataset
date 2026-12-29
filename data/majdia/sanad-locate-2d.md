# MajdiA/SANAD-LOCATE-2D

## Resumen

SANAD LOCATE 2D es un procedimiento de localizacion de deriva de radiofrecuencia (RF) en arrays de antenas planos rectangulares, distribuido por Majdi Shokri (SANAD Technologies) como repositorio de codigo fuente y modelo de investigacion. No es un modelo de lenguaje ni una red neuronal entrenada: es un estimador determinista basado en NumPy que, a partir de observaciones de covarianza de un panel sospechoso conocido, identifica que elemento del array presenta una deriva relativa de ganancia y fase. Para un panel de 4x4 hay 16 candidatos globales.

Su relevancia radica en que resuelve el problema sin entrenamiento, sin iteraciones y en CPU, con un tiempo mediano de metodo de 3,925 ms para 96 informes frente a los 3,200 ms de un minimo cuadratico plano denso. En la prueba confirmatoria con semillas nuevas (63/63 lotes, 16 candidatos, 11 puntos de Eb/N0 de -10 a +15 dB) alcanza una localizacion conjunta condicional del 98,70% (IC bootstrap del 95%: 97,37-99,75%), frente al 95,96% del estimador denso plano y el 91,13% del metodo basado solo en potencia.

Se publica bajo licencia Apache-2.0, con el codigo fuente completo, el cuaderno de inicio rapido en CPU y los datos de evidencia cientifica. El repositorio ocupa 0,0 GB en Hugging Face, lo que confirma que no contiene pesos de un modelo de aprendizaje automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador de procesamiento de senal no iterativo y sin entrenamiento, basado en estadisticas de fase ponderadas por ganancia y coherencia, con NumPy |
| Parametros totales | No aplica (no hay parametros aprendidos; el estimador esta congelado por hash SHA-256) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; trabaja sobre ventanas terminales de 96 informes (24 h nominales) y ventanas multiples de cuatro informes terminales |
| Tipos de cuantizacion | No aplica (calculos en punto flotante NumPy, sin cuantizacion de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No hay pesos; distribucion como archivo ZIP de codigo fuente (`SANAD_LOCATE_2D_v0.1.0_653d2ac_Source.zip`) y metadatos `config.json` |

## Arquitectura y entrenamiento

LOCATE 2D no es una red neuronal: no existen pesos, dataset de entrenamiento ni fases de preentrenamiento, ajuste supervisado o RLHF. El estimador deriva estadisticas de fase ponderadas por ganancia y coherencia a partir de matrices de covarianza hermitianas (una por informe, o `None` cuando no hay observacion) y evalua los 16 candidatos globales de una matriz plana 4x4 para seleccionar el elemento con deriva relativa. Las fases no observables pueden llegar como NaN. La API expuesta es `locate_2d(reports, shape=(4, 4))`, que devuelve entre otros campos el indice global `antenna` en el rango 0..15; si las matrices no estan en orden fila-mayor se deben aportar las posiciones enteras de fila y columna.

La validacion cientifica se realizo sobre trazas simuladas de deriva RF conjunta en escenarios UMi y UMa. La evidencia de retencion (126 lotes en dos cohortes disjuntas de 63) contiene 72.072 registros primarios de ensayos y tablas resumen auditables. El metodo se compara con una adaptacion de minimos cuadraticos ponderados dispersa (sparse OWLS) y con estimadores planos densos. El repositorio incluye un adaptador de observaciones especifico para Sionna (entorno de NVIDIA), aunque su prueba unitaria se omite si Sionna no esta instalado. El estimador congelado coincide con el manifiesto `FROZEN.json` y los 39 archivos rastreados del repositorio de GitHub se verifican contra sus hashes de blob de Git.

## Capacidades

- Localizacion de un unico elemento RF con deriva relativa (ganancia y fase) en un array plano rectangular completo, con 16 candidatos en un panel 4x4.
- Funcionamiento sin entrenamiento y sin iteraciones: el mismo codigo determinista sirve para cualquier panel sospechoso conocido.
- Estimacion a partir de matrices de covarianza hermitianas, admitiendo informes ausentes (`None`) y fases no observables (NaN).
- Soporte de posiciones de fila y columna arbitrarias cuando las matrices no llegan en orden fila-mayor.
- Ejecucion en CPU con NumPy (y SciPy para las pruebas comparativas), sin GPU ni servicios de pago.
- Auditoria reproducible: huellas SHA-256 del estimador y del codigo fuente, pruebas unitarias de CPU y auditoria de evidencia publica (72.072 registros primarios, 1.638 recuentos por lote, 26 filas de bootstrap por cluster, 16 contrastes exactos de sign-flip).
- Integracion con flujos de Sionna mediante adaptador de observaciones (requiere el entorno Sionna fijado).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion de deriva en estaciones base 5G/6G con arrays planos: se alimenta el estimador con las matrices de covarianza del panel sospechoso en ventanas terminales de 96 informes (24 h nominales) y se obtiene el indice del elemento con deriva para programar mantenimiento o recalibracion.
- Calibracion de arrays MIMO-OFDM en laboratorio: con trazas sinteticas o medidas de un panel 4x4, el estimador identifica el elemento desviado en milisegundos, lo que permite iterar rapidamente sobre hipotesis de fallo.
- Diagnostico de averias en cadenas RF (ganancia o fase): la descomposicion reportada (solo ganancia 91,05%, solo fase 93,87%) orienta si la causa es un amplificador, un desfase de cadena o un problema conjunto.
- Validacion de algoritmos de localizacion en investigacion: la evidencia publica con 72.072 ensayos y contrastes apareados sirve como referencia reproducible para comparar estimadores propios frente a LOCATE 2D y frente a sparse OWLS.
- Integracion en pipelines de AI-RAN: al ejecutarse en CPU en 3,925 ms medianos para 96 informes, puede insertarse en bucles de telemetria de red sin consumir recursos de GPU dedicados.
- Verificacion en entornos de gemelo digital con Sionna: el adaptador de observaciones permite generar matrices de covarianza simuladas y comprobar la localizacion en escenarios UMi/UMa antes de desplegar en campo.
- Auditoria de reproducibilidad en entornos academicos: el cuaderno de inicio rapido descarga el archivo fijado, comprueba el SHA-256 del estimador congelado y ejecuta las 10 pruebas de CPU sin clave de API ni GPU.

## Benchmarks y rendimiento

Prueba confirmatoria con semillas nuevas (63/63 lotes; localizacion conjunta de ganancia y fase top-1 sobre 16 candidatos; ventana terminal de 96 informes; 11 puntos de Eb/N0 de -10 a +15 dB; 252 trayectorias por celda):

| Metodo | Localizacion conjunta condicional | IC bootstrap del 95% |
|---|---:|---:|
| SANAD LOCATE 2D | 98,70% | 97,37-99,75% |
| Dense planar LS | 95,96% | 93,61-97,94% |
| Power only | 91,13% | 87,95-94,23% |

Mejora apareada de LOCATE frente a dense planar LS: +2,74 puntos porcentuales (IC apareado del 95%: +1,15 a +4,55 pp). Tiempo mediano de metodo en CPU con 96 informes: 3,925 ms frente a 3,200 ms de dense planar LS. Desglose: solo ganancia 91,05%; solo fase 93,87%. Las condiciones de SNR repiten las mismas trayectorias y no son trayectorias independientes adicionales.

Prueba cientifica de retencion (126 lotes en dos cohortes disjuntas UMi/UMa de 63 lotes; 72.072 registros primarios):

| Metrica | LOCATE 2D (UMi / UMa) | Sparse OWLS adaptado (UMi / UMa) |
|---|---:|---:|
| Localizacion conjunta condicional | 98,16% / 99,57% | 100% / 100% |
| Tiempo mediano de metodo en CPU, cuatro ventanas terminales | 12,27 / 12,30 ms | 99,60 / 99,44 ms |

LOCATE logra tiempos medianos 8,12x y 8,08x menores. El bootstrap bloqueado favorecio a sparse OWLS en precision UMi, pero el test de sensibilidad exacto de sign-flip apareado post hoc no retuvo esa diferencia tras el ajuste familywise (p=0,125). Ninguno de los dos metodos es un ganador universal.

Estado de las pruebas publicadas el 29 de diciembre de 2026 (Python 3.12.16, NumPy 2.3.5, pandas 2.2.3):

| Prueba | Resultado |
|---|---|
| Integridad del codigo fuente del estimador congelado | PASS |
| Pruebas unitarias del estimador en CPU | 6 PASS |
| Pruebas de adaptacion de metodos publicados | 4 PASS |
| Adaptador de observaciones especifico de Sionna | 1 SKIPPED (entorno Sionna fijado no instalado) |
| Auditoria compacta de evidencia publica | PASS (72.072 registros primarios, 1.638 recuentos por lote, 26 filas de bootstrap por cluster, 16 contrastes exactos de sign-flip) |

En el cuaderno publicado (Colab CPU gratuito), la descarga anonima y los dos hashes de codigo fuente pasaron, y las 10 pruebas de CPU pasaron (con un skip intencional de Sionna). El ejemplo sintetico recupero la antena 9 con -0,5 dB y +5 grados exactamente.

## Requisitos de hardware

- VRAM estimada: 0 MB; el estimador no usa GPU, solo CPU y memoria del orden de las matrices de covarianza recibidas.
- CPU: cualquier procesador con Python 3.12; el entorno de validacion usa Python 3.12.16, NumPy 2.3.5 y SciPy 1.16.3 (SciPy solo para las pruebas comparativas).
- GPU recomendadas: no aplica. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier equipo: incluso en CPU de Google Colab gratuito, sin clave de API ni servicio de pago.
- Despliegue: instalacion local con `pip install -e . "scipy==1.16.3"` y uso directo como biblioteca Python (`from sanad_locate_2d import locate_2d`); opcionalmente via el cuaderno de inicio rapido de Colab. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 3,925 ms medianos por invocacion con 96 informes en la prueba confirmatoria; 12,27-12,30 ms medianos con cuatro ventanas terminales en la prueba de retencion; 3,200 ms para dense planar LS y 99,60-99,44 ms para sparse OWLS en la misma medida.
- Descarga de datos: el archivo ZIP de codigo fuente ocupa 0,0 GB en el Hub; la evidencia publica de la prueba de retencion se distribuye por separado.

## Comparativa con modelos similares

| Metodo | Tipo | Precision conjunta condicional | Tiempo mediano de metodo en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANAD LOCATE 2D | Estadisticas de fase ponderadas por ganancia y coherencia, sin entrenamiento | 98,70% (prueba confirmatoria); 98,16% / 99,57% UMi / UMa (retencion) | 3,925 ms (96 informes); 12,27-12,30 ms (cuatro ventanas terminales) | Apache-2.0 | Codigo fuente publico en Hugging Face y GitHub (commit fijado 653d2ac) |
| Dense planar LS | Minimos cuadrados plano denso | 95,96% | 3,200 ms (96 informes) | No disponible | Implementacion comparativa incluida en el repositorio |
| Power only | Localizacion basada solo en potencia | 91,13% | No disponible | No disponible | Implementacion comparativa incluida en el repositorio |
| Sparse OWLS adaptado | Minimos cuadrados ponderados dispersos | 100% / 100% UMi / UMa | 99,60-99,44 ms (cuatro ventanas terminales) | No disponible | Implementacion comparativa incluida en el repositorio |

## Limitaciones y advertencias

- No es un modelo de aprendizaje automatico ni un endpoint de inferencia alojado: es codigo fuente de investigacion. No existe checkpoint de Transformers ni pesos descargables.
- Localiza un unico elemento relativamente desviado en un panel sospechoso conocido; no es un detector general de deriva ni identifica multiples elementos con problemas.
- Requiere conocer la geometria del array (`shape`, por ejemplo 4x4) y, si las matrices no llegan en orden fila-mayor, las posiciones enteras de fila y columna.
- Puede admitir fases no observables (NaN) y matrices ausentes (`None`), pero el rendimiento reportado se obtiene con ventanas terminales de 96 informes y condiciones de Eb/N0 de -10 a +15 dB; no se informa del comportamiento con ventanas mas cortas.
- En precision UMi frente a sparse OWLS, la prueba post hoc no confirma superioridad tras el ajuste familywise (p=0,125); la ventaja de LOCATE 2D es principalmente de tiempo de computo.
- Las condiciones de SNR de la prueba confirmatoria repiten las mismas trayectorias, por lo que no constituyen trayectorias independientes adicionales.
- La prueba del adaptador de Sionna queda omitida si no se instala el entorno fijado de Sionna; la validacion de ese camino no esta cubierta en el entorno de CPU estandar.
- El cuaderno de inicio rapido descarga `config.json` antes del archivo fijado para contabilizar descargas en el Hub; las descargas directas solo del ZIP o desde GitHub no se reflejan necesariamente en las estadisticas.
- La version privada anterior, LOCATE V2 unidimensional, no se distribuye.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y aviso de cambios, pero el software se ofrece sin garantias; la precision reportada procede de simulacion y debe validarse en campo antes de uso en produccion.
- No se dispone de informacion sobre sesgos, idiomas ni alucinacion, porque no son conceptos aplicables a un estimador de procesamiento de senal.

## Enlaces

- Hugging Face: https://huggingface.co/MajdiA/SANAD-LOCATE-2D
- Notebook de inicio rapido en CPU: https://huggingface.co/MajdiA/SANAD-LOCATE-2D/blob/main/LOCATE_2D_Quickstart.ipynb
- Archivo de codigo fuente fijado (ZIP): https://huggingface.co/MajdiA/SANAD-LOCATE-2D/blob/main/SANAD_LOCATE_2D_v0.1.0_653d2ac_Source.zip
- Evidencia de la prueba de retencion (126 lotes): https://huggingface.co/MajdiA/SANAD-LOCATE-2D/blob/main/SANAD_LOCATE_2D_Heldout126_Evidence.zip
- Detalles de validacion: https://huggingface.co/MajdiA/SANAD-LOCATE-2D/blob/main/VALIDATION.md
- Manifiesto SHA-256 del codigo fuente: https://huggingface.co/MajdiA/SANAD-LOCATE-2D/blob/main/SHA256SUMS
- Repositorio GitHub (revision fijada): https://github.com/majdishokri/SANAD-LOCATE-2D/tree/653d2ac69f14ff9cce030cf1683369887eb797ce
- Resultados con semillas nuevas (63 lotes): https://github.com/majdishokri/SANAD-LOCATE-2D/tree/653d2ac69f14ff9cce030cf1683369887eb797ce/docs/FRESH63_RESULTS.md
- ORCID del autor: https://orcid.org/0009-0002-4826-3937
- Documentacion de estadisticas de descargas del Hub: https://huggingface.co/docs/hub/models-download-stats
