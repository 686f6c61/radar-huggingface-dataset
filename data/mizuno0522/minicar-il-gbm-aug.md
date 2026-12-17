# mizuno0522/minicar-il-gbm-aug

## Resumen

minicar-il-gbm-aug es una política de conducción de tamaño reducido para un coche autónomo en miniatura, entrenada mediante imitación (behavior cloning) a partir de una demostración de un conductor experto en el simulador jetracer_sim. Lo desarrolla el autor mizuno0522 como material didáctico para el laboratorio "Mini-car Imitation Lab" (AI Programming Lab 2026), con el objetivo de ilustrar conceptos de aprendizaje por imitación, covariate shift y comparación de tamaños de modelo en simulación.

El modelo no es una red neuronal profunda ni un transformer: es un ensamble de árboles de decisión (HistGradientBoosting de scikit-learn) que mapea 7 observaciones tabulares derivadas de la pose y el mapa del circuito (error transversal, error de rumbo, velocidad y cuatro valores de curvatura a distintas distancias) a 2 acciones: ángulo de dirección y velocidad objetivo 0,3 s por delante. Se distribuye en formato skops, con 24.400 nodos de árbol y un fichero de 3226 KB.

Su relevancia es principalmente pedagógica y de referencia: demuestra que en tareas de control cerrado un modelo de árboles de 3,2 MB puede igualar (13,90 s de mejor vuelta, 0 contactos con muros) a un MLP de 434 pesos y superar en fiabilidad a modelos más grandes, lo que sirve como caso práctico de que el error offline no basta para elegir un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de árboles de decisión (HistGradientBoosting, scikit-learn), dos modelos independientes para dirección y velocidad |
| Parametros totales | 24.400 nodos de árbol (no es una red neuronal; no aplica recuento de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular sin ventana de contexto; entrada fija de 7 observaciones) |
| Tipos de cuantizacion | No disponible (formato nativo skops; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés y japonés (documentación); el modelo no procesa lenguaje, solo variables numéricas |
| Licencia | MIT |
| Formato de pesos | skops (model.skops) |
| Entrada | 7 observaciones numéricas: error transversal [m], error de rumbo [rad], velocidad [m/s], curvatura a +0,3/+0,6/+1,0/+1,5 m [1/m] |
| Salida | 2 acciones: ángulo de dirección [rad] (satura cerca de ±27°) y velocidad objetivo a 0,3 s [m/s] |
| Tamaño del fichero | 3226 KB |
| Latencia por decisión | 5,98 ms (CPU de la máquina de entrenamiento, del orden de 17 Hz) |

## Arquitectura y entrenamiento

El modelo es un ensamble de gradient boosting sobre árboles (HistGradientBoosting) con hasta 200 árboles por salida y dos salidas modeladas por separado: dirección y velocidad objetivo. Las observaciones se estandarizan antes de la inferencia. No emplea visión por computador ni redes neuronales; toda la información de entrada proviene de la pose del vehículo y del mapa del circuito.

Los datos de entrenamiento proceden de una única demostración del conductor "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05. El bag contiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que se usan 819 muestras en movimiento (> 0,3 m/s). La vuelta 3 se reserva para validación, quedando 3871 muestras de entrenamiento y 266 de validación. El entrenamiento completo tarda 1,76 s en CPU con semilla 0 y una sola ejecución.

La innovación técnica destacable es la aumentación por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término correctivo de dirección. Esta aumentación es clave para mitigar el covariate shift propio del behavior cloning. El demostrador original logra una mejor vuelta de 13,60 s, 0 contactos con muros y un RMS de error transversal de 1,8 cm.

## Capacidades

- Regresión tabular de dos salidas simultáneas (dirección y velocidad objetivo) a partir de 7 variables numéricas.
- Control de conducción en bucle cerrado dentro del simulador jetracer_sim sobre el circuito M-05.
- Generalización limitada gracias a la aumentación por desplazamiento lateral y de rumbo, que aporta señales correctivas ante desviaciones.
- Ejecución muy ligera en CPU (5,98 ms por decisión), apta para ordenadores embebidos modestos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües reales: los idiomas declarados se refieren únicamente a la documentación.
- No procesa imágenes, audio ni texto; solo observaciones numéricas precalculadas.

## Casos de uso

- Docencia de aprendizaje por imitación: el modelo sirve como ejemplo mínimo y reproducible de behavior cloning, con entrenamiento en menos de 2 segundos y código de carga en pocas líneas, ideal para explicar el ciclo demostración-entrenamiento-evaluación en clase.
- Estudio de covariate shift: al comparar su error offline (1,03° de MAE en dirección) con su comportamiento en bucle cerrado (RMS de error transversal de 9,0 cm frente a 1,8 cm del demostrador), se ilustra por qué las métricas offline no predicen el rendimiento real de una política.
- Comparación de tamaños de modelo: forma parte de una familia de seis hermanos (lineal, MLP tiny/small/base/large y GBM) entrenados con la misma demostración y partición, lo que permite analizar el compromiso entre error offline, tiempo de vuelta, contactos con muros y tamaño de fichero.
- Control de bajo coste en robótica educativa: con 5,98 ms por decisión en CPU y un fichero de 3,2 MB, puede ejecutarse en placas como Raspberry Pi o Jetson Nano en un coche de juguete, siempre que se replique el circuito y las condiciones del simulador.
- Generación de políticas de referencia en simulación: sirve como línea base para comparar algoritmos de imitación más complejos (redes convolucionales, transformers, RL) sobre el mismo circuito M-05 y la misma demostración.
- Validación de pipelines de evaluación en bucle cerrado: su inclusión en el model-index con métricas de vuelta, contactos y tiempo permite probar herramientas de seguimiento de experimentos y reproducción de resultados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| MAE de dirección, vuelta reservada, offline [°] | 1,026 |
| MAE de velocidad objetivo, vuelta reservada, offline [m/s] | 0,01 |
| Mejor vuelta, simulación en bucle cerrado, hasta 3 vueltas [s] | 13,9 |
| Vueltas completadas, bucle cerrado | 3 |
| Contactos con muros, bucle cerrado | 0 |
| RMS de error transversal, bucle cerrado [cm] | 9,0 |
| Latencia por decisión [ms] | 5,98 |

Comparación con modelos hermanos entrenados sobre la misma demostración y partición:

| Modelo | Tamaño | Fichero | Latencia | MAE dirección | Mejor vuelta | Contactos |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo de CPU sin uso de GPU documentado. El fichero ocupa 3226 KB en disco y en memoria.
- GPU recomendadas: no se requiere GPU; puede ejecutarse en cualquier CPU. En la máquina de entrenamiento (por ejemplo, Colab) la latencia medida es de 5,98 ms por decisión.
- Cabe en cualquier ordenador de consumo, incluida una Raspberry Pi o un Jetson Nano, aunque el autor advierte de que un ordenador de a bordo pequeño será más lento que la máquina de entrenamiento.
- Opciones de despliegue: carga directa con skops.io (recomendado inspeccionar los tipos no confiables antes de cargar) o pickle si se acepta el riesgo; no se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama, que no aplican a este formato.
- Throughput estimado: alrededor de 17 Hz en bucle cerrado según la latencia de 5,98 ms por decisión.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | MAE dirección | Mejor vuelta | Contactos | Licencia |
|---|---|---|---|---|---|---|
| minicar-il-gbm-aug | Gradient boosting | 24.400 nodos, 3226 KB | 1,03° | 13,90 s | 0 | MIT |
| minicar-il-mlp-small-aug | MLP | 434 pesos, 47 KB | 1,64° | 13,90 s | 0 | MIT |
| minicar-il-mlp-large-aug | MLP | 134.146 pesos, 1093 KB | 1,02° | 14,10 s | 3 | MIT |
| minicar-il-linear-aug | Regresión lineal | 16 pesos, 19 KB | 3,00° | 15,45 s | 6 | MIT |

El GBM iguala en mejor vuelta al MLP-small y lo supera en tamaño de fichero y latencia (5,98 ms frente a 0,52 ms, en contra del GBM), mientras que el MLP-large obtiene un MAE ligeramente mejor pero más contactos con muros en bucle cerrado. La conclusión del autor es que, contando conducción cerrada, velocidad y tamaño, el modelo más grande no es necesariamente el mejor.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva hacia estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es la limitación principal del behavior cloning y no está resuelta del todo por la aumentación.
- Sesgo de la demostración: entrenado con una única grabación de 41,3 s y 2 vueltas de un conductor concreto en un simulador con parámetros por defecto; no hay diversidad de estilos ni de condiciones.
- Uso fuera de alcance: el autor indica explícitamente que no debe usarse tal cual para conducir un coche real; la evaluación es solo en simulación, sobre el circuito M-05 y sin personas ni obstáculos.
- Dependencia del simulador: las observaciones requieren pose y mapa del circuito; no hay visión por computador ni percepción del entorno.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas ante entradas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el bag de entrenamiento no está publicado, lo que dificulta la reproducción exacta.
- Restricción práctica: el formato skops requiere inspeccionar los tipos antes de cargar; cargar ficheros no confiables con pickle supone un riesgo de seguridad.
- Idiomas: el modelo no procesa lenguaje; la declaración de inglés y japonés se refiere solo a la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Modelo hermano Linear + aug: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-small + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano MLP-large + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Ficha de datos (DATASHEET.md, referenciada en la model card): https://huggingface.co/mizuno0522/minicar-il-gbm-aug/blob/main/DATASHEET.md
- Referencias citadas en los tags: arXiv 1604.07316, arXiv 1011.0686, arXiv 1810.03993 y arXiv 1803.09010 (enlaces directos no proporcionados en la información disponible)
