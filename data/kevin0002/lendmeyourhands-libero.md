# kevin0002/LendMeYourHands-libero

## Resumen

LendMeYourHands-libero es un world-action model (WAM) para manipulación robótica entrenado por el usuario kevin0002. Se obtiene mediante post-entrenamiento del modelo base LendMeYourHands-pretrain (90.000 pasos sobre datos egocéntricos) sobre el benchmark LIBERO, con 21.700 pasos de ajuste fino. El modelo resuelve el problema de aprendizaje de políticas de manipulación a partir de vídeo egocéntrico, combinando modelado del mundo y predicción de acciones en un único artefacto.

El modelo se publica junto con su checkpoint de pesos (libero_plus_ego90k_step21700.pt) y las estadísticas de normalización de estados y acciones (norm_stats.json), y se evalúa sobre LIBERO, LIBERO-Plus y LIBERO-PRO. Su relevancia radica en que parte de un preentrenamiento puramente egocéntrico (anotaciones de OpenAoE y Gen-HumanEgo) y demuestra transferencia a tareas de manipulación estándar en robótica, una línea de investigación activa que busca escalar el aprendizaje de políticas robóticas a partir de vídeo humano.

El repositorio ocupa 12,4 GB y se distribuye bajo licencia MIT. No se especifican en la información disponible el número de parámetros, la longitud de contexto ni los idiomas soportados, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .pt (checkpoint PyTorch, libero_plus_ego90k_step21700.pt); estadísticas en norm_stats.json |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de world-action models: sistemas que aprenden conjuntamente una representación del entorno y una política de acción a partir de observaciones. El preentrenamiento (LendMeYourHands-pretrain) se realizó durante 90.000 pasos exclusivamente sobre datos egocéntricos, procesados a partir de las anotaciones de OpenAoE y Gen-HumanEgo publicadas en el dataset LendMeYourHands-data. Sobre esa base, el post-entrenamiento en LIBERO se ejecutó durante 21.700 pasos según la configuración configs/posttrain/libero.yaml.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La carga del checkpoint se realiza mediante la función wam.training.checkpoint.load_wam_checkpoint, y las estadísticas de normalización de estados y acciones se aplican a través de la variable de entorno WAM_NORM_STATS.

## Capacidades

- Predicción de acciones de manipulación robótica a partir de observaciones egocéntricas.
- Modelado del mundo: representación conjunta del entorno y de la dinámica de la tarea.
- Ejecución de políticas en entornos de manipulación del benchmark LIBERO.
- Evaluación en variantes LIBERO-Plus y LIBERO-PRO, orientadas a condiciones más exigentes.
- Integración con el código de entrenamiento e inferencia del repositorio LendMeYourHands.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponibles (modelo orientado a robótica, no a texto).

## Casos de uso

- Investigación en aprendizaje por imitación desde vídeo egocéntrico: el modelo sirve como punto de partida para estudiar la transferencia de datos humanos a políticas robóticas, gracias a su preentrenamiento de 90.000 pasos sobre OpenAoE y Gen-HumanEgo.
- Evaluación comparativa en LIBERO: permite reproducir y comparar resultados en las tareas de manipulación de LIBERO, LIBERO-Plus y LIBERO-PRO usando el checkpoint libero_plus_ego90k_step21700.pt.
- Base para post-entrenamiento en nuevos dominios: al igual que el autor hizo con RoboTwin 2.0, se puede ajustar el modelo sobre otros entornos de manipulación partiendo de los pesos publicados.
- Desarrollo de políticas de manipulación en simulación: el modelo puede integrarse en pipelines de simulación para generar trayectorias de acciones antes de transferirlas a un robot real.
- Reproducibilidad de experimentos: la publicación de norm_stats.json y de la configuración de post-entrenamiento facilita replicar el ajuste fino sobre LIBERO.
- Estudio de world models en robótica: el artefacto permite analizar cómo la representación del mundo aprendida influye en la calidad de las acciones predichas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una orientación del orden de magnitud de los pesos, pero no se especifica el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante wam.training.checkpoint.load_wam_checkpoint del repositorio de código; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LendMeYourHands-libero | no disponible | no disponible | no disponible | MIT | Hugging Face |
| LendMeYourHands-robotwin | no disponible | no disponible | no disponible | MIT (según repositorio del autor) | Hugging Face |
| LendMeYourHands-pretrain | no disponible | no disponible | no disponible | MIT (según repositorio del autor) | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- El modelo está especializado en manipulación robótica en entornos LIBERO; su generalización fuera de ese dominio no está documentada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se especifican sesgos conocidos, pero al entrenarse con datos egocéntricos humanos puede heredar sesgos de esos datasets.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí riesgo de predicciones de acción incorrectas fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales sobre los datos de entrenamiento subyacentes.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual, lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Modelo base: https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Variante RoboTwin: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Dataset: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Código: https://github.com/kevin2000A/LendMeYourHands
- Página del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
