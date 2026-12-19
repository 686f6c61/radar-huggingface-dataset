# anatolicvs/pi05-r2s-g1-tabletop-lora

## Resumen

`anatolicvs/pi05-r2s-g1-tabletop-lora` es un adaptador LoRA sobre el modelo vision-language-action (VLA) pi0.5 de Physical Intelligence, ajustado para controlar un robot humanoide Unitree G1 con manos Dex3-1 en una escena de sobremesa simulada en MuJoCo. La política recibe observaciones visuales y de estado, y emite comandos de locomoción (3 dimensiones), brazos (14) y manos (14); una política de marcha aprendida convierte el comando de locomoción en consignas para las piernas. La tarea concreta es caminar hasta una mesa, agarrar una lata de té, transportarla y colocarla.

El modelo parte del checkpoint `pi05_base` de openpi y aplica LoRA de rango 16 sobre el backbone Gemma 2B y de rango 32 sobre el experto de acciones. Se entrenó con 300 episodios exitosos de un experto programado (dataset `anatolicvs/r2s-g1-tabletop-demos`), batch 32, learning rate pico de 5e-5 con decaimiento coseno y chunk de acciones de 10 pasos, durante 10.000 pasos y con cuatro semillas independientes (seed0 a seed3). El repositorio pesa 19,7 GB y contiene los checkpoints finales (paso 9999) de cada semilla, más los ficheros de resultados de las semillas 1 a 3.

Es relevante porque muestra un flujo completo de real2sim2real para robótica humanoide con un VLA de código abierto, publicando los pesos, las estadísticas de normalización y los resultados de rollout de varias semillas, lo que permite reproducir y auditar el ajuste sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: backbone Gemma 2B con adaptadores LoRA (rango 16) y experto de acciones con LoRA (rango 32); salida de chunk de 10 pasos |
| Parametros totales | no disponible (el repo contiene checkpoints de 6,3 GB por semilla, sin desglose de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no se documentan capacidades lingüísticas) |
| Licencia | Gemma Terms of Use (derivado de Gemma/PaliGemma); código openpi Apache-2.0; datos de entrenamiento obra propia Apache-2.0 |
| Formato de pesos | Checkpoint openpi (`params/` y `assets/` con estadísticas de normalización); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La política es un VLA pi0.5 construido sobre openpi. El backbone lingüístico-visual es Gemma 2B, sobre el que se aplica LoRA de rango 16; el experto de acciones lleva LoRA de rango 32. La política produce un chunk de acciones de 10 pasos que codifica un comando de marcha de 3 dimensiones, 14 dimensiones para ambos brazos y 14 para ambas manos. Una política de marcha aprendida (entrenada aparte) traduce el comando de marcha en objetivos de pierna, de modo que el VLA no controla directamente las articulaciones de las piernas.

El entrenamiento usó 300 episodios exitosos generados por un experto programado en una escena MuJoCo propia (dataset `anatolicvs/r2s-g1-tabletop-demos`), con batch 32, learning rate pico de 5e-5 con decaimiento coseno y 10.000 pasos. Se lanzaron cuatro semillas (job Slurm 26318539) y se publican los checkpoints del paso 9999 sin estado del optimizador. Los resultados de rollout están en `results/pi05_g1_main_seed{1,2,3}.json`; la evaluación de seed0 no generó fichero de resultados. El código y la configuración están en `real2sim2real/policy` (`pi05_r2s_g1_lora`, `openpi_r2s.py`) con el lanzador `slurms/r2s_pi05.sh`.

## Capacidades

- Control robótico de un humanoide Unitree G1 con manos Dex3-1 en tarea de sobremesa: caminar hasta la mesa, agarrar una lata de té, transportarla y colocarla.
- Política vision-language-action: consume observaciones de cámara y estado del robot y emite comandos de marcha, brazos y manos.
- Salida en chunks de acciones de 10 pasos, adecuada para control a frecuencia de política en simulación.
- Integración con el servidor de inferencia de openpi (`python -m real2sim2real.policy.openpi_r2s serve`).
- Entrenamiento con LoRA, lo que permite ajustar el modelo con recursos moderados frente a un fine-tuning completo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo: el modelo está especializado en la tarea de manipulación descrita.

## Casos de uso

- Investigación en VLA para humanoides: usar los cuatro checkpoints como línea base reproducible para comparar técnicas de ajuste (LoRA frente a full fine-tuning) en una tarea de manipulación concreta.
- Evaluación de robustez entre semillas: los resultados de rollout de las semillas 1 a 3 permiten medir la varianza del entrenamiento y elegir la semilla más estable antes de desplegar.
- Desarrollo de flujos real2sim2real: el pipeline (escena MuJoCo, experto programado, política de marcha, VLA) sirve de plantilla para trasladar tareas de sobremesa a un robot real una vez validada la simulación.
- Generación de datos sintéticos: la política entrenada puede generar rollouts adicionales en MuJoCo para aumentar el dataset de demostraciones o para entrenar políticas de marcha.
- Integración en un servidor de políticas: el modo `serve` de openpi expone la política por red (puerto 8000), lo que permite conectarla a un bucle de control externo o a un entorno de simulación distribuido.
- Estudio de adaptación con LoRA en robótica: la configuración concreta (rango 16 en Gemma 2B, rango 32 en el experto de acciones, LR 5e-5) es un punto de partida documentado para ajustar pi0.5 a otras tareas de mesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros de resultados de rollout (`results/pi05_g1_main_seed1.json`, `seed2`, `seed3`) para la tarea de sobremesa, pero no se proporcionan métricas numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint de semilla ocupa 6,3 GB en disco, por lo que la inferencia en precisión nativa requiere al menos ese orden de memoria más el estado de la política de marcha y los búferes de observación.
- GPU recomendadas: no disponible; por el tamaño del backbone (Gemma 2B más experto de acciones) cabría esperar GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090), pero el autor no lo documenta.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: servidor de openpi (`python -m real2sim2real.policy.openpi_r2s serve --config pi05_r2s_g1_lora --checkpoint ... --port 8000`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repo completo ocupa 19,7 GB (25,3 GB según el recuento de ficheros de la model card); descargar solo una semilla con `hf download ... --include "main_seed1/*"` reduce el espacio a unos 6,3 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/pi05-r2s-g1-tabletop-lora` | VLA pi0.5 + LoRA para Unitree G1 en MuJoCo | no disponible (checkpoint 6,3 GB) | no disponible | Gemma Terms of Use | Hugging Face, 4 semillas |
| `pi05_base` (openpi, Physical Intelligence) | VLA base pi0.5 | no disponible | no disponible | Gemma Terms of Use | GitHub openpi / checkpoints |
| Políticas de imitación específicas de tarea (p. ej. ACT/DP) | Políticas de imitación | no disponible | no disponible | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente a `pi05_base` es el ajuste LoRA específico para la tarea de sobremesa del G1 y la publicación de resultados de varias semillas.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot real, según la propia model card.
- Requiere exactamente las mismas cámaras, disposición de estado, política de marcha y normalización que la escena de entrenamiento; cualquier cambio de escena o de sensores invalida la política.
- Licencia Gemma Terms of Use: los pesos son un derivado de Gemma y están sujetos a las restricciones de uso de la sección 3.2, incluida la Gemma Prohibited Use Policy; estas restricciones deben transmitirse a terceros.
- Riesgo de alucinación y sesgos: no se documentan análisis; al ser una política de control, el fallo se manifiesta como acciones incorrectas o agarres fallidos más que como texto inventado.
- La evaluación de seed0 no generó fichero de resultados, por lo que solo hay métricas de rollout de tres de las cuatro semillas.
- El estado del optimizador no está incluido, lo que impide reanudar el entrenamiento desde el paso 9999.
- No se documentan capacidades lingüísticas ni multilingües; el modelo no debe usarse como modelo de lenguaje general.
- Atribución obligatoria: los objetos 3D de R2S2R (InSpatio Team) están bajo CC BY 4.0 y el modelo Unitree G1 de MuJoCo Menagerie bajo BSD-3-Clause.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/pi05-r2s-g1-tabletop-lora
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-g1-tabletop-demos
- Código del pipeline (real2sim2real/policy): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/policy
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Objetos 3D R2S2R (InSpatio Team, CC BY 4.0): https://huggingface.co/datasets/inspatio/R2S2R
- MuJoCo Menagerie (Unitree G1 con manos Dex3-1, BSD-3-Clause): https://github.com/google-deepmind/mujoco_menagerie
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
