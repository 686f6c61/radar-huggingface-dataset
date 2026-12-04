# mizuno0522/minicar-il-gbm-aug

## Resumen

minicar-il-gbm-aug es una política de conducción autónoma de escala reducida entrenada por imitación (behavior cloning) para un minicoche en el simulador jetracer_sim. Lo desarrolla el usuario mizuno0522 como material didáctico del laboratorio "Mini-car Imitation Lab" (AI Programming Lab 2026). No es un modelo de lenguaje: es un regresor tabular que mapea siete observaciones derivadas de la pose y el mapa del circuito a dos acciones de control (ángulo de dirección y velocidad objetivo).

El modelo emplea un ensamblado de árboles con HistGradientBoosting de scikit-learn, con hasta 200 árboles y dos salidas modeladas por separado. Con 24.400 nodos de árbol y un fichero de 3226 KB en formato skops, se sitúa como la variante más pesada de una familia de seis hermanos (lineal, cuatro MLP y este GBM) entrenados sobre la misma demostración y la misma partición, lo que permite comparar tamaño frente a rendimiento en bucle cerrado.

Su relevancia es metodológica: la model card insiste en que las métricas offline no bastan para elegir un modelo y que hay que evaluar en bucle cerrado. Este GBM logra el mejor tiempo de vuelta de la familia (13,90 s, igualado con MLP-small) y cero contactos con el muro, pero con un error de seguimiento lateral de 9,0 cm frente a los 1,8 cm del demostrador, y una latencia de 5,98 ms por decisión, muy superior a la de los MLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblado de árboles (HistGradientBoosting, scikit-learn) |
| Parámetros totales | 24.400 nodos de árbol (no aplica recuento de pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 7 observaciones) |
| Tipos de cuantización | no disponible (formato skops; no se documentan cuantizaciones) |
| Idiomas soportados | en, ja (documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops) |
| Entradas | 7 observaciones: error transversal, error de rumbo, velocidad y curvatura a +0,3/+0,6/+1,0/+1,5 m |
| Salidas | 2 acciones: ángulo de dirección [rad] y velocidad objetivo a 0,3 s [m/s] |
| Tamaño de fichero | 3226 KB |
| Latencia por decisión | 5,98 ms (CPU de la máquina de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de árboles de gradiente boosting implementado con HistGradientBoosting de scikit-learn, con hasta 200 árboles y dos salidas modeladas de forma independiente (dirección y velocidad). Las observaciones se estandarizan antes de la predicción. No hay componente neuronal ni atención: la entrada es un vector fijo de siete características calculadas a partir de la pose y el mapa del circuito, sin imágenes de cámara.

Los datos de entrenamiento provienen de una demostración del conductor "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05. El rosbag original contiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que se usan 819 muestras en movimiento (velocidad superior a 0,3 m/s). La partición reserva la vuelta 3 para validación, con 3871 muestras de entrenamiento y 266 de validación. Se aplica aumento por desplazamiento lateral (±6 y ±12 cm en lateral, ±8° en rumbo) etiquetado con un término correctivo de dirección. El entrenamiento tarda 1,76 s en CPU con semilla 0 en una única ejecución.

## Capacidades

- Regresión tabular de dos salidas: predice ángulo de dirección y velocidad objetivo a partir de siete observaciones de estado y mapa.
- Conducción autónoma en bucle cerrado dentro del simulador jetracer_sim, circuito M-05.
- Recuperación limitada de desviaciones gracias al aumento por desplazamiento lateral con etiquetas correctivas.
- Inferencia en CPU sin GPU, con latencia de 5,98 ms por decisión (aproximadamente 17 Hz en el bucle de simulación).
- Serialización segura mediante skops, con inspección previa de tipos no confiables antes de cargar.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Docencia de imitation learning: sirve como ejemplo ejecutable de behavior cloning con un pipeline mínimo (descarga, inspección de tipos skops, carga y predicción) para explicar el desajuste entre error offline y comportamiento en bucle cerrado.
- Comparación de tamaño de modelo: al compartir demostración y partición con cinco hermanos (lineal y cuatro MLP), permite analizar la relación entre capacidad, latencia y éxito en conducción real simulada.
- Estudio de covariate shift: la model card documenta explícitamente que el modelo puede no saber recuperarse cuando el coche entra en estados no visitados por el demostrador, lo que lo convierte en un caso de estudio controlado de este fenómeno.
- Prototipado rápido de políticas de control en robótica de bajo coste: al entrenar en 1,76 s en CPU y predecir en milisegundos, se puede iterar sobre representaciones de observaciones (curvaturas a distintas distancias) sin infraestructura de GPU.
- Referencia de línea base para un minicoche real: aunque el modelo no está validado fuera del simulador, su interfaz de siete observaciones y dos acciones es un punto de partida para comparar con políticas neuronales en la misma plataforma.
- Análisis de latencia en sistemas embebidos: con 5,98 ms por decisión en CPU de escritorio, sirve para estimar el presupuesto de cómputo necesario en una placa a bordo antes de desplegar un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Métrica | Este modelo | Demostrador |
|---|---|---|
| MAE de dirección, vuelta reservada, offline [°] | 1,026 | no disponible |
| MAE de velocidad objetivo, vuelta reservada, offline [m/s] | 0,01 | no disponible |
| Mejor vuelta, simulación en bucle cerrado, hasta 3 vueltas [s] | 13,90 | 13,60 |
| Vueltas completadas, bucle cerrado | 3 | 2 |
| Contactos con el muro, bucle cerrado | 0 | 0 |
| RMS de error transversal, bucle cerrado [cm] | 9,0 | 1,8 |
| Latencia por decisión [ms] | 5,98 | no disponible |

Comparación con los modelos hermanos de la misma familia (misma demostración y partición):

| Modelo | Tamaño | Fichero | Latencia | MAE dirección | Mejor vuelta | Contactos |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| GBM + aug (este) | 24.400 nodos | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU (scikit-learn y skops).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el fichero ocupa 3226 KB y el modelo se carga en memoria principal sin problemas.
- Opciones de despliegue: skops con huggingface_hub para descarga y carga; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia: 5,98 ms por decisión en la CPU de la máquina de entrenamiento (por ejemplo, Colab); la model card advierte de que un ordenador de a bordo pequeño será más lento.
- Throughput en simulación: el bucle de control corre a aproximadamente 17 Hz con este modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Latencia | MAE dirección | Mejor vuelta | Contactos | Licencia |
|---|---|---|---|---|---|---|---|
| minicar-il-gbm-aug | GBM (árboles) | 24.400 nodos, 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 | MIT |
| minicar-il-mlp-small-aug | MLP | 434 pesos, 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 | MIT |
| minicar-il-mlp-large-aug | MLP | 134.146 pesos, 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 | MIT |
| minicar-il-linear-aug | Regresión lineal | 16 pesos, 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 | MIT |

Frente a los MLP, el GBM iguala el mejor tiempo de vuelta y logra cero contactos, pero paga un coste de latencia de un orden de magnitud y un fichero mucho mayor. MLP-small ofrece el mismo tiempo de vuelta con 0,52 ms de latencia y 47 KB, lo que lo convierte en la alternativa más eficiente de la familia para el mismo resultado en bucle cerrado.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva hacia estados que el demostrador nunca visitó, la política puede no saber recuperarse; la model card lo señala como el riesgo central del behavior cloning.
- Error de seguimiento lateral elevado en bucle cerrado (9,0 cm de RMS frente a 1,8 cm del demostrador), pese al buen tiempo de vuelta.
- Validación exclusivamente en simulación: no está evaluado en un coche real, en otros circuitos ni en entornos con personas u obstáculos; su uso fuera de ese alcance queda explícitamente desaconsejado.
- Entrenamiento con una sola ejecución y semilla 0, sin análisis de varianza entre semillas.
- El rosbag de demostración no está publicado, lo que limita la reproducibilidad exacta del entrenamiento.
- Latencia alta para un modelo de este tamaño (5,98 ms), que puede reducir la frecuencia de control en hardware embebido.
- Al cargar el fichero skops es necesario inspeccionar antes los tipos no confiables con sio.get_untrusted_types, tal como indica la model card.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para conducción real y su uso en producción fuera del simulador no está respaldado por ninguna evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Modelo hermano lineal: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-small: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano MLP-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Ficha de datos del modelo (DATASHEET.md, referenciada en la model card): https://huggingface.co/mizuno0522/minicar-il-gbm-aug/blob/main/DATASHEET.md
- Paper de referencia sobre conducción autónoma con redes (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Paper de referencia sobre comportamiento de conductores (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Paper de referencia sobre modelos de comportamiento (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Paper de referencia sobre documentación de datasets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010
