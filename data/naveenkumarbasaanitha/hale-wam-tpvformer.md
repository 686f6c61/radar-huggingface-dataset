# naveenkumarbasaanitha/hale-wam-tpvformer

## Resumen

HALE-WAM TPVFormer es un conjunto de checkpoints multi-etapa para un pipeline de tipo World-Action Model (WAM) y Vision-Language-Action (VLA) orientado a robótica, publicado por el usuario naveenkumarbasaanitha en Hugging Face bajo licencia MIT. El modelo combina una arquitectura TPVFormer (Tri-Perspective View, habitualmente empleada para representaciones 3D de escenas) con un esquema de entrenamiento en tres fases: preentrenamiento con vídeo egocéntrico de manos humanas, midtraining mediante behavior cloning en el simulador MuJoCo ALOHA y postentrenamiento con refuerzo (PPO y GRPO) usando un juez de recompensa basado en el modelo de visión-lenguaje LiquidAI/LFM3-VL-2B.

El repositorio no contiene una model card convencional con especificaciones de parámetros, contexto o benchmarks, sino un README que documenta la estructura de directorios, los comandos de entrenamiento y las visualizaciones por etapa. El tamaño total del repositorio es de 11,6 GB, lo que sugiere checkpoints de varios miles de millones de parámetros, aunque el dato exacto no está publicado. Es relevante ahora porque ejemplifica una tendencia creciente: pipelines VLA entrenados con refuerzo y jueces VLM para control robótico en simulación, con artefactos reproducibles (configs YAML, métricas y rollouts visuales) liberados abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPVFormer (Tri-Perspective View) combinada con pipeline World-Action Model / VLA; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`*.pt`) |

## Arquitectura y entrenamiento

La arquitectura se identifica en los tags como TPVFormer, un backbone de representación 3D por vistas tri-perspectiva, integrado en un pipeline denominado HALE-WAM (World-Action Model) con capacidades VLA. El entrenamiento se organiza en tres etapas documentadas en el README:

- **Stage 1 (pretrain):** preentrenamiento con vídeo egocéntrico de manos humanas (`jesbu1/egodex_rfm`, `egodex_test`), lo que aporta priors de interacción manual y percepción egocéntrica.
- **Stage 2 (midtrain):** behavior cloning en el entorno simulado MuJoCo ALOHA (`simulation_bc`), inicializado desde el checkpoint de la etapa 1 mediante `--init_from`.
- **Stage 3 (post-train):** ajuste con aprendizaje por refuerzo en dos variantes, PPO (`posttrain/`) y GRPO (`posttrain_grpo/`), empleando `LiquidAI/LFM3-VL-2B` como juez de recompensa.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada de los datasets ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico y generación de acciones en entornos simulados (MuJoCo ALOHA).
- Modelado de mundo y acción (World-Action Model) con representaciones 3D TPVFormer.
- Percepción visual egocéntrica derivada del preentrenamiento con vídeo de manos humanas.
- Aprendizaje por refuerzo con PPO y GRPO guiado por un juez VLM externo.
- Behavior cloning en simulación como etapa intermedia.
- Capacidades de visión-lenguaje-acción (VLA) según los tags del repositorio.
- Soporte de tool calling, agentes multi-paso o capacidades multilingües: no disponible.

## Casos de uso

- **Investigación en VLA y WAM:** el repositorio ofrece checkpoints por etapa, configs YAML resueltas y métricas (`fidelity.json`, `results.json`), lo que permite reproducir y comparar pipelines de preentrenamiento, midtraining y RL en robótica simulada.
- **Behavior cloning en MuJoCo ALOHA:** la etapa 2 proporciona un checkpoint inicializado desde vídeo egocéntrico humano, útil para experimentos de transferencia de priors humanos a manipulación simulada.
- **Ajuste por refuerzo con jueces VLM:** las etapas 3a y 3b permiten evaluar PPO frente a GRPO usando `LiquidAI/LFM3-VL-2B` como juez de recompensa, un patrón aplicable a otros entornos robóticos.
- **Generación de rollouts visuales para depuración:** los GIFs por época (`quadrant.gif`, `rollout_model_view.gif`, `rollout_task.gif`) sirven para inspeccionar cualitativamente el comportamiento del policy en cada etapa.
- **Punto de partida para fine-tuning robótico:** al estar bajo licencia MIT y en formato PyTorch, los checkpoints pueden reutilizarse como inicialización en proyectos de manipulación con distintos simuladores o datasets.
- **Estudio de representaciones 3D con TPVFormer:** el uso de TPVFormer en un pipeline VLA permite investigar cómo las representaciones tri-perspectiva afectan al control y a la fidelidad del modelo de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye métricas internas por etapa (`fidelity.json`, `results.json` en la etapa 3), pero sus valores no aparecen en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita; el repositorio ocupa 11,6 GB, lo que sugiere checkpoints de varios miles de millones de parámetros y requisitos de VRAM en el rango de 24-80 GB según precisión y cuantización.
- **GPU recomendadas:** no disponibles; por el tamaño del repo, se esperan GPUs de gama alta (A100, H100) para entrenamiento y GPUs de 24 GB o superiores para inferencia.
- **Consumer GPU:** no confirmado; probablemente viable en RTX 4090 (24 GB) con cuantización o carga en fp16 si el checkpoint cabe en memoria.
- **Opciones de despliegue:** el README documenta entrenamiento con `make pretrain`, `make midtrain`, `make vlm-ppo-small` y `make vlm-grpo-small`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas (parámetros, contexto, benchmarks o licencia de modelos comparables no están publicados). El modelo pertenece a la categoría de pipelines VLA/WAM para robótica simulada, donde alternativas habituales incluyen familias como OpenVLA, Octo o RT-2, pero no hay datos en la información proporcionada para comparar de forma rigurosa.

## Limitaciones y advertencias

- **Ausencia de model card convencional:** no se publican parámetros, contexto, idiomas, cuantizaciones ni benchmarks, lo que dificulta evaluar el modelo antes de descargarlo.
- **Entrenamiento exclusivamente en simulación:** las etapas 2 y 3 se realizan en MuJoCo ALOHA; no hay evidencia de transferencia a robots reales.
- **Dependencia de un juez VLM externo:** el postentrenamiento con PPO y GRPO depende de `LiquidAI/LFM3-VL-2B` como juez de recompensa, lo que introduce sesgos y limitaciones heredadas de ese modelo.
- **Riesgo de sobreajuste al simulador:** el behavior cloning y el RL en un único entorno simulado pueden degradar el rendimiento fuera de la distribución de entrenamiento.
- **Licencia MIT:** permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias de los datasets (`jesbu1/egodex_rfm`) y del juez VLM.
- **Repositorio con 0 descargas y 0 likes:** no hay evidencia comunitaria de validación ni reportes de terceros.
- **Tamaño del repo (11,6 GB):** requiere espacio en disco y ancho de banda considerables para su descarga y uso.

## Enlaces

- Hugging Face: https://huggingface.co/naveenkumarbasaanitha/hale-wam-tpvformer
- Dataset de preentrenamiento citado: `jesbu1/egodex_rfm` (referenciado en la model card, sin URL directa proporcionada)
- Juez de recompensa citado: `LiquidAI/LFM3-VL-2B` (referenciado en la model card, sin URL directa proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
