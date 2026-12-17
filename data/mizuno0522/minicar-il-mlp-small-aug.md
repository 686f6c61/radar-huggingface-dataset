# mizuno0522/minicar-il-mlp-small-aug

## Resumen

`minicar-il-mlp-small-aug` es una política de conducción compacta entrenada mediante imitación (behavior cloning) para un mini-coche autónomo en el simulador `jetracer_sim`. Lo desarrolla el usuario mizuno0522 como material docente del "Mini-car Imitation Lab" (AI Programming Lab 2026), con el objetivo de ilustrar conceptos de imitation learning, covariate shift y comparación de tamaños de modelo en simulación.

No es un modelo de lenguaje: es un perceptrón multicapa (MLP) de scikit-learn que mapea 7 observaciones tabulares derivadas de la pose y el mapa del circuito (error lateral, error de rumbo, velocidad y cuatro curvaturas a distintos horizontes) a 2 acciones (ángulo de dirección y velocidad objetivo 0,3 s por delante). Con solo 434 pesos y 47 KB en formato skops, su interés radica en servir como referencia reproducible y ligera para estudiar el desajuste entre métricas offline y rendimiento en bucle cerrado.

La relevancia actual del modelo es metodológica: demuestra que un MLP pequeño con augmentación de desplazamiento lateral puede completar vueltas sin contactos con pared en el simulador, superando en bucle cerrado a variantes más grandes entrenadas con los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (scikit-learn), capas ocultas 16-16, estandarización de observaciones |
| Parametros totales | 434 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular sin contexto secuencial; 7 observaciones por decisión) |
| Tipos de cuantizacion | no disponible (no aplica; formato skops) |
| Idiomas soportados | en, ja (documentación); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`, 47 KB) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de dos capas ocultas de 16 neuronas cada una, implementado con scikit-learn y serializado con skops. Recibe 7 observaciones escalares: error transversal (m), error de rumbo (rad), velocidad (m/s) y cuatro valores de curvatura a horizontes de +0,3, +0,6, +1,0 y +1,5 m. Produce dos salidas: ángulo de dirección (rad, saturando cerca de ±27°) y velocidad objetivo 0,3 s por delante (m/s). Las observaciones se estandarizan antes de la inferencia.

El entrenamiento se realizó por behavior cloning sobre una demostración del conductor "Good driver (sim)" grabada en el circuito M-05 del simulador `jetracer_sim` (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral). El conjunto original tiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenar; la vuelta 3 se reservó para validación (3871 muestras de entrenamiento / 266 de validación tras la augmentación). Se aplicó augmentación por desplazamiento lateral (±6 y ±12 cm) y de rumbo (±8°), etiquetando con un término correctivo de dirección. El entrenamiento tardó 3,39 s en CPU con semilla 0 y una sola ejecución, usando early stopping.

## Capacidades

- Regresión tabular de 7 observaciones a 2 acciones continuas (dirección y velocidad objetivo).
- Conducción autónoma en bucle cerrado dentro del simulador `jetracer_sim`, circuito M-05.
- Recuperación implícita de desviaciones laterales y de rumbo gracias a la augmentación con término correctivo.
- Inferencia muy rápida: 0,52 ms por decisión en CPU (aproximadamente 17 Hz en el bucle de simulación).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.
- Capacidades multilingües: no aplica; el modelo no maneja texto (la documentación está en inglés y japonés).

## Casos de uso

- Docencia de imitation learning: el modelo sirve como ejemplo mínimo y reproducible para explicar behavior cloning, con código de carga y predicción de pocas líneas y un fichero de 47 KB fácil de inspeccionar.
- Estudio de covariate shift: al comparar esta variante con augmentación frente a las versiones sin ella, se observa cómo la política reacciona cuando el coche entra en estados no visitados por el demostrador.
- Comparación de tamaños de modelo: forma parte de una familia (linear, mlp-tiny, mlp-small, mlp-base, mlp-large, gbm) entrenada con la misma demostración y partición, lo que permite analizar el compromiso entre error offline, rendimiento en bucle cerrado, latencia y tamaño de fichero.
- Prototipado de controladores en simulación: puede integrarse en el bucle de `jetracer_sim` para generar trayectorias de referencia o políticas base antes de entrenar controladores más complejos.
- Benchmark de despliegue en hardware embebido: con 434 pesos y 0,52 ms de latencia en CPU, es un candidato realista para ejecutarse en un ordenador de a bordo de recursos limitados (aunque la latencia medida es en la máquina de entrenamiento).
- Validación de pipelines de evaluación offline y cerrada: sirve como caso de prueba para verificar que un pipeline de evaluación reproduce las métricas publicadas (MAE de dirección, MAE de velocidad objetivo, tiempo de vuelta, contactos con pared).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Steering MAE, vuelta reservada, offline [deg] | 1,642 |
| Target-speed MAE, vuelta reservada, offline [m/s] | 0,024 |
| Mejor vuelta, sim en bucle cerrado, hasta 3 vueltas [s] | 13,9 |
| Vueltas completadas, sim en bucle cerrado | 2 |
| Contactos con pared, sim en bucle cerrado | 0 |
| Latencia por decisión (1 fila -> acción) | 0,52 ms |

Comparación con variantes hermanas entrenadas con la misma demostración y partición:

| Modelo | Tamaño | Fichero | Latencia | Steering MAE | Mejor vuelta | Contactos con pared |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug (este modelo) | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

Para referencia, el demostrador "Good driver (sim)" logra una mejor vuelta de 13,60 s, 0 contactos con pared y un RMS de error transversal de 1,8 cm (frente a 7,1 cm de este modelo en bucle cerrado).

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en cualquier CPU, incluidos ordenadores de a bordo de recursos limitados (la latencia de 0,52 ms se midió en la máquina de entrenamiento, por ejemplo Colab; un ordenador de a bordo pequeño será más lento).
- Opciones de despliegue: carga directa con `huggingface_hub` y `skops.io` en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 0,52 ms por decisión en CPU; el bucle de simulación ejecuta la política a aproximadamente 17 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mejor vuelta / contactos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicar-il-linear-aug | 16 pesos | no aplica | 15,45 s / 6 | MIT | Hugging Face |
| minicar-il-mlp-tiny-aug | 82 pesos | no aplica | 14,00 s / 6 | MIT | Hugging Face |
| minicar-il-mlp-small-aug (este) | 434 pesos | no aplica | 13,90 s / 0 | MIT | Hugging Face |
| minicar-il-mlp-base-aug | 4.802 pesos | no aplica | 14,05 s / 2 | MIT | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | no aplica | 14,10 s / 3 | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | no aplica | 13,90 s / 0 | MIT | Hugging Face |

Todas las variantes comparten demostración, partición de datos y tarea; la diferencia está en la familia de modelo, el tamaño y la latencia. El modelo GBM iguala el mejor tiempo de vuelta y los cero contactos, pero con una latencia 11 veces mayor (5,98 ms) y un fichero 68 veces más grande.

## Limitaciones y advertencias

- Covariate shift: cuando el coche entra en estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en MLP sin augmentación.
- Evaluado únicamente en simulación: fuera de alcance conducir un coche real tal cual, otros circuitos o entornos con personas u obstáculos.
- Las métricas offline no bastan para elegir modelo: el autor lo señala explícitamente como advertencia clave; el rendimiento en bucle cerrado puede no correlacionar con el MAE offline.
- Error transversal en bucle cerrado de 7,1 cm frente a 1,8 cm del demostrador: la política se desvía más de la línea de referencia.
- El rosbag de la demostración no está publicado, lo que limita la reproducibilidad exacta del entrenamiento.
- Entrenamiento con una sola ejecución (semilla 0) y sin barrido de hiperparámetros: la varianza entre semillas no está caracterizada.
- Documentación y evaluación en inglés y japonés; el modelo no procesa texto, por lo que las etiquetas de idioma solo aplican a la documentación.
- Licencia MIT: permite uso comercial, pero el modelo está pensado como material didáctico y su uso en producción real no está validado.
- El formato skops requiere inspeccionar los tipos no confiables antes de cargar el fichero (`sio.get_untrusted_types`), tal como indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Variante linear: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Variante mlp-tiny: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Variante mlp-base: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Variante mlp-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Variante gradient boosting: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Ficha de datos: DATASHEET.md (referenciado en la model card del repositorio)
- Paper de referencia sobre conducción end-to-end (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Paper de referencia (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Paper de referencia (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Paper de referencia (arXiv:1803.09010): https://arxiv.org/abs/1803.09010
