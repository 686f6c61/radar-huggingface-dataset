# mizuno0522/minicar-il-mlp-base-aug

## Resumen

minicar-il-mlp-base-aug es una política de conducción autónoma a escala reducida entrenada mediante imitación (behavior cloning) para un mini-coche sobre el simulador jetracer_sim. Lo desarrolla mizuno0522 en el marco del "Mini-car Imitation Lab" (AI Programming Lab 2026) y resuelve un problema acotado: mapear siete observaciones derivadas de la pose y el mapa del circuito (error transversal, error de rumbo, velocidad y cuatro curvaturas a distintos horizontes) a dos acciones (ángulo de dirección y velocidad objetivo 0,3 s hacia delante). No procesa imágenes de cámara: es un regresor tabular puro.

Técnicamente es un perceptrón multicapa (MLP) de dos capas ocultas de 64 neuronas cada una, implementado con scikit-learn, con 4.802 pesos y un fichero de 81 KB en formato skops. Se entrenó en 5,27 s sobre CPU a partir de 3.871 muestras de entrenamiento (819 muestras en movimiento de una bolsa de 827 filas a 20 Hz) y emplea aumento de datos por desplazamiento lateral (±6 y ±12 cm) y de rumbo (±8°) con etiquetas correctivas.

Su relevancia es fundamentalmente didáctica y metodológica: forma parte de una familia de seis modelos del mismo autor (lineal, MLP tiny/small/base/large y gradient boosting) entrenados sobre la misma demostración, lo que permite ilustrar el covariate shift y el compromiso entre error offline, comportamiento en bucle cerrado, latencia y tamaño de fichero. El modelo base logra el mejor error de dirección offline de su familia (1,16°) pero no el mejor tiempo de vuelta ni el menor número de contactos con el muro, lo que subraya que minimizar el error offline no garantiza el mejor rendimiento en conducción real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con capas ocultas 64-64, scikit-learn, observaciones estandarizadas |
| Parámetros totales | 4.802 pesos |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 7 observaciones; sin ventana de contexto) |
| Tipos de cuantización | no disponible (formato skops, sin cuantización publicada) |
| Idiomas soportados | en, ja (documentación y model card; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de regresión supervisada con dos capas ocultas de 64 unidades y estandarización de las siete observaciones de entrada. La salida son dos valores continuos: ángulo de dirección en radianes (positivo a la izquierda, saturando cerca de ±27°) y velocidad objetivo 0,3 s hacia delante en m/s. El entrenamiento se realizó con scikit-learn, con parada temprana en las capas MLP, semilla 0 y una única ejecución, en 5,27 s sobre CPU.

Los datos provienen de una demostración del conductor "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05 con parámetros por defecto. La bolsa contiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenamiento; la vuelta 3 se reservó para validación, resultando en 3.871 muestras de entrenamiento y 266 de validación. La innovación técnica destacable es el aumento de datos por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término de dirección correctivo, lo que mitiga parcialmente el covariate shift. El demostrador logró una mejor vuelta de 13,60 s, 0 contactos con el muro y un RMS de error transversal de 1,8 cm.

## Capacidades

- Regresión tabular para control de conducción: predice ángulo de dirección y velocidad objetivo a partir de siete observaciones geométricas y cinemáticas.
- Conducción autónoma en bucle cerrado dentro del simulador jetracer_sim sobre el circuito M-05.
- Recuperación parcial ante desviaciones laterales gracias al aumento de datos con etiquetas correctivas.
- Inferencia de muy baja latencia (0,52 ms por decisión, aproximadamente 17 Hz en el bucle de simulación).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en sentido estricto: solo documentación en inglés y japonés.
- No dispone de modo thinking, visión, audio ni procesamiento de imágenes.

## Casos de uso

- Material didáctico de imitation learning: el modelo sirve para explicar behavior cloning, covariate shift y el efecto del aumento de datos en un curso de aprendizaje por imitación, con una latencia de entrenamiento de apenas 5 s que permite iterar en clase.
- Comparación de tamaños de modelo: al compartir demostración y partición con sus cinco hermanos, permite estudiar empíricamente cómo escala el error offline frente al comportamiento en bucle cerrado, la latencia y el tamaño de fichero.
- Validación de pipelines de simulación: su latencia de 0,52 ms y su formato skops lo hacen adecuado para probar integraciones de inferencia en el simulador antes de escalar a políticas mayores.
- Prototipado rápido de controladores geométricos: sirve como línea base de referencia para comparar con controladores clásicos (pure pursuit, Stanley) sobre las mismas siete observaciones.
- Investigación sobre robustez y recuperación: permite analizar cómo un MLP con aumento lateral recupera (o no) tras desviaciones, con 2 contactos con el muro y un RMS transversal de 10,1 cm frente a los 1,8 cm del demostrador.
- Docencia sobre evaluación offline frente a online: ilustra con datos concretos por qué un MAE de dirección de 1,16° no se traduce necesariamente en el mejor tiempo de vuelta (14,05 s frente a 13,90 s de MLP-small y gradient boosting).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre la vuelta de validación reservada y el simulador en bucle cerrado:

| Métrica | Este modelo | Demostrador |
|---|---|---|
| MAE de dirección, offline [°] | 1,158 | — |
| MAE de velocidad objetivo, offline [m/s] | 0,015 | — |
| Mejor vuelta, bucle cerrado [s] | 14,05 | 13,60 |
| Vueltas completadas | 2 | 2 |
| Contactos con el muro | 2 | 0 |
| RMS de error transversal [cm] | 10,1 | 1,8 |
| Latencia por decisión [ms] | 0,52 | — |

Comparación dentro de la familia (misma demostración y partición):

| Modelo | Tamaño | Fichero | Latencia | MAE dirección | Mejor vuelta | Contactos |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1.093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos | 3.226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo (81 KB, 4.802 pesos) se ejecuta en CPU sin GPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU sirve. El autor midió la latencia en la CPU de la máquina de entrenamiento (por ejemplo, Colab); un ordenador de a bordo pequeño será más lento.
- Cabe en cualquier GPU de consumo, aunque no la aprovecha; también en Raspberry Pi y microcontroladores con suficiente memoria para scikit-learn.
- Despliegue: skops (skops.io) para carga del modelo; al ser scikit-learn, puede servirse con cualquier stack Python estándar. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,52 ms por decisión (1 fila a acción) en CPU; el bucle de simulación corre a aproximadamente 17 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicar-il-mlp-base-aug | 4.802 pesos | no aplica | MAE 1,16°, vuelta 14,05 s, 2 contactos | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | no aplica | MAE 1,64°, vuelta 13,90 s, 0 contactos | MIT | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | no aplica | MAE 1,02°, vuelta 14,10 s, 3 contactos | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos de árbol | no aplica | MAE 1,03°, vuelta 13,90 s, 0 contactos | MIT | Hugging Face |

Los cuatro comparten demostración, partición y licencia, por lo que la comparación es directa. Fuera de esta familia no se dispone de modelos comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva a estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en los MLP sin aumento de datos.
- Sesgo de la demostración: el modelo imita a un único conductor en un único circuito (M-05) con parámetros por defecto del simulador; no generaliza a otros trazados ni condiciones.
- Alucinación no aplica en sentido generativo, pero sí existe riesgo de acciones incorrectas fuera de distribución, con contactos con el muro observados (2 en bucle cerrado).
- El error offline no predice el rendimiento en bucle cerrado: el modelo base tiene mejor MAE que MLP-small pero peor vuelta y más contactos.
- Uso previsto exclusivamente didáctico y en simulación; el autor declara fuera de alcance conducir un coche real tal cual, otros circuitos o entornos con personas u obstáculos.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte; el modelo no ha sido verificado de forma independiente (métricas con verified: false).
- La bolsa de demostración no está publicada, lo que limita la reproducibilidad completa del entrenamiento.
- Idiomas limitados a en y ja en la documentación; el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano linear: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-small: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano gradient boosting: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Referencia: End to End Learning for Self-Driving Cars (arXiv:1604.07316)
- Referencia: A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning (arXiv:1011.0686)
- Referencia: A Survey of Deep Learning Techniques for Autonomous Driving (arXiv:1810.03993)
- Referencia: Datasheets for Datasets (arXiv:1803.09010)
