# Mark-ZJTang/alam_plus_pi_metaworld_mt50

## Resumen

ALAM + pi0 es un checkpoint de política robótica (visión-lenguaje-acción) obtenido tras un post-entrenamiento del modelo base pi0 sobre el benchmark MetaWorld MT50, publicado por el usuario Mark-ZJTang. El artefacto es un checkpoint Orbax de solo inferencia en el paso 30.000, pensado para reproducir la evaluación oficial del benchmark MetaWorld MT50 con 50 tareas y 10 episodios por tarea. No se trata de un modelo de lenguaje general, sino de un modelo de control motor que consume observaciones visuales y produce secuencias de acciones para brazos robóticos simulados.

La relevancia del artefacto es doble: por un lado, documenta una configuración de evaluación concreta (horizonte de acción bruto de 6, horizonte efectivo de inferencia de 5, replanificación cada 5 pasos y posición de cámara `(0.71, 0.075, 0.70)`), y por otro reporta resultados medidos sobre el protocolo congelado de 50 tareas: 432/500 episodios exitosos (86,4 % ponderado por episodio) y 85,37 % de éxito tras media macro por dificultad en la ejecución con cámara en x=0,71. Una ejecución histórica con cámara en x=0,70 alcanzó 434/500 (86,8 %) y 85,0 % macro.

El modelo se distribuye como repositorio JAX de 12,1 GB que incluye `params`, metadatos de checkpoint y estadísticas de normalización (`assets/metaworld_mt50/norm_stats.json`), excluyendo intencionadamente el `train_state` del optimizador. Comparte el tokenizador de acciones latentes `alam_pretrain_latent_action_tokenizer` con las evaluaciones de MetaWorld y LIBERO, lo que vincula este checkpoint al ecosistema de preentrenamiento ALAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visión-lenguaje-acción derivada de pi0; sin detalle de capas en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción bruto 6, horizonte efectivo de inferencia 5, replanificación cada 5 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint Orbax en precisión nativa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (JAX), con `params`, `_CHECKPOINT_METADATA` y `norm_stats.json` |
| Paso de entrenamiento | 30.000 |
| Tamaño del repositorio | 12,1 GB |
| Hardware de post-entrenamiento | 8 GPUs (contrato del recurso público) |
| Hardware de inferencia | 1 GPU suficientemente grande e inactiva |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificar el modelo como una combinación de ALAM y pi0 post-entrenada para MetaWorld MT50. pi0 es un modelo de política robótica de tipo visión-lenguaje-acción; ALAM aporta el tokenizador de acciones latentes `alam_pretrain_latent_action_tokenizer`, compartido entre las evaluaciones de MetaWorld y LIBERO. El checkpoint publicado corresponde al paso 30.000 y es de solo inferencia: el `train_state` del optimizador se excluye deliberadamente, de modo que no es posible reanudar entrenamiento desde este artefacto sin reconstruir el estado.

El post-entrenamiento se realizó con un contrato de recursos de 8 GPUs, mientras que la inferencia y la aceptación documentada en simulador requieren una única GPU suficientemente grande e inactiva. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO; tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La configuración de evaluación sí está fijada: horizonte de acción bruto 6, horizonte efectivo de inferencia 5, paso de replanificación 5 y posición de cámara `(0.71, 0.075, 0.70)`.

## Capacidades

- Control robótico de manipulación en el benchmark MetaWorld MT50 (50 tareas, 10 episodios por tarea).
- Generación de secuencias de acciones a partir de observaciones visuales y del estado del entorno simulado.
- Replanificación periódica cada 5 pasos con horizonte efectivo de inferencia de 5 acciones.
- Uso de un tokenizador de acciones latentes compartido con la evaluación LIBERO, lo que facilita reutilizar infraestructura entre ambos entornos.
- Inferencia en una sola GPU, lo que simplifica el despliegue en máquinas únicas frente a configuraciones multi-GPU.
- Compatibilidad con el flujo de publicación y descarga del repositorio GitHub de ALAM (`download_huggingface.py`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento extendido; el alcance es exclusivamente robótico.

## Casos de uso

- Reproducción de la evaluación MetaWorld MT50: descargar el checkpoint y el tokenizador con `download_huggingface.py` y ejecutar `evaluate_mt50.sh --gpu 0` para verificar los 432/500 episodios exitosos reportados con cámara en x=0,71.
- Línea base para investigación en manipulación: sirve como referencia cuantitativa (86,4 % ponderado por episodio, 85,37 % macro por dificultad) contra la que comparar nuevas políticas o variantes de post-entrenamiento.
- Estudio de sensibilidad a la cámara: la diferencia entre las ejecuciones con cámara en x=0,70 (434/500) y x=0,71 (432/500) permite analizar la robustez del modelo frente a pequeñas variaciones de calibración extrínseca.
- Evaluación de tokenizadores de acciones latentes: al compartir tokenizador con LIBERO, el checkpoint permite estudiar la transferibilidad del espacio latente de acciones entre MetaWorld y otros entornos.
- Despliegue en simulador con una sola GPU: útil en laboratorios con recursos limitados que necesitan ejecutar el protocolo completo sin un clúster de 8 GPUs.
- Integración en pipelines de publicación de artefactos: el flujo de descarga y evaluación documentado en el repositorio GitHub facilita automatizar la validación de checkpoints antes de distribuirlos.
- Análisis de curvas de éxito por dificultad: los resultados macro sobre los grupos Easy, Medium, Hard y Very-Hard permiten estudiar en qué franjas de dificultad se concentran los fallos.

## Benchmarks y rendimiento

| Ejecución | Configuración de cámara | Éxitos por episodio | Éxito ponderado por episodio | Éxito macro por dificultad |
|---|---|---|---|---|
| Histórica | x = 0,70 | 434/500 | 86,8 % | 84,98 % (reportado como 85,0 %) |
| Actual | x = 0,71 | 432/500 | 86,4 % | 85,366883 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es una política robótica y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,1 GB en disco, pero la model card no desglosa el tamaño de los parámetros ni el pico de memoria en GPU.
- GPU recomendadas: no se especifican modelos concretos; la documentación indica únicamente "una GPU suficientemente grande e inactiva" para inferencia y aceptación en simulador.
- GPU de consumo: no confirmado; no hay datos que permitan asegurar que quepa en tarjetas consumer como RTX 4090.
- Post-entrenamiento: contrato de 8 GPUs según el recurso público de post-entrenamiento completo.
- Opciones de despliegue: JAX con checkpoints Orbax; el flujo documentado usa scripts del repositorio GitHub de ALAM (`download_huggingface.py` y `evaluate_mt50.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en MetaWorld MT50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALAM + pi0 (este checkpoint) | no disponible | no disponible | 86,4 % ponderado por episodio; 85,37 % macro (cámara x=0,71) | no disponible | Hugging Face, JAX/Orbax, 12,1 GB |
| pi0 base | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada |
| Otras políticas para MetaWorld MT50 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de solo inferencia: el `train_state` del optimizador está excluido, por lo que no se puede reanudar el entrenamiento directamente desde este artefacto.
- Resultados ligados a una configuración concreta: los números reportados dependen de la posición de cámara, el horizonte de acción y el paso de replanificación documentados; variaciones en estos parámetros invalidan la comparación.
- Dos ejecuciones separadas: los resultados con cámara en x=0,70 y x=0,71 provienen de ejecuciones distintas y no deben promediarse ni combinarse.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se documenta ningún soporte lingüístico, lo que limita el uso fuera de instrucciones en el formato esperado por el modelo.
- Dependencia del tokenizador externo: requiere `alam_pretrain_latent_action_tokenizer` y la configuración de `ALAM_METAWORLD_TOKENIZER` y `ALAM_LIBERO_TOKENIZER` en `.env`; una ruta incorrecta rompe la evaluación.
- Alcance restringido a simulación: la validación documentada es en el simulador MetaWorld MT50; no hay evidencia de transferencia a robots físicos.
- Sin datos de sesgos, alucinación o robustez fuera de distribución más allá de la variación de cámara observada.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes), lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mark-ZJTang/alam_plus_pi_metaworld_mt50
- Tokenizador de acciones latentes: https://huggingface.co/Mark-ZJTang/alam_pretrain/tree/main/alam_pretrain_latent_action_tokenizer
- Perfil de release y resultados de evaluación: https://github.com/Mark-zjtang/ALAM/blob/main/workflows/metaworld_evaluation/RELEASE_PROFILE.md
- Repositorio GitHub de ALAM: https://github.com/Mark-zjtang/ALAM
