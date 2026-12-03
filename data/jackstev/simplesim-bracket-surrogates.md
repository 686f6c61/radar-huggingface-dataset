# jackstev/simplesim-bracket-surrogates

## Resumen

SimpleSim bracket surrogates es una coleccion de modelos de regresion tabular publicados por el desarrollador jackstev bajo el identificador `jackstev/simplesim-bracket-surrogates`. No es un modelo de lenguaje: son sustitutos (surrogates) de un solver de elementos finitos que predicen la tension maxima de von Mises y la deflexion maxima de un soporte de acero (bracket) a partir de sus dimensiones geometricas y del coeficiente de Poisson. Sustituyen una resolucion de CalculiX de uno a tres minutos por una prediccion en milisegundos, con una banda de incertidumbre calibrada al 90%.

La publicacion incluye dos familias de modelos. La primera combina una media de ley de potencias (ajuste lineal en el logaritmo de las entradas) con un proceso gaussiano de scikit-learn con kernel Matern 5/2, una longitud de escala por entrada y ruido blanco, que aprende lo que el ajuste lineal no captura. La segunda es la ley de potencias sola, implementada solo con NumPy y con una banda constante derivada de residuos de validacion cruzada de 5 folds. Los modelos cubren dos familias de geometria (soporte en L simple `l_bracket_v0` y soporte en L con cartela `l_bracket_gusset_v1`) y diez plantillas de soporte (T01 a T10).

El modelo es relevante para equipos de diseno mecanico que necesitan explorar rapidamente el espacio de diseno antes de lanzar simulaciones caras. El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y esta pensado para integrarse en la aplicacion de escritorio SimpleSim, que usa los modelos para preseleccionar disenos antes de que el motor de elementos finitos valide los finalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proceso gaussiano (Matern 5/2, una longitud de escala por entrada, ruido blanco) sobre media de ley de potencias; alternativa de ley de potencias pura |
| Parametros totales | no disponible (modelo de regresion tabular; los hiperparametros del GP se ajustan por maxima verosimilitud marginal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 5 a 9 dimensiones mas coeficiente de Poisson) |
| Tipos de cuantizacion | no aplica (no hay pesos de red neuronal; serializacion en pickle y JSON) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pkl` para los modelos GP (scikit-learn `GaussianProcessRegressor`), `.json` para los modelos de ley de potencias |

## Arquitectura y entrenamiento

Los modelos GP usan `GaussianProcessRegressor` de scikit-learn con kernel Matern 5/2, una longitud de escala por cada variable de entrada y un termino de ruido blanco. La media del proceso es una ley de potencias: log(tension) y log(deflexion) se ajustan como rectas en el logaritmo de las entradas. Los hiperparametros del kernel se obtienen por maxima verosimilitud marginal con 3 reinicios del optimizador en v0 y 1 en v1. Las entradas son las dimensiones de la familia en milimetros (5 para v0, 8 para v1, entre 6 y 9 para las plantillas) mas el coeficiente de Poisson. Las salidas son tension y deflexion a la carga y rigidez de entrenamiento (500 N, E = 200.000 MPa); como el analisis es elastico lineal, el codigo escala la tension con la carga y la deflexion con carga entre rigidez, de modo que ningun modelo aprende esa relacion. La masa se calcula en forma cerrada a partir de la geometria y no se predice.

Los datos de entrenamiento son resoluciones de CalculiX sobre solidos de CadQuery mallados con Gmsh. Para v0 se usan 200 filas muestreadas por hipercubo latino (144 de entrenamiento, 16 de calibracion, 40 de test); para v1, 2.048 filas con Sobol aleatorizado (1.474 de entrenamiento, 164 de calibracion, 410 de test); para cada plantilla, 80 filas (60 de hipercubo latino y 20 variantes emparejadas, con 64 de entrenamiento y 16 de validacion). La particion usa semilla 0, 20% de test y despues 10% del resto para calibracion. La banda del 90% se reescala para que el 90% de las filas reservadas caiga dentro; en v1 se usan las 164 filas de calibracion y en v0, por insuficiencia de filas, los residuos out-of-fold de 5 folds sobre las 160 filas no de test. El ajuste GP de v1 tardo unos 500 s en un portatil de 4 nucleos con otras tareas en marcha, y el de v0 unos 12 s. El entorno de referencia es Python 3.12, scikit-learn 1.9.1, NumPy 2.5.5 y pandas 3.1.1.

## Capacidades

- Prediccion de tension maxima de von Mises y deflexion maxima de un soporte de acero a partir de sus dimensiones geometricas.
- Estimacion de incertidumbre: banda calibrada al 90% para cada salida.
- Generalizacion entre familias de geometria: v0 (soporte en L simple), v1 (soporte en L con cartela) y diez plantillas T01 a T10.
- Escalado analitico de resultados a otras cargas y rigideces gracias a la linealidad elastica del analisis.
- Calculo en forma cerrada de la masa a partir de la geometria.
- Ejecucion en milisegundos frente a los uno a tres minutos de una resolucion de CalculiX.
- Dos implementaciones: GP (requiere scikit-learn) y ley de potencias (solo requiere NumPy), esta ultima como respaldo y para las plantillas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un regresor tabular.

## Casos de uso

- Preseleccion de disenos en bucle de optimizacion: el modelo evalua miles de combinaciones de dimensiones en segundos y descarta las que superan los limites de tension o deflexion antes de lanzar CalculiX sobre los finalistas, reduciendo el coste computacional del ciclo de diseno.
- Exploracion de espacio de diseno con incertidumbre: la banda calibrada al 90% permite identificar disenos cercanos al limite y priorizar los que requieren validacion fina con el solver completo.
- Integracion en la aplicacion SimpleSim: los modelos GP de v0 y v1 se cargan cuando scikit-learn esta instalado y la ley de potencias actua como respaldo y para las diez plantillas, ofreciendo respuesta interactiva en la interfaz de escritorio.
- Analisis de sensibilidad de parametros: al disponer de una longitud de escala por entrada en el kernel Matern, se puede estudiar que dimensiones influyen mas en la tension y la deflexion de cada familia.
- Estimacion rapida de masa y rigidez en fases tempranas de diseno conceptual, cuando aun no se ha construido el modelo de elementos finitos.
- Docencia y prototipado de metodologias surrogate: el repositorio incluye cuaderno de Colab para cargar, entrenar, evaluar y predecir, util para ensenar el flujo FEA-surrogate con datos reales.
- Filtrado previo en pipelines de diseno generativo: acoplar el surrogate a un generador de geometrias para puntuar candidatos antes de la validacion con el solver.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del repositorio ejecutada el 2026-12-03 con las versiones fijadas. El error es el error porcentual absoluto en filas reservadas, en escala original; la cobertura es la proporcion de filas reservadas dentro de la banda del 90%, antes y despues de calibrar.

**Soporte en L con cartela v1, 410 filas de test**

| Modelo | Tension mediana | Tension p95 | Deflexion mediana | Deflexion p95 | Cobertura tension | Cobertura deflexion |
|---|---|---|---|---|---|---|
| Baseline mediana | 39,03% | 105,90% | 55,54% | 234,59% | no disponible | no disponible |
| Ley de potencias | 3,48% | 9,82% | 4,18% | 15,62% | 90% a 89% | 90% a 90% |
| GP | 1,87% | 5,22% | 0,02% | 0,09% | 90% a 90% | 98% a 94% |

**Soporte en L simple v0, 40 filas de test** (la cobertura se mueve en pasos del 2,5%)

| Modelo | Tension mediana | Tension p95 | Deflexion mediana | Deflexion p95 | Cobertura tension | Cobertura deflexion |
|---|---|---|---|---|---|---|
| Baseline mediana | 36,88% | 100,11% | 58,14% | 284,85% | no disponible | no disponible |
| Ley de potencias | 1,01% | 4,15% | 0,60% | 1,57% | 88% a 88% | 95% a 95% |
| GP | 1,01% | 3,08% | 0,02% | 0,08% | 80% a 82% | 98% a 80% |

**Diez plantillas, filas de validacion** (16 por plantilla; mediana / p90)

| Modelo | Entrenado con | Tension | Deflexion |
|---|---|---|---|
| Ley de potencias, T01 doble agujero | 64 | 3,0% / 3,8% | 0,65% / 1,29% |
| Ley de potencias, T02 ranura simple | 64 | 0,8% / 2,7% | 0,82% / 1,21% |
| Ley de potencias, T03 ranura doble | 64 | 1,8% / 4,0% | 0,66% / 1,31% |
| Ley de potencias, T04 ventana redondeada | 64 | 4,2% / 6,3% | 0,78% / 1,65% |
| Ley de potencias, T05 muescas laterales | 64 | 2,2% / 6,2% | 1,05% / 2,35% |
| Ley de potencias, T06 ahusado | 64 | 1,6% / 3,3% | 0,83% / 1,87% |
| Ley de potencias, T08 doble cartela | 64 | no disponible | no disponible |

La informacion disponible no incluye resultados de las plantillas T07, T09 y T10 ni de T08 en la tabla mostrada.

## Requisitos de hardware

- VRAM: no aplica; son modelos de regresion tabular sin pesos de red neuronal.
- Memoria RAM: el repositorio completo ocupa 0,1 GB; el modelo GP serializado y el JSON de ley de potencias son ligeros y caben en cualquier equipo.
- CPU: el ajuste del GP de v1 tardo unos 500 s en un portatil de 4 nucleos con otras tareas en marcha; el de v0, unos 12 s. La inferencia es de milisegundos.
- GPU: no necesaria ni soportada por la implementacion de scikit-learn.
- Despliegue: carga directa con `pickle` y `GaussianProcessRegressor` de scikit-learn (Python 3.12, scikit-learn 1.9.1, NumPy 2.5.5, pandas 3.1.1); la ley de potencias solo requiere NumPy. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prediccion en milisegundos por diseno, frente a uno a tres minutos de una resolucion de CalculiX.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Error tipico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SimpleSim GP (v1) | Proceso gaussiano sobre ley de potencias | no disponible | no aplica | Tension mediana 1,87%; deflexion 0,02% | MIT | Hugging Face |
| SimpleSim ley de potencias | Regresion lineal log-log | no disponible | no aplica | Tension mediana 3,48%; deflexion 4,18% (v1) | MIT | Hugging Face |
| CalculiX (solver FEA) | Elementos finitos | no aplica | no aplica | Exacto por definicion (referencia) | GPL | Software libre |
| Surrogates genericos de scikit-learn (p. ej. `GaussianProcessRegressor` sin media fisica) | Proceso gaussiano | no disponible | no aplica | no disponible | BSD | scikit-learn |

No se dispone de una comparativa publica con otros surrogates de FEA especificos para soportes en L en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo cubre las familias v0, v1 y las plantillas T01 a T10; no generaliza a geometrias fuera de esas familias.
- Condiciones fijas: las salidas corresponden a carga de 500 N y E = 200.000 MPa; el escalado a otras cargas y rigideces es valido solo dentro del regimen elastico lineal.
- El modelo GP enviado se reajusta sobre todas las filas de su familia y conserva las escalas de banda halladas en entrenamiento, por lo que ha visto las filas de test y no debe re-puntuarse sobre ellas.
- v0 dispone de solo 40 filas de test y 16 de calibracion; la cobertura de la banda se mueve en pasos del 2,5% y la calibracion de deflexion empeoro del 98% al 80% tras calibrar.
- Las plantillas se entrenan con solo 64 filas cada una; su capacidad de generalizacion fuera de la plantilla es limitada.
- El modelo de lenguaje del chat de SimpleSim (OpenAI `gpt-6-luna`) es un componente externo y no se describe ni se cubre por esta ficha.
- No procesa texto ni imagenes; no tiene capacidades multilingues, de tool calling ni de agentes.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la precision en aplicaciones criticas de seguridad; para certificacion estructural debe validarse con el solver completo.

## Enlaces

- Hugging Face: https://huggingface.co/jackstev/simplesim-bracket-surrogates
- Dataset de entrenamiento: https://huggingface.co/datasets/jackstev/simplesim-bracket-fea
- Codigo fuente: https://github.com/jackstev-edu/SimpleSim
- Cuaderno de Colab: https://colab.research.google.com/github/jackstev-edu/SimpleSim/blob/main/notebooks/simplesim_surrogates.ipynb
- Instrucciones de la aplicacion: https://github.com/jackstev-edu/SimpleSim#start-here-run-the-app
