# cnpcshangbo/agent-arcade-classic-baselines

## Resumen
`agent-arcade-classic-baselines` es un repositorio de Hugging Face publicado por `cnpcshangbo` que contiene dos políticas pequeñas de behavior cloning (imitación) para un juego arcade de tres carriles: una MLP de sensores y una CNN de frames. El entorno es un simulador incluido en el propio repositorio, en el que el agente controla una nave entre tres carriles para recoger monedas (+10) y esquivar peligros (-12).

Ambos modelos se entrenan imitando al mismo profesor basado en reglas (`expert_v2`) sobre 2.400 filas etiquetadas generadas por el simulador, sin datos externos. Se publican como punto de partida "clásico" para comparar contra políticas modernas tipo VLA: en el mismo juego, una SmolVLA afinada durante 20.000 pasos con 108.000 frames obtiene 241,1 puntos y el profesor 250,0.

El interés del recurso es metodológico: documenta con detalle un bug de augmentation (flip vertical en lugar de horizontal en la CNN), el efecto que tuvo en el rendimiento y la diferencia entre accuracy de decisiones y puntuación en bucle cerrado. Todo el entrenamiento cabe en CPU en menos de dos minutos combinados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas de salida (modelo de sensores) y CNN convolucional con dos bloques conv+pool más cabeza fully connected |
| Parametros totales | 4.675 (MLP) / 152.803 (CNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la CNN procesa frames de 3x48x24 y la MLP 4 valores de sensores) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión estándar) |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mlp_sensor_2400.safetensors`, `cnn_frame_2400.safetensors`) |

## Arquitectura y entrenamiento
La MLP (`mlp_sensor_2400.safetensors`) recibe cuatro valores normalizados de sensores: offset de carril y distancia al peligro más cercano, y offset de carril y distancia a la moneda más cercana. Se entrenó sobre 2.400 filas balanceadas por clase (800 LEFT, 800 STAY, 800 RIGHT) durante 60 épocas con Adam, learning rate 3e-3 y batch size 64.

La CNN (`cnn_frame_2400.safetensors`) recibe un frame cenital de 3x48x24 con un canal para monedas, otro para peligros y otro para la nave. Se entrenó con las mismas 2.400 filas renderizadas como frames, duplicadas a 4.800 muestras mediante una augmentation de flip izquierda/derecha exacta (mirror de carriles con intercambio de LEFT y RIGHT), durante 25 épocas con Adam, learning rate 1e-3 y batch size 64. El entrenamiento es por behavior cloning supervisado: no hay RLHF ni DPO.

La model card documenta una corrección relevante: la primera versión de la CNN (diciembre de 2026) usaba `frames[:, :, ::-1]` sobre un tensor `(N, 3, 48, 24)`, lo que invertía filas (frame boca abajo) en lugar de columnas, y además dejaba el desplazamiento de un carril sin corregir. Al corregirlo a `frames[:, :, :, ::-1]` junto con el roll de una columna, la accuracy pasa de 0,928 a 0,945 y la puntuación de 212,0 a 239,6 en los mismos seeds de test. Los pesos publicados son un reentrenamiento con seed fijada (seed 0).

## Capacidades
- Control de un agente en un juego arcade de tres carriles mediante política de imitación (LEFT, STAY, RIGHT).
- Percepción basada en estado numérico (MLP de sensores) o en imagen cenital de baja resolución 3x48x24 (CNN).
- Generalización a seeds no vistas del simulador: ambos modelos sobreviven los 10 seeds de test no vistos.
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No hay modo de "pensamiento" ni etiquetas think; la salida es una acción discreta por paso.

## Casos de uso
- Baseline de behavior cloning en investigación de imitación: sirve como referencia mínima reproducible (2.400 muestras, entrenamiento en CPU en segundos) frente a políticas a escala VLA como SmolVLA.
- Validación de pipelines de recolección y etiquetado: el repositorio incluye el simulador y demuestra cómo generar 2.400 filas etiquetadas por un profesor de reglas y verificar su composición por clase.
- Auditoría de augmentations: el caso del flip invertido se puede usar como ejemplo de test de regresión para fusión de datos (comprobar que el flip izquierda/derecha coincide con un re-render espejado).
- Selección de métricas en aprendizaje por imitación: ilustra por qué la accuracy sobre trayectorias del profesor no se traslada a la puntuación en bucle cerrado (MLP 0,888 con 240,2 puntos frente a CNN 0,945 con 239,6).
- Educación y docencia sobre learning from demonstrations: los dos modelos permiten comparar representaciones (estado numérico frente a píxeles) con coste de entrenamiento de segundos.
- Análisis de sensibilidad a seeds: el repositorio reporta desviaciones estándar poblacionales de puntuación de 28,9 (MLP) y 30,7 (CNN), útiles para dimensionar experimentos con réplicas.

## Benchmarks y rendimiento

Los datos vienen de la model card. La accuracy se mide sobre 600 acciones etiquetadas por el profesor de 20 seeds de test con mezcla natural (33 LEFT, 535 STAY, 32 RIGHT). La puntuación es el score del juego en bucle cerrado promediado sobre los 10 primeros seeds de test, 300 pasos cada uno. La segunda columna de puntuación usa los 10 primeros seeds del conjunto de entrenamiento.

| Modelo | Accuracy | Score, seeds no vistos | Score, seeds de entrenamiento |
|---|---|---|---|
| Profesor `expert_v2` | 1,000 (por construcción) | 250,0 | 229,0 |
| SmolVLA, 20k pasos (registrado 2026-11-26, no reejecutado) | 0,950 | 241,1 | no registrado |
| k-NN k=9, 240 filas, 1 seed (referencia) | 0,870 | 235,4 | 195,4 |
| MLP de sensores, reentrenamiento de este repo | 0,888 | 240,2 | 209,6 |
| MLP de sensores, ejecución de diciembre | 0,892 | 236,6 | 197,7 |
| CNN pequeña, reentrenamiento con flip corregido | 0,945 | 239,6 | 208,8 |
| CNN pequeña, ejecución de diciembre con bug de flip | 0,928 | 212,0 | 166,2 |

Accuracy por clase del reentrenamiento: MLP LEFT 0,970, STAY 0,892, RIGHT 0,750; CNN LEFT 0,939, STAY 0,942, RIGHT 1,000. Desviación estándar poblacional del score sobre seeds no vistos: MLP 28,9, CNN 30,7, k-NN 30,3. La CNN con bug murió pronto en el seed de test 547 (36 puntos frente a 226 del profesor); la corregida consigue 204 en ese seed.

## Requisitos de hardware
- Inferencia: ambos modelos son diminutos (4.675 y 152.803 parámetros); caben en cualquier GPU consumer y en CPU sin problema. La VRAM necesaria es inferior a 100 MB en el caso de la CNN.
- Entrenamiento: la ejecución de diciembre tardó unos 6 s (MLP) y 81 s (CNN) en una CPU de 4 núcleos; el reentrenamiento tardó 0,5 s y 6,8 s en una estación de 24 núcleos con 4 hilos de torch.
- GPU recomendadas: no se requiere GPU; no hay datos de latencia o throughput con GPU.
- Despliegue: carga directa en PyTorch (`library_name: pytorch`); no se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: el repositorio no reporta medidas de inferencia por paso; solo tiempos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Accuracy | Score (seeds no vistos) | Datos | Licencia |
|---|---|---|---|---|---|---|
| MLP de sensores (este repo) | 4.675 | 4 sensores normalizados | 0,888 | 240,2 | 2.400 filas | Apache 2.0 |
| CNN de frames (este repo) | 152.803 | Frame 3x48x24 | 0,945 | 239,6 | 2.400 filas (4.800 con flip) | Apache 2.0 |
| k-NN k=9 (referencia en la model card) | No aplica | Estado | 0,870 | 235,4 | 240 filas, 1 seed | No disponible |
| SmolVLA, 20k pasos (referencia en la model card) | No disponible | Frames | 0,950 | 241,1 | 108.000 frames | No disponible |
| Profesor `expert_v2` | Basado en reglas | Estado/frame | 1,000 | 250,0 | Reglas | No disponible |

## Limitaciones y advertencias
- Dominio muy restringido: un único juego de tres carriles; no hay soporte para otras tareas ni para lenguaje natural.
- Accuracy frente a score: los modelos pueden acertar decisiones aisladas sobre trayectorias del profesor y fallar en bucle cerrado cuando un error temprano lleva a estados no visitados. Un MLP entrenado con 240 filas naturales alcanzó 0,923 de accuracy pero solo 155 puntos y no se publicó.
- Desbalance de clases: el conjunto de test natural tiene 89 % de STAY; por eso se publican las métricas por clase. El RIGHT del MLP es débil (0,750).
- Ruido de seeds elevado: desviaciones estándar de 29-31 puntos en el score; comparaciones con diferencias de 1-2 puntos (240,2 frente a 239,6) no son concluyentes.
- Historial de bug: la primera versión de la CNN tenía el flip vertical, lo que degradaba el score a 212,0; cualquier comparación contra resultados de diciembre debe usar los pesos reentrenados.
- La columna de score sobre seeds de entrenamiento no es una prueba de memorización: el seed 101 es el único que se usó literalmente en entrenamiento.
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas, pero el modelo no está pensado para producción en tareas reales; su alcance es de benchmark educativo.

## Enlaces
- Hugging Face: https://huggingface.co/cnpcshangbo/agent-arcade-classic-baselines
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada; los datos se limitan a la model card del repositorio anterior.
