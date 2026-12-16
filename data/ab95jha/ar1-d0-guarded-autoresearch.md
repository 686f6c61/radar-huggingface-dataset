# ab95jha/ar1-d0-guarded-autoresearch

## Resumen

`ab95jha/ar1-d0-guarded-autoresearch` es un emulador aprendido para regresion tabular sobre el conjunto de datos Linear Radiation Transport de NVIDIA, orientado a predecir la absorcion integrada de muestras de red cristalina o hohlraum a partir de sus parametros de diseno. Lo desarrolla ASPL Fusion (Agnira Sanlayan Private Limited, Nueva Delhi), con Abhinav Jha como autor principal, y no almacena pesos: el repositorio contiene unicamente el codigo de entrenamiento (`train.py`) que ajusta el modelo a partir de los datos preparados en segundos.

El interes del proyecto no es tanto el modelo en si como el proceso: se trata de un bucle de "autoresearch" con guardas en el que un agente de IA (gpt-6.1-sol) escribio y envio cada version del programa de entrenamiento, con registro de auditoria de todas las propuestas (40 versiones en 28 minutos, 39 puntuadas, una rechazada y nueve conservadas). El objetivo declarado es acortar la puesta en marcha de fuentes de neutrones accionadas por acelerador mediante emuladores aprendidos verificables.

La arquitectura subyacente es un modelo de regresion tabular de scikit-learn (no una red neuronal ni un transformer), con prediccion de intervalos al 90% y deteccion de entradas fuera de los limites de entrenamiento de cada familia con un margen del 1,5% (minimo 1e-8), usando coeficientes de red transformados logaritmicamente. El ambito es estrictamente en ingles y dentro de la distribucion del conjunto de datos publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de regresion tabular de scikit-learn (no disponible el estimador concreto) |
| Parametros totales | No disponible (sin pesos almacenados; se ajusta en tiempo de ejecucion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache-2.0 para el codigo; CC BY 4.0 para la nota tecnica y resultados derivados |
| Formato de pesos | Sin pesos almacenados; codigo Python (`train.py`) que ajusta el modelo desde los datos preparados |

## Arquitectura y entrenamiento

El modelo es un emulador de regresion tabular implementado con scikit-learn. A partir de los parametros de diseno de una muestra de red o hohlraum, predice la absorcion integrada junto con un intervalo de confianza al 90%, y marca como fuera de rango las entradas que exceden los limites de entrenamiento de cada familia mas un margen del 1,5% (con un minimo de 1e-8). Utiliza coeficientes de red transformados logaritmicamente como caracteristicas de entrada. El estimador exacto de scikit-learn no se detalla en la informacion disponible.

Los datos de entrenamiento proceden del conjunto Linear Radiation Transport de NVIDIA (revision `62af8a73`, licencia CC BY 4.0), que comprende dos familias de muestras. El proceso de desarrollo fue un bucle de optimizacion con guardas dirigido por Abhinav Jha, en el que un agente de IA escribio y envio cada version del programa de entrenamiento; el ejecutor puntuo 39 de las 40 propuestas, rechazo una y conservo nueve. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, al no tratarse de un modelo de lenguaje. La reproducibilidad se apoya en scripts de extraccion, preparacion y verificacion (`extract_d0.py`, `prepare_d0.py`, `verify_prepared.py`, `score_d0.py`) y en un registro de auditoria de cada envio.

## Capacidades

- Regresion tabular: prediccion de la absorcion integrada a partir de parametros de diseno de muestras de red o hohlraum.
- Cuantificacion de incertidumbre: intervalos de confianza al 90% junto a cada prediccion.
- Deteccion de extrapolacion: marca entradas fuera de los limites de entrenamiento de cada familia con un margen del 1,5% (minimo 1e-8).
- Transformacion de caracteristicas: uso de coeficientes de red transformados logaritmicamente.
- Reproducibilidad: scripts de extraccion, preparacion, verificacion y puntuacion incluidos en el repositorio.
- Ajuste rapido: el modelo se entrena desde los datos preparados en segundos, sin necesidad de descargar pesos.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Emulacion de transporte radiativo en diseno de experimentos: dado un conjunto de parametros de diseno de una muestra de red o hohlraum, el modelo predice la absorcion integrada con un intervalo al 90%, lo que permite explorar configuraciones sin ejecutar simulaciones completas de transporte.
- Filtrado previo de candidatos en optimizacion de diseno: la deteccion de entradas fuera de los limites de entrenamiento (con margen del 1,5%) permite descartar configuraciones que el emulador no puede evaluar con fiabilidad antes de lanzar simulaciones costosas.
- Puesta en marcha de fuentes de neutrones accionadas por acelerador: el modelo forma parte de una cadena de emuladores aprendidos que ASPL Fusion pretende validar contra mediciones, empezando por este primer eslabon de transporte radiativo.
- Investigacion sobre bucles de autoresearch con guardas: el repositorio sirve como caso de estudio reproducible de un bucle en el que un agente de IA propone versiones de un programa de entrenamiento y un ejecutor las puntua, rechaza o conserva con registro de auditoria.
- Evaluacion de metodologias de regresion tabular: el modelo final se compara con un proceso gaussiano ajustado, regresion ridge sobre caracteristicas polinomicas y arboles potenciados cuantilicos, lo que lo hace util como referencia en estudios de seleccion de modelo.
- Verificacion de reproducibilidad cientifica: los scripts incluidos permiten reconstruir los datos preparados y reproducir las puntuaciones de validacion con las semillas 17, 29 y 43, util en revisiones por pares o auditorias internas.
- Prototipado de emuladores fisicos en entornos con recursos limitados: al no almacenar pesos y ajustarse en segundos con NumPy, SciPy y scikit-learn, puede integrarse en flujos de trabajo ligeros sin GPU.

## Benchmarks y rendimiento

Media sobre las semillas 17, 29 y 43 del error absoluto logaritmico en el percentil 90 sobre celdas objetivo resueltas. Menor es mejor.

| Modelo | Validacion | Test publico |
|---|---:|---:|
| Modelo final del bucle (`train.py`, fila 197 del registro) | 0.00232 | 0.00224 |
| Proceso gaussiano ajustado | 0.00343 | 0.00308 |
| Ridge sobre caracteristicas polinomicas, ajustado | 0.0170 | 0.0177 |
| Arboles potenciados cuantilicos, ajustados | 0.0235 | 0.0259 |
| Mediana de entrenamiento (`baseline_median_train.py`, programa inicial) | 0.452 | 0.457 |

El test publico, puntuado una sola vez por modelo, es la comparacion homogenea: el error del proceso gaussiano ajustado es 1,37 veces el del modelo final, es decir, el modelo final reduce el error en torno a un 27%. En validacion la ratio es 1,48, pero el bucle selecciono sobre validacion. Las ratios usan puntuaciones sin redondear. Los modelos de comparacion se ajustaron dentro de rangos fijados de antemano, solo con filas de entrenamiento; los resultados sin ajustar y de vecinos mas cercanos estan en la nota y en el registro de auditoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es de regresion tabular sobre CPU con scikit-learn.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la inferencia se ejecutan en CPU con Python 3, NumPy, SciPy y scikit-learn.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Opciones de despliegue: ejecucion directa de `train.py` con Python 3 aislado (`python3 -I`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Almacenamiento: la descarga del conjunto de datos ocupa unos 1,7 GB y las mallas extraidas unos 7,2 GB; se recomienda disponer de al menos 13 GiB libres.
- Latencia y throughput: el ajuste del modelo se completa en segundos segun la model card; no se publican cifras de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (test publico, error p90 log) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ab95jha/ar1-d0-guarded-autoresearch` | Regresion tabular (scikit-learn) | Sin pesos almacenados | No aplica | 0.00224 | Apache-2.0 (codigo) / CC BY 4.0 (nota) | Hugging Face |
| Proceso gaussiano ajustado (comparador del estudio) | Regresion tabular | No disponible | No aplica | 0.00308 | No disponible | No disponible como repositorio propio |
| Ridge sobre caracteristicas polinomicas, ajustado | Regresion tabular | No disponible | No aplica | 0.0177 | No disponible | No disponible como repositorio propio |
| Arboles potenciados cuantilicos, ajustados | Regresion tabular | No disponible | No aplica | 0.0259 | No disponible | No disponible como repositorio propio |

Los tres comparadores son modelos de referencia evaluados dentro del mismo estudio, no repositorios independientes; no se dispone de informacion sobre su empaquetado, licencia o disponibilidad publica.

## Limitaciones y advertencias

- Solo dentro de la distribucion: el modelo cubre dos familias de un unico conjunto de datos publico; no se garantiza su comportamiento fuera de ese dominio.
- Seleccion guiada por validacion: la puntuacion de validacion no es independiente, ya que el bucle selecciono sobre ella.
- Test publico agotado: la comprobacion en test publico uso una carpeta que tambien contenia las etiquetas de test; el codigo congelado no las leyo, pero el test publico queda consumido para este modelo y no debe volver a puntuarse.
- Aislamiento solo por deteccion: el aislamiento se verifico a posteriori bajo la cuenta del fundador; no se impidio el acceso, y no puede excluirse un acceso oculto mas alla del envio.
- Tres semillas: las semillas 17, 29 y 43 solo varian la particion entre ajuste y calibracion; la regla de conservacion es un margen heuristico, no una prueba de significacion.
- Cobertura de intervalos: la cobertura observada de los intervalos al 90% es un resultado empirico en este benchmark, no una garantia.
- Restricciones de licencia: el codigo es Apache-2.0 y la nota tecnica y resultados derivados son CC BY 4.0; el conjunto de datos de NVIDIA es CC BY 4.0 y requiere atribucion.
- Reproduccion parcial: el repositorio registra la configuracion y puntuaciones del baseline, pero no incluye el ejecutor original ni la implementacion de ajuste del baseline.
- Seguridad en la reproducibilidad: las instrucciones recomiendan ejecutar desde fuera del directorio de descarga y no ejecutar ficheros descargados; `extract_d0.py` usa el filtro de datos de tar de Python, que rechaza enlaces y ficheros especiales.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de extrapolacion silenciosa si no se respeta la marca de fuera de rango.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ab95jha/ar1-d0-guarded-autoresearch
- Conjunto de datos: https://huggingface.co/datasets/nvidia/Linear-Radiation-Transport (revision `62af8a731e4ea5714e874f2c87f5797f36d998ac`)
- Nota tecnica (DOI): https://doi.org/10.5281/zenodo.24557382
- Articulo de referencia: https://arxiv.org/abs/2505.17284
- Nota del fundador de ASPL Fusion: https://asplfusion.com/insights/a-world-model-of-a-neutron-source.html
