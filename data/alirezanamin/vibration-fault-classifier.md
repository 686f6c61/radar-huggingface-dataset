# alirezanamin/vibration-fault-classifier

## Resumen

Vibration Fault Classifier es un modelo de clasificacion de senales de vibracion desarrollado por el usuario de Hugging Face alirezanamin. Su proposito es identificar el estado de una maquina rotativa a partir de una senal de vibracion, distinguiendo entre estado sano y cinco fallos habituales: desequilibrio (imbalance), pista interna (inner_race), pista externa (outer_race), holgura (looseness) y desalineacion (misalignment).

No es una red neuronal ni un modelo de lenguaje: es un pipeline clasico de scikit-learn que extrae 19 caracteristicas de la senal (picos en multiplos de la velocidad del eje, espectro envolvente, curtosis) y las pasa a una regresion logistica. El modelo se serializa con skops y funciona exclusivamente en CPU, lo que lo hace extremadamente ligero.

Su relevancia es practica y acotada: sirve como ejemplo reproducible de un flujo de mantenimiento predictivo de principio a fin, con codigo de extraccion de caracteristicas y de entrenamiento incluido. Conviene subrayar que se ha entrenado y evaluado solo con senales sinteticas, no con maquinas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre 19 caracteristicas extraidas de la senal (no es una red neuronal) |
| Parametros totales | No disponible (no aplica; modelo clasico de scikit-learn) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entrada de longitud fija por ventana de senal) |
| Tipos de cuantizacion | No aplica (modelo clasico, sin pesos en coma flotante de red) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`) |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. Primero, `features.extract(signal, rpm, sampling_rate)` calcula 19 descriptores: amplitud de picos en multiplos de la frecuencia de giro del eje, caracteristicas del espectro envolvente y estadisticos como la curtosis. Segundo, un clasificador de regresion logistica de scikit-learn recibe ese vector y devuelve una de las seis clases. El entrenamiento se realizo sobre el dataset `Alirezanamin/synthetic-vibration-faults`, generado de forma sintetica con `generate.py`.

La calibracion del modelo depende de dos constantes concretas: la frecuencia de muestreo (4.096 Hz en entrenamiento, suficiente para capturar la resonancia del rodamiento) y la geometria del cojinete. Si se cambia de rodamiento hay que ajustar `BPFO` y `BPFI` en `features.py` y `generate.py` y reentrenar con `python train.py <carpeta del dataset>`. No se documentan numero de tokens, composicion del dataset ni tecnicas como RLHF o DPO, porque no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de senales de vibracion en seis clases: `healthy`, `imbalance`, `inner_race`, `looseness`, `misalignment` y `outer_race`.
- Extraccion automatica de 19 caracteristicas espectrales y estadisticas a partir de la senal, la velocidad en rpm y la frecuencia de muestreo.
- Ejecucion integra en CPU, sin dependencia de GPU.
- Reproducibilidad completa: incluye codigo de extraccion, generacion de datos y entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales, por su naturaleza de clasificador clasico.

## Casos de uso

- Monitorizacion de bancos de ensayo en laboratorio: el modelo clasifica ventanas de senal de vibracion en tiempo real en CPU, lo que permite validar prototipos de rodamientos antes de escalar a maquinas reales.
- Prototipado de pipelines de mantenimiento predictivo: el codigo de extraccion y entrenamiento sirve como plantilla reproducible para construir un clasificador propio con datos propios de la planta.
- Generacion de datos sinteticos de fallo: reutilizando `generate.py` se pueden crear conjuntos etiquetados para probar algoritmos de deteccion antes de disponer de registros reales.
- Educacion y formacion tecnica: el ejemplo muestra de forma compacta el ciclo completo de un proyecto de senal y aprendizaje automatico (caracteristicas, modelo, evaluacion, despliegue).
- Analisis exploratorio de espectros envolventes: los 19 descriptores pueden inspeccionarse para comprender que componentes (frecuencias de paso de bola o de pista) impulsan cada diagnostico.
- Evaluacion de robustez ante ruido: las matrices de confusion publicadas permiten estudiar cuanto empeora el modelo al aumentar el ruido y ampliar el rango de velocidades.

## Benchmarks y rendimiento

| Conjunto | Accuracy | Macro F1 |
|---|---|---|
| test (mismas condiciones que entrenamiento) | 94,4 % | 0,95 |
| test_shifted (mas ruido, mayor rango de velocidad) | 76,2 % | 0,79 |

Matriz de confusion, test:

| true \ predicted | healthy | imbalance | inner_race | looseness | misalignment | outer_race |
|---|---|---|---|---|---|---|
| healthy | 70 | 5 | 0 | 0 | 0 | 0 |
| imbalance | 10 | 64 | 0 | 0 | 1 | 0 |
| inner_race | 4 | 0 | 71 | 0 | 0 | 0 |
| looseness | 0 | 0 | 0 | 75 | 0 | 0 |
| misalignment | 5 | 0 | 0 | 0 | 70 | 0 |
| outer_race | 0 | 0 | 0 | 0 | 0 | 75 |

Matriz de confusion, test_shifted:

| true \ predicted | healthy | imbalance | inner_race | looseness | misalignment | outer_race |
|---|---|---|---|---|---|---|
| healthy | 75 | 0 | 0 | 0 | 0 | 0 |
| imbalance | 28 | 44 | 3 | 0 | 0 | 0 |
| inner_race | 25 | 0 | 50 | 0 | 0 | 0 |
| looseness | 9 | 0 | 0 | 66 | 0 | 0 |
| misalignment | 13 | 0 | 1 | 0 | 61 | 0 |
| outer_race | 27 | 0 | 1 | 0 | 0 | 47 |

## Requisitos de hardware

- VRAM: no aplica, el modelo no usa GPU; la inferencia se ejecuta en CPU.
- Memoria RAM: no disponible de forma explicita, pero al ser un clasificador de scikit-learn con 19 caracteristicas el consumo es minimo.
- GPU recomendadas: ninguna; basta con un procesador convencional.
- Despliegue: scikit-learn 1.9.1, skops y huggingface_hub. Ollama, vLLM y TGI no aplican.
- Latencia y throughput: no disponibles. Con caracteristicas de dimension 19 y un modelo lineal, la clasificacion por ventana debe ser del orden de microsegundos a milisegundos, pero el dato no esta publicado.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible. Como referencia de categoria, cualquier clasificador tabular de scikit-learn compartiria las mismas caracteristicas generales (entrenamiento en CPU, licencia libre, ausencia de contexto y de capacidades multimodales), pero no se dispone de alternativas concretas con las que contrastar resultados.

## Limitaciones y advertencias

- Entrenado y evaluado solo con senales sinteticas; no ha sido validado en maquinas reales y no debe usarse para decisiones de seguridad.
- En condiciones de ruido elevado la mayoria de los errores son fallos clasificados como `healthy`, precisamente el tipo de error mas costoso en mantenimiento. Un resultado `healthy` sobre una senal ruidosa no es prueba de que la maquina este bien.
- Asume una unica geometria de cojinete; con otro rodamiento hay que modificar `BPFO` y `BPFI` y reentrenar.
- Requiere conocer la velocidad del eje en rpm y una frecuencia de muestreo suficiente para capturar la resonancia del rodamiento (4.096 Hz en entrenamiento).
- Licencia MIT: permite uso comercial y modificacion, aunque el autor desaconseja explicitamente aplicar el modelo a decisiones criticas.
- No hay informacion sobre sesgos, idiomas aplicables ni validacion de contexto, por no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alirezanamin/vibration-fault-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Alirezanamin/synthetic-vibration-faults
