# naami3/behavior26-pi05-radio

## Resumen

`behavior26-pi05-radio` es un checkpoint de política robótica basado en π₀.₅ (openpi), desarrollado por Imaan Soltanalipour y Jeffrey Le (sin afiliación institucional) y presentado al 2026 BEHAVIOR-1K Challenge. El modelo es un VLA (Vision-Language-Action) especializado en una única tarea de manipulación doméstica, `turning_on_radio`, sobre el robot Galaxea R1Pro. Se inicializa desde el checkpoint `pi05_b1k` liberado por los organizadores y se afina durante 6.000 pasos con batch 32 sobre 200 demostraciones de la tarea, manteniendo congelado el backbone visión-lenguaje.

La contribución técnica principal es una cabeza auxiliar de progreso (una capa lineal sobre los tokens del experto de acciones, entrenada con entropía cruzada binaria y peso de pérdida λ = 0,15) que no se utiliza en inferencia. El modelo ocupa 6,2 GB en el repositorio (formato orbax, solo `params/`) y requiere una GPU con soporte bfloat16 y aproximadamente 6 GB de VRAM. Es relevante como ejemplo reproducible de afinado de un VLA fundacional para una tarea concreta y como referencia metodológica: el propio autor reporta que la cabeza de progreso no produjo una mejora medible (diferencia emparejada de +0,019, IC 95 % [−0,091, +0,128], p = 0,73).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π₀.₅ (openpi): backbone visión-lenguaje PaliGemma congelado + experto de acciones con decodificador flow-matching |
| Parametros totales | no disponible (repo de 6,2 GB en orbax, solo `params/`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones GGUF/int8/int4) |
| Idiomas soportados | no disponible (el prompt es el nombre de la tarea, `turning_on_radio`) |
| Licencia | Gemma Terms of Use (derivado de PaliGemma); código del repo MIT; openpi Apache-2.0 |
| Formato de pesos | orbax (`params/` únicamente, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ de openpi: un backbone visión-lenguaje (PaliGemma) que procesa observaciones visuales y el prompt textual, acoplado a un experto de acciones que genera trayectorias mediante un decodificador de flow-matching. En este checkpoint el backbone VLM está congelado (configuración `pi05_b1k_frozen_vlm_progress`), de modo que el afinado se concentra en el experto de acciones. El prompt de inferencia es simplemente el nombre de la tarea (`turning_on_radio`) y las estadísticas de normalización provienen del checkpoint original (`assets/turning_on_radio/norm_stats.json`).

El entrenamiento parte del checkpoint `pi05_b1k` de los organizadores y ejecuta 6.000 pasos con batch 32 y semilla 42 sobre las 200 demostraciones de `turning_on_radio` del dataset del reto. La innovación declarada es la cabeza auxiliar de progreso: una capa lineal sobre los tokens del experto de acciones promediados (mean pooling), supervisada con entropía cruzada binaria frente a una etiqueta de progreso hacia el objetivo y ponderada con λ = 0,15. Esta cabeza solo actúa como regularizador durante el entrenamiento; en inferencia las acciones provienen del decodificador flow-matching sin modificar. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset más allá de las 200 demostraciones ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas (política VLA) para la tarea `turning_on_radio` sobre el robot Galaxea R1Pro en el entorno BEHAVIOR-1K.
- Percepción visual y comprensión del prompt textual a través del backbone PaliGemma congelado.
- Decodificación de trayectorias mediante flow-matching condicionado en observaciones y prompt.
- Entrenamiento auxiliar con señal de progreso hacia el objetivo (cabeza de progreso, no usada en inferencia).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; la política ejecuta una tarea de manipulación de un solo objetivo.
- Capacidades multilingües: no disponible (el único prompt documentado es el nombre de la tarea en inglés).
- Capacidades especiales: checkpoint especializado en una única tarea del reto; incluye imagen Docker lista para servir en el puerto 8000.

## Casos de uso

- Evaluación reproducible en el BEHAVIOR-1K Challenge: el checkpoint sirve como entrada directa del evaluador oficial contra el puerto 8000, permitiendo reproducir el 9/20 (45 %) reportado en las instancias públicas 301–320 con un único rollout por instancia.
- Investigación en afinado de VLA fundacionales: sirve como referencia para estudiar el efecto de congelar el backbone VLM y añadir cabezas auxiliares de progreso en tareas de manipulación con pocas demostraciones (200 episodios).
- Control de robots de servicio en tareas domésticas acotadas: la política puede desplegarse sobre el Galaxea R1Pro para ejecutar `turning_on_radio` en entornos BEHAVIOR-1K, con ~6 GB de VRAM en una GPU Ampere o superior.
- Servicio de política remoto: la imagen Docker `wimaan3/behavior26-policy:armB-5999` expone la política en el puerto 8000, lo que permite integrarla en un bucle de control cliente-servidor sin reinstalar dependencias.
- Estudio de A/B testing metodológico: el par fine-tune con y sin cabeza de progreso (40/108 frente a 38/108 en las instancias 10–36) documenta un caso real de comparación estadística con intervalos de confianza en robótica.
- Línea base para transferencia a otras tareas del reto: el pipeline de parches sobre openpi (`apply_openpi_patches.sh`) y la configuración `pi05_b1k_frozen_vlm_progress` pueden reutilizarse para afinar el mismo checkpoint en las 99 tareas restantes.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Instancias públicas de test 301–320, 1 rollout cada una (entrada enviada) | 9/20 (45 %) |
| Instancias de entrenamiento 10–36, 4 rollouts cada una | 40/108 (37,0 %) |
| Mismo fine-tune sin cabeza de progreso (control), instancias 10–36 | 38/108 (35,2 %) |
| Diferencia emparejada A/B (con vs. sin cabeza) | +0,019, IC 95 % [−0,091, +0,128], p = 0,73 |
| Puntuación global estimada del reto (1 de 100 tareas) | ≈ 0,0045 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es un LLM de propósito general y la única evaluación reportada es la del reto BEHAVIOR-1K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en bfloat16, según la model card.
- GPU recomendadas: una GPU con soporte bfloat16 (Ampere o más nueva); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU Ampere o posterior con al menos ~6 GB de VRAM (por ejemplo, RTX 3060 12 GB o superiores), siempre que soporte bfloat16.
- Opciones de despliegue: servidor `scripts/b1k/serve_b1k.py` de openpi parcheado (puerto 8000) o la imagen Docker `wimaan3/behavior26-policy:armB-5999` con `docker run --gpus all -p 8000:8000`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / repo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| behavior26-pi05-radio | VLA π₀.₅ afinado (1 tarea) | 6,2 GB (orbax) | no disponible | 9/20 (45 %) en test público 301–320 | Gemma Terms of Use | Hugging Face + Docker |
| π₀.₅ `pi05_b1k` (organizadores) | VLA π₀.₅ base del reto | no disponible | no disponible | no disponible | Gemma Terms of Use | Checkpoint de los organizadores |
| Control sin cabeza de progreso | VLA π₀.₅ afinado (1 tarea) | no disponible | no disponible | 38/108 (35,2 %) en instancias 10–36; 9/20 en 301–320 | Gemma Terms of Use | No publicado como checkpoint independiente |

No se dispone de datos de otros VLA comparables (por ejemplo, RT-2, OpenVLA u Octo) en la información proporcionada; la comparativa se limita a las variantes del propio reto.

## Limitaciones y advertencias

- Especialización extrema: solo se ha entrenado y evaluado la tarea `turning_on_radio` de las 100 del reto; la puntuación global estimada es ≈ 0,0045.
- La cabeza auxiliar de progreso no aporta mejora medible (p = 0,73); no debe asumirse que el mecanismo sea efectivo en esta tarea.
- Tasa de éxito moderada: 45 % en las instancias públicas 301–320 y 37,0 % en las de entrenamiento 10–36, con 4 rollouts por instancia.
- Riesgo de sobreajuste a las 200 demostraciones de entrenamiento y al robot Galaxea R1Pro concreto; no hay evidencia de generalización a otras plataformas o variaciones de la tarea.
- Requiere openpi parcheado: la cabeza de progreso añade parámetros que la versión estándar de openpi no reconoce; es necesario aplicar los parches del repositorio GitHub o usar la imagen Docker.
- Restricciones de licencia: los pesos son un derivado de Gemma y se rigen por los Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial está sujeto a dichas condiciones. El código del repositorio es MIT y openpi es Apache-2.0.
- No se documentan sesgos, comportamiento multilingüe ni evaluación de alucinación; el prompt está restringido al nombre de la tarea.
- No se proporcionan datos de latencia, throughput ni cuantizaciones alternativas para despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/naami3/behavior26-pi05-radio
- Repositorio GitHub (código, configs, logs y technical report `report/behavior26_report.pdf`): https://github.com/wimaan3/behavior26
- openpi (base del framework): https://github.com/wensi-ai/openpi
- BEHAVIOR-1K Challenge 2026: https://behavior.stanford.edu/challenge/index.html
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Imagen Docker: `wimaan3/behavior26-policy:armB-5999@sha256:84f7bd76d2edc28eeb88c4a16dd119d7c6fd3d5de55d77b85a46bd3ba904a73e`
