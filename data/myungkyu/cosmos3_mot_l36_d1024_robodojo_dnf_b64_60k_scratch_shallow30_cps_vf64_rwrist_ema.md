# Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rwrist_ema

## Resumen

Cosmos3-Nano es un modelo de mundo en vídeo (video world model) desarrollado por NVIDIA dentro del ecosistema Cosmos, orientado a robótica y control de robots. Este repositorio concreto, publicado por el usuario Myungkyu, contiene un ajuste fino (fine-tuning) de Cosmos3-Nano sobre el simulador RoboDojo Sim, con una política de acción externa implementada como un DiT (Diffusion Transformer) adicional. El resultado es una política de acción (action policy) que combina generación de vídeo con predicción de acciones para control robótico en bucle cerrado.

La innovación principal del modelo reside en su esquema de condicionamiento unidireccional vídeo-a-acción: el ruido de la acción se muestrea de forma independiente al del vídeo, y la predicción de acciones se realiza sobre una pasada de vídeo puramente de ruido y sin gradiente. Esto desacopla los horarios de ruido de ambos componentes y permite un control más estable en bucle cerrado.

El repositorio pesa 32,9 GB e incluye pesos en bf16 almacenados como checkpoint de torch.distributed (DCP), junto con el archivo de configuración de entrenamiento. El modelo está pensado para su uso a través del servidor de políticas de acción del framework Cosmos, no como un modelo de lenguaje convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano (video world model) con DiT de acción externo; condicionamiento vídeo-a-acción unidireccional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP), bf16, claves `net.*` |
| Tamano del repositorio | 32,9 GB |
| Dataset de entrenamiento | RoboDojo Sim (LeRobot v3.0) |
| Checkpoint | EMA (net_ema) del checkpoint final de entrenamiento, sin estado del optimizador |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Nano, un modelo de mundo en vídeo de la familia Cosmos de NVIDIA, al que se le acopla un DiT de acción externo para producir políticas de control robótico. La configuración de entrenamiento indica una profundidad de 36 capas y una dimensión de 1024 (l36_d1024), con un tamaño de batch de 64 y 60 000 pasos de entrenamiento (b64_60k), partiendo de un entrenamiento desde cero (scratch) con un esquema de capas superficiales (shallow30) y un factor de visión de 64 (vf64). El sufijo rwrist sugiere el uso de una cámara de muñeca (wrist) en la observación.

La innovación técnica clave es el desacoplamiento de los horarios de ruido: el ruido de la acción se muestrea de forma independiente al del vídeo, y la predicción de acciones se calcula sobre una pasada de vídeo puramente de ruido y sin gradiente. Este condicionamiento unidireccional vídeo-a-acción permite que el modelo de vídeo actúe como representación del estado del mundo mientras el DiT de acción genera las acciones de control. El modelo se entrena sobre el simulador RoboDojo Sim en formato LeRobot v3.0, y los pesos publicados son los pesos EMA del checkpoint final, convertidos a bf16.

## Capacidades

- Generación de vídeo como modelo de mundo para simulación y predicción de estados futuros.
- Predicción de acciones de robot (action policy) para control en bucle cerrado.
- Condicionamiento vídeo-a-acción con horarios de ruido desacoplados.
- Integración con el servidor de políticas de acción del framework Cosmos.
- Entrenamiento sobre datos de simulación robótica (RoboDojo Sim, LeRobot v3.0).
- Uso de observaciones con cámara de muñeca (wrist) según el sufijo del nombre.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo predice acciones a partir de observaciones visuales y las ejecuta en bucle cerrado sobre el simulador RoboDojo Sim, aprovechando el condicionamiento vídeo-a-acción para mantener coherencia entre el estado visual y la acción.
- Investigación en modelos de mundo para robótica: permite estudiar cómo un modelo de vídeo preentrenado (Cosmos3-Nano) puede adaptarse a políticas de acción mediante un DiT externo y horarios de ruido desacoplados.
- Evaluación de políticas en entornos simulados: sirve como base para comparar estrategias de entrenamiento (scratch, shallow, EMA) en tareas de manipulación con cámara de muñeca.
- Generación de trayectorias sintéticas: el componente de vídeo puede emplearse para predecir estados futuros y generar datos de entrenamiento adicionales para otras políticas.
- Prototipado de pipelines de robótica con LeRobot: al entrenarse sobre formato LeRobot v3.0, se integra en flujos de trabajo existentes de la comunidad LeRobot.
- Investigación en desacoplamiento de ruido en modelos de difusión: el esquema de ruido independiente entre vídeo y acción es un caso de estudio para quienes investigan modelos de difusión multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de pesos ocupa 32,9 GB en bf16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más overhead del framework y del VAE.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, se necesitan GPU de clase profesional (A100, H100) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No es probable con los pesos en bf16 completos; no se documentan cuantizaciones que permitan reducir el uso de memoria.
- Opciones de despliegue: servidor de políticas de acción del framework Cosmos (`--checkpoint-path <repo> --config-file config.yaml`), que construye el modelo a partir de la configuración. Requiere un archivo VAE local de Wan2.2 (`Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmos3_mot_l36_d1024_robodojo (este) | no disponible | no disponible | Política de acción robótica con world model | no disponible | Hugging Face, 0 descargas |
| Cosmos3-Nano (base) | no disponible | no disponible | Video world model | no disponible | Ecosistema NVIDIA Cosmos |
| Modelos de política robótica tipo diffusion policy | no disponible | no disponible | Control robótico | variable | Comunidad LeRobot |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de usarlo en producción.
- Modelo entrenado exclusivamente sobre RoboDojo Sim: es probable que generalice mal a entornos reales o a otros simuladores sin un ajuste adicional.
- Pesos publicados como checkpoint DCP de un solo rango, sin estado del optimizador: no están pensados para reanudar entrenamiento directamente.
- Requiere archivos externos (VAE de Wan2.2) y rutas locales configuradas en `config.yaml`, con marcadores de posición que deben sustituirse.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación visual y de acciones incoherentes fuera de la distribución de entrenamiento; no se documentan evaluaciones de robustez.
- Sin información sobre sesgos, idiomas ni limitaciones de contexto.
- El esquema de ruido desacoplado y la pasada de vídeo sin gradiente son decisiones de diseño específicas que pueden dificultar la reproducibilidad sin el código del framework Cosmos.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rwrist_ema
- VAE de referencia (Wan2.2): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Framework Cosmos (NVIDIA): no disponible en la información proporcionada
- Dataset RoboDojo Sim (LeRobot v3.0): no disponible en la información proporcionada
