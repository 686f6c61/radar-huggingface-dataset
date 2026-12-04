# mizuno0522/minicar-il-mlp-large-aug

## Resumen

minicar-il-mlp-large-aug es una política de conducción autónoma para un minicoche (mini-car) entrenada mediante imitación (behavior cloning) a partir de las demostraciones de un conductor virtual en el simulador jetracer_sim. No es un modelo de lenguaje: se trata de un perceptrón multicapa (MLP) de scikit-learn que mapea 7 observaciones tabulares derivadas de la pose y el mapa del circuito (error de trayectoria, error de rumbo, velocidad y cuatro muestras de curvatura) a 2 acciones de control (ángulo de dirección y velocidad objetivo). Lo desarrolla el autor mizuno0522 como material didáctico del "Mini-car Imitation Lab" (AI Programming Lab 2026).

Su relevancia es metodológica más que de rendimiento: forma parte de una familia de modelos hermanos (lineal, MLP-tiny, MLP-small, MLP-base, MLP-large y gradient boosting) entrenados sobre la misma demostración y el mismo split, lo que permite estudiar empíricamente el efecto del tamaño del modelo, el covariate shift y la diferencia entre métricas offline y conducción en bucle cerrado. Es un caso de estudio compacto y reproducible de imitación en robótica.

El modelo tiene 134.146 pesos en una red de capas ocultas 256-256-256, ocupa 1093 KB en formato skops, se entrenó en CPU en 33,89 s con semilla 0 y declara licencia MIT. Su pipeline en Hugging Face es tabular-regression y la librería es sklearn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de scikit-learn, capas ocultas 256-256-256, observaciones estandarizadas |
| Parametros totales | 134.146 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 7 observaciones, salida de 2 acciones) |
| Tipos de cuantizacion | no disponible (formato skops, sin variantes cuantizadas publicadas) |
| Idiomas soportados | en, ja (solo documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops, 1093 KB) |

## Arquitectura y entrenamiento

La arquitectura es un MLP denso con tres capas ocultas de 256 unidades y estandarización de las observaciones de entrada. La entrada son 7 observaciones calculadas a partir de la pose y el mapa del circuito, sin imágenes de cámara: error de trayectoria (m, positivo a la izquierda de la línea de referencia), error de rumbo (rad), velocidad (m/s) y curvatura a 0,3, 0,6, 1,0 y 1,5 m por delante (1/m, positivo en giro a la izquierda). La salida son 2 acciones: ángulo de dirección (rad, positivo a la izquierda, satura cerca de ±27°) y velocidad objetivo 0,3 s por delante (m/s).

Los datos de entrenamiento provienen de la demostración "Good driver (sim)" grabada en el simulador simple de jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05 con parámetros por defecto. El bag contiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que se usan 819 muestras en movimiento (> 0,3 m/s). El split reserva la vuelta 3 para validación: 3871 muestras de entrenamiento y 266 de validación. El demostrador logró una mejor vuelta de 13,60 s, 0 contactos con el muro y un RMS de error de trayectoria de 1,8 cm.

La innovación técnica destacable es la augmentación por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término de dirección correctivo. El entrenamiento usó early stopping y se completó en 33,89 s en CPU con una única ejecución (semilla 0). No se reporta RLHF ni DPO (no aplica a este tipo de modelo).

## Capacidades

- Regresión tabular para control de conducción: mapea 7 observaciones a ángulo de dirección y velocidad objetivo.
- Behavior cloning / imitation learning a partir de demostraciones de un conductor experto en simulación.
- Conducción en bucle cerrado dentro del simulador jetracer_sim (circuito M-05), a unos 17 Hz.
- Inferencia de latencia muy baja: 0,60 ms por decisión (1 fila a acción) en CPU de la máquina de entrenamiento.
- Robustez parcial a desviaciones laterales y de rumbo gracias a la augmentación (desplazamientos de ±6/±12 cm y ±8°).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.
- Capacidades multilingües: no aplica al modelo; solo la documentación está en inglés y japonés.

## Casos de uso

- Docencia de imitation learning: sirve como modelo de referencia para explicar behavior cloning, sobreajuste y diferencia entre métricas offline y bucle cerrado, ya que forma parte de una familia con el mismo split y demostración.
- Estudio de covariate shift: al compararlo con sus hermanos (MLP-small sin contactos con el muro, MLP-large con 3), permite analizar cómo el tamaño del modelo afecta a la recuperación ante estados no visitados.
- Comparación de arquitecturas en robótica de bajo coste: enfrentarlo a gradient boosting (13,90 s de mejor vuelta, 0 contactos) o al modelo lineal (15,45 s) para decidir el compromiso entre tamaño de fichero, latencia y estabilidad en pista.
- Prototipado rápido en CPU: con 1093 KB y 0,60 ms por decisión, se puede desplegar en un ordenador de a bordo modesto o en Colab para iterar sobre el pipeline de percepción (cálculo de las 7 observaciones).
- Validación de un simulador cinemático: usar el modelo como política de referencia para comprobar que el simulador (retardo de dirección de 80 ms, límite de 4,41 m/s²) reproduce comportamientos realistas antes de trasladar el pipeline a un vehículo físico.
- Generación de datos sintéticos de recuperación: ejecutar la política en bucle cerrado y registrar los estados donde se desvía para aumentar el dataset de demostración con correcciones (DAgger).
- Análisis de sensibilidad de la augmentación: comparar esta variante "aug" con las versiones sin augmentación de la familia para cuantificar el efecto del desplazamiento lateral en la estabilidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Este modelo | Demostrador |
|---|---|---|
| Steering MAE, vuelta reservada, offline [°] | 1,016 | no disponible |
| Target-speed MAE, vuelta reservada, offline [m/s] | 0,013 | no disponible |
| Mejor vuelta, sim en bucle cerrado, hasta 3 vueltas [s] | 14,1 | 13,60 |
| Vueltas completadas, sim en bucle cerrado | 3 | 2 |
| Contactos con el muro, sim en bucle cerrado | 3 | 0 |
| Cross-track RMS, bucle cerrado [cm] | 8,3 | 1,8 |
| Latencia por decisión (1 fila a acción) [ms] | 0,60 | no disponible |

Comparación con modelos hermanos (misma demostración y split):

| Modelo | Tamano | Fichero | Latencia | Steering MAE | Mejor vuelta | Contactos con el muro |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug (este) | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU con sklearn y no requiere GPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU sirve. El autor midió la latencia en la CPU de la máquina de entrenamiento (por ejemplo, Colab); un ordenador de a bordo pequeño será más lento.
- Cabe en cualquier GPU consumer, pero no la aprovecha; el cuello de botella es la CPU y el cálculo de las 7 observaciones.
- Opciones de despliegue: skops (skops.io) para carga segura del modelo; al ser scikit-learn, se puede serializar a pickle o joblib, aunque skops es el formato publicado. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,60 ms por decisión en CPU de referencia; el bucle de conducción corre a unos 17 Hz en el simulador.
- Throughput: no disponible (no se reporta más allá de la latencia por fila).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mejor vuelta / contactos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicar-il-mlp-large-aug | 134.146 pesos | entrada fija de 7 obs. | 14,10 s / 3 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | entrada fija de 7 obs. | 13,90 s / 0 | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | entrada fija de 7 obs. | 13,90 s / 0 | MIT | Hugging Face |
| minicar-il-linear-aug | 16 pesos | entrada fija de 7 obs. | 15,45 s / 6 | MIT | Hugging Face |

La comparativa relevante es interna a la familia: el MLP-large tiene el menor error offline (1,02°) pero no la mejor conducción en bucle cerrado; MLP-small y gradient boosting logran mejores vueltas y cero contactos con el muro. No se dispone de comparación con políticas de conducción de terceros en la información proporcionada.

## Limitaciones y advertencias

- Covariate shift: cuando el coche deriva a estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en los MLP sin augmentación.
- El modelo está evaluado únicamente en simulación; no debe usarse tal cual para conducir un coche real.
- Solo válido para el circuito M-05 de jetracer_sim con los parámetros por defecto del simulador; no generaliza a otras pistas.
- No apto para entornos con personas u obstáculos.
- Las métricas offline no bastan para elegir modelo: el mejor MAE offline no garantiza la mejor conducción en bucle cerrado (3 contactos con el muro frente a 0 de MLP-small y GBM).
- El bag de demostración no está publicado, lo que limita la reproducibilidad completa del entrenamiento.
- Entrenamiento con una única ejecución (semilla 0); no se reporta varianza entre semillas.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a material didáctico y simulación; el uso en un vehículo real queda fuera del alcance declarado.
- El formato skops requiere inspeccionar los tipos no confiables antes de cargar el modelo (get_untrusted_types) por seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano Linear + aug: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-small + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano Gradient boosting + aug: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Ficha de datos (DATASHEET.md): referenciada en la model card, no disponible como URL directa
- Paper de referencia sobre conducción end-to-end (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Paper de referencia sobre comportamiento de conducción (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Paper de referencia sobre calibración de modelos (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Paper de referencia sobre datasheets for datasets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010
