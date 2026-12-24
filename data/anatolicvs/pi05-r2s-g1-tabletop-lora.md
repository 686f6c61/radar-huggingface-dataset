# anatolicvs/pi05-r2s-g1-tabletop-lora

## Resumen

`anatolicvs/pi05-r2s-g1-tabletop-lora` es un conjunto de cuatro checkpoints (uno por semilla de entrenamiento) de pi0.5, el modelo de vision-language-action (VLA) de Physical Intelligence, ajustado con LoRA para controlar un humanoide Unitree G1 con manos Dex3-1 en una escena de sobremesa simulada en MuJoCo. La tarea consiste en caminar hasta la mesa, agarrar una lata de té, transportarla y colocarla; la política emite un comando de marcha (3 dimensiones), ambos brazos (14) y ambas manos (14), y una política de marcha aprendida aparte convierte ese comando en objetivos de pierna.

El modelo no parte de cero: se construye sobre `pi05_base` (base PaliGemma/Gemma 2B con un experto de acciones), aplicando LoRA de rango 16 sobre Gemma 2B y rango 32 sobre el experto de acciones, con lote 32, tasa de aprendizaje máxima 5e-5 con decaimiento coseno y chunks de acción de 10 pasos. El entrenamiento usa 300 episodios exitosos de un experto programado (dataset `anatolicvs/r2s-g1-tabletop-demos`).

Su relevancia es metodológica: prueba que la misma receta y escena usadas con un robot móvil funcionan también con un humanoide cuando una política de marcha independiente se encarga del equilibrio. El repositorio pesa 19,7 GB en Hugging Face (25,3 GB contando todos los archivos de las cuatro semillas), y cada carpeta `main_seedN/9999` contiene pesos y estadísticas de normalización del paso final 9999, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: columna Gemma 2B/PaliGemma con experto de acciones; ajuste con LoRA (rango 16 en Gemma 2B, rango 32 en el experto de acciones) |
| Parametros totales | No disponible de forma explícita; el checkpoint base es `pi05_base` y cada `main_seedN/9999` ocupa 6,3 GB en disco |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el repo distribuye pesos en el formato nativo de openpi (`params/`), sin variantes GGUF ni cuantizadas publicadas |
| Idiomas soportados | No disponible (el modelo es una política robótica con entrada visual y de estado, no un modelo de chat) |
| Licencia | Gemma Terms of Use (derivado de Gemma; incluye `LICENSE_GEMMA.txt` y `NOTICE`; restricciones de la sección 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | Checkpoint nativo de openpi (`params/` y `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

pi0.5 es un modelo de visión-lenguaje-acción que combina una columna de lenguaje-visión (Gemma 2B, heredada de la línea PaliGemma) con un experto de acciones que genera secuencias de acciones (chunks de 10 pasos en este ajuste). En esta variante se congelan los pesos base y se insertan adaptadores LoRA: rango 16 en la parte Gemma 2B y rango 32 en el experto de acciones. La política resultante produce un vector de 31 dimensiones por paso: 3 para el comando de marcha, 14 para los brazos y 14 para las manos Dex3-1. Un módulo de marcha aprendido traduce el comando de marcha en objetivos de pierna, de modo que el VLA no tiene que resolver el equilibrio.

El entrenamiento se realizó sobre 300 episodios exitosos generados por un experto programado en una escena MuJoCo propia (`anatolicvs/r2s-g1-tabletop-demos`), con lote 32, tasa de aprendizaje máxima 5e-5 con decaimiento coseno y 9999 pasos. Se entrenaron cuatro semillas (`main_seed0` a `main_seed3`); el estado del optimizador no se incluye. El código y la configuración están en `real2sim2real/policy` (`pi05_r2s_g1_lora`, lanzador `slurms/r2s_pi05.sh`, trabajo Slurm 26318539). El diseño persigue un flujo real2sim2real: misma escena, misma receta y validación de que la aproximación escala a un humanoide.

## Capacidades

- Generación de comandos de acción para un humanoide Unitree G1 con manos Dex3-1 en una tarea concreta de sobremesa: caminar hasta la mesa, agarrar la lata de té, transportarla y colocarla.
- Control multimodal: entrada visual (cámaras de la escena) más estado del robot, salida como comando de marcha, ángulos de brazos y valores de manos.
- Predicción en chunks de 10 pasos de acción, lo que reduce la frecuencia de inferencia necesaria.
- Coordinación con una política de marcha externa que convierte el comando de 3 dimensiones en objetivos de piernas, manteniendo el equilibrio.
- Capacidades de razonamiento lingüístico, tool calling, agentes o multilingüismo: no disponibles; es un modelo de política robótica, no un modelo conversacional.

## Casos de uso

- Investigación en manipulación con humanoides en simulación: replicar la tarea de sobremesa en MuJoCo con el modelo Unitree G1 del Menagerie y comparar las cuatro semillas para estudiar varianza y robustez.
- Validación real2sim2real de recetas VLA: usar estos checkpoints como referencia para comprobar si un pipeline de entrenamiento diseñado para robots móviles transfiere a humanoides cuando se separa la locomoción del VLA.
- Transferencia con adaptadores LoRA: servir como plantilla de ajuste LoRA sobre `pi05_base` (rango 16/32) para nuevas tareas de manipulación, reutilizando el lanzador y la configuración publicados.
- Integración en pipelines de openpi: desplegar el checkpoint vía `openpi_r2s serve` en un puerto local y conectarlo a un entorno MuJoCo para evaluaciones automatizadas de episodios.
- Estudio de la política de marcha: analizar cómo el comando de 3 dimensiones generado por pi0.5 interactúa con la política de marcha aprendida y qué errores de agarre derivan de la planificación de locomoción.
- Benchmarks comparativos entre humanoides y robots móviles: contrastar resultados con el checkpoint hermano `pi05-r2s-tidybot-tabletop-lora` sobre la misma escena y receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye los resultados de rollout de las semillas 1, 2 y 3 en `results/pi05_g1_main_seed*.json` (33,4 KB cada uno), pero la model card no reproduce métricas numéricas y la evaluación de la semilla 0 no generó archivo de resultados.

## Requisitos de hardware

- Tamaño del checkpoint: 6,3 GB por semilla en disco (`main_seedN/9999`); el repo completo ocupa 19,7 GB en Hugging Face y 25,3 GB sumando todos los archivos y resultados.
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño del checkpoint (base Gemma 2B más experto de acciones) es razonable esperar un consumo de una GPU con al menos 16-24 GB en precisión nativa, aunque el dato no se publica.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se realizó en un clúster Slurm (trabajo 26318539) cuya GPU no se especifica.
- Encaje en GPU de consumo: no confirmado. El tamaño de pesos permite teóricamente ejecutar modelos de esta escala en tarjetas como RTX 4090, pero no hay confirmación publicada del autor.
- Opciones de despliegue: servidor de inferencia de openpi (`python -m real2sim2real.policy.openpi_r2s serve --config pi05_r2s_g1_lora --checkpoint ... --port 8000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias de entorno: MuJoCo con el modelo Unitree G1 + Dex3-1 de MuJoCo Menagerie, la política de marcha aprendida (`anatolicvs/g1-dex3-walking-policy`) y las estadísticas de normalización incluidas en `assets/`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/pi05-r2s-g1-tabletop-lora` | VLA pi0.5 + LoRA para humanoide G1 | Checkpoint de 6,3 GB por semilla (base pi0.5 con Gemma 2B) | No disponible | Rollouts en `results/` para semillas 1-3, sin métricas publicadas | Gemma Terms of Use | Hugging Face y Kaggle |
| `anatolicvs/pi05-r2s-tidybot-tabletop-lora` | VLA pi0.5 + LoRA para robot móvil TidyBot, misma escena y receta | No disponible | No disponible | No disponible | Gemma Terms of Use | Hugging Face |
| `anatolicvs/g1-dex3-walking-policy` | Política de marcha aprendida para Unitree G1 con manos Dex3-1 | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| `pi05_base` (Physical Intelligence, openpi) | Modelo base VLA pi0.5 | Gemma 2B + experto de acciones | No disponible | No disponible | Gemma Terms of Use (código Apache-2.0) | GitHub de openpi |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que la política nunca se ejecutó en un robot real.
- Dependencia fuerte del entorno: exige las mismas cámaras, disposición de estado, política de marcha y normalización que la escena de entrenamiento; cualquier cambio de sensores o cinemática invalida el modelo.
- Entrenado únicamente sobre 300 episodios de un experto programado en una escena concreta; no hay evidencia de generalización a otros objetos, posiciones o tareas.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero una política entrenada solo con éxitos puede fallar silenciosamente fuera de distribución; no se han publicado tasas de fallo.
- La semilla 0 no tiene archivo de resultados de rollout, por lo que no hay datos de evaluación para esa semilla.
- Licencia Gemma Terms of Use: el uso está sujeto a la sección 3.2 y a la Gemma Prohibited Use Policy, y las restricciones deben transmitirse a cualquier tercero que reciba los pesos.
- Atribución obligatoria: los objetos 3D de R2S2R (InSpatio Team) usados en las imágenes de cámara son CC BY 4.0 y requieren mención; el modelo Unitree G1 del Menagerie es BSD-3-Clause y openpi es Apache-2.0.
- El repo no incluye estado del optimizador, así que no se puede reanudar el entrenamiento desde estos checkpoints.
- Longitud de contexto, idiomas y tipos de cuantización no están disponibles; no asumir compatibilidad con formatos GGUF ni con motores de inferencia genéricos.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/anatolicvs/pi05-r2s-g1-tabletop-lora>
- Mismo modelo en Kaggle: <https://www.kaggle.com/models/aytacozkan/pi05-r2s-g1-tabletop-lora>
- Código y lección (real2sim2real/policy): <https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/policy>
- Dataset de demostraciones: <https://huggingface.co/datasets/anatolicvs/r2s-g1-tabletop-demos>
- Escena de sobremesa: <https://huggingface.co/datasets/anatolicvs/r2s-tabletop-scene>
- Política de marcha del G1: <https://huggingface.co/anatolicvs/g1-dex3-walking-policy>
- Checkpoint hermano para TidyBot: <https://huggingface.co/anatolicvs/pi05-r2s-tidybot-tabletop-lora>
- openpi (Physical Intelligence): <https://github.com/Physical-Intelligence/openpi>
- Objetos 3D R2S2R (InSpatio Team): <https://huggingface.co/datasets/inspatio/R2S2R>
- MuJoCo Menagerie (Unitree G1 con manos Dex3-1): <https://github.com/google-deepmind/mujoco_menagerie>
- Gemma Terms of Use: <https://ai.google.dev/gemma/terms>
- Gemma Prohibited Use Policy: <https://ai.google.dev/gemma/prohibited_use_policy>
