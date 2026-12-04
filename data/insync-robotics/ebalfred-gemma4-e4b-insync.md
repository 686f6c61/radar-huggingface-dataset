# insync-robotics/ebalfred-gemma4-e4b-insync

## Resumen

InSync EB-ALFRED Planner (Gemma-4-E4B-it) es un modelo vision-lenguaje desarrollado por insync-robotics que actúa como planificador de "Sistema 2" para el entorno de robótica doméstica EB-ALFRED de EmbodiedBench. Partiendo de google/gemma-4-E4B-it, el modelo se entrena en dos etapas: primero un ajuste supervisado (SFT) sobre trazas de planificación y después un entrenamiento con aprendizaje por refuerzo (InSync RL) que penaliza las inconsistencias entre el plan generado y lo que el ejecutor simbólico de habilidades ("Sistema 1", basado en AI2-THOR) realmente ejecuta.

La innovación principal es el uso de un verificador de estado del mundo basado en reglas durante el entrenamiento: cada comando se comprueba contra el estado antes y después de la ejecución, y las inconsistencias verificadas se penalizan en la recompensa (R = S − λV, con λ = 0,5 y un suelo de éxito de 0,2). El verificador solo se usa en entrenamiento y el Sistema 1 permanece congelado. El resultado es un planificador que emite planes en el esquema JSON de EmbodiedBench y que replanifica a partir del feedback cuando una acción falla.

El modelo es relevante ahora porque demuestra que el RL con verificación de consistencia mejora sustancialmente la fiabilidad de la planificación agéntica: alcanza un 80,7 % de éxito en EB-ALFRED (frente al 74,3 % de GRPO y el 69,7 % de GiGPO sobre la misma base) y reduce las inconsistencias verificadas a 2,83 por cada 100 acciones, 5,0 veces menos que GRPO. Además, transfiere sin entrenamiento específico a EB-Habitat con un 53,7 % de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Gemma 4 E4B-it), usado como planificador Sistema 2 |
| Parametros totales | 7.996.156.490 (~8,0 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers; compatible con Transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es un Gemma-4-E4B-it (familia Gemma 4, variante E4B, vision-lenguaje) ajustado en dos fases. La primera fase es un SFT sobre 19.819 trazas de planificación que produce el modelo base `ebalfred-gemma4-e4b-sft`. La segunda fase es InSync RL, que parte de 3.618 estados iniciales de RL y usa el modelo SFT como referencia KL. El entrenamiento se implementa sobre verl y vLLM, con el entorno EmbodiedBench y el ejecutor simbólico de habilidades de EB-ALFRED sobre AI2-THOR como Sistema 1 congelado.

La contribución técnica es la función de recompensa con verificación de consistencia: un verificador de estado del mundo basado en reglas comprueba cada comando antes y después de su ejecución, y las inconsistencias verificadas se penalizan con λ = 0,5 por unidad, con un suelo de éxito de 0,2. La entrada del modelo es el prompt de EB-ALFRED (tarea, lista de habilidades e historial de feedback) junto con el frame actual, y la salida es un plan en el esquema JSON de EmbodiedBench. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de trazas y estados.

## Capacidades

- Planificación de tareas de robótica doméstica en el entorno EB-ALFRED, emitiendo planes en el esquema JSON de EmbodiedBench.
- Replanificación a partir del feedback cuando una acción falla, manteniendo la coherencia con lo que el Sistema 1 ha ejecutado realmente.
- Procesamiento de imagen y texto (pipeline image-text-to-text): recibe el frame actual junto con el prompt de la tarea.
- Razonamiento de tipo "Sistema 2" sobre listas de habilidades e historial de interacción.
- Transferencia cero a EB-Habitat sin entrenamiento específico en ese entorno (53,7 % de éxito).
- Decodificación restringida por esquema JSON para garantizar planes sintácticamente válidos.
- Modo thinking desactivado por defecto: el modelo se entrenó y evaluó con `enable_thinking: false`.
- No se documentan en la información disponible capacidades de tool calling genérico, agentes multi-paso fuera de EmbodiedBench ni soporte multilingüe.

## Casos de uso

- Planificación en robótica doméstica simulada: el modelo genera el plan de alto nivel que un ejecutor simbólico de habilidades ejecuta en AI2-THOR, lo que permite montar un bucle completo de Sistema 2 + Sistema 1 en investigación de agentes encarnados.
- Replanificación ante fallos de ejecución: gracias a su entrenamiento con feedback, el modelo puede recibir el historial de acciones fallidas y emitir un plan alternativo, reduciendo los bucles improductivos en entornos con acciones no deterministas.
- Investigación en aprendizaje por refuerzo para agentes: sirve como referencia reproducible para comparar InSync RL frente a GRPO y GiGPO sobre la misma base Gemma-4-E4B-it.
- Evaluación de transferencia entre entornos: su 53,7 % de éxito en EB-Habitat sin entrenamiento específico lo hace útil para estudiar la generalización de planificadores entre dominios de EmbodiedBench.
- Prototipado de asistentes de manipulación en simulación: con 8 B de parámetros y pesos bf16, se puede servir con vLLM en una o dos GPU para iterar sobre nuevas tareas domésticas.
- Generación de datos de planificación: sus planes en JSON pueden usarse como datos sintéticos o como referencia para entrenar ejecutores o evaluar la coherencia de otros planificadores.
- Docencia y demostraciones de planificación agéntica: el modelo y sus scripts de evaluación permiten reproducir el pipeline completo de EmbodiedBench con resultados y intervalos de confianza bootstrap.

## Benchmarks y rendimiento

Resultados publicados en la model card. SR: tasa de éxito (%). Inc.: inconsistencias verificadas por cada 100 acciones ejecutadas. 300 episodios por benchmark, decodificación greedy.

| Modelo | EB-ALFRED SR (%) | EB-ALFRED Inc. | EB-Habitat SR (%) zero-shot |
|---|---|---|---|
| InSync (este modelo) | 80,7 | 2,83 | 53,7 |
| GRPO | 74,3 | 14,24 | 39,3 |
| GiGPO | 69,7 | 12,19 | 39,7 |
| SFT | 55,7 | 16,86 | 38,3 |

Referencia adicional en EB-ALFRED:

| Modelo | SR (%) | Inc. |
|---|---|---|
| GPT-6-Astra (propietario) | 89,0 | 0,16 |
| GPT-5.6 (propietario) | 78,3 | 0,54 |
| RoboAgent-3B | 67,0 | no disponible |
| WAP-7B | 62,7 | no disponible |
| RoboGPT-R1-3B (Qwen2.5-VL) | 55,3 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,996 B de parámetros en bf16, los pesos ocupan aproximadamente 16 GB; en FP8 unos 8 GB y en cuantización de 4 bits unos 4-5 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servir el modelo en bf16 con margen para el procesador de imágenes y el contexto; los scripts de evaluación usan vLLM con dos GPU (`VLLM_GPUS=0,1`).
- Consumer GPU: cabe en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en bf16 ajustado o FP8; en 4 bits podría caber en GPU de 8-12 GB, aunque no hay datos publicados de esta configuración.
- Opciones de despliegue: vLLM es la vía documentada y la usada en la evaluación; al ser formato Transformers, también es desplegable con TGI u otras pilas compatibles. No se documentan GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: usar greedy decoding, temperatura 0 y decodificación restringida al esquema JSON; un placeholder `<|image|>` por imagen cuando se construyen peticiones vLLM manualmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EB-ALFRED SR (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSync EB-ALFRED Planner | ~8,0 B | no disponible | 80,7 | Apache 2.0 | Hugging Face |
| GRPO (misma base Gemma-4-E4B-it) | ~8,0 B | no disponible | 74,3 | Apache 2.0 (base) | no disponible como checkpoint independiente |
| GiGPO (misma base Gemma-4-E4B-it) | ~8,0 B | no disponible | 69,7 | Apache 2.0 (base) | no disponible como checkpoint independiente |
| RoboGPT-R1-3B (Qwen2.5-VL) | 3 B | no disponible | 55,3 | no disponible | no disponible |
| WAP-7B | 7 B | no disponible | 62,7 | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para el esquema de planificación de EmbodiedBench y EB-ALFRED; su uso fuera de ese pipeline (por ejemplo, como asistente general) no está validado.
- El modo thinking debe permanecer desactivado; activarlo se aleja de la configuración de entrenamiento y evaluación.
- La decodificación debe ser greedy, con temperatura 0 y restricción al esquema JSON; en otro modo los resultados pueden degradarse.
- Dependencia del verificador solo en entrenamiento: la coherencia con el Sistema 1 está incentivada, pero no garantizada en producción, y las inconsistencias verificadas no son cero (2,83 por 100 acciones).
- Riesgo de alucinación en la planificación: el modelo puede emitir planes sintácticamente válidos pero inviables si el estado del mundo difiere del esperado.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones de la base Gemma-4-E4B-it de Google, que pueden imponer términos adicionales.
- La evaluación se limita a 300 episodios por benchmark con intervalos de confianza bootstrap; la varianza en entornos reales puede ser mayor.
- No hay datos publicados de cuantización, latencia ni throughput, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/ebalfred-gemma4-e4b-insync
- Modelo SFT base: https://huggingface.co/insync-robotics/ebalfred-gemma4-e4b-sft
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/insync-robotics/ebalfred-insync-data
- Paper: https://arxiv.org/abs/2612.04415
- Código: https://github.com/InSync-robotics/InSync
- Página del proyecto: https://InSync-robotics.github.io
- Evaluación en EmbodiedBench: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/README.md#evaluation
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
- verl: https://github.com/verl-project/verl
- vLLM: https://github.com/vllm-project/vllm
