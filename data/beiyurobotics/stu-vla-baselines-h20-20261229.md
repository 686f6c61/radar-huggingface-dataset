# beiyurobotics/stu-vla-baselines-h20-20261229

## Resumen

`beiyurobotics/stu-vla-baselines-h20-20261229` es un repositorio de artefactos de entrenamiento (checkpoints finales) para tres políticas robóticas de acción visión-lenguaje: π0.5, SLA y X-VLA, entrenadas sobre dos tareas concretas ("Four Books" y "Fruits Card"). Lo publica el usuario `beiyurobotics` dentro del pipeline `robotics` de Hugging Face, con etiquetas de visión-lenguaje-acción (VLA) y aprendizaje robótico.

El interés del repo es metodológico: agrupa en un único espacio de nombres las líneas base de tres familias de VLA bajo un protocolo de entrenamiento común (10 000 actualizaciones del optimizador, 32 ventanas por actualización, semilla 42, horizonte de acción de 30 pasos), lo que facilita comparaciones reproducibles entre políticas. Cada política parte de sus propios pesos base y no distribuye pesos del modelo base, sino el estado resultante del ajuste.

Con 42,8 GB y formato `safetensors`, el repositorio está pensado para consumo en infraestructura de entrenamiento o evaluación robótica, no para inferencia ligera en equipos de escritorio. La model card advierte explícitamente de que son artefactos de entrenamiento y de que no se incluyen resultados de evaluación sobre robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas visión-lenguaje-acción (VLA); familias π0.5, SLA y X-VLA (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `safetensors`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `safetensors` / Orbax (checkpoints con índice de paso base cero) |

Otros datos del repositorio:

| Parametro | Valor |
|---|---|
| Owner | beiyurobotics |
| Pipeline | robotics |
| Tamaño del repositorio | 42,8 GB |
| Creación | 2026-12-28T22:56:21Z |
| Actualización | 2026-12-29T04:30:54Z |
| Descargas / likes | 0 / 0 |
| Región | us |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de las políticas; solo identifica tres familias: π0.5, SLA y X-VLA. Todas son modelos de tipo visión-lenguaje-acción que consumen observaciones de cámara y emiten acciones de robot. No se indica número de parámetros, encoder visual, tokenizador ni longitud de contexto en la información disponible.

El protocolo de entrenamiento sí está detallado. Cada ejecución realiza 10 000 actualizaciones del optimizador con 32 ventanas por actualización, semilla 42, horizonte de acción de 30 pasos y entra desde los pesos base propios de cada política. La resolución de entrada varía: "Fruits Card π0.5" usa 448 × 448 en ambas vistas de cámara con cuatro GPU, microbatch de cuatro por GPU y dos pasos de acumulación, mientras que el resto de ejecuciones emplean 224 × 224 para la cámara de cabeza y 672 × 672 para la muñeca derecha. Los checkpoints incluyen estado de entrenamiento, estadísticas de normalización y parámetros, con índices de paso Orbax base cero y manifiestos `manifest.json` con rutas, tamaños y hashes SHA-256; un `verified.json` firmado registra una verificación independiente de descarga y bytes.

Rutas planificadas de checkpoints finales:

| Política | Four Books | Fruits Card |
|---|---|---|
| π0.5 | `four_books/pi05/9999` | `fruits_card/pi05/9999` |
| SLA | `four_books/sla/9999` | `fruits_card/sla/9999` |
| X-VLA | `four_books/xvla/ckpt-10000` | `fruits_card/xvla/ckpt-10000` |

No se documenta uso de RLHF, DPO ni ninguna técnica de optimización posterior al ajuste supervisado.

## Capacidades

- Percepción visual multi-cámara: las políticas se entrenan con una cámara de cabeza y una cámara de muñeca derecha (resoluciones 224 × 224 y 672 × 672, o 448 × 448 en ambas vistas para Fruits Card π0.5).
- Predicción de acciones de robot con horizonte de 30 pasos.
- Condicionamiento por instrucciones en lenguaje natural implícito en el paradigma VLA (no se documenta el conjunto de idiomas).
- Ejecución de dos tareas específicas de manipulación: "Four Books" y "Fruits Card".
- Compatibilidad con carga de parámetros, estadísticas de normalización y estado de entrenamiento desde los checkpoints incluidos.
- Verificación de integridad de descarga mediante manifiestos con SHA-256 y `verified.json` firmado.
- No se documenta soporte de tool calling, function calling, comportamiento de agente multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de líneas base VLA: usar los tres checkpoints finales con el mismo protocolo (10 000 actualizaciones, 32 ventanas, semilla 42, horizonte 30) para comparar π0.5, SLA y X-VLA sobre una tarea idéntica sin reintroducir variaciones de preprocesado.
- Investigación comparativa controlada: emplear la pareja de tareas "Four Books" y "Fruits Card" para medir transferencia y sensibilidad de cada política a dos dominios distintos manteniendo constante el presupuesto de entrenamiento.
- Ajuste fino posterior (fine-tuning) sobre nuevas tareas: partir de los niveles por tarea (`four_books/sla/9999`, etc.) en lugar de trabajar desde pesos base, aprovechando que los checkpoints incluyen normalización y estado de entrenamiento.
- Estudio de sensibilidad a resolución de cámara: aprovechar la diferencia documentada entre la configuración 448 × 448 y la de 224 × 224 / 672 × 672 para estudiar el impacto del aumento de resolución y del paralelismo efectivo (cuatro GPU, microbatch 4, acumulación 2).
- Auditoría de linaje de artefactos: utilizar `manifest.json` y `verified.json` en pipelines internos que exijan integridad criptográfica de pesos antes de desplegar o evaluar.
- Evaluación en simulador robótico: cargar las políticas y someterlas a entornos de simulación tipo MuJoCo/Isaac para obtener métricas de éxito por tarea, dado que el repositorio no aporta esas cifras.
- Base para incorporar a un banco de pruebas de VLA en fin de año: el sufijo de fecha (`20261229`) permite versionar las ejecuciones y fijar una referencia temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "These are training artifacts. No robot evaluation results are included."

## Requisitos de hardware

- Tamaño del repositorio: 42,8 GB, lo que implica al menos ese espacio en disco para descargar todos los artefactos.
- VRAM estimada para inferencia: no disponible. No se documentan parámetros totales ni cuantizaciones, por lo que no puede calcularse una cifra fiable por política.
- Referencia de hardware del propio autor: el entrenamiento de "Fruits Card π0.5" empleó cuatro GPU con microbatch de cuatro por GPU y dos pasos de acumulación; no se especifica el modelo de GPU (no disponible).
- GPU recomendadas: no disponible (no se indican A100, H100 ni RTX 4090).
- ¿Cabe en GPU de consumo? no disponible; el tamaño del repo sugiere que el conjunto completo no encaja en tarjetas de consumo, pero no se especifica el tamaño del checkpoint individual.
- Opciones de despliegue: no disponible. Los checkpoints están en `safetensors`/Orbax, no se ofrecen pesos GGUF y por tanto `llama.cpp` u `Ollama` no son opciones documentadas. Para vLLM o TGI no se indica compatibilidad con estas políticas de acción.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beiyurobotics/stu-vla-baselines-h20-20261229` (π0.5, SLA y X-VLA) | no disponible | no disponible | Four Books, Fruits Card | no disponible | Hugging Face, 0 descargas |
| Otros modelos de la familia π0.5 | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| Otros modelos de la familia SLA | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| Otros modelos de la familia X-VLA | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de comparativas con terceros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de evaluación: no hay resultados de rendimiento sobre robot real ni en simulación; no debe asumirse tasa de éxito.
- Ausencia de licencia declarada: sin licencia explícita no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Artefactos de entrenamiento: los checkpoints incluyen estado de entrenamiento y optimizador, no son necesariamente paquetes listos para inferencia y puede requerir limpieza.
- Alcance muy restringido: dos tareas concretas ("Four Books" y "Fruits Card"); no se documenta generalización a otras tareas ni a otras morfologías de robot.
- Idiomas: no documentados; no se garantiza el seguimiento de instrucciones en inglés ni castellano.
- Configuración heterogénea: la variación de resolución y de paralelismo en "Fruits Card π0.5" respecto al resto introduce una diferencia de condiciones que debe tenerse en cuenta al comparar políticas.
- Rutas planificadas: la propia card señala que la tabla lista rutas planificadas y que un checkpoint está listo solo cuando su directorio padre contiene `manifest.json`; debe verificarse antes de usar.
- Sin información sobre sesgos, alucinación o seguridad física: al tratarse de políticas que emiten acciones de robot y que no van acompañadas de evaluación, la aplicación en entornos físicos requiere protección externa y validación propia.
- Disponibilidad en fecha temprana: el repositorio tiene 0 descargas y 0 likes y fue creado recientemente; puede cambiar o desaparecer.

## Enlaces

- Hugging Face: https://huggingface.co/beiyurobotics/stu-vla-baselines-h20-20261229
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la información disponible.
