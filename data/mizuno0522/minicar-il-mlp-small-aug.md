# mizuno0522/minicar-il-mlp-small-aug

## Resumen

minicar-il-mlp-small-aug es una política de conducción autónoma a pequeña escala entrenada mediante imitación (behavior cloning) para un minicoche en simulación. Lo desarrolla el autor independiente mizuno0522 en el contexto del "Mini-car Imitation Lab" (AI Programming Lab 2026), y resuelve el problema de mapear siete observaciones derivadas de la pose y el mapa del circuito a dos acciones de control: ángulo de dirección y velocidad objetivo. No es un modelo de lenguaje ni un transformer: es un perceptrón multicapa de dos capas ocultas (16-16) implementado con scikit-learn y serializado en formato skops.

Su relevancia es fundamentalmente didáctica y metodológica. Con solo 434 pesos y 47 KB de fichero, sirve como banco de pruebas reproducible para estudiar covariate shift, aumentar datos mediante desplazamiento lateral y comparar el equilibrio entre error offline y rendimiento en bucle cerrado. El autor insiste en una idea clave: el error offline por sí solo no basta para elegir un modelo, porque un MLP con mejor MAE puede conducir peor que otro con peor MAE.

El modelo se entrenó en 3,39 segundos sobre CPU a partir de una demostración de 827 filas grabadas a 20 Hz (41,3 s, 2 vueltas) del conductor sintético "Good driver (sim)" en el circuito M-05 de jetracer_sim. Está pensado exclusivamente para simulación y material docente, no para conducir un vehículo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con capas ocultas 16-16, implementado en scikit-learn; observaciones estandarizadas |
| Parametros totales | 434 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 7 observaciones; no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (formato skops; sin cuantización documentada) |
| Idiomas soportados | en, ja (documentación en inglés y japonés; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops, 47 KB) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas ocultas de 16 neuronas cada una, con estandarización de las observaciones de entrada. La entrada son 7 observaciones calculadas a partir de la pose y el mapa del circuito, sin imágenes de cámara: error de desviación lateral (cross-track error, en metros, positivo a la izquierda de la línea de referencia), error de rumbo (radianes), velocidad (m/s) y cuatro curvaturas a 0,3, 0,6, 1,0 y 1,5 metros por delante (1/m, positivo en giro a la izquierda). La salida son 2 acciones: ángulo de dirección en radianes (positivo a la izquierda, satura cerca de ±27°) y velocidad objetivo 0,3 s por delante en m/s.

El entrenamiento usa behavior cloning sobre la demostración "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral). El conjunto original tiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que 819 son muestras en movimiento (> 0,3 m/s). La división reserva la vuelta 3 para validación, resultando 3871 muestras de entrenamiento y 266 de validación. Se aplica aumento por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término correctivo de dirección. El entrenamiento tarda 3,39 s en CPU con semilla 0 (una sola ejecución) y usa parada temprana. El demostrador logró una mejor vuelta de 13,60 s, 0 contactos con el muro y un RMS de desviación lateral de 1,8 cm.

## Capacidades

- Regresión tabular de acciones de control: mapea 7 observaciones a dirección y velocidad objetivo.
- Conducción autónoma en bucle cerrado dentro del simulador jetracer_sim (circuito M-05), completando 2 vueltas sin contactos con el muro.
- Generalización limitada a estados no visitados gracias al aumento por desplazamiento lateral (±6/±12 cm, ±8° de rumbo).
- Inferencia de baja latencia: 0,52 ms por decisión (una fila a una acción) en CPU de la máquina de entrenamiento, ejecutándose a unos 17 Hz en simulación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas a la documentación (inglés y japonés); el modelo no procesa lenguaje.

## Casos de uso

- Material docente de imitation learning: el modelo sirve para explicar behavior cloning en clase, cargándolo con skops y ejecutándolo sobre observaciones sintéticas para ilustrar cómo se mapea el estado a la acción.
- Estudio de covariate shift: al comparar este MLP con y sin aumento, se puede demostrar cómo el desplazamiento de la distribución degrada la conducción en bucle cerrado y por qué el error offline no predice el rendimiento real.
- Comparación de tamaños de modelo: junto a sus hermanos (linear, mlp-tiny, mlp-base, mlp-large y gradient boosting), permite analizar el equilibrio entre número de pesos, latencia, MAE y vueltas completadas en una misma demostración y partición.
- Prototipado rápido de políticas de control en simulación: con 47 KB y 0,52 ms de latencia, se puede integrar en bucles de simulación a 17 Hz sin cuello de botella computacional.
- Validación de pipelines de aumento de datos: el aumento lateral con etiquetas correctivas se puede replicar y medir su efecto sobre contactos con el muro y RMS de desviación.
- Referencia base para experimentos de robótica educativa: sirve como línea base mínima contra la que comparar políticas más complejas (por ejemplo, gradient boosting con 24.400 nodos de árbol) en el mismo circuito y demostración.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card:

| Metrica | Este modelo | Demostrador |
|---|---|---|
| MAE de dirección, vuelta reservada, offline [°] | 1,642 | no disponible |
| MAE de velocidad objetivo, vuelta reservada, offline [m/s] | 0,024 | no disponible |
| Mejor vuelta, simulación en bucle cerrado, hasta 3 vueltas [s] | 13,9 | 13,60 |
| Vueltas completadas, bucle cerrado | 2 | 2 |
| Contactos con el muro, bucle cerrado | 0 | 0 |
| RMS de desviación lateral, bucle cerrado [cm] | 7,1 | 1,8 |
| Latencia por decisión (1 fila a acción) [ms] | 0,52 | no disponible |

Comparación con modelos hermanos entrenados sobre la misma demostración y partición:

| Modelo | Tamano | Fichero | Latencia | MAE direccion | Mejor vuelta | Contactos |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug (este) | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU y ocupa 47 KB en disco.
- GPU recomendadas: ninguna necesaria; no requiere aceleración por hardware.
- Cabe en cualquier GPU de consumo y también en CPU embebida; la latencia medida (0,52 ms) corresponde a la CPU de la máquina de entrenamiento (por ejemplo, Colab), y el autor advierte que un ordenador de a bordo pequeño será más lento.
- Opciones de despliegue: carga mediante huggingface_hub y skops.io, inspeccionando previamente los tipos con get_untrusted_types antes de cargar; no aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,52 ms por decisión, ejecutándose a unos 17 Hz en el bucle de simulación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE direccion | Mejor vuelta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| minicar-il-mlp-small-aug | 434 pesos | no aplica | 1,64° | 13,90 s | MIT | Hugging Face |
| minicar-il-mlp-base-aug | 4.802 pesos | no aplica | 1,16° | 14,05 s | MIT | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | no aplica | 1,02° | 14,10 s | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | no aplica | 1,03° | 13,90 s | MIT | Hugging Face |

No se dispone de comparación con modelos de otras familias fuera del conjunto de hermanos del mismo autor.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva a estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en MLP sin aumento, aunque este modelo sí lo incorpora.
- Evaluado exclusivamente en simulación; el autor declara fuera de alcance conducir un coche real tal cual.
- Válido solo para el circuito M-05 de jetracer_sim; no se ha evaluado en otros circuitos ni en entornos con personas u obstáculos.
- El error offline no basta para elegir modelo: un MAE mejor puede corresponder a peor conducción en bucle cerrado (véase MLP-base y MLP-large, con mejor MAE pero más contactos y peor vuelta que este modelo).
- Entrenado con una única ejecución (semilla 0) y una demostración pequeña (819 muestras en movimiento); la varianza entre semillas no está documentada.
- El bag de la demostración no está publicado, lo que limita la reproducibilidad exacta del conjunto de datos.
- La licencia MIT permite uso comercial, pero el modelo no está pensado para producción real; cualquier uso fuera de docencia o simulación requiere validación adicional.
- Riesgo de alucinación no aplica (no genera texto), pero sí de acciones erróneas fuera de la distribución de entrenamiento.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano Linear + aug: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano MLP-large + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano Gradient boosting + aug: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Referencia End to End Learning for Self-Driving Cars (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Referencia sobre modelos cinemáticos de vehículo (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Referencia sobre disentanglement (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Referencia Datasheets for Datasets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010
