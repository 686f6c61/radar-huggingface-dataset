# GuanjieChen/RoboDojo-H5-11K-EMA

## Resumen

RoboDojo-H5-11K-EMA es un checkpoint de pesos en media móvil exponencial (EMA) correspondiente al paso de entrenamiento 11.000 de un modelo de robótica denominado RoboDojo H5, publicado por el usuario GuanjieChen. El repositorio contiene únicamente los pesos de inferencia en formato SafeTensors BF16, repartidos en seis shards, junto con la configuración del modelo y el índice de pesos que coinciden con la release original de 11K del proyecto RoboDojo-H5. No incluye estado del optimizador.

El artefacto suma 62.028.430.328 bytes (aproximadamente 62 GB) distribuidos en 2.480 tensores. Por el tamaño en BF16 (2 bytes por parámetro), el modelo ronda los 31.000 millones de parámetros, aunque la model card no declara explícitamente el recuento. Se trata de un modelo de la categoría "robotics" orientado a políticas de control robótico, no a generación de texto.

Su relevancia es acotada: es una release de pesos de un proyecto de investigación en robótica (RoboDojo) sin licencia declarada, sin idiomas declarados y sin métricas publicadas en la información disponible. Resulta útil principalmente para reproducir evaluaciones del checkpoint EMA en el paso 11.000 y para comparar el efecto del promediado EMA frente a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de robótica; la model card no describe la arquitectura) |
| Parametros totales | No disponible de forma explícita; ~31.000 millones inferidos a partir de 62.028.430.328 bytes en BF16 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | SafeTensors BF16 en 6 shards (`model_ema_bf16-00000.safetensors` a `model_ema_bf16-00005.safetensors`), con índice de pesos y configuración del modelo |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La model card indica que se trata de los pesos EMA de la etapa 2 (Stage 2) en el paso de entrenamiento 11.000, y que los seis shards BF16, la configuración del modelo y el índice de pesos coinciden con la release original de 11K (revisión `de83c3e49ebce2d1bf89c10b19458b3373746a3c`). El repositorio contiene 2.480 tensores en total.

Los archivos suplementarios `ema_export.json` y `train_config.json` recogen los ajustes empleados para la evaluación; sus campos de procedencia identifican qué ajustes se infirieron de la evaluación anterior, y se han eliminado las rutas del sistema de archivos local. Los datos de perfil y normalización son entradas externas. El checkpoint contiene solo pesos de inferencia y no incluye estado del optimizador. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Políticas de control robótico: el pipeline declarado es `robotics`, por lo que el modelo está orientado a la toma de decisiones y control en entornos robóticos del proyecto RoboDojo.
- Pesos de inferencia listos para evaluación: el checkpoint está pensado para ejecutar evaluaciones con los ajustes registrados en `ema_export.json` y `train_config.json`.
- Integridad verificable: la model card publica el tamaño en bytes y el hash SHA-256 de cada shard, lo que permite validar la descarga.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación reproducible de checkpoints EMA: usar los seis shards junto con `ema_export.json` y `train_config.json` para reproducir la evaluación del paso 11.000 y comparar el rendimiento del promediado EMA frente a los pesos originales de la release de 11K.
- Investigación en robótica: emplear el modelo como política base en experimentos del entorno RoboDojo, cargando los pesos BF16 en el framework de inferencia del proyecto.
- Verificación de integridad en pipelines de descarga: comprobar los hashes SHA-256 de cada shard antes de cargar el modelo en un clúster, dado que el repo pesa 62 GB y una descarga corrupta invalidaría la evaluación.
- Comparación de técnicas de entrenamiento: analizar el efecto del promediado exponencial de pesos (EMA) en la etapa 2 del entrenamiento, comparando este checkpoint con la release original de 11K que comparte configuración e índice de pesos.
- Servido en infraestructura de investigación: desplegar los pesos BF16 en GPUs de centro de datos para inferencia por lotes en tareas de control robótico, siempre que se disponga de los datos externos de perfil y normalización.
- Reutilización como punto de partida: cargar los pesos como inicialización para ajuste fino posterior en tareas robóticas específicas, teniendo en cuenta que no se incluye estado del optimizador y que la licencia no está declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 62.028.430.328 bytes (~57,8 GiB); se necesita al menos esa cantidad de VRAM más el overhead de activaciones y buffers de inferencia, por lo que en la práctica se requieren GPUs de 80 GB o reparto multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16.
- Cuantización: no se documentan versiones cuantizadas; no hay GGUF ni formatos de menor precisión publicados en la información disponible.
- Opciones de despliegue: no disponible (la model card no especifica framework de inferencia; el pipeline declarado es `robotics`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboDojo-H5-11K-EMA (este) | ~31.000 M (inferido de 62 GB BF16) | No disponible | No disponible | No disponible | Hugging Face, 6 shards BF16 |
| RoboDojo-H5 (release original 11K) | Coincide en configuración e índice de pesos | No disponible | No disponible | No disponible | Hugging Face, revisión `de83c3e49ebce2d1bf89c10b19458b3373746a3c` |
| Otros modelos de robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con la release original de RoboDojo-H5 en el paso 11K, de la que este checkpoint difiere únicamente por aplicar promediado EMA a los pesos.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso, por lo que el uso comercial queda sin autorización explícita.
- Sin métricas publicadas: no hay benchmarks ni resultados de evaluación en la información disponible para valorar el rendimiento real del checkpoint.
- Arquitectura y datos de entrenamiento no documentados: se desconoce el diseño interno, el volumen de datos y el proceso de entrenamiento.
- Solo pesos de inferencia: no incluye estado del optimizador, lo que limita la reanudación directa del entrenamiento.
- Dependencias externas: los datos de perfil y normalización son entradas externas no incluidas en el repositorio; sin ellos la inferencia no es reproducible.
- Ajustes inferidos: los campos de procedencia de `ema_export.json` y `train_config.json` indican que parte de los ajustes se infirieron de la evaluación anterior, no de la configuración original.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; no hay información sobre sesgos del modelo.
- Tamaño del repo: 62 GB en seis shards, lo que exige almacenamiento y ancho de banda considerables para descarga y carga.

## Enlaces

- Hugging Face: https://huggingface.co/GuanjieChen/RoboDojo-H5-11K-EMA
- Release original de RoboDojo-H5 (revisión de 11K): https://huggingface.co/1v1-j12/RoboDojo-H5/tree/de83c3e49ebce2d1bf89c10b19458b3373746a3c
- Archivos suplementarios en el repo: `ema_export.json` y `train_config.json`
