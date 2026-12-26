# Dexverse-CSI/DexJoCo-X_single_XL-VLA_smolvla_held-out

## Resumen

DexJoCo-X_single_XL-VLA_smolvla_held-out es un checkpoint de política de visión-lenguaje-acción (VLA) orientado a manipulación diestra robótica, publicado por Dexverse-CSI como parte del proyecto DexJoCo-X. El modelo se construye sobre la arquitectura SmolVLA y se ha entrenado para el brazo único de DexJoCo-X, con el objetivo de evaluar la generalización composicional: el sistema se entrena en 18 celdas de la matriz (tarea, mano) y se mide en tres celdas retenidas (*hammer_nail* con XHand, *pick_bucket* con Allegro y *single_hand_hanoi* con Wuji).

El resultado es negativo y por eso resulta relevante: en las tres celdas retenidas la tasa de éxito es de 0/150 (0,0 %), mientras que en las 18 celdas de entrenamiento se alcanza 487/900 (54,1 %) con 50 episodios por celda. Es decir, el modelo memoriza parcialmente combinaciones vistas pero no generaliza a nuevas combinaciones de tarea y efectuador, lo que convierte este checkpoint en un artefacto de referencia para estudiar el fallo de generalización composicional en políticas VLA.

El checkpoint se distribuye en formato safetensors (0,9 GB en el repo), con 450.060.582 parámetros, y sigue la convención de checkpoints `pretrained_model` de LeRobot. No se especifican licencia ni idiomas en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política VLA basada en SmolVLA (no se detalla la arquitectura interna) |
| Parámetros totales | 450.060.582 |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El checkpoint se presenta como una política VLA sobre SmolVLA aplicada a un brazo único de DexJoCo-X. El material distribuido no detalla la arquitectura interna (número de capas, dimensión del encoder visual, ventana de observación ni frecuencia de control). El espacio de acciones corresponde al del modelo *DexJoCo-X_XL-VLA_space_single_right_held-out*, con un directorio `normalization/` que contiene normalización de tarea, escala de muñeca (*wrist scale*) y estadísticas latentes.

El entrenamiento siguió un esquema de generalización composicional: 18 celdas (tarea, mano) en el conjunto de entrenamiento frente a tres celdas retenidas, con 50 episodios por celda en evaluación. Los datos disponibles no indican el número de tokens, la composición del dataset, el uso de RLHF/DPO ni intervenciones técnicas adicionales. Los resultados registrados en `eval/metrics.json` muestran 487/900 (54,1 %) en las celdas entrenadas y 0/150 (0,0 %) en las retenidas.

## Capacidades

- Generación de acciones de manipulación robótica condicionada por visión y lenguaje, dentro del entorno DexJoCo-X de brazo único.
- Manipulación diestra: el espacio de acciones asocia cada tarea a un efecto terminal concreto (XHand, Allegro, Wuji).
- Ejecución de tareas de las 18 celdas entrenadas, con una tasa de éxito agregada del 54,1 %.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión, audio o modo de pensamiento más allá de las necesarias para una política VLA.
- Evaluación sistemática por celdas mediante el archivo `eval/metrics.json`.

## Casos de uso

- Estudio de generalización composicional en robótica: el checkpoint sirve como línea base experimental para medir cuánto falla SmolVLA al transferir combinaciones de tarea y mano no vistas. Su tasa de 0 % en celdas retenidas es el dato de referencia.
- Auditoría de políticas VLA antes de despliegue: usar el reparto 54,1 % entrenadas frente a 0 % retenidas para calibrar qué métricas de validación in-distribution ocultan fallos de transferencia.
- Reentrenamiento y ablación: partir del checkpoint (450 M de parámetros, safetensors) para añadir las celdas retenidas o técnicas de aumento de diversidad y comparar de forma directa con la métrica publicada.
- Reproducción de experimentos con LeRobot: al seguir la convención `pretrained_model` con `settings.json`, `normalization/` y `eval/metrics.json`, se integra en pipelines de evaluación de LeRobot sin conversión de formato.
- Diseño de protocolos de evaluación de manipulación diestra: el fichero `eval/metrics.json` con 50 episodios por celda proporciona una estructura reutilizable para comparar efectos terminales distintos.
- Investigación sobre transferencia entre efectuadores: las celdas retenidas cubren tres manos (XHand, Allegro, Wuji), lo que permite analizar si el fallo depende del tipo de mano o de la tarea.

## Benchmarks y rendimiento

| Conjunto | Celdas | Episodios | Tasa de éxito |
|---|---|---|---|
| Celdas retenidas | 3 (*hammer_nail*:XHand, *pick_bucket*:Allegro, *single_hand_hanoi*:Wuji) | 150 | 0,0 % (0/150) |
| Celdas entrenadas | 18 | 900 | 54,1 % (487/900) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se documentan configuraciones de inferencia. A partir de los 450.060.582 parámetros, una inferencia en fp32 rondaría 1,8 GB de pesos y en fp16/bf16 unos 0,9 GB, sin contar el encoder visual ni el búfer de observaciones.
- GPU recomendadas: no disponible.
- Consumer GPU: no disponible; no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: formato LeRobot `pretrained_model` con `settings.json`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_XL-VLA_smolvla_held-out | 450.060.582 | No disponible | 0,0 % retenidas; 54,1 % entrenadas | No disponible | Hugging Face (26 descargas) |
| SmolVLA | No disponible | No disponible | No disponible | No disponible | Base arquitectónica citada por el autor |
| Otros modelos VLA de manipulación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Fallo total de generalización composicional: 0/150 en las tres celdas retenidas, por lo que el modelo no debe usarse para combinaciones de tarea y mano no incluidas en las 18 celdas de entrenamiento.
- Rendimiento limitado incluso in-distribution: 54,1 % de éxito en las celdas vistas implica que casi la mitad de los episodios fallan.
- Alcance restringido: entrenado solo para brazos únicos y el espacio de acciones declarado; no se documenta soporte bimanual ni de otros entornos.
- Licencia no disponible: la ausencia de licencia explícita impide determinar las condiciones de uso comercial; debe tratarse como uso sujeto a consulta con el autor.
- Idiomas no disponibles en los metadatos; no se especifica comportamiento multilingüe de las instrucciones.
- No se documentan sesgos, riesgo de alucinación en texto ni limitaciones de contexto, ya que el modelo no se publicita como generador de texto.
- El checkpoint depende del espacio de acciones externo *DexJoCo-X_XL-VLA_space_single_right_held-out* y de los ficheros de `normalization/`; usar pesos sin esos artefactos invalida la evaluación.
- No se han replicado externamente las métricas: los datos proceden exclusivamente de `eval/metrics.json` publicado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_XL-VLA_smolvla_held-out
- Espacio de acciones referenciado: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_single_right_held-out
- Repositorio y papers adicionales: no disponible
