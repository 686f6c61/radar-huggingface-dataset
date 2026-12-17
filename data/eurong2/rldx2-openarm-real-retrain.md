# Eurong2/rldx2-openarm-real-retrain

## Resumen

RLDX-2 OpenArm es una colección de políticas robóticas (visión-lenguaje-acción, VLA) para el brazo robótico OpenArm, publicada por el usuario Eurong2. El repositorio agrupa doce variantes de un mismo modelo base, todas derivadas del checkpoint sim-only de 60k pasos (`Eurong2/rldx2-openarm-simonly`) y reentrenadas durante 10k pasos adicionales con batch 32 sobre 7.412 episodios simulados más los rollouts reales propios de cada política recogidos en el robot OpenArm.

La relevancia de la publicación es metodológica: compara sistemáticamente cómo influye el tipo de entrada de política (RGB solo frente a RGB más render del robot), el conjunto de rollouts reales (colecciones de 12-13 y 12-15 episodios) y la estrategia de ajuste (LoRA r32 sobre la atención de la torre generativa y el DiT de acciones, o ajuste exclusivo del DiT de acciones con el backbone congelado). También explora cómo tratar los fallos reales: como vídeo sin pérdida de acción, o con instrucción vacía para que los fallos caigan en el hueco incondicional de CFG.

El repositorio ocupa 191,1 GB y se distribuye como pesos DCP (checkpoints distribuidos de PyTorch) acompañados de índices de episodios, no como un modelo de texto convencional. No se dispone de información sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) con torre generativa (atención) y DiT de acciones; backbone base no especificado en detalle |
| Parametros totales | No disponible (solo se indica que el ajuste LoRA r32 cubre el 0,37 % de los pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | DCP (`.metadata` + `__*_0.distcp`) |
| Entradas de politica | RGB solo o RGB + render del robot (dos ramas por variante) |
| Pasos de entrenamiento | 10k pasos, batch 32, desde el checkpoint sim-only de 60k |
| Datos de entrenamiento | 7.412 episodios simulados + 12-13 o 12-15 rollouts reales propios por política |
| Estrategias de ajuste | LoRA r32 (atención de torre generativa + DiT de acciones) o solo DiT de acciones con backbone congelado |
| Tamano del repositorio | 191,1 GB |

## Arquitectura y entrenamiento

El modelo es una política de control robótico de tipo VLA que combina una torre generativa con atención y un DiT (diffusion transformer) de acciones. La inferencia se sirve mediante un servidor de política (`policy_server_openarm.py`) que acepta parámetros de pasos de muestreo (`num_steps`, por defecto 4) y guía (`guidance`, por defecto 3,0), lo que confirma el uso de muestreo guiado por classifier-free guidance sobre el DiT de acciones.

Todas las variantes parten del checkpoint sim-only de 60k pasos y se reentrenan durante 10k pasos con batch 32 sobre 7.412 episodios simulados más los rollouts reales propios de cada política. Los rollouts reales se usan de cuatro formas distintas: solo vídeo (pérdida de acción a cero, estilo VLAW), solo vídeo con instrucción vacía (los fallos caen en el hueco incondicional de CFG y la ruta instruida aprende solo de éxitos simulados), acciones propias (ventanas de rollout entrenan vídeo y las acciones ejecutadas), y ajuste restringido al DiT de acciones con el backbone congelado y sin pérdida de vídeo. El ajuste LoRA usa rango 32 sobre la atención de la torre generativa y el DiT de acciones, afectando al 0,37 % de los pesos. No se detalla la composición del dataset simulado ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones de control para el brazo robótico OpenArm a partir de observaciones visuales e instrucciones.
- Dos modalidades de entrada: RGB solo o RGB más render del robot.
- Acondicionamiento por instrucción en lenguaje natural, con variante que usa instrucción vacía para separar fallos.
- Muestreo guiado por CFG con control de pasos (`num_steps`) y escala de guía (`guidance`).
- Ajuste fino eficiente mediante LoRA r32 o ajuste del DiT de acciones.
- Servido como política remota mediante servidor Python.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Evaluación comparativa de estrategias de fine-tuning real: el repositorio permite comparar directamente LoRA frente a solo-DiT y distintas formas de incorporar fallos reales, usando los índices de episodios para reproducir la evaluación.
- Investigación en aprendizaje desde rollouts reales: útil para estudiar cómo los fallos reales afectan al aprendizaje cuando se tratan como vídeo sin acción o con instrucción vacía en el hueco incondicional de CFG.
- Despliegue de políticas sobre OpenArm: el servidor `policy_server_openarm.py` permite servir cualquiera de las variantes con configuración de pasos y guía para control en robot real.
- Estudio de entradas de política: comparar RGB solo frente a RGB más render del robot para decidir la configuración sensorial en producción.
- Reproducción de experimentos de sim-a-real: partir del checkpoint sim-only de 60k y reproducir el reentrenamiento con rollouts propios de 12-13 o 12-15 episodios.
- Selección de checkpoint por tarea: los doce directorios permiten elegir la variante con mejor comportamiento según la estrategia de ajuste y la colección de rollouts usada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 191,1 GB, pero cada variante se descarga por separado; no se indica el tamaño de una sola variante ni de sus pesos DCP.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` del repositorio `openarm-mine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de muestreo por defecto es de 4 pasos con guía 3,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 OpenArm (este) | Política VLA robótica | No disponible | No disponible | No disponible | Hugging Face, 191,1 GB, 12 variantes |
| RLDX-2 OpenArm sim-only (`Eurong2/rldx2-openarm-simonly`) | Política VLA robótica | No disponible | No disponible | No disponible | Checkpoint base de 60k usado por este repositorio |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Los pesos están en formato DCP con rutas de clúster en `config.yaml` (checkpoint base, VAE, `OA_INDEX`), lo que exige ajustar rutas antes de servir.
- Cada variante depende de los índices de episodios (`openarm_index`) y de la colección de rollouts concreta (12-13 o 12-15), por lo que no son intercambiables sin revisar la configuración.
- El entrenamiento con rollouts reales es de escala muy reducida (12-15 episodios por política), lo que limita la generalización fuera de las condiciones recogidas.
- El ajuste LoRA cubre solo el 0,37 % de los pesos, por lo que la capacidad de adaptación está acotada.
- No hay datos de benchmarks ni de rendimiento en robot real publicados en la información disponible.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible al tratarse de una política de control y no de un modelo de lenguaje.
- El repositorio es de gran tamaño (191,1 GB); conviene descargar solo la carpeta de la variante necesaria más los índices.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-real-retrain
- Checkpoint base sim-only: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Código de servido: https://github.com/EuroMinyoung186/openarm-mine
