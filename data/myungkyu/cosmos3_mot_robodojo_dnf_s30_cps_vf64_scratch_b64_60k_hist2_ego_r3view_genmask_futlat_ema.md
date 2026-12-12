# Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_r3view_genmask_futlat_ema

## Resumen

Cosmos3-Nano es un modelo del mundo (world model) de vídeo orientado a robótica, desarrollado dentro del ecosistema Cosmos de NVIDIA. Esta ficha concreta corresponde a un ajuste fino (fine-tuning) del modelo base realizado por el usuario Myungkyu, que lo adapta como política de acción (action policy) para control de robots en bucle cerrado. El modelo combina un world model de vídeo con un ActionDiT externo que consume las claves y valores (K/V) de la pasada de entrenamiento de vídeo, con horarios de ruido desacoplados entre la rama de vídeo y la de acción.

El ajuste se ha realizado sobre el conjunto de datos RoboDojo Sim en formato LeRobot v3.0 y se distribuye en pesos EMA en bf16 como checkpoint DCP de rango único. El repositorio ocupa 32,9 GB y no incluye estado del optimizador. Es un artefacto de investigación muy específico: no incluye model card extensa, no declara licencia ni idiomas, y su uso previsto es el servidor de políticas de acción de cosmos-framework.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación reproducible (se publican config y sumas SHA-256) más que de un modelo listo para producción. No hay benchmarks publicados ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model de vídeo Cosmos3-Nano con ActionDiT externo (condicionamiento unidireccional vídeo-a-acción, horarios de ruido desacoplados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP) de rango único, bf16, claves `net.*`; config.yaml y SHA256SUMS |
| Tamano del repositorio | 32,9 GB |
| VAE asociado | Wan2.2 VAE (`Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B) |
| Dataset de ajuste | RoboDojo Sim (LeRobot v3.0) |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano, un world model de vídeo, y le acopla un ActionDiT externo. El condicionamiento es unidireccional: la rama de acción lee las claves y valores (K/V) de la pasada forward de entrenamiento de vídeo, que se encuentran separadas (detached) del grafo de la rama de vídeo. Los horarios de ruido de ambas ramas están desacoplados, de modo que el ruido de la acción se muestrea de forma independiente al del vídeo. Este diseño permite entrenar la política de acción sobre las representaciones internas del world model sin propagar gradientes hacia él.

El ajuste se realizó sobre RoboDojo Sim en formato LeRobot v3.0. El nombre del checkpoint codifica la configuración: `s30` (probablemente escala o paso), `cps`, `vf64`, `scratch`, `b64` (batch 64), `60k` (60 000 pasos), `hist2` (histórico de 2), `ego` (vista egocéntrica), `r3view` (tres vistas), `genmask`, `futlat` (latente futuro) y `ema`. La lectura exacta de cada abreviatura no está documentada en la información disponible. Los pesos publicados son los EMA finales, convertidos a bf16 y almacenados bajo los nombres `net.*`, sin estado del optimizador.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo RLHF o DPO (poco probable en un modelo de control robótico).

## Capacidades

- Control robótico en bucle cerrado mediante predicción de acciones a partir de observaciones visuales.
- Condicionamiento vídeo-a-acción: la política de acción explota las representaciones K/V del world model de vídeo.
- Modelado de vídeo (world model) heredado de Cosmos3-Nano, con VAE de Wan2.2 para la codificación visual.
- Procesamiento de múltiples vistas (`r3view`) e histórico de observaciones (`hist2`).
- Uso de máscaras generativas (`genmask`) y latente futuro (`futlat`) según la configuración de entrenamiento.
- Integración con el servidor de políticas de acción de cosmos-framework.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general o audio.

## Casos de uso

- Investigación en políticas de acción para manipulación robótica: el modelo se carga en el servidor de cosmos-framework con `--checkpoint-path` y `--config-file config.yaml`, y se evalúa en tareas de RoboDojo Sim.
- Reproducción de experimentos: al publicarse config.yaml y SHA256SUMS, un grupo de investigación puede replicar el ajuste y verificar la integridad de los pesos.
- Evaluación de world models como base para control: permite estudiar si las representaciones K/V de un modelo de vídeo son suficientes para derivar acciones sin entrenamiento conjunto.
- Benchmarking de políticas en simulación: sirve como punto de comparación frente a políticas entrenadas de forma independiente (por ejemplo, BC o diffusion policies) en el mismo entorno RoboDojo.
- Estudio de condicionamiento desacoplado de ruido: la separación de horarios de ruido entre vídeo y acción es un objeto de estudio interesante para quienes investigan modelos generativos aplicados a control.
- Prototipado de pipelines de robótica con LeRobot v3.0: el formato del dataset y la integración con cosmos-framework facilitan montar un pipeline completo de datos, entrenamiento y despliegue en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 32,9 GB en bf16, por lo que la inferencia requiere al menos ese orden de magnitud de memoria, más el VAE de Wan2.2 y las activaciones del world model.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, se requiere una GPU de centro de datos (A100 80 GB, H100) o varias GPU con paralelismo; no se documenta el esquema de despliegue.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) en bf16; requeriría cuantización, que no está documentada.
- Opciones de despliegue: servidor de políticas de acción de cosmos-framework (`--checkpoint-path <dir> --config-file config.yaml`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cosmos3-Nano + ActionDiT, RoboDojo) | World model + política de acción | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Cosmos3-Nano base | World model de vídeo | no disponible | no disponible | no disponible | Ecosistema Cosmos (NVIDIA) |
| Políticas de acción tipo diffusion policy / BC en RoboDojo | Política de control | variable | no aplica | variable | Repositorios de investigación |
| Wan2.2-TI2V-5B (solo VAE usado aquí) | Modelo de vídeo texto-imagen-vídeo | ~5B (VAE asociado) | no disponible | no disponible | Hugging Face (Wan-AI) |

La comparación cuantitativa no está disponible: no hay benchmarks ni métricas publicadas para este checkpoint.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial es incierto y requiere contactar con el autor.
- Es un artefacto de investigación con 0 descargas y 0 likes; no hay validación externa de su funcionamiento.
- El checkpoint es un DCP de rango único pensado para el servidor de cosmos-framework; no es directamente cargable en frameworks estándar como transformers.
- Requiere un VAE externo (Wan2.2 VAE) que debe descargarse por separado y configurarse en `vae_path`.
- El config.yaml contiene rutas locales sustituidas por marcadores de posición; es necesario adaptarlas antes de usarlo.
- Entrenado exclusivamente en RoboDojo Sim: probable brecha sim-to-real y escasa generalización fuera de ese dominio.
- No hay información sobre sesgos, alucinación (concepto poco aplicable a control) ni idiomas.
- No se documentan el número de parámetros ni el contexto, lo que dificulta estimar requisitos y comparar con alternativas.
- El nombre del checkpoint sugiere una configuración experimental concreta; no se garantiza que sea la mejor variante del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_r3view_genmask_futlat_ema
- VAE de referencia: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
