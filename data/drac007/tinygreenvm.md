# drac007/tinygreenvm

## Resumen

TinyGreenVM es un modelo de prediccion de series temporales publicado por el usuario drac007 en Hugging Face. Consiste en un transformer de tamano minimo (19.494 parametros) que pronostica el uso de CPU y memoria de maquinas virtuales en la nube con un horizonte de 15 minutos (3 lecturas a intervalos de 5 minutos), tomando como entrada la ultima hora de telemetria (12 lecturas de 2 variables). El problema que aborda es la consolidacion de VM en centros de datos con criterios de eficiencia energetica: el pronostico alimenta un planificador que decide consolidar cargas antes de que se produzcan sobrecargas.

El modelo se entrena sobre la traza Bitbrains fastStorage (GWA-T-12), de un mes de duracion y pasos de 5 minutos, con 1.234 de 1.250 VM utilizables en un particionado temporal 70/15/15. El repositorio, de 0,1 GB, incluye los pesos de seis ejecuciones de entrenamiento, el simulador de planificacion y los resultados experimentales completos. Su relevancia es practica y metodologica: demuestra que un modelo de apenas 19.494 parametros, con inferencia de 0,746 ms en GPU y 0,074 mJ por llamada sobre una Tesla T4, puede integrarse en un bucle de planificacion energetica con un coste computacional despreciable frente al ahorro obtenido (14,3% a 23,0% de energia entre cuatro cargas de trabajo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) de pronostico de series temporales, en dos variantes: directa y residual |
| Parametros totales | 19.494 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 pasos de entrada (1 hora a 5 minutos por paso); salida de 3 pasos (15 minutos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | No disponible |
| Formato de pesos | Pesos de PyTorch dentro del directorio `model/` del repositorio (formato exacto no especificado) |

## Arquitectura y entrenamiento

TinyGreenVM es un transformer pequeno orientado a regresion multihorizonte: recibe un tensor de forma `(batch, 12, 2)` con CPU y memoria normalizados como fracciones de la capacidad aprovisionada de cada VM y devuelve `(batch, 3, 2)` con las tres predicciones siguientes. Se entrenaron dos variantes, directa y residual, con tres semillas cada una (42, 43 y 44). La variante residual con semilla 42 fue la seleccionada por error de validacion, sin usar criterios externos al pronostico.

Los datos proceden de la traza Bitbrains fastStorage (GWA-T-12), con particionado estrictamente temporal (70% entrenamiento, 15% validacion, 15% test) sobre 1.234 VM validas. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, dado que la tarea es de regresion supervisada. Las seis ejecuciones completaron entre 10 y 24 epocas, con un coste de entre 245 y 589 segundos y entre 16,5 y 39,7 kJ de energia de GPU por ejecucion. El entrenamiento se realizo con PyTorch 2.11.0+cu130 sobre una Tesla T4.

## Capacidades

- Pronostico de dos variables correlacionadas (uso de CPU y uso de memoria) con horizonte de 15 minutos y resolucion de 5 minutos.
- Inferencia por lotes con escalado casi lineal: de 0,746 ms de mediana con 1 VM a 2,403 ms con 1.024 VM.
- Integracion directa en un simulador de planificacion de VM, con reglas de consolidacion, migraciones y control de sobrecarga.
- Modo de disparo por eventos: solo invoca el modelo cuando cambia el estado del sistema, lo que reduce llamadas un 27% frente a la politica siempre activa.
- Capacidad de servir como componente de un lazo de control energetico en lugar de como modelo generativo generalista.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Consolidacion energetica de VM en centros de datos: el modelo predice el consumo de las proximas tres ventanas de 5 minutos y el planificador decide si conviene migrar cargas; en la carga mixta simulada se obtiene un ahorro del 14,43% ± 1,00% frente a no consolidar.
- Planificacion con SLA ajustada: con la regla de sobrecarga configurada, TinyGreenVM mantiene el tiempo de VM en hosts sobrecargados en el 0,4412% frente al 1,7615% sin consolidacion, aunque por detras del 0,2867% de la politica siempre activa.
- Reduccion del coste de monitorizacion: al dispararse solo ante eventos hace 3.524 llamadas frente a las 4.820 implicadas en la politica siempre activa, con un gasto de inferencia de 14,8 J frente a 25,3 J en el total de 121,3 kWh de la simulacion.
- Investigacion de planificadores con oraculo: el repositorio incluye el simulador y los resultados comparativos frente a pronostico perfecto, lo que permite medir el margen de mejora disponible bajo unas reglas dadas.
- Punto de partida para modelos de prediccion de carga: al incluir los seis entrenamientos, curvas de validacion y errores por horizonte, sirve como linea base reproducible de bajo coste frente a regresiones ridge o politicas de ultimo valor.
- Despliegue en entornos con GPU de baja gama o incluso CPU: con 1.024 VM por llamada la latencia mediana es de 2,403 ms en T4, y en CPU de un hilo con 256 VM es de 11,255 ms, lo que permite ejecutarlo junto al propio planificador.

## Benchmarks y rendimiento

Errores de pronostico medidos en puntos porcentuales de la capacidad aprovisionada de cada VM, salvo indicacion contraria.

| Modelo | CPU MAE | CPU RMSE | RAM MAE | RAM RMSE | CPU MAE (MHz) | RAM MAE (GB) |
|---|---|---|---|---|---|---|
| Ultimo valor (last value) | 1,041 | 6,500 | 2,770 | 5,816 | 159,355 | 0,206 |
| Regresion ridge | 1,487 | 6,514 | 2,312 | 4,714 | 216,000 | 0,203 |
| Tiny transformer (directo) | 1,224 | 5,855 | 2,129 | 4,328 | 178,714 | 0,184 |
| Tiny transformer (residual, usado en simulacion) | 1,296 | 5,841 | 2,089 | 4,318 | 186,675 | 0,178 |

Coste de inferencia medido en una Tesla T4 (energia de placa por encima del reposo):

| Dispositivo | VM por llamada | Latencia mediana (ms) | Latencia p95 (ms) | Energia por llamada (mJ) | Energia por VM (mJ) |
|---|---|---|---|---|---|
| GPU | 1 | 0,746 | 0,909 | 0,074 | 0,074 |
| GPU | 16 | 0,781 | 0,907 | 0,767 | 0,048 |
| GPU | 64 | 0,789 | 0,919 | 3,785 | 0,059 |
| GPU | 256 | 0,813 | 0,988 | 25,969 | 0,101 |
| GPU | 1.024 | 2,403 | 2,471 | 93,324 | 0,091 |
| CPU, 1 hilo | 1 | 0,547 | 0,664 | No disponible | No disponible |
| CPU, 1 hilo | 64 | 3,384 | 3,839 | No disponible | No disponible |
| CPU, 1 hilo | 256 | 11,255 | 12,657 | No disponible | No disponible |

Resultados de planificacion en la carga mixta (200 VM por ejecucion, 10 semillas, 4,5 dias de test):

| Politica | Energia (kWh) | Ahorro vs sin consolidacion | Tiempo en host sobrecargado (%) | Migraciones | Llamadas al modelo | Energia de inferencia (J) |
|---|---|---|---|---|---|---|
| Sin consolidacion | 141,63 ± 22,00 | No aplica | 1,7615 | 0,0 | 0 | 0,0 |
| Reactiva (sin pronostico) | 121,47 ± 19,77 | 14,31% ± 0,99 | 0,3994 | 1.480,3 | 0 | 0,0 |
| Transformer siempre activo | 121,47 ± 19,88 | 14,32% ± 1,01 | 0,2867 | 1.392,7 | 1.296 | 25,3 |
| TinyGreenVM | 121,31 ± 19,75 | 14,43% ± 1,00 | 0,4412 | 1.123,6 | 3.524 | 14,8 |
| Evento + ridge | 121,41 ± 19,90 | 14,37% ± 1,04 | 0,4198 | 1.052,7 | 3.509 | 0,0 |
| Evento + ultimo valor | 121,32 ± 19,77 | 14,42% ± 1,01 | 0,4338 | 1.108,8 | 3.497 | 0,0 |
| Evento + pronostico perfecto | 121,48 ± 19,92 | 14,32% ± 1,08 | 0,1702 | 965,5 | 3.464 | 0,0 |

## Requisitos de hardware

- Inferencia en GPU: con 19.494 parametros, el modelo ocupa unos pocos cientos de kilobytes en punto flotante de 32 bits; la memoria necesaria es despreciable y no se reporta un minimo de VRAM.
- GPU empleada en la evaluacion: NVIDIA Tesla T4, con PyTorch 2.11.0+cu130.
- Inferencia en CPU: viable y en algunos casos mas rapida en lotes pequenos (0,547 ms de mediana con 1 VM en un hilo) que en GPU (0,746 ms).
- Cualquier GPU consumer puede ejecutarlo; no se han publicado pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: el modelo se carga con `huggingface_hub.snapshot_download` y la funcion `forecast` del modulo `modeling`, sobre PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni exportacion a GGUF.
- Throughput: no se reporta throughput agregado; la latencia mediana de 1.024 VM por llamada es de 2,403 ms en T4.
- Consumo: 0,074 mJ por VM pronosticada en el mejor caso (lote de 16) y 0,048 mJ/VM en ese punto, medido como energia de placa por encima del reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / horizonte | RAM MAE (%) | Latencia mediana GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyGreenVM (residual) | 19.494 | 12 pasos / 3 pasos | 2,089 | 0,746 ms (lote 1) | No disponible | Hugging Face, repo de 0,1 GB |
| Tiny transformer (directo) | 19.494 | 12 pasos / 3 pasos | 2,129 | No disponible | No disponible | Incluido en el mismo repo |
| Regresion ridge | No aplica | 12 pasos / 3 pasos | 2,312 | No disponible | No disponible | Implementada en el repo |
| Politica de ultimo valor | No aplica | 12 pasos / 3 pasos | 2,770 | No aplica | No disponible | Implementada en el repo |

La comparativa con modelos de series temporales de proposito general (por ejemplo, familias tipo PatchTST o informes de fundacion temporal) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La precision en CPU es inferior a una politica trivial de ultimo valor: 1,296 puntos porcentuales de MAE frente a 1,041, por lo que el transformer no mejora el pronostico de CPU en este conjunto de datos.
- Frente a la politica reactiva, TinyGreenVM consume menos energia en las cargas mixta y rafaga, pero mas en las cargas estable y variable, y solo cumple el limite de sobrecarga en 2 de las 4 cargas de trabajo.
- La ventaja frente al pronostico perfecto es pequena: el oraculo reduce el tiempo en hosts sobrecargados al 0,1702%, mientras que TinyGreenVM se queda en el 0,4412%.
- Los resultados dependen de un simulador con hosts Dell PowerEdge R720 (51 W en reposo, 231 W a plena carga) y 200 VM por ejecucion, por lo que la extrapolacion a centros de datos reales requiere validacion adicional.
- El modelo esta entrenado exclusivamente sobre la traza Bitbrains fastStorage, con un mes de datos y pasos de 5 minutos; el rendimiento fuera de esa distribucion de carga no esta verificado.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial en produccion sin contactar con el autor.
- No se especifica el formato exacto de los pesos ni si existe version cuantizada, y no hay documentacion sobre sesgos al tratarse de datos de infraestructura y no de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/drac007/tinygreenvm
- Traza de datos: Bitbrains fastStorage (GWA-T-12), cita recomendada: Shen, van Beek e Iosup, CCGrid 2015
- Articulo del simulador y resultados: `results/RESULTS.md` dentro del repositorio de Hugging Face
- Codigo del simulador: `src/` dentro del repositorio de Hugging Face
- Pesos y configuracion del modelo: `model/` dentro del repositorio de Hugging Face
