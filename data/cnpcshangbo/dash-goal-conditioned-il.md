# cnpcshangbo/dash-goal-conditioned-il

## Resumen

`cnpcshangbo/dash-goal-conditioned-il` es una política de imitación condicionada por objetivo (goal-conditioned imitation learning) para el robot educativo Wonder Workshop Dash. Desarrollada por el usuario cnpcshangbo, predice el desplazamiento del robot en el siguiente segundo (avance, desplazamiento lateral y cambio de rumbo) a partir de un fotograma en escala de grises de 64x48 px capturado con un móvil, el desplazamiento del segundo anterior y una posición objetivo expresada en el marco del robot.

No es un modelo de lenguaje ni un modelo visión-lenguaje-acción: no hay entrada de lenguaje ni backbone preentrenado. Técnicamente es una regresión ridge sobre 65 características hechas a mano (48 medias de bloques de imagen, 8 gradientes horizontales, 4 valores de acción previa y 5 valores de objetivo), con los pesos en un fichero `model.npz` y una inferencia que solo requiere NumPy.

Su relevancia es la de un punto de partida reproducible: el autor publica junto al modelo el conjunto de datos de exploración, los registros de ejecución y las métricas de validación cruzada, incluidas las que muestran un rendimiento peor que la línea base trivial, para validar que los datos permiten entrenar una política antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión ridge lineal sobre 65 características hechas a mano (modelo lineal, sin red neuronal) |
| Parametros totales | No disponible (65 coeficientes de regresión más término independiente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de un único fotograma de 64x48 px más acción previa y vector de objetivo |
| Tipos de cuantizacion | No disponible (pesos almacenados en coma flotante en `model.npz`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (el modelo no tiene entrada ni salida de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy (`model.npz`), más `config.json` con el diseño de características y métricas, e `inference.py` |

## Arquitectura y entrenamiento

El modelo es una regresión ridge entrenada sobre 65 características derivadas de tres fuentes: 48 medias de bloques de la imagen de 64x48 en escala de grises, 8 valores de gradiente horizontal, 4 valores de acción previa (desplazamiento del segundo anterior) y 5 valores de objetivo (avance, desplazamiento lateral, distancia, seno y coseno del rumbo). La salida son tres componentes continuas: desplazamiento hacia delante en metros, desplazamiento lateral en metros y cambio de rumbo en radianes. Los pesos publicados se reentrenan sobre las 524 muestras totales, mientras que las métricas reportadas corresponden a validación cruzada.

Los datos de entrenamiento son 524 muestras de 3 ejecuciones de exploración (`gain-session1`, `curves-session1`, `nearest-session2`) muestreadas a 2 fps. Cada muestra empareja un fotograma de móvil con odometría; la etiqueta de acción es el desplazamiento durante el segundo siguiente en el marco del robot. Los objetivos provienen del registro de eventos del planificador de exploración. Las dos primeras muestras de cada ejecución tienen acción previa nula al no existir desplazamiento anterior. El autor subraya dos hallazgos: la imagen por sí sola apenas supera a predecir la acción media, porque las decisiones de exploración dependen del mapa de celdas visitadas que un único fotograma no contiene; y añadir el objetivo reduce el error de rumbo de 11,3 a 6,1 grados, batiendo a la línea base de persistencia en rumbo, mientras que la imagen aporta casi nada una vez presentes objetivo y acción previa.

## Capacidades

- Predicción de desplazamiento del robot en el siguiente segundo: avance en metros, desplazamiento lateral en metros y cambio de rumbo en radianes.
- Condicionamiento por objetivo: acepta una posición objetivo en el marco del robot (avance, lateral, distancia, seno y coseno del rumbo).
- Consumo de un fotograma de cámara de móvil en escala de grises de 64x48 px como entrada visual.
- Inferencia autocontenida con NumPy: `inference.py` más `model.npz` no requieren dependencias de aprendizaje profundo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión de propósito general, audio ni lenguaje natural.
- No es un modelo de lenguaje: sin entrada ni salida de texto, sin capacidades multilingües.

## Casos de uso

- Línea base reproducible para el conjunto de datos de exploración de Dash: permite verificar que los datos publicados (`cnpcshangbo/dash-exploration-video` con registros de las ejecuciones run-027, run-028 y run-029) pueden entrenar una política, comparando contra las líneas base de acción media y persistencia con errores leave-one-run-out.
- Evaluación de componentes de entrada en robótica de bajo coste: el modelo permite medir el efecto aislado de imagen, acción previa y objetivo sobre el error de predicción, útil para decidir qué modalidades incluir en un modelo mayor.
- Prototipado de políticas de navegación hacia un objetivo en robots educativos: con el vector de objetivo procedente de un planificador, el modelo estima la acción de avance y giro necesaria para acercarse a la posición deseada.
- Investigación en imitación condicionada por objetivo con hardware mínimo: sirve de referencia metodológica (validación cruzada dejando una ejecución completa fuera) para equipos sin acceso a GPU.
- Enseñanza de aprendizaje por imitación: por su simplicidad (regresión ridge sobre 65 características) y su licencia Apache-2.0, puede usarse como ejemplo didáctico de un pipeline completo datos-odometría-política.
- Punto de partida para entrenar políticas sobre objetivos fijados por marcadores visuales: el autor prevé como siguiente paso una tarea en la que la imagen decida la acción (conducción hacia una etiqueta AprilTag), para la que este modelo actúa como referencia previa.
- No es adecuado para despliegue en producción ni para control en bucle cerrado: la política no ha conducido el robot real.

## Benchmarks y rendimiento

Los únicos resultados publicados son errores medios absolutos en predicción a un segundo vista en validación cruzada dejando una ejecución completa fuera (leave-one-run-out), de modo que ningún fotograma de la ejecución de test aparece en entrenamiento.

| Modelo | Avance (m) | Lateral (m) | Rumbo (deg) |
|---|---|---|---|
| Acción media | 0.055 | 0.007 | 14.4 |
| Solo imagen | 0.053 | 0.007 | 14.1 |
| Persistencia (repetir acción previa) | 0.026 | 0.006 | 9.0 |
| Imagen + acción previa | 0.030 | 0.007 | 11.3 |
| Solo objetivo | 0.051 | 0.009 | 6.3 |
| Acción previa + objetivo | 0.032 | 0.010 | 6.1 |
| Imagen + acción previa + objetivo (este modelo) | 0.033 | 0.010 | 6.1 |

Lectura de los resultados: el modelo mejora la línea base de persistencia en rumbo (6,1 frente a 9,0 grados) gracias al objetivo, pero queda peor que persistencia en avance (0,033 frente a 0,026 m) y en lateral (0,010 frente a 0,006 m), porque el robot a menudo se detiene o gira en el sitio y un modelo lineal suaviza ese comportamiento. La imagen apenas aporta mejora sobre la combinación acción previa más objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB. Los pesos son 65 coeficientes en `model.npz` y la inferencia es NumPy puro, sin GPU.
- GPU recomendadas: no se requiere GPU; el modelo se ejecuta en CPU, incluyendo portátiles y ordenadores de placa única.
- Cabe en cualquier GPU consumer (RTX 4090, tarjetas integradas, etc.) y también sin GPU alguna.
- Opciones de despliegue: ejecución directa de `inference.py` con NumPy; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con una entrada de 64x48 px y una regresión de 65 características, la carga de cómputo es despreciable, pero el autor no publica mediciones.
- Para reproducir el entrenamiento (`train.py`) sí se necesita `ffmpeg` en el PATH y los vídeos de móvil y registros de ejecución descargados del dataset y del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Contexto / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dash-goal-conditioned-il (este modelo) | Regresión ridge lineal, 65 características | Imagen 64x48, acción previa, objetivo | 524 muestras, 3 ejecuciones, una habitación | Apache-2.0 | Hugging Face, NumPy |
| Línea base de persistencia | Repetir la acción previa | Acción previa | Sin entrenamiento | No aplica | Definida en la model card |
| Línea base de acción media | Constante predicha | Ninguna | Estimada de los datos | No aplica | Definida en la model card |
| Persistencia con objetivo | Acción previa más objetivo | Acción previa, objetivo | Mismas 524 muestras | Apache-2.0 (los datos) | Resultado reportado en la model card |

No se dispone de otros modelos de política comparables en la información proporcionada. Frente a las líneas base, este modelo solo es claramente superior en error de rumbo respecto a persistencia; en avance y lateral, las líneas base triviales rinden mejor en los errores reportados.

## Limitaciones y advertencias

- Conjunto de datos muy reducido: 524 muestras, 3 ejecuciones, una habitación y un robot. Nada de lo aprendido generaliza fuera de ese ajuste.
- Solo validación offline: la política no ha conducido el robot real; el comportamiento en bucle cerrado, el error acumulado y la seguridad no están probados.
- El objetivo de entrada procede del planificador que generó los datos; una política que reciba objetivos de otra fuente puede comportarse de forma distinta.
- Modelo lineal sobre características de imagen hechas a mano: no representa decisiones de evitación de obstáculos que dependan de la disposición de la escena.
- Las decisiones de exploración dependen del mapa de celdas visitadas, que un único fotograma no contiene; de ahí que la imagen apenas aporte mejora.
- Riesgo de sobreajuste al ajuste de una sola habitación: el error en avance y lateral es peor que el de la línea base de persistencia, de modo que no debe tratarse como un modelo listo para producción.
- Licencia Apache-2.0, permisiva y apta para uso comercial del código y los pesos; no obstante, el conjunto de datos y el modelo se publican como referencia académico-experimental.
- No hay mediciones de sesgo, de latencia en tiempo real ni de robustez a condiciones de iluminación distintas a las de las grabaciones.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/cnpcshangbo/dash-goal-conditioned-il
- Conjunto de datos en Hugging Face: https://huggingface.co/datasets/cnpcshangbo/dash-exploration-video
- Copia archivada con DOI en Zenodo: https://doi.org/10.5281/zenodo.25737084
- Repositorio con registros y predicciones (carpeta `datasets/dash-exploration`): https://github.com/cnpcshangbo/wonder_dash/tree/main/datasets/dash-exploration
