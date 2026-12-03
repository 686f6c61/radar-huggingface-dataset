# escapebirdy/dvrk_rope_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`dvrk_rope_cam01_zero_state_mtdit_baseframe_policy` es una política de robótica entrenada con LeRobot por el usuario escapebirdy. Se trata de un modelo `multi_task_dit` (diffusion transformer multitarea) orientado a control robótico a partir de observaciones de cámara, entrenado sobre el dataset `escapebirdy/dvrk_rope_cam012_baseframe`. El nombre sugiere un escenario de manipulación de cuerda con el sistema quirúrgico da Vinci Research Kit (dVRK), usando la cámara 01 y un estado inicial a cero ("zero_state"), con predicción en el marco base ("baseframe").

El modelo tiene 248.896.266 parámetros (aproximadamente 249 millones) según los pesos en safetensors, y el repositorio ocupa 1.0 GB. Es un modelo pequeño orientado a inferencia en tiempo real en entornos de investigación robótica, no un modelo de lenguaje general.

Su relevancia es acotada: es una política de imitación experimental publicada en el Hub de Hugging Face con 77 descargas y sin likes, pensada para reproducir un experimento concreto de manipulación con dVRK. No dispone de model card descriptiva más allá de la plantilla por defecto de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multi_task_dit (diffusion transformer multitarea, política de imitación LeRobot) |
| Parametros totales | 248.896.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `multi_task_dit`, un diffusion transformer multitarea integrado en el ecosistema LeRobot. Este tipo de política genera acciones robóticas mediante un proceso de difusión condicionado por observaciones (imágenes de cámara y estado del robot), lo que permite modelar distribuciones multimodales de acciones y ejecutar tareas de manipulación de forma estable.

El entrenamiento se realizó sobre el dataset `escapebirdy/dvrk_rope_cam012_baseframe`, que por el nombre corresponde a grabaciones con el sistema dVRK centradas en la manipulación de cuerda, con imágenes de las cámaras 01 y 02 y acciones expresadas en el marco base. No se dispone de información sobre el número de episodios, tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o refinamiento posteriores. La model card no aporta detalles técnicos adicionales más allá de la plantilla estándar de LeRobot.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales y de estado, en el marco de referencia base.
- Política multitarea: el nombre `multi_task_dit` indica que el modelo fue entrenado para varias tareas dentro del mismo dataset.
- Integración nativa con LeRobot para entrenamiento, evaluación y despliegue (`lerobot-train`, `lerobot-record`).
- Ejecución de políticas de imitación en robots tipo `so100_follower` según los ejemplos de la model card.
- No soporta tool calling, function calling, agentes basados en texto ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modos de razonamiento explícito.

## Casos de uso

- Investigación en manipulación de cuerda con dVRK: la política puede desplegarse para reproducir trayectorias de manipulación de cuerda aprendidas del dataset, sirviendo como línea base en experimentos de imitación.
- Evaluación comparativa de políticas de imitación: al ser un checkpoint LeRobot, permite comparar arquitecturas `multi_task_dit` frente a ACT u otras políticas sobre el mismo dataset.
- Reproducción de experimentos: el repositorio incluye instrucciones para entrenar desde cero y evaluar con `lerobot-record`, lo que facilita replicar los resultados en un laboratorio.
- Prototipado de pipelines de robótica con LeRobot: útil como ejemplo funcional de entrenamiento y despliegue de una política de difusión multitarea.
- Docencia y formación en aprendizaje por imitación: modelo pequeño (249 M de parámetros) que cabe en GPU de consumo y permite experimentar con difusión para control robótico.
- Base para fine-tuning en tareas quirúrgicas simuladas: al estar entrenado en el marco base del dVRK, puede servir de inicialización para tareas relacionadas de manipulación fina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 248,9 M de parámetros; en fp32 ocupa aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB. Con overhead de activaciones y procesamiento de imágenes, se estima un uso de 2-4 GB de VRAM, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; se recomiendan RTX 3060/4060 o superiores para despliegue en laboratorio, y A100/H100 solo si se entrena desde cero.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), tal como indica la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvrk_rope_cam01_zero_state_mtdit_baseframe_policy | 248,9 M | Política de difusión multitarea (LeRobot) | no aplica | apache-2.0 | Hugging Face (77 descargas) |
| Políticas ACT de LeRobot | no disponible | Transformer de imitación | no aplica | apache-2.0 (típicamente) | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | Diffusion policy | no aplica | varía | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: sin model card descriptiva, sin benchmarks y con muy poca tracción (77 descargas, 0 likes); no debe asumirse robustez en producción.
- Especializado en un único entorno (dVRK, manipulación de cuerda, cámara 01, marco base); su generalización a otros robots, cámaras o tareas es muy limitada.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier uso fuera del control robótico carece de sentido.
- Riesgo de sobreajuste al dataset de entrenamiento y de degradación ante cambios de iluminación, posición de cámara o configuración del robot.
- No se documentan sesgos ni evaluaciones de seguridad; en un contexto quirúrgico, la supervisión humana es imprescindible.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de documentación y validación desaconseja cualquier despliegue real sin evaluación propia.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/dvrk_rope_cam01_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/dvrk_rope_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
