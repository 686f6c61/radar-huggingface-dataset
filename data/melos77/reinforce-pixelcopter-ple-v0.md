# melos77/Reinforce-Pixelcopter-PLE-v0

## Resumen

Reinforce-Pixelcopter-PLE-v0 es un agente de aprendizaje por refuerzo entrenado desde cero con el algoritmo REINFORCE en PyTorch para resolver el entorno Pixelcopter-PLE-v0, un juego de arcade de la familia Pygame Learning Environment. Lo publica el usuario melos77 en Hugging Face como parte de la Unidad 4 del curso Deep RL de Hugging Face, con una implementación propia del algoritmo y del preprocesado de observaciones.

El modelo no es un modelo de lenguaje: es una red neuronal pequeña (MLP de 7 entradas, dos capas ocultas de 64 unidades y 2 salidas) que produce una política de dos acciones (subir o no hacer nada) a partir de un vector de siete características derivadas del estado del juego. Su relevancia es educativa y experimental: muestra cómo el diseño de las características de entrada puede desbloquear el aprendizaje cuando las observaciones crudas del entorno provocan estancamiento.

El autor reporta una recompensa media de 106.13 +/- 60.62 sobre 100 cuevas fijas con un límite de 1.000 movimientos por intento, y de 184.30 +/- 218.00 con un límite de 10.000 movimientos. El repositorio tiene un tamaño de 0.0 GB y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa): Linear(7, 64), ReLU, Linear(64, 64), ReLU, Linear(64, 2) |
| Parametros totales | no disponible (calculable a partir de las capas: 7*64+64 + 64*64+64 + 64*2+2 = 4.738 aproximadamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el entorno no tiene ventana de contexto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `model.pt`, sin variantes GGUF u otras) |
| Idiomas soportados | no aplica (agente de control, no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch) |

## Arquitectura y entrenamiento

La política es una red fully connected de tres capas lineales con activación ReLU entre ellas. Recibe siete características numéricas derivadas del estado del juego y emite dos logits correspondientes a las acciones "subir" (salida 0) y "no hacer nada" (salida 1). El preprocesado de observaciones aplica una función `near(x) = clip(x, -12, 12) / 4` y combina la posición vertical del jugador normalizada (`(player_y - 24) / 8`), la velocidad vertical escalada (`player_vel * 2`), las distancias al techo y al suelo cercanas, la distancia al siguiente obstáculo limitada a 40 y escalada por 12, y la diferencia y el valor absoluto de la diferencia entre el techo del bloque siguiente y la posición del jugador, ambos con la función `near` o escalados por 4.

El entrenamiento emplea REINFORCE implementado desde cero en PyTorch con línea base (baseline) para reducir la varianza del gradiente. Los hiperparámetros reportados son: 3.000.000 de pasos, tasa de aprendizaje 0.003, factor de descuento gamma 0.95, 64 unidades ocultas, 16 episodios por actualización y bonus de entropía 0.0. La innovación destacable que el autor señala es el uso de diferencias relativas entre el jugador y el obstáculo en lugar de las siete cifras crudas del entorno: con las observaciones originales el entrenamiento se quedaba estancado en torno a 20 puntos con cualquier configuración probada.

## Capacidades

- Control de política en el entorno Pixelcopter-PLE-v0: selecciona entre dos acciones discretas a partir de siete características numéricas.
- Política determinista en evaluación: el autor indica que en la prueba se toma siempre el movimiento más probable.
- Aprendizaje por refuerzo con REINFORCE y línea base, implementado desde cero en PyTorch.
- Preprocesado de características propio (normalización, recorte con `clip` y diferencias relativas jugador-obstáculo).
- No soporta tool calling, function calling, agentes multimodales ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión, de audio ni modo de pensamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo reproducible de REINFORCE en un entorno discreto y de bajo coste computacional, pensado para la Unidad 4 del curso Deep RL de Hugging Face.
- Ingeniería de características en RL: permite estudiar el impacto de transformar observaciones crudas en diferencias relativas, comparando el estancamiento en 20 puntos con la mejora obtenida al usar distancias normalizadas.
- Pruebas de integración con Gymnasium/PLE: el checkpoint `model.pt` se puede cargar para validar pipelines de evaluación sobre Pixelcopter-PLE-v0 con límites de pasos configurables (1.000 o 10.000 movimientos).
- Benchmark de referencia para variantes de REINFORCE: la recompensa media reportada (106.13 +/- 60.62 con límite de 1.000 movimientos) sirve como línea base al probar cambios como bonus de entropía, tamaño de capa o número de episodios por actualización.
- Estudio de varianza en entornos con colisiones casi aleatorias: el autor documenta que un piloto con conocimiento completo de la cueva colisionaba aproximadamente cada 2.200 movimientos, lo que convierte este entorno en un caso útil para analizar la dispersión de recompensas con límites largos.
- Prototipado de agentes ligeros en entornos 2D de arcade: la red de 4.738 parámetros aproximadamente puede ejecutarse en CPU sin GPU, útil para experimentos rápidos de hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Entorno | Metrica | Valor | Configuracion |
|---|---|---|---|
| Pixelcopter-PLE-v0 | mean_reward | 106.13 +/- 60.62 | 100 cuevas fijas, máximo 1.000 movimientos, acción más probable |
| Pixelcopter-PLE-v0 | mean_reward | 184.30 +/- 218.00 | 100 cuevas fijas, máximo 10.000 movimientos, acción más probable |

Hiperparámetros de entrenamiento reportados:

| Ajuste | Valor |
|---|---|
| steps | 3.000.000 |
| learning_rate | 0.003 |
| gamma | 0.95 |
| hidden_units | 64 |
| episodes_per_update | 16 |
| entropy_bonus | 0.0 |
| baseline | sí |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros agentes (por ejemplo, PPO o A2C) en el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; la red tiene del orden de 4.738 parámetros y el checkpoint está en `model.pt`, por lo que cabe en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; ejecución en CPU es suficiente para inferencia y para experimentos de entrenamiento de corta duración.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en entornos sin GPU.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`torch.load`) en un bucle de evaluación con Gymnasium/PLE; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño de la red se espera una inferencia de microsegundos a milisegundos por paso en CPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reinforce-Pixelcopter-PLE-v0 (este) | MLP 7-64-64-2, REINFORCE | no disponible (aprox. 4.738) | Pixelcopter-PLE-v0 | no disponible | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ámbito muy restringido: el agente solo funciona en Pixelcopter-PLE-v0 y depende por completo del preprocesado de siete características descrito en la model card; cambiar el vector de entrada invalida la política.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso fuera del ámbito educativo.
- Resultados no verificados: la métrica `mean_reward` figura con `verified: false` en el model-index, y procede de la model card del autor.
- Alta varianza: la desviación típica reportada es 60.62 sobre una media de 106.13 con límite de 1.000 movimientos, y 218.00 sobre 184.30 con límite de 10.000; la recompensa depende fuertemente del límite de pasos y del conjunto de cuevas.
- Sesgo del conjunto de evaluación: los resultados se miden sobre 100 cuevas fijas, no sobre una distribución aleatoria de episodios, por lo que pueden no generalizar a cuevas no vistas.
- Entorno con colisiones casi aleatorias: el autor señala que incluso un piloto con conocimiento completo de la cueva colisionaba aproximadamente cada 2.200 movimientos, lo que limita el techo práctico de la métrica.
- Sin datos de idioma, cuantización ni despliegue en servidores de inferencia; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Repositorio sin descargas ni likes en el momento de la consulta; el tamaño reportado de 0.0 GB sugiere que los pesos pueden no estar presentes o que el cálculo de tamaño es aproximado, por lo que conviene verificar el contenido del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melos77/Reinforce-Pixelcopter-PLE-v0
- Curso Deep RL de Hugging Face (referenciado en la model card como Unit 4 del Deep RL course): no se proporciona URL en la información disponible
- Entorno Pixelcopter-PLE-v0 (Pygame Learning Environment): no se proporciona URL en la información disponible
