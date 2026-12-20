# ExclusiveMoviesOfficial/MR-EX-ASI-Normalizing-Flows-arz

## Resumen

MR-EX-ASI-Normalizing-Flows-arz es un modelo de densidad bidimensional basado en normalizing flows, desarrollado por ExclusiveMoviesOfficial y entrenado desde cero con NumPy. No es un modelo de lenguaje: modela la dependencia entre pares de bytes consecutivos procedentes de frases en arabe de Tatoeba, con una arquitectura de 10 capas que alternan acoplamientos afines (affine coupling) y flujos planares (planar flow) sobre una base gaussiana N(0, I).

El modelo tiene 995 parametros y se entrena sobre 2.723.675 pares de bytes consecutivos, evaluandose en 305.556 pares de held-out con verosimilitud exacta. Su resultado principal es una mejora de 3,17 bits por dimension respecto a su inicializacion, pero queda 1,08 bits por dimension por debajo de una linea base trivial consistente en un histograma independiente por byte con 256 bins. El autor documenta este resultado como el hallazgo honesto del experimento, no como un exito.

Su relevancia es metodologica: sirve como ejercicio reproducible de entrenamiento de flows con algebra verificada contra una implementacion de referencia en NumPy, y como registro de un instrumento de medida corregido (la primera version, v1, fue retirada por producir numeros sin sentido). No tiene aplicaciones practicas de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Normalizing flow: 10 capas alternando affine coupling (2D, split 1, condicionador tanh de 32 unidades) y planar flow, base N(0, I) |
| Parametros totales | 995 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modela solo pares de bytes adyacentes en 2 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en NumPy `.npz`, sin cuantizacion) |
| Idiomas soportados | No disponible (datos de entrenamiento en arabe de Tatoeba) |
| Licencia | exclusive-movies-ltd (etiquetada como `other`) |
| Formato de pesos | NumPy `.npz` (`row13_flows_v2_weights.npz`, 8.788 bytes) |

## Arquitectura y entrenamiento

El modelo es un normalizing flow de 10 capas que alternan transformaciones de acoplamiento afin bidimensionales (con split 1 y un condicionador tanh de 32 unidades) y flujos planares, partiendo de una distribucion base gaussiana estandar N(0, I). Los datos son pares de bytes consecutivos extraidos de frases en arabe de Tatoeba, dequantizados con `x = (b + u)/128 - 1` donde `u ~ U[0,1)` con semilla fija (dequantizacion uniforme sembrada). Se usaron 2.723.675 pares de entrenamiento y 305.556 pares de held-out (sha256 `368e5b24...ab4204c`).

El entrenamiento empleo Adam durante 6.000 pasos, batch de 4.096, learning rate 3e-3 con decaimiento coseno y semilla 0, con un tiempo de ejecucion de 139,7 segundos en CPU. El bucle de entrenamiento reimplementa el algebra de los flows en PyTorch y la verifica contra las funciones NumPy del repositorio antes de calcular gradientes; la diferencia absoluta maxima fue de 1,11e-16. Una primera version (v1) fue retirada por usar dequantizacion por punto medio y escalas aleatorias, lo que producia numeros sin sentido (606,57 -> -0,51 bits/dim); la v2 corrige el instrumento con dequantizacion uniforme sembrada e inicializacion identidad.

## Capacidades

- Estimacion de densidad bidimensional sobre pares de bytes consecutivos con verosimilitud exacta (sin cotas ni muestreo por importancia).
- Evaluacion de log-verosimilitud y muestreo mediante transformaciones invertibles (affine coupling y planar flow).
- No es un modelo de lenguaje: no genera texto ni mantiene contexto mas alla de un par de bytes adyacentes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Docencia y estudio de normalizing flows: el modelo sirve como ejemplo minimo y reproducible de un flow de 995 parametros con algebra verificada, util para explicar acoplamientos afines y flujos planares en un curso o tutorial.
- Validacion de implementaciones de flows: el harness compara las funciones PyTorch contra las NumPy de referencia con una diferencia de 1,11e-16, por lo que puede usarse como test de regresion para verificar que una implementacion propia del algebra de flows es correcta.
- Reproduccion de experimentos de densidad: el kernel publico en Kaggle y los hashes de los ficheros permiten reproducir exactamente el entrenamiento y la evaluacion, util para auditar resultados de investigacion.
- Estudio de instrumentos de medida en ML: la documentacion de la v1 retirada y la v2 corregida ilustra como una dequantizacion mal disenada puede producir numeros sin sentido, caso practico para discutir buenas practicas de evaluacion.
- Linea base para modelos de densidad de bytes: el resultado (1,08 bits/dim peor que un histograma independiente) sirve como referencia negativa para comparar arquitecturas de flows mas grandes o con mas contexto en la misma tarea.
- Analisis de dependencia entre bytes adyacentes en arabe: el modelo cuantifica la estructura de pares de bytes en el corpus de Tatoeba, aunque un histograma simple lo supera en este regimen.

## Benchmarks y rendimiento

Resultados de held-out en bits por dimension (verosimilitud exacta del flow):

| Modelo / referencia | bits / dim |
|---|---|
| Flow antes del entrenamiento (inicializacion seed-0, base gaussiana) | 1,3097370607586654 |
| Flow despues de 6.000 pasos | -1,85960631034514 |
| Cambio | -3,169343371103805 |
| Histograma independiente por byte (256 bins, suavizado add-0.5) | -2,9401323912812387 |
| Producto de gaussianas independientes por byte | 0,9585873011009 |
| Densidad uniforme en la caja | 1,0 |

El flow mejora 3,17 bits/dim respecto a su inicializacion, pero queda 1,08 bits/dim por debajo del histograma independiente por byte. Los valores negativos se deben a que la densidad continua sobre una rejilla dequantizada mide entropia diferencial y el espaciado de rejilla es 1/128, lo que resta 7 bits/dim respecto a la entropia discreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan 8.788 bytes en `.npz` y el modelo tiene 995 parametros.
- GPU recomendadas: no requiere GPU; el entrenamiento completo se ejecuto en CPU en 139,7 segundos.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: carga directa con NumPy (`np.load` sobre `row13_flows_v2_weights.npz`, con `w.shape == (995,)`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entrenamiento de 6.000 pasos con batch 4.096 tardo 139,7 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits/dim held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-Normalizing-Flows-arz | 995 | Pares de bytes adyacentes | -1,8596 | exclusive-movies-ltd | Hugging Face |
| Histograma independiente por byte (referencia) | No aplica | Pares de bytes adyacentes | -2,9401 | No aplica | Referencia del propio autor |
| Producto de gaussianas independientes (referencia) | No aplica | Pares de bytes adyacentes | 0,9586 | No aplica | Referencia del propio autor |

No se dispone de otros modelos comparables de normalizing flows para esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo pierde frente a un histograma independiente por byte en 1,08 bits/dim; no supera lineas base triviales en esta tarea.
- Modela unicamente dependencia entre bytes adyacentes en dos dimensiones; no captura contexto mas largo.
- No es un modelo de lenguaje y no es comparable con filas de bits por byte de modelos de lenguaje (distinto instrumento, unidad y objeto).
- La licencia `exclusive-movies-ltd` (etiquetada como `other`) no especifica condiciones de uso comercial; debe consultarse el enlace de licencia antes de cualquier uso.
- El autor no afirma que los flows sean peores que los histogramas en general; la conclusion se limita a este dato, este tamano y este presupuesto de entrenamiento.
- La primera version (v1) fue retirada por un instrumento defectuoso; cualquier numero de v1 debe considerarse invalido.
- Sin datos sobre sesgos, alucinacion ni comportamiento en otros idiomas distintos del arabe.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Normalizing-Flows-arz
- Licencia: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento (Kaggle): https://www.kaggle.com/code/midom80802000/row13-normalizing-flows-v2
- Corpus Tatoeba arabe: https://downloads.tatoeba.org/exports/per_language/ara/ara_sentences.tsv.bz2
