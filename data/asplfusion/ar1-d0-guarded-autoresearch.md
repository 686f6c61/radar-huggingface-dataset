# asplfusion/ar1-d0-guarded-autoresearch

## Resumen

AR-1 day 0 (`asplfusion/ar1-d0-guarded-autoresearch`) es un emulador tabular de regresion desarrollado por ASPL Fusion (Agnira Sanlayan Private Limited, Nueva Delhi) sobre el conjunto de datos publico Linear Radiation Transport de NVIDIA. El modelo predice la absorcion integrada de muestras de lattice o hohlraum a partir de sus parametros de diseno, junto con un intervalo del 90 %, y marca como fuera de distribucion las entradas que exceden los limites de entrenamiento de cada familia mas un margen del 1,5 % (minimo 1e-8), aplicando transformacion logaritmica a los coeficientes de lattice.

El repositorio no almacena pesos: contiene unicamente el codigo de entrenamiento (`train.py`), que ajusta el modelo a partir de los datos preparados en segundos. El interes del proyecto no es tanto el rendimiento predictivo como la metodologia: un agente de IA (gpt-6.1-sol) genero y envio 40 versiones del programa dentro de un bucle de optimizacion "guardado", del que el runner puntuo 39, rechazo una y conservo 9, todo con traza de auditoria publica.

Se trata de un artefacto de investigacion reproducible orientado a validar si un bucle de autoresearch automatizado puede someterse a reglas verificables, como primer paso hacia emuladores aprendidos de la cadena fuente-aplicacion para fuentes de neutrones accionadas por acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de regresion tabular clasico (scikit-learn); no es una red neuronal ni un transformer |
| Parametros totales | No aplica: no se almacenan pesos; el modelo se ajusta en tiempo de ejecucion desde los datos preparados |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (no procede) |
| Idiomas soportados | Ingles (documentacion y codigo) |
| Licencia | Apache-2.0 para el codigo; CC BY 4.0 para la nota tecnica y resultados derivados |
| Formato de pesos | No hay pesos almacenados; se distribuye codigo Python (`train.py`, `extract_d0.py`, `prepare_d0.py`, `verify_prepared.py`, `score_d0.py`) |

## Arquitectura y entrenamiento

El modelo es un emulador de regresion tabular implementado con NumPy, SciPy y scikit-learn. No hay arquitectura neuronal: el programa de entrenamiento ajusta un regresor sobre caracteristicas tabulares derivadas de los parametros de diseno de cada muestra, con transformacion logaritmica de los coeficientes de lattice, y produce predicciones puntuales acompanadas de un intervalo del 90 %. El ajuste se realiza en segundos a partir de los datos preparados y no requiere GPU.

Los datos provienen del dataset Linear Radiation Transport de NVIDIA (revision `62af8a73`, licencia CC BY 4.0), que comprende dos familias de muestras. El bucle de optimizacion fue dirigido por Abhinav Jha y ejecutado por un agente de IA que propuso 40 versiones del programa en 28 minutos; el runner puntuo 39, rechazo una y conservo 9 segun una regla heuristica de margen. La evaluacion promedia tres semillas (17, 29 y 43) que varian la particion entre ajuste y calibracion. No se emplearon tecnicas como RLHF, DPO ni decodificacion especulativa, por tratarse de un modelo de regresion y no de un modelo generativo.

## Capacidades

- Prediccion de regresion tabular: estima la absorcion integrada a partir de parametros de diseno de lattice o hohlraum.
- Cuantificacion de incertidumbre: devuelve un intervalo del 90 % junto a cada prediccion.
- Deteccion de entradas fuera de distribucion: marca entradas que superan los limites de entrenamiento de cada familia mas un margen del 1,5 % (minimo 1e-8).
- Transformacion logaritmica de coeficientes de lattice como preprocesado integrado.
- Reproducibilidad completa: scripts de extraccion, preparacion, verificacion y puntuacion incluidos en el repositorio.
- Trazabilidad de auditoria: cada version enviada por el agente queda registrada.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Emulacion rapida en diseno de blancos de fusion: sustituir calculos de transporte radiativo lineales por una prediccion en segundos durante barridos de parametros de lattice o hohlraum, con intervalo del 90 % para acotar la incertidumbre antes de lanzar simulaciones costosas.
- Filtrado previo de candidatos de diseno: usar la marca de fuera de distribucion (margen del 1,5 %, minimo 1e-8) para descartar configuraciones alejadas del dominio de entrenamiento antes de invertir tiempo en calculos detallados.
- Validacion de pipelines de datos cientificos: los scripts `extract_d0.py`, `prepare_d0.py` y `verify_prepared.py` permiten reconstruir y verificar el conjunto de entrada a partir de la revision fijada del dataset de NVIDIA, util como plantilla de reproducibilidad en proyectos de ML cientifico.
- Estudio de metodologia de autoresearch: el repositorio sirve como caso de referencia para evaluar bucles de optimizacion con agentes de IA bajo reglas verificables (39 versiones puntuadas, 1 rechazada, 9 conservadas, con traza de auditoria).
- Linea base para emuladores mas complejos: el modelo y sus comparativas (proceso gaussiano, ridge polinomial, arboles cuantiles) proporcionan referencias calibradas para medir si un emulador neuronal posterior mejora el error p90 de log-absoluto en este benchmark.
- Docencia y formacion en incertidumbre en regresion: el intervalo del 90 % observado y las limitaciones declaradas (cobertura no garantizada, seleccion sobre validacion) son un ejemplo didactico de buenas practicas y caveats en evaluacion.

## Benchmarks y rendimiento

Metrica: media sobre las semillas 17, 29 y 43 del error absoluto logaritmico del percentil 90 sobre celdas objetivo resueltas. Menor es mejor.

| Modelo | Validacion | Test publico |
|---|---:|---:|
| Modelo final del bucle (`train.py`, fila 197 del registro) | 0.00232 | 0.00224 |
| Proceso gaussiano ajustado | 0.00343 | 0.00308 |
| Ridge sobre caracteristicas polinomicas, ajustado | 0.0170 | 0.0177 |
| Arboles potenciados cuantiles, ajustados | 0.0235 | 0.0259 |
| Mediana de entrenamiento (`baseline_median_train.py`, programa inicial) | 0.452 | 0.457 |

En el test publico, puntuado una sola vez por modelo, el error del proceso gaussiano ajustado es 1,37 veces el del modelo final (aproximadamente un 27 % menor para el modelo final). En validacion la ratio es 1,48, pero el bucle selecciono sobre validacion, por lo que esa cifra no es independiente. Los modelos de comparacion se ajustaron dentro de rangos fijados de antemano y solo con filas de entrenamiento.

## Requisitos de hardware

- VRAM: no requiere GPU; el ajuste y la inferencia se ejecutan en CPU con NumPy, SciPy y scikit-learn.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica (no necesita GPU).
- Almacenamiento: la descarga del dataset es de unos 1,7 GB y las mallas extraidas unos 7,2 GB; se recomienda disponer de al menos 13 GiB libres.
- Entorno: Python 3 con soporte de filtros de extraccion de `tarfile`, mas la CLI de Hugging Face (`hf`).
- Despliegue: ejecucion directa de los scripts del repositorio (`extract_d0.py`, `prepare_d0.py`, `verify_prepared.py`, `train.py`, `score_d0.py`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el ajuste se completa en segundos segun la model card; no se publican cifras de latencia de inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Tipo | Error p90 log-abs (test publico) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| AR-1 day 0 (este) | Regresor tabular con intervalo del 90 % | 0.00224 | Apache-2.0 (codigo) | Codigo en Hugging Face, sin pesos |
| Proceso gaussiano ajustado | Regresor no parametrico | 0.00308 | No disponible | Referencia dentro del mismo estudio |
| Ridge polinomial ajustado | Regresion lineal regularizada | 0.0177 | No disponible | Referencia dentro del mismo estudio |
| Arboles potenciados cuantiles | Ensemble de arboles | 0.0259 | No disponible | Referencia dentro del mismo estudio |

No se dispone de comparacion con emuladores de transporte radiativo de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo en distribucion: el modelo cubre dos familias de un unico dataset publico; fuera de ese dominio las predicciones no son fiables.
- Seleccion guiada por validacion: la puntuacion de validacion no es independiente.
- Test publico gastado: la comprobacion uso una carpeta que contenia tambien las etiquetas de test (el codigo congelado no las leyo); no debe volver a puntuarse con este modelo.
- Aislamiento solo detectivo: el aislamiento del agente se verifico mediante transcripcion a posteriori bajo la cuenta del fundador; no se impidio el acceso y no puede descartarse acceso oculto.
- Tres semillas: solo varian la particion ajuste/calibracion; la regla de conservacion es un margen heuristico, no un test de significancia.
- Cobertura de intervalos: el 90 % es un resultado observado en este benchmark, no una garantia.
- Licencia: Apache-2.0 para el codigo y CC BY 4.0 para la nota y resultados derivados; el dataset de NVIDIA tiene licencia CC BY 4.0. Verificar atribucion si se redistribuyen datos derivados.
- Reproducibilidad parcial: el lanzamiento registra ajustes y puntuaciones de la linea base, pero no incluye el runner original ni la implementacion de ajuste de la linea base.
- Seguridad operativa: ejecutar los scripts siempre desde fuera del directorio de descarga y nunca ejecutar ficheros descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asplfusion/ar1-d0-guarded-autoresearch
- Dataset NVIDIA Linear Radiation Transport: https://huggingface.co/datasets/nvidia/Linear-Radiation-Transport
- Nota del fundador sobre el proyecto: https://asplfusion.com/insights/a-world-model-of-a-neutron-source.html
- DOI de la nota tecnica: 10.5281/zenodo.24557382
- Referencias arXiv citadas en los tags: arXiv:2610.04665 y arXiv:2505.17284
