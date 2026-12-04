# mizuno0522/minicar-il-linear-aug

## Resumen

minicar-il-linear-aug es una política de conducción autónoma de tamaño mínimo para un coche a escala (mini-car) en simulación, entrenada mediante imitación (behavior cloning) sobre una única demostración de un conductor experto en el simulador jetracer_sim. No es un modelo de lenguaje ni una red neuronal profunda: es una regresión Ridge de scikit-learn con 16 pesos que mapea 7 observaciones derivadas de la pose y el mapa del circuito a dos acciones de control (ángulo de dirección y velocidad objetivo). El autor es mizuno0522 y el modelo se publica como material didáctico del "Mini-car Imitation Lab" (AI Programming Lab 2026).

Su relevancia no está en el rendimiento absoluto, sino en servir de línea base extrema para estudiar el compromiso entre tamaño del modelo, error offline y comportamiento en bucle cerrado. El autor demuestra explícitamente que un error offline menor no garantiza mejor conducción real: este modelo lineal obtiene 3,00° de MAE de dirección y completa 2 vueltas con 6 contactos con pared, mientras que sus hermanos MLP reducen el error hasta 1,02° y logran vueltas de 13,90 s sin contactos.

El modelo se distribuye en formato skops (19 KB), tarda 0,65 ms por decisión en CPU y está pensado únicamente para simulación; el autor excluye explícitamente su uso en un coche real, en otros circuitos o en entornos con personas u obstáculos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión lineal Ridge (scikit-learn), suma ponderada de 7 observaciones + sesgo por salida, con estandarización de entradas |
| Parámetros totales | 16 pesos (modelo lineal) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular sin contexto secuencial; entrada de 7 observaciones) |
| Tipos de cuantización | No disponible (no procede; pesos en coma flotante estándar de scikit-learn) |
| Idiomas soportados | en, ja (documentación; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops, 19 KB); serialización segura de scikit-learn |
| Entradas | 7 observaciones: error transversal (m), error de rumbo (rad), velocidad (m/s), curvatura a +0,3/+0,6/+1,0/+1,5 m (1/m) |
| Salidas | 2 acciones: ángulo de dirección (rad, saturación ±27°) y velocidad objetivo a 0,3 s (m/s) |
| Tamaño de archivo | 19 KB |
| Latencia por decisión | 0,65 ms en CPU (máquina de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una regresión Ridge por salida sobre 7 observaciones estandarizadas más término de sesgo, implementada con scikit-learn. No hay capas ocultas ni mecanismos de atención: la política es lineal en el espacio de observaciones, lo que la convierte en la cota inferior de complejidad de la familia de modelos del laboratorio.

Los datos de entrenamiento provienen de una única demostración del conductor "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05. El bag contiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las cuales 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenar; la vuelta 3 se reservó para validación (3.871 muestras de entrenamiento / 266 de validación). La innovación técnica destacable es la aumentación por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetando cada muestra aumentada con un término de dirección correctivo. El entrenamiento tarda 0,00 s en CPU con semilla 0 en una única ejecución.

## Capacidades

- Regresión tabular: mapea 7 observaciones geométricas y cinemáticas a dirección y velocidad objetivo.
- Conducción imitada en bucle cerrado dentro del simulador jetracer_sim, circuito M-05, a aproximadamente 17 Hz.
- Recuperación limitada de desviaciones laterales gracias a la aumentación con término correctivo (±6/±12 cm, ±8°).
- Inferencia en CPU con latencia de 0,65 ms por decisión, apta para ordenadores de a bordo modestos.
- Serialización segura mediante skops, con inspección de tipos no confiables antes de cargar.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Línea base de referencia en experimentos de imitation learning: sirve para cuantificar cuánto mejora un MLP o un gradient boosting sobre el mismo conjunto de demostración y el mismo split, como hace el propio autor con cinco hermanos.
- Estudio de covariate shift en docencia: al ser lineal, el modelo falla de forma predecible cuando el coche sale de la distribución del demostrador, lo que lo hace idóneo para ilustrar el fenómeno en clase.
- Comparación de tamaño de modelo frente a rendimiento en bucle cerrado: con 16 pesos y 19 KB permite trazar la curva tamaño-error-tiempo de vuelta sin coste de cómputo.
- Despliegue en hardware embebido de muy bajos recursos: 0,65 ms por decisión en CPU y 19 KB de archivo caben en cualquier microcontrolador con Python o en un ordenador de a bordo mínimo para pruebas en simulación.
- Validación de pipelines de evaluación offline y closed-loop: sirve como caso de prueba para verificar que un arnés de evaluación distingue correctamente entre MAE offline y métricas de conducción real (vueltas, contactos, RMS transversal).
- Prototipado rápido de políticas de control en robótica educativa: permite iterar sobre el diseño de observaciones (errores, curvaturas) antes de invertir en redes mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Métrica | Este modelo | Demostrador |
|---|---|---|
| MAE de dirección, vuelta reservada, offline (°) | 2,996 | — |
| MAE de velocidad objetivo, offline (m/s) | 0,161 | — |
| Mejor vuelta, simulación en bucle cerrado, hasta 3 vueltas (s) | 15,45 | 13,60 |
| Vueltas completadas, bucle cerrado | 2 | 2 |
| Contactos con pared, bucle cerrado | 6 | 0 |
| RMS de error transversal, bucle cerrado (cm) | 17,9 | 1,8 |
| Latencia por decisión (ms) | 0,65 | — |

Comparación con los hermanos del mismo laboratorio (misma demostración y split):

| Modelo | Tamaño | Archivo | Latencia | MAE dirección | Mejor vuelta | Contactos |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1.093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos | 3.226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU sin GPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU sirve.
- Cabe en cualquier GPU de consumo y en microcontroladores: 19 KB de archivo y 16 pesos.
- Opciones de despliegue: Python con scikit-learn y skops (carga segura con inspección de tipos), o exportación manual de los 16 coeficientes a cualquier runtime embebido.
- Latencia: 0,65 ms por decisión en la CPU de la máquina de entrenamiento (tipo Colab); un ordenador de a bordo pequeño será algo más lento, según advierte el autor.
- Throughput: no se reporta una cifra agregada; a 0,65 ms por inferencia el límite práctico es de aproximadamente 1.500 decisiones por segundo en esa CPU, muy por encima de los 17 Hz del bucle de simulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE dirección | Mejor vuelta | Contactos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minicar-il-linear-aug | 16 pesos | No aplica | 3,00° | 15,45 s | 6 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | No aplica | 1,64° | 13,90 s | 0 | No disponible en la información | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | No aplica | 1,02° | 14,10 s | 3 | No disponible en la información | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | No aplica | 1,03° | 13,90 s | 0 | No disponible en la información | Hugging Face |

La comparativa relevante no es frente a modelos de lenguaje, sino frente a los hermanos del mismo laboratorio: el lineal es el más pequeño y rápido de cargar, pero el MLP-small ofrece el mejor equilibrio (0 contactos, 13,90 s, 47 KB) y el gradient boosting iguala el mejor tiempo a costa de 5,98 ms de latencia y 3,2 MB de archivo.

## Limitaciones y advertencias

- Covariate shift: cuando el coche entra en estados que el demostrador nunca visitó, la política lineal puede no saber recuperarse y el error crece; es la limitación principal señalada por el autor.
- El error offline no basta para elegir modelo: este modelo tiene el peor MAE de dirección de la familia y, sin embargo, completa 2 vueltas, pero con 6 contactos con pared y 17,9 cm de RMS transversal frente a 1,8 cm del demostrador.
- Uso previsto exclusivamente en simulación: el autor excluye explícitamente conducir un coche real tal cual, otros circuitos y cualquier entorno con personas u obstáculos.
- Entrenado con una sola demostración de 41,3 s y 2 vueltas: cobertura de estados muy reducida y riesgo alto de sobreajuste al trazado M-05.
- El bag de entrenamiento no se publica, lo que limita la reproducibilidad exacta del entrenamiento.
- El modelo no procesa lenguaje, imágenes ni audio; los idiomas declarados (en, ja) se refieren solo a la documentación.
- Licencia MIT: permite uso comercial, pero el alcance práctico del modelo está acotado al simulador y a fines didácticos.
- Latencia medida en la CPU de la máquina de entrenamiento; en hardware de a bordo más lento la frecuencia del bucle de control puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Hermano MLP-tiny: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Hermano MLP-small: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Hermano MLP-base: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Hermano MLP-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Hermano gradient boosting: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Ficha de datos del modelo (DATASHEET.md): https://huggingface.co/mizuno0522/minicar-il-linear-aug/blob/main/DATASHEET.md
- Paper de referencia sobre conducción con redes (NVIDIA, arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Paper de referencia sobre calibración (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Paper de referencia sobre model cards (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Paper de referencia sobre datasheets for datasets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010
