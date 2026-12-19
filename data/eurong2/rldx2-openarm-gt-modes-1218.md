# Eurong2/rldx2-openarm-gt-modes-1218

## Resumen

RLDX-2 OpenArm es un conjunto de checkpoints de política robótica (pipeline `robotics`) publicado por el usuario Eurong2, entrenado sobre el brazo robótico OpenArm. No es un modelo de lenguaje: se trata de un modelo de control visuomotor que, a partir de observaciones visuales, predice acciones y flujos de vídeo. El entrenamiento parte de un checkpoint sim-only de 60k pasos (con entrada de RGB y render del robot) y se afina con 7.412 episodios simulados más los rollouts reales de esa política (12-15 episodios, incluyendo todos los fallos).

El repositorio contiene cinco variantes entrenadas con distintas configuraciones de "ground truth" en las ventanas de rollout real: dos con LoRA (rgb_gt_lora y render_gt_lora) y tres que solo entrenan el DiT de acción (rgb_gt_dit, render_gt_dit e idm_dit, esta última como modelo de dinámica inversa). Cada variante incluye checkpoints a 1k y 10k pasos. El autor indica que el rendimiento real en lazo abierto (MAE de brazo derecho y mano) fue mejor a 1k que a 10k en todos los runs, y que `rgb_gt_lora` a 1k es el mejor punto de partida.

Su relevancia es acotada: es un experimento de investigación sobre adaptación de políticas simuladas a datos reales escasos, con un tamaño de repositorio de 572,6 GB y sin licencia ni idiomas declarados. No hay información pública de benchmarks ni de requisitos de despliegue más allá del script de servidor incluido en el repositorio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor menciona un "action DiT" y capas LoRA; no se detalla la arquitectura completa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en DCP, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las instrucciones de texto se usan como entrada y se dejan vacías en ventanas de rollout) |
| Licencia | no disponible |
| Formato de pesos | DCP (`.metadata` + `__*_0.distcp`) |
| Pipeline | robotics |
| Tamano del repositorio | 572,6 GB |
| Checkpoints por variante | 1k y 10k pasos |
| Variantes | rgb_gt_lora, render_gt_lora, rgb_gt_dit, render_gt_dit, idm_dit |

## Arquitectura y entrenamiento

La información disponible describe un modelo de política visuomotora que recibe RGB y render del robot y predice acciones, además de un flujo de vídeo en las variantes que no lo reciben como ground truth. El autor menciona explícitamente un "action DiT" (Diffusion Transformer para acciones) y entrenamiento con LoRA en dos de las variantes. No se especifica el backbone visual, el número de parámetros ni el mecanismo de difusión o flow matching empleado.

El entrenamiento parte de un checkpoint sim-only de 60k pasos y se ejecuta con batch 32 sobre 7.412 episodios simulados más 12-15 rollouts reales de esa política (todos los fallos, con la mitad de las ventanas muestreadas). En las ventanas de rollout la instrucción se deja vacía y se proporciona limpio uno o ambos flujos de vídeo; las ventanas simuladas se entrenan como antes. Las cinco variantes difieren en qué parte se entrena (LoRA o solo el DiT de acción) y en qué modalidad se da como ground truth: RGB real, render del robot, o ambos (en `idm_dit`, que actúa como dinámica inversa y solo predice acciones). Se desconoce si hubo RLHF, DPO u otras etapas de ajuste.

## Capacidades

- Predicción de acciones para el brazo robótico OpenArm (brazo derecho y mano) a partir de observaciones visuales.
- Predicción de flujos de vídeo (RGB o render) en las variantes `rgb_gt_*` y `render_gt_*`.
- Dinámica inversa en `idm_dit`: dadas ambas secuencias de vídeo, infiere las acciones.
- Acepta instrucciones textuales como entrada, aunque en las ventanas de rollout real se dejan vacías.
- Inferencia con pasos de difusión configurables (`num_steps`, por defecto 4) y guiado (`guidance`, por defecto 3,0) según el script de servidor.
- No dispone de tool calling, capacidades de agente, razonamiento multilingüe ni visión generalista fuera del dominio robótico.

## Casos de uso

- Evaluación de adaptación sim-a-real: usar `rgb_gt_lora` a 1k como política base y medir el MAE de brazo y mano en conjuntos reales no vistos, comparando con los checkpoints a 10k para estudiar el sobreajuste.
- Control en lazo abierto del brazo OpenArm: cargar el checkpoint con `policy_server_openarm.py` y reproducir las acciones predichas sobre las ventanas reales del índice `openarm_index`.
- Estudio de dinámica inversa: emplear `idm_dit` para etiquetar automáticamente acciones a partir de pares de vídeos (RGB y render) de demostraciones reales.
- Aumento de datos de entrenamiento: usar las variantes `rgb_gt_*` y `render_gt_*` para generar flujos de vídeo sintéticos condicionados a una modalidad dada como ground truth.
- Análisis de fallos de política: los rollouts reales incluyen todos los fallos, lo que permite entrenar y evaluar variantes centradas en recuperación de errores.
- Investigación de ajuste eficiente: comparar LoRA frente a ajuste completo del DiT de acción con el mismo presupuesto de datos reales (12-15 episodios).
- Reproducción de experimentos: el repositorio de código y los índices de episodios permiten repetir los runs con los mismos conjuntos de ventanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta cualitativamente que el MAE real en lazo abierto (brazo derecho y mano) fue mejor a 1k que a 10k pasos en todos los runs sobre conjuntos reales no vistos, y que `rgb_gt_lora` a 1k fue el mejor. No se proporcionan cifras numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 572,6 GB, pero no se indica el tamaño de cada checkpoint ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio incluido en el repositorio de código (`rj/policy_server_openarm.py`), con parámetros de carpeta, paso (1000 o 10000), puerto, `num_steps` y `guidance`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Modelo de investigación con datos reales muy escasos (12-15 rollouts): riesgo alto de sobreajuste, coherente con el empeoramiento observado a 10k pasos.
- El autor recomienda explícitamente usar el checkpoint de 1k, no el de 10k.
- Sin benchmarks numéricos ni evaluación estandarizada publicada: el rendimiento solo se describe de forma cualitativa.
- Depende de un pipeline de código externo (`openarm-mine`) y de un formato de pesos DCP poco habitual, lo que complica la integración con herramientas estándar.
- Dominio muy restringido (brazo OpenArm); no es transferible a otras tareas de robótica sin reentrenamiento.
- El tamaño del repositorio (572,6 GB) implica costes de almacenamiento y descarga considerables; la descarga selectiva por carpeta es posible con `hf download --include`.
- No hay información sobre sesgos, alucinación en el sentido de modelos de lenguaje, ni soporte multilingüe, porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-gt-modes-1218
- Código de serving: https://github.com/EuroMinyoung186/openarm-mine
