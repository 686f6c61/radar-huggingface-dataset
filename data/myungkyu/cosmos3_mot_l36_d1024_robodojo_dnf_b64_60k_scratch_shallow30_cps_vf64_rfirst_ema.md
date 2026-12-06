# Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rfirst_ema

## Resumen

Cosmos3-MoT es un modelo de política de acción (action policy) para control robótico de bucle cerrado, construido a partir de Cosmos3-Nano, un modelo de mundo de vídeo (video world model) del framework Cosmos. El modelo ha sido ajustado (fine-tuned) por el usuario Myungkyu sobre el conjunto de datos RoboDojo Sim en formato LeRobot v3.0, empleando una arquitectura Mixture-of-Transformers (MoT) con un DiT de acción externo.

La innovación principal reside en su esquema de condicionamiento unidireccional vídeo-a-acción: el ruido de la acción se muestrea de forma independiente al del vídeo, y se ejecuta una pasada de vídeo puro (sin gradientes) para condicionar la generación de acciones. Esto desacopla los horarios de ruido (noise schedules) de ambas modalidades, lo que permite un control robótico más estable en entornos simulados.

El modelo se distribuye como un checkpoint de entrenamiento de rango único en formato torch.distributed.checkpoint (DCP), con pesos EMA en bf16, sin estado del optimizador. Su tamaño de repositorio es de 32,9 GB y está pensado para desplegarse mediante el servidor de políticas de acción del framework Cosmos. Es relevante para investigadores en robótica y aprendizaje por imitación que necesiten un world model preentrenado adaptado a control motor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con DiT de acción externo sobre Cosmos3-Nano (world model de vídeo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos EMA); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto) |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP), archivos `model/__0_0.distcp` y `model/.metadata` |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano, un world model de vídeo, y le acopla un DiT de acción externo mediante un esquema de condicionamiento unidireccional vídeo-a-acción. La arquitectura MoT (Mixture-of-Transformers) mantiene torres separadas para vídeo y acción, con horarios de ruido desacoplados: el ruido de la acción se muestrea independientemente del ruido del vídeo, y se realiza una pasada de vídeo puro en modo sin gradientes (no-grad) para condicionar la acción. El sufijo del nombre (`l36_d1024`) sugiere 36 capas y dimensión oculta de 1024, aunque este dato no se confirma explícitamente en la model card.

El entrenamiento se realizó desde cero (scratch) sobre RoboDojo Sim en formato LeRobot v3.0, con 60k pasos (`60k`), batch de 64 (`b64`), ratio de vídeo `vf64`, y una configuración `shallow30_cps` y `rfirst`. Los pesos publicados son los EMA (`net_ema` convertidos a bf16, almacenados bajo los nombres `net.*`) del checkpoint final. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Control robótico de bucle cerrado en entornos simulados (RoboDojo Sim).
- Generación de acciones motoras condicionadas por observación de vídeo.
- Modelado de mundo de vídeo (world model) heredado de Cosmos3-Nano.
- Condicionamiento unidireccional vídeo-a-acción con horarios de ruido desacoplados.
- Integración con el servidor de políticas de acción del framework Cosmos.
- No se documentan capacidades de texto, código, matemáticas, visión general, tool calling ni agentes multi-paso.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo puede usarse como política de acción preentrenada sobre RoboDojo Sim para experimentar con variantes de condicionamiento vídeo-a-acción y horarios de ruido desacoplados.
- Evaluación de world models para robótica: permite comparar la calidad de las predicciones de vídeo y acción en tareas simuladas, sirviendo de base para estudios de planificación basada en modelo.
- Desarrollo de controladores de bucle cerrado: el checkpoint EMA en bf16 puede desplegarse con el servidor de políticas de Cosmos para generar acciones en tiempo de inferencia a partir de observaciones de vídeo.
- Reproducción de experimentos: al incluir `config.yaml` y `SHA256SUMS`, el repositorio facilita la reproducción del entrenamiento y la verificación de integridad de los pesos.
- Punto de partida para fine-tuning en nuevos dominios: al ser un checkpoint sin estado del optimizador, puede reutilizarse como inicialización para ajustes sobre otros datasets LeRobot v3.0.
- Integración en pipelines de simulación a realidad: el modelo puede servir como componente de un sistema de control basado en world model, evaluando primero en simulación antes de transferir a un robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 32,9 GB en bf16, por lo que se requiere al menos una GPU con 40 GB o más para cargar los pesos completos sin cuantización.
- GPU recomendadas: A100 40/80 GB, H100 80 GB; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del checkpoint (32,9 GB en bf16), no cabría en GPUs de 24 GB sin cuantización adicional, que no se documenta.
- Opciones de despliegue: servidor de políticas de acción del framework Cosmos (`--checkpoint-path <repo> --config-file config.yaml`), que requiere un VAE Wan2.2 local (`Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (políticas de acción sobre world models de vídeo) en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Entrenado exclusivamente sobre RoboDojo Sim: el rendimiento fuera de ese entorno simulado no está validado.
- Pesos en formato DCP de rango único: requiere el servidor del framework Cosmos para cargarlos; no es un formato estándar como safetensors o GGUF.
- Dependencia de un VAE externo (Wan2.2_VAE.pth): el despliegue no es autocontenido.
- Sin estado del optimizador: no permite reanudar el entrenamiento tal cual, solo fine-tuning desde los pesos EMA.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- Checkpoint con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El nombre del modelo incluye configuraciones (`shallow30_cps`, `rfirst`) cuyo significado no se detalla en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_l36_d1024_robodojo_dnf_b64_60k_scratch_shallow30_cps_vf64_rfirst_ema
- VAE Wan2.2 (dependencia): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
