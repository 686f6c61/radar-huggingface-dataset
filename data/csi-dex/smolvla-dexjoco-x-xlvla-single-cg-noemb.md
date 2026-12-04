# CSI-Dex/smolvla-dexjoco-x-xlvla-single-cg-noemb

## Resumen

SmolVLA DexJoCo-X single (xlvla, cg, sin nombre de mano en el prompt) es un modelo de política visuolingüística para manipulación robótica diestra, desarrollado por el grupo CSI-Dex. Se trata de un ajuste fino completo del modelo base lerobot/smolvla_base sobre el conjunto de datos DexJoCo-X training_v1, con 50 demostraciones por celda y tres tareas concretas (clavar un clavo con martillo, recoger un cubo y resolver la torre de Hanói con una sola mano) sobre siete manos robóticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand).

El modelo aborda el problema de la generalización de composición en manipulación diestra: se entrena sobre 18 celdas tarea-mano y se reservan tres combinaciones no vistas (hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji) para evaluar la capacidad de generalizar a emparejamientos tarea-mano no observados durante el entrenamiento. La innovación clave es que el prompt de instrucción no incluye el nombre de la mano (se elimina el prefijo "Embodiment: <hand>." mediante la función clean() de training/dexjoco_prompt.py), de modo que el modelo debe inferir la morfología del efector final a partir de la observación visual.

Con 450 millones de parámetros, el modelo se sitúa en la gama ligera de políticas VLA, lo que facilita su despliegue en entornos de investigación con recursos limitados. Utiliza un espacio de acciones XL-VLA de 38 dimensiones (6 del brazo más 32 latentes) y se distribuye en formato safetensors con un tamaño de repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA, con experto de accion y espacio de acciones XL-VLA de 38 dimensiones (brazo 6 + latente 32) |
| Parametros totales | 450.060.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea en robotica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Espacio de acciones | XL-VLA, single_right38 (38-D) |
| Pasos de entrenamiento | 30.000, seed 42, batch global 128 (1 B200) |
| Tipo de ajuste | full fine-tune (VLM + experto de accion, FULLFT=1) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, un transformer visuolingüístico que combina un codificador visual, un modelo de lenguaje y un experto de acción que produce comandos motores de 38 dimensiones en el espacio XL-VLA (6 dimensiones de brazo más 32 latentes). Se ha realizado un ajuste fino completo tanto del VLM como del experto de acción sobre el checkpoint lerobot/smolvla_base, con 30.000 pasos de entrenamiento, semilla 42 y un batch global de 128 en una única GPU B200.

Los datos de entrenamiento provienen de DexJoCo-X training_v1, con 50 demostraciones por celda. Se cubren tres tareas (hammer_nail, pick_bucket, single_hand_hanoi) sobre siete manos, sumando 18 celdas entrenadas y tres reservadas para evaluación de generalización de composición. La innovación técnica principal es la eliminación del prefijo "Embodiment: <hand>." del prompt de instrucción mediante la función clean() de training/dexjoco_prompt.py, aplicada tanto en entrenamiento como en evaluación. Esto fuerza al modelo a inferir la morfología de la mano a partir de la observación visual en lugar de depender de una etiqueta textual. El checkpoint incluye latent_stats.json y prompt.json (con strip_embodiment) necesarios para la inferencia. El código de entrenamiento está disponible en el repositorio HyeonseokE/cross_dex, con scripts copiados en training/.

## Capacidades

- Manipulación robótica diestra: genera comandos motores de 38 dimensiones para brazos con siete morfologías de mano distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand).
- Generalización de composición: entrenado para ejecutar tareas en emparejamientos tarea-mano no vistos durante el entrenamiento, infiriendo la morfología del efector final a partir de la observación visual.
- Ejecución de tareas específicas: hammer_nail (clavar un clavo con martillo), pick_bucket (recoger un cubo) y single_hand_hanoi (torre de Hanói con una sola mano).
- Política visuolingüística: procesa instrucciones de tarea en lenguaje natural (sin nombre de mano) junto con observaciones visuales para producir acciones.
- Inferencia sin etiqueta de morfología: no requiere que el prompt incluya el nombre de la mano, lo que simplifica el despliegue en sistemas con múltiples efectores.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (modelo de política de un solo paso por observación).
- Capacidades multilingües: no disponible.
- Capacidades especiales: espacio de acciones latente XL-VLA de 38 dimensiones; checkpoint con estadísticas latentes (latent_stats.json) para normalización.

## Casos de uso

- Investigación en generalización de composición para manipulación diestra: el modelo permite evaluar cómo una política VLA generaliza a emparejamientos tarea-mano no vistos, sirviendo como banco de pruebas para estudiar la transferencia entre morfologías de mano robótica.
- Benchmark de políticas VLA ligeras: con 450 millones de parámetros y 0,9 GB de pesos, es adecuado como línea base en comparativas de eficiencia frente a políticas VLA de mayor tamaño en entornos académicos.
- Despliegue en laboratorios con recursos limitados: su tamaño reducido permite ejecutar inferencia en una sola GPU de gama media-alta, facilitando experimentos con hardware asequible.
- Estudio de prompts sin etiqueta de morfología: el diseño sin nombre de mano permite investigar hasta qué punto la información visual es suficiente para identificar el efector final en tareas de manipulación.
- Evaluación de transferencia entre manos: las tres celdas reservadas (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji) permiten medir la degradación de rendimiento al cambiar de morfología.
- Base para ajuste fino en nuevas tareas: al derivar de lerobot/smolvla_base y distribuirse con safetensors, puede servir como punto de partida para fine-tuning en tareas de manipulación adicionales con las siete manos cubiertas.
- Reproducción de experimentos: el checkpoint incluye latent_stats.json, prompt.json y scripts de entrenamiento, lo que facilita la reproducción y verificación de resultados por parte de otros grupos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito por tarea ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 1,8 GB solo para pesos; en fp16/bf16 unos 0,9 GB. A ello hay que sumar el codificador visual y las activaciones, por lo que se estima un consumo total de 2-4 GB en fp16, aunque no se dispone de cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200. Para inferencia, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente; se recomiendan RTX 3090, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4070, RTX 4080 y RTX 4090, dado el reducido tamaño del modelo.
- Opciones de despliegue: el modelo está integrado en el ecosistema LeRobot, por lo que el despliegue natural es mediante las utilidades de LeRobot. No se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo al uso sino una política visuolingüística.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSI-Dex/smolvla-dexjoco-x-xlvla-single-cg-noemb | 450 M | no disponible | Manipulacion diestra (3 tareas, 7 manos) | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Politica VLA general base | no disponible | Hugging Face |
| OpenVLA | 7 B | no disponible | Manipulacion robotica general | no disponible | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | Manipulacion general | no disponible | no disponible |

El modelo se posiciona como un ajuste especializado y ligero (450 M) frente a políticas VLA de mayor escala como OpenVLA (7 B), lo que lo hace más adecuado para despliegue con recursos limitados pero con menor cobertura de tareas. La comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Cobertura de tareas muy restringida: solo se entrena sobre tres tareas (hammer_nail, pick_bucket, single_hand_hanoi) y siete manos concretas; no se espera generalización a otras tareas o efectores fuera de ese conjunto.
- Sin datos de rendimiento publicados: la model card no reporta tasas de éxito ni métricas de evaluación, por lo que no es posible valorar su calidad real sin reproducir los experimentos.
- Dependencia del preprocesado del prompt: el modelo requiere que se elimine el prefijo "Embodiment: <hand>." del prompt en evaluación mediante la función clean(); si no se aplica, el rendimiento puede degradarse.
- Riesgo de alucinación motora: como política visuolingüística, puede generar acciones inconsistentes ante observaciones fuera de distribución o iluminación distinta a la del conjunto de entrenamiento.
- Licencia no especificada: al no indicarse licencia, no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se documenta soporte multilingüe; las instrucciones de tarea están en inglés.
- Modelo de investigación: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-04) en los metadatos, lo que puede indicar un repositorio reciente o un error de marcado temporal.

## Enlaces

- Hugging Face: https://huggingface.co/CSI-Dex/smolvla-dexjoco-x-xlvla-single-cg-noemb
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo de entrenamiento: https://github.com/HyeonseokE/cross_dex
