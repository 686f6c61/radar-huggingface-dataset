# manyuan97/SPAR-9B-RL-RoboDojo

## Resumen

SPAR-9B-RL-RoboDojo es un checkpoint de un modelo de visión-lenguaje-acción (VLM) orientado al control robótico nativo, desarrollado por Meituan Robotics y publicado en el marco del proyecto SPAR (*Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment*). Se construye sobre el backbone `Qwen/Qwen3.5-9B` sin modificar la arquitectura ni añadir cabezas de acción: el modelo emite directamente comandos de control bimanual de 14 grados de libertad en forma de deltas de efector final (ΔEEF) en JSON, dentro del espacio de tokens original del modelo base.

El checkpoint corresponde a la etapa 3 del ciclo de entrenamiento (RL online multi-tarea bimanual a escala completa sobre RoboDojo) y opera en modo "0-CoT Fast", es decir, sin cadena de razonamiento: genera directamente la acción tras una prefill mínima. Su relevancia radica en que demuestra que un VLM de 9.400 millones de parámetros puede servir simultáneamente como agente robótico de control y como modelo generalista de visión-lenguaje, con transferencia zero-shot a RoboTwin 2.0 y LIBERO y una latencia P50 de 176,0 ms con tres cámaras sobre una única GPU de consumo (RTX 5090D, 7,8 GiB).

La licencia es Apache 2.0 y el repo ocupa 18,8 GB en formato safetensors, con 76 descargas registradas en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-9B: 24 capas Gated DeltaNet + 8 capas de atención completa |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio indicada en la model card; el entrenamiento CoSFT usó 27,8K de contexto) |
| Tipos de cuantizacion | no disponible (la model card indica `--dtype bfloat16` para vLLM; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (heredados del backbone Qwen3.5-9B; no se detallan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` sin modificaciones: 24 capas Gated DeltaNet y 8 capas de atención completa, sin cabezas de acción adicionales ni cirugía de vocabulario. La acción robótica se representa como JSON de 14-DoF dual-arm ΔEEF emitido en el espacio de tokens nativo del modelo. El entrenamiento sigue un ciclo de varias etapas: CPT encarnado conjunto con aproximadamente 45.000 millones de tokens, CoSFT con contexto de 27,8K y, finalmente, RL online multi-turno a escala completa sobre tareas bimanuales de RoboDojo. La etapa de RL emplea Frontier-Discounted Policy Optimization (FDPO) con anclaje KL (`beta_KL = 0.01`) y se inicializa desde `SPAR-9B-CoSFT`, entrenando estrictamente con tareas RoboDojo sin replay de LIBERO, RoboTwin 2.0 ni de datos VLM.

El modo de control es "0-CoT Fast": el modelo usa etiquetas think vacías seguidas de la acción directa en JSON. Para que la tokenización BPE de números negativos coincida con la del entrenamiento, la model card recomienda prellenar hasta los dos puntos de apertura de la coordenada mediante `build_bpe_safe_json_prefill` (en `spar.protocol`), sin espacios finales. El despliegue se realiza con vLLM (`--dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) o con el stack de servicio para una sola RTX 5090D incluido en el repositorio.

## Capacidades

- Control robótico bimanual nativo de 14 DoF mediante emisión directa de JSON ΔEEF en el espacio de tokens del modelo.
- Modo 0-CoT Fast: generación directa de acciones sin cadena de razonamiento intermedia, con etiquetas think vacías.
- Percepción visual multi-cámara: la evaluación de latencia se realiza con tres cámaras simultáneas.
- Capacidad VLM generalista retenida: 73,00 % en un conjunto de 16 benchmarks VLM (59.214 muestras), +4,84 pp sobre Qwen3.5-9B base.
- Transferencia zero-shot a RoboTwin 2.0 (bimanual) y a LIBERO (un solo brazo: LIBERO-2000, Plus y Pro).
- Razonamiento multi-etapa en tareas de manipulación: la suite `5-Hard` evalúa cadenas de subtareas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no detalladas; dependen del backbone Qwen3.5-9B.
- Capacidades de visión, audio o thinking mode adicionales: no disponibles.

## Casos de uso

- Control de robots bimanuales en producción: el modelo emite directamente comandos ΔEEF de 14 DoF en JSON, por lo que puede integrarse en el bucle de control de un robot de dos brazos sin un planificador intermedio ni cabezas de acción específicas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 7,8 GiB de uso y 176,0 ms P50 sobre una RTX 5090D con tres cámaras, es adecuado para laboratorios o células robóticas donde no hay presupuesto para A100/H100.
- Evaluación de políticas en simulación y transferencia a hardware: el checkpoint transfiere zero-shot a RoboTwin 2.0 (50,00 %) y LIBERO (94,05 % en LIBERO-2000), lo que permite validar políticas en simuladores antes de desplegarlas en el robot real.
- Agente robótico con percepción visual y lenguaje: al conservar el 73,00 % en el conjunto de 16 benchmarks VLM, el mismo modelo puede interpretar instrucciones en lenguaje natural y generar la acción correspondiente sin cambiar de modelo.
- Investigación en RL para robótica: el checkpoint sirve como referencia reproducible de la etapa 3 (RL online multi-tarea con FDPO y anclaje KL) para comparar métodos de post-entrenamiento robótico sobre VLMs.
- Servicio de inferencia de bajo coste con vLLM: la model card proporciona comandos de servicio (`vllm serve ... --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y un endpoint compatible con la API de OpenAI, lo que facilita integrarlo en pipelines existentes.
- Tareas de manipulación multi-etapa: la suite `5-Hard` (37,69 %, 37,7× PEAR-27B) indica que el modelo puede abordar secuencias de subtareas encadenadas, útil para picking, alineación y colocación en almacenes.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-RoboDojo (0-CoT) |
|---|---|
| RoboDojo completo (`Full-2.1K`, 54 tareas no vistas) | 12,27 % global (24/54 tareas no nulas, 2,95× PEAR-27B) |
| RoboDojo `Strat-432` (8 episodios × 54 tareas no vistas) | 11,36 % (14/54 tareas no nulas, 3,75× PEAR-27B) |
| RoboDojo-2 layouts no vistos (`layout_set=0`) | 92,00 % (94,0 % Align / 90,0 % Pickup) |
| RoboDojo `5-Hard` multi-etapa | 37,69 % (37,7× PEAR-27B) |
| RoboTwin 2.0 bimanual zero-shot | 50,00 % (+5,00 pp frente a Co-SFT pre-RL) |
| LIBERO-2000 / Plus / Pro zero-shot (un brazo) | 94,05 % / 83,43 % / 75,73 % (0 % replay de LIBERO) |
| Conjunto de 16 benchmarks VLM (59.214 muestras) | 73,00 % (+4,84 pp frente a Qwen3.5-9B base) |
| Latencia RoboDojo con 3 cámaras, RTX 5090D | 176,0 ms P50 |

No se han publicado en la información disponible resultados de benchmarks estándar de texto como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada: 7,8 GiB en la configuración de servicio con tres cámaras sobre RTX 5090D; en bfloat16 el peso completo de 9,41 mil millones de parámetros ocupa aproximadamente 18,8 GB, por lo que la cifra de 7,8 GiB corresponde a una configuración cuantizada o de memoria gestionada no detallada en la model card.
- GPU recomendadas: NVIDIA RTX 5090D (configuración de referencia con 176,0 ms P50). No se especifican A100, H100 ni otras GPU en la información disponible.
- GPU de consumo: sí, cabe en una RTX 5090D según la evaluación publicada; no se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-RL-RoboDojo --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y el stack de servicio para una sola RTX 5090D del repositorio `manyuan97/spar`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 176,0 ms P50 con tres cámaras en RoboDojo; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-RoboDojo | 9,41 mil millones | 32.768 | 12,27 % RoboDojo full; 94,05 % LIBERO-2000 zero-shot; 73,00 % VLM 16-bench | Apache 2.0 | Hugging Face (`manyuan97/SPAR-9B-RL-RoboDojo`) |
| PEAR-27B | no disponible | no disponible | Referencia de comparación: el checkpoint SPAR lo supera 2,95× en RoboDojo full y 37,7× en `5-Hard` | no disponible | no disponible |
| Qwen3.5-9B (base) | 9,41 mil millones | no disponible | Base de SPAR; el checkpoint SPAR mejora +4,84 pp en el conjunto VLM de 16 benchmarks | no disponible | Hugging Face (`Qwen/Qwen3.5-9B`) |

No se dispone de datos suficientes para comparar con otros agentes robóticos basados en VLM de tamaño similar.

## Limitaciones y advertencias

- El rendimiento absoluto en RoboDojo completo es bajo (12,27 % global, con solo 24 de 54 tareas no nulas), por lo que no es adecuado como política generalista sin ajuste adicional.
- El modo 0-CoT Fast depende de una prefill específica (`build_bpe_safe_json_prefill`, sin espacios finales) para que la tokenización BPE de números negativos coincida con el entrenamiento; una prefill incorrecta degrada la generación de acciones.
- El entrenamiento RL se realizó estrictamente sobre tareas RoboDojo, sin replay de LIBERO, RoboTwin 2.0 ni datos VLM; el rendimiento zero-shot en otros dominios puede variar.
- Riesgo de alucinación en la generación de JSON de acciones: no se documentan mecanismos de validación sintáctica o de seguridad en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se detalla el comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- La latencia de 176,0 ms P50 está medida en una RTX 5090D con tres cámaras; no se garantiza en otras GPU.
- No se publican cuantizaciones oficiales ni requisitos de VRAM para GPUs de gama inferior.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-RoboDojo
- Página del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe técnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Colección en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resumen en arXivDaily: https://www.arxivdaily.com/papers/2612.22941
