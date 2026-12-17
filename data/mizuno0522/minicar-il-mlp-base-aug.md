# mizuno0522/minicar-il-mlp-base-aug

## Resumen

minicar-il-mlp-base-aug es una política de conducción neuronal muy pequeña (perceptrón multicapa de dos capas ocultas de 64 neuronas, 4.802 pesos, archivo de 81 KB) desarrollada por mizuno0522 para un minicoche autónomo en el simulador jetracer_sim. Se entrena mediante imitación (behavior cloning) a partir de una grabación de un conductor experto en el circuito M-05, y su propósito es didáctico: servir como material de laboratorio para estudiar imitación, covariate shift y comparación de tamaños de modelo en simulación.

El modelo no procesa imágenes: recibe 7 observaciones tabulares (error transversal, error de rumbo, velocidad y cuatro curvaturas a distintas distancias) y predice 2 acciones (ángulo de dirección y velocidad objetivo 0,3 s por delante). Está empaquetado en formato skops para scikit-learn y su entrenamiento completo tarda 5,27 s en CPU, lo que lo convierte en un caso de estudio de bajo coste computacional más que en un sistema de producción.

Su relevancia actual es metodológica: la propia model card insiste en que las métricas offline no bastan para elegir modelo, y publica una comparativa de seis variantes (desde una regresión lineal hasta gradient boosting) que muestra que el modelo más grande no es necesariamente el mejor en bucle cerrado. Es un ejemplo explícito de cómo el error de imitación se degrada al salir de la distribución de la demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con capas ocultas 64-64, observaciones estandarizadas, implementado en scikit-learn |
| Parametros totales | 4.802 pesos (archivo de 81 KB en formato skops) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: modelo tabular sin contexto secuencial; entrada fija de 7 observaciones |
| Tipos de cuantizacion | No disponible (modelo tabular en skops, no se publican cuantizaciones) |
| Idiomas soportados | No aplica en sentido lingüístico; la model card declara en y ja, y las etiquetas incluyen ar |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`), cargable con `skops.io` |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas ocultas de 64 neuronas cada una que mapea 7 observaciones a 2 salidas de regresión. Las entradas son error transversal (m), error de rumbo (rad), velocidad (m/s) y curvatura de la referencia a +0,3, +0,6, +1,0 y +1,5 m (1/m). Las salidas son el ángulo de dirección (rad, saturando cerca de ±27°) y la velocidad objetivo 0,3 s por delante (m/s). El entrenamiento usa early stopping y se ejecutó en una única semilla (seed 0) durante 5,27 s en CPU.

Los datos provienen de una demostración del conductor "Good driver (sim)" grabada en jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral): 827 filas a 20 Hz (41,3 s), 2 vueltas, de las cuales 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenar. El reparto reserva la vuelta 3 para validación (3.871 muestras de entrenamiento / 266 de validación). La innovación técnica principal es el aumento por desplazamiento lateral: las observaciones se desplazan ±6/±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término de dirección correctivo, técnica habitual para mitigar el covariate shift en behavior cloning.

## Capacidades

- Regresión tabular de dos salidas simultáneas: dirección y velocidad objetivo a partir de 7 observaciones geométricas.
- Conducción en bucle cerrado dentro del simulador jetracer_sim, circuito M-05, ejecutándose a unos 17 Hz.
- Recuperación parcial ante desviaciones laterales gracias al aumento por desplazamiento lateral con etiquetas correctivas.
- Inferencia de muy baja latencia: 0,52 ms por decisión (una fila a una acción) medida en CPU.
- No dispone de visión por computador, tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje natural.
- No es un modelo de lenguaje: las etiquetas de idioma de la model card no implican capacidades lingüísticas.

## Casos de uso

- Docencia de imitation learning: el modelo sirve como ejemplo mínimo y reproducible de behavior cloning, con un entrenamiento de 5,27 s en CPU y un archivo de 81 KB, ideal para que estudiantes comparen arquitecturas sin infraestructura GPU.
- Estudio de covariate shift en laboratorio: al comparar este MLP con la variante lineal y la de gradient boosting sobre la misma demostración, se observa cómo el error offline baja (1,16° frente a 3,00°) mientras el comportamiento en bucle cerrado no mejora de forma monótona (2 contactos con pared frente a 6).
- Selección de arquitectura para robótica de bajo coste: la model card demuestra que MLP-small (434 pesos, 47 KB) logra 13,90 s y 0 contactos frente a los 14,05 s y 2 contactos de este MLP-base, lo que orienta decisiones de despliegue en microcontroladores.
- Prototipado de políticas de dirección en simulación: permite validar en minutos el bucle completo observación-acción (7 entradas, 2 salidas) antes de invertir en modelos con entrada de cámara.
- Análisis de latencia en computación embebida: con 0,52 ms por decisión en CPU y 17 Hz de frecuencia de control, el modelo deja margen para ejecutarse en ordenadores de a bordo modestos, aunque el autor advierte de que un equipo embebido será más lento.
- Evaluación de métricas de validación: sirve para ilustrar que un MAE de dirección de 1,16° y un MAE de velocidad de 0,015 m/s en la vuelta reservada no garantizan una conducción sin colisiones (el modelo registra 2 contactos con pared y un error transversal RMS de 10,1 cm frente a 1,8 cm del demostrador).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Metrica | Este modelo | Demostrador |
|---|---|---|
| Steering MAE, vuelta reservada, offline [deg] | 1,158 | — |
| Target-speed MAE, vuelta reservada, offline [m/s] | 0,015 | — |
| Mejor vuelta, simulación en bucle cerrado, hasta 3 vueltas [s] | 14,05 | 13,60 |
| Vueltas completadas, bucle cerrado | 2 | 2 |
| Contactos con pared, bucle cerrado | 2 | 0 |
| Error transversal RMS, bucle cerrado | 10,1 cm | 1,8 cm |
| Latencia por decisión (1 fila a acción) | 0,52 ms | — |

Comparativa con variantes hermanas entrenadas sobre la misma demostración y el mismo reparto:

| Modelo | Tamaño | Archivo | Latencia | Steering MAE | Mejor vuelta | Contactos con pared |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug (este modelo) | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1.093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3.226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y se ejecuta en CPU con scikit-learn.
- GPU recomendadas: no requiere GPU; el entrenamiento completo se realizó en CPU en 5,27 s.
- Cabe en cualquier equipo: el archivo pesa 81 KB y la inferencia por fila tarda 0,52 ms en CPU (medido en la máquina de entrenamiento, por ejemplo Colab).
- Despliegue: carga con `skops.io` desde `huggingface_hub`; no se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama porque el formato skops no es compatible con ellos.
- Latencia y throughput: 0,52 ms por decisión; la política opera a unos 17 Hz en el simulador. El autor advierte de que un ordenador de a bordo pequeño será más lento.
- Integración en simulación: el bucle cerrado simulado usa un modelo cinemático con 80 ms de retardo de dirección y un límite de aceleración lateral de 4,41 m/s².

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Steering MAE | Mejor vuelta | Contactos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minicar-il-mlp-base-aug | 4.802 pesos | No aplica (7 observaciones) | 1,16° | 14,05 s | 2 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | No aplica (7 observaciones) | 1,64° | 13,90 s | 0 | No disponible en la información | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | No aplica (7 observaciones) | 1,02° | 14,10 s | 3 | No disponible en la información | Hugging Face |
| minicar-il-linear-aug | 16 pesos | No aplica (7 observaciones) | 3,00° | 15,45 s | 6 | No disponible en la información | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos de árbol | No aplica (7 observaciones) | 1,03° | 13,90 s | 0 | No disponible en la información | Hugging Face |

La comparativa muestra que el mejor error offline (MLP-large, 1,02°) no se traduce en la mejor vuelta ni en ausencia de colisiones, y que MLP-small y gradient boosting igualan la mejor vuelta (13,90 s) con 0 contactos con pared. No se dispone de comparación con políticas de conducción de terceros en la información proporcionada.

## Limitaciones y advertencias

- Covariate shift: cuando el coche entra en estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en los MLP sin aumento de datos.
- Uso fuera de alcance: el modelo está evaluado solo en simulación y no debe usarse tal cual para conducir un coche real, ni en otros circuitos, ni en entornos con personas u obstáculos.
- Entrada limitada: no procesa imágenes de cámara; depende de pose y mapa del circuito para calcular las 7 observaciones.
- Rendimiento en bucle cerrado peor que el demostrador: 2 contactos con pared y error transversal RMS de 10,1 cm frente a 0 contactos y 1,8 cm del demostrador.
- Entrenamiento con una sola semilla (seed 0) y una única ejecución: no se reporta variabilidad entre semillas.
- Datos no publicados: el rosbag de la demostración no está publicado, lo que limita la reproducibilidad completa.
- Métricas no verificadas: todos los resultados del model-index figuran con `verified: false`.
- Latencia medida en CPU de la máquina de entrenamiento; en hardware embebido será mayor.
- Licencia MIT: permite uso comercial, pero la model card restringe explícitamente el uso a simulación y a material didáctico.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de acciones incorrectas fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Variante lineal: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Variante MLP-tiny: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Variante MLP-small: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Variante MLP-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Variante gradient boosting: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Artículo referenciado (arxiv:1604.07316): https://arxiv.org/abs/1604.07316
- Artículo referenciado (arxiv:1011.0686): https://arxiv.org/abs/1011.0686
- Artículo referenciado (arxiv:1810.03993): https://arxiv.org/abs/1810.03993
- Artículo referenciado (arxiv:1803.09010): https://arxiv.org/abs/1803.09010
