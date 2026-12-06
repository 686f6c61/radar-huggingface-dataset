# Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rwrist_egogen_ema

## Resumen

Cosmos3-Nano es un modelo de mundo (world model) de video desarrollado en el marco del proyecto Cosmos de NVIDIA, aquí en su variante "Nano". Este repositorio concreto contiene un ajuste fino (fine-tuning) de dicho modelo para control robótico de bucle cerrado, combinado con un DiT (Diffusion Transformer) de acciones externo que condiciona la generación de acciones a partir del video mediante un esquema unidireccional video-a-acción. Lo publica el usuario Myungkyu bajo el paraguas del framework cosmos-framework.

El modelo resuelve el problema de convertir observaciones visuales en políticas de acción para robots, es decir, actuar como política de acción (action policy) entrenada sobre el simulador RoboDojo Sim en formato LeRobot v3.0. La relevancia actual reside en la creciente línea de investigación de world models aplicados a robótica, donde el modelo aprende dinámica del entorno y la usa para planificar y ejecutar acciones.

Los pesos publicados corresponden a los pesos EMA del checkpoint final de entrenamiento, en precisión bf16, empaquetados como un checkpoint de torch.distributed (DCP) de rango único. El repositorio ocupa 32,9 GB. La información pública disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano (world model de video) con DiT de acciones externo; etiquetas internas l36_d1024 sugieren 36 capas y dimensión 1024 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo orientado a video y acciones, no a texto) |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP): `model/__0_0.distcp` y `model/.metadata`, con claves `net.*` |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano, un world model de video, y se ajusta con un DiT de acciones externo que recibe condicionamiento unidireccional video-a-acción. Una innovación destacable es el uso de esquemas de ruido desacoplados: el ruido de las acciones se muestrea de forma independiente al del video, sobre una pasada de video puramente de ruido y sin gradientes. El nombre del repositorio sugiere detalles adicionales de configuración: l36 (36 capas), d1024 (dimensión 1024), b64 (probablemente batch 64), 60k pasos de entrenamiento, "scratch" (entrenamiento desde cero en alguna componente), "shallow30", "cps", "vf64", "rwrist" y "egogen" (posiblemente generación de ego-video), aunque estos extremos no están confirmados en la model card.

El entrenamiento se realizó sobre el dataset RoboDojo Sim en formato LeRobot v3.0. Los pesos publicados son los EMA (net_ema) del checkpoint final, convertidos a bf16 y almacenados bajo los nombres `net.*`, sin estado del optimizador. El repositorio incluye un `config.yaml` con la configuración de entrenamiento (rutas locales sustituidas por marcadores de posición) y un fichero `SHA256SUMS` con los hashes de integridad. No se documentan el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de video como world model: predice dinámica visual del entorno.
- Política de acción para control robótico de bucle cerrado, condicionada por video.
- Condicionamiento unidireccional video-a-acción mediante DiT de acciones externo.
- Integración con el servidor de políticas del framework cosmos-framework.
- Entrenado sobre simulación robótica (RoboDojo Sim), orientado a transferencia a control real.
- No se documentan capacidades de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo actúa como política de acción que, a partir de observaciones visuales, genera comandos de control en bucle cerrado, adecuado por su entrenamiento específico sobre RoboDojo Sim.
- Investigación en world models para robótica: permite estudiar cómo un world model de video condiciona la generación de acciones y evaluar la calidad de la dinámica aprendida.
- Evaluación de políticas en entornos simulados: sirve como referencia para comparar estrategias de condicionamiento video-a-acción en tareas de manipulación.
- Desarrollo de pipelines de imitación visual: el esquema de ruido desacoplado facilita experimentar con la independencia entre la generación de video y la de acciones.
- Prototipado de control con cámara en muñeca (wrist camera): el sufijo "rwrist" sugiere entrenamiento con vistas de muñeca, útil para tareas de agarre fino.
- Reproducción de experimentos de entrenamiento: el `config.yaml` incluido permite reconstruir la configuración y reentrenar o evaluar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los pesos en bf16 ocupan aproximadamente 32,9 GB en disco, por lo que se requiere al menos una GPU con memoria suficiente para cargar el checkpoint completo (del orden de 40 GB o más, más margen para activaciones).
- GPU recomendadas: A100 80 GB o H100 para carga completa en bf16; no se documenta despliegue en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; probablemente no en configuraciones de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: servidor de políticas de cosmos-framework (`--checkpoint-path <dir> --config-file config.yaml`); requiere un VAE de Wan2.2 (`Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano (este fine-tune) | no disponible | no disponible | World model de video + política de acción | no disponible | Hugging Face (repo de 32,9 GB) |
| Cosmos3-Nano base | no disponible | no disponible | World model de video | no disponible | Proyecto Cosmos (NVIDIA) |
| Alternativas de política robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Información muy escasa: no se documentan parámetros, contexto, licencia ni idiomas; la evaluación en producción exige verificación adicional.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Entrenado exclusivamente sobre RoboDojo Sim: el rendimiento en entornos reales no está validado y puede degradarse por la brecha sim-a-real.
- Riesgo de alucinación en la dinámica visual: el world model puede generar predicciones plausibles pero incorrectas, lo que afecta a la política de acción derivada.
- Los pesos son EMA en bf16 empaquetados como DCP de rango único: la carga requiere el servidor de cosmos-framework y un VAE de Wan2.2 concreto.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni reportes de uso.
- No se documentan sesgos, pero al ser un modelo de robótica entrenado en simulación, puede heredar sesgos de la distribución del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rwrist_egogen_ema
- VAE requerido: Wan-AI/Wan2.2-TI2V-5B (https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- Framework: cosmos-framework (no se proporciona URL específica en la información disponible)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
