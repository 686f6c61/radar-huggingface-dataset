# jordykieto/carla-imitation-learning

## Resumen

Carla imitation learning es una política de conducción autónoma compacta entrenada mediante clonación de comportamiento (behavioral cloning) sobre demostraciones del piloto automático de CARLA, el simulador de conducción urbana. La desarrolla Jordy Kieto y se publica como un modelo multimodal que combina cámara RGB, LiDAR en vista cenital (BEV), telemetría y waypoints de ruta para producir directamente las tres señales de control del vehículo: acelerador, freno y dirección. El modelo tiene 1.358.211 parámetros y opera a 20 Hz en modo síncrono de CARLA 0.9.16.

No es un modelo de lenguaje: es un policy network de robótica y conducción autónoma, implementado en Keras y exportado también a ONNX. Su relevancia radica en que ejemplifica un pipeline completo de aprendizaje por imitación de extremo a extremo en un simulador, con datos, código, paper y demo publicados de forma abierta. Está pensado para investigación en conducción autónoma y como referencia reproducible de clonación de comportamiento multimodal.

La arquitectura usa codificadores CNN y MLP por paso temporal y dos bloques Transformer sobre la dimensión temporal, procesando pilas de 5 fotogramas. Se entrenó con 236.882 ventanas (aproximadamente 3,3 horas) procedentes de 448 grabaciones del piloto automático en los mapas Town01 y Town02.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificadores CNN/MLP por paso temporal + 2 bloques Transformer sobre el tiempo |
| Parámetros totales | 1.358.211 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 5 fotogramas de historia (pilas de 5 pasos temporales) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de control de conducción, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Keras (`policy.keras`) y ONNX (`policy.onnx`) |
| Entradas | `vision (5,96,96,3)` RGB/255, `lidar (5,64,64,1)` BEV, `telemetry (5,5)`, `waypoints (5,25,3)` |
| Salida | `controls (3,)` = acelerador [0,1], freno [0,1], dirección [-1,1] |
| Frecuencia de control | 20 Hz (CARLA modo síncrono) |
| Datos de entrenamiento | 236.882 ventanas (~3,3 h), 448 grabaciones en Town01/Town02 |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es una red neuronal multimodal con codificadores independientes por modalidad y por paso temporal: una CNN para la imagen RGB de 96x96, una CNN para el histograma LiDAR en BEV de 64x64, un MLP para la telemetría de 5 dimensiones y otro para los waypoints de 25x3. Las representaciones resultantes se combinan y pasan por dos bloques Transformer que modelan la dependencia temporal a lo largo de los 5 fotogramas de historia. La cabeza de salida produce un vector de 3 valores continuos correspondientes a acelerador, freno y dirección.

El entrenamiento es clonación de comportamiento supervisada sobre demostraciones del piloto automático de CARLA: 236.882 ventanas temporales extraídas de 448 grabaciones en los mapas Town01 y Town02, con un total aproximado de 3,3 horas de conducción. No se menciona uso de RLHF, DPO ni refuerzo por recompensa. La validación empleada es un hold-out temporal dentro de las propias grabaciones de entrenamiento, no rutas ni mapas no vistos. Los waypoints de ruta provienen de información privilegiada del mapa HD del simulador.

## Capacidades

- Conducción autónoma de extremo a extremo en CARLA 0.9.16, generando acelerador, freno y dirección a 20 Hz.
- Fusión multimodal de cámara RGB, LiDAR en BEV, telemetría y waypoints de ruta.
- Modelado temporal de corto alcance mediante 2 bloques Transformer sobre pilas de 5 fotogramas.
- Inferencia en tiempo real por su reducido tamaño (1,36 M de parámetros) y su exportación a ONNX.
- Ejecución closed-loop dentro del simulador mediante el script `drive.py` del repositorio.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en clonación de comportamiento: sirve como referencia reproducible de un policy network multimodal completo, con datos, código y paper, para comparar variantes de arquitectura o de fusión sensorial.
- Desarrollo de pipelines de conducción de extremo a extremo en simulador: el modelo demuestra cómo mapear observaciones multimodales a controles continuos a 20 Hz, útil como base para experimentos en CARLA.
- Benchmark de fusión sensorial: al incluir cámaras, LiDAR, telemetría y waypoints por separado, permite ablaciones para medir la contribución de cada modalidad en el rendimiento de conducción.
- Despliegue ligero en entornos embebidos: con 1,36 M de parámetros y exportación ONNX, es adecuado para probar inferencia de baja latencia en hardware modesto o en el bucle del simulador.
- Docencia y formación en aprendizaje por imitación: el pipeline completo (recolección de demos, entrenamiento, evaluación closed-loop) es un caso didáctico realista.
- Prototipado de controladores de vehículo en simulación: puede integrarse en entornos de prueba de planificación y control para generar trayectorias base antes de sustituir el controlador por uno basado en reglas u optimización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de rendimiento de conducción (como éxito de ruta, colisiones o desviación lateral) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamaño de 1,36 M de parámetros y las entradas de baja resolución (imágenes de 96x96 y LiDAR de 64x64).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; también puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU consumer: sí, con amplio margen, e incluso en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (ejemplo oficial en la model card), Keras/TensorFlow para cargar `policy.keras`, y el script `drive.py` del repositorio para ejecución dentro de CARLA 0.9.16.
- Latencia y throughput: no disponibles de forma explícita; el modelo está diseñado para operar a la frecuencia de control de 20 Hz del modo síncrono de CARLA.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de conducción autónoma comparables con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La validación es un hold-out temporal dentro de las propias grabaciones de entrenamiento, no rutas ni mapas no vistos; el rendimiento en generalización no está demostrado.
- Los waypoints de ruta provienen de información privilegiada del mapa HD del simulador, lo que limita su traslado a entornos reales sin esa información.
- Las demostraciones no incluyen otros vehículos ni peatones, por lo que el modelo no ha aprendido a interactuar con tráfico dinámico.
- Entrenado únicamente en los mapas Town01 y Town02 de CARLA; no se ha evaluado en otros mapas o escenarios.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Riesgo de sobreajuste a las trayectorias del piloto automático y de comportamiento frágil ante distribuciones de observación distintas de las de entrenamiento.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento simbólico.
- El paper incluye una auditoría de afirmaciones (`paper/CLAIMS.md`) que distingue lo medido de lo observado; conviene consultarla antes de extraer conclusiones de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordykieto/carla-imitation-learning
- Dataset de demostraciones: https://huggingface.co/datasets/jordykieto/carla-driving-demos
- Paper (arXiv 2609.17757): https://arxiv.org/abs/2609.17757
- Repositorio de código: https://github.com/JordyKieto/carla-imitation-learning
- Demo en YouTube: https://youtu.be/rr_uS4bf0B4
- Página de investigación del autor: https://jordykieto.tech/research
