# geonmin-kim/d3-a2d-v4

## Resumen

d3-a2d-v4 es un adaptador LoRA (PEFT) sobre el modelo base `vllm-sr/d3`, desarrollado por el usuario geonmin-kim. No es un modelo de lenguaje de propósito general, sino un adaptador especializado en la toma de decisiones de un agente robótico bimanual que clasifica objetos en tres cestas dentro del entorno RoboDojo (`classify_objects`). El adaptador responde a preguntas concretas de percepción y estado que el agente plantea durante la ejecución: dónde ha caído un objeto liberado (D1), si un paso en curso ha terminado (D3), si la escena de clasificación es correcta (cesta mixta, ubicación de categoría, clasificación completa) y, novedad en la versión v4, comprobaciones en el momento en que el robot sostiene un objeto (qué tipo de objeto ha agarrado y si coincide con el del paso actual) y una guarda de liberación que evita soltar el objeto sobre la cesta equivocada.

La propuesta técnica central es la **calibración**: el adaptador se entrena para que las respuestas erróneas vengan acompañadas de baja confianza, de modo que el agente pueda delegar la decisión a un planificador mayor cuando la confianza cae por debajo de un umbral τ. El repositorio incluye un `calibration.json` con la temperatura (T = 0.65) y los umbrales por tipo de decisión.

Es relevante porque demuestra un patrón de despliegue híbrido (modelo pequeño especializado + planificador grande) para robótica, con métricas de test medidas sobre semillas de episodios reservadas (36-39) y mejoras sustanciales frente al modelo base sin adaptador en casi todas las decisiones, especialmente en identidad del objeto sostenido (62,4% → 95,3%). El adaptador se distribuye bajo licencia Apache-2.0 y solo se publican los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el backbone de `vllm-sr/d3` (64 capas de lenguaje con atención, Gated DeltaNet y proyecciones MLP; codificador de visión congelado) |
| Parametros totales | no disponible (solo se distribuye el adaptador, 0,9 GB de repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se entrena y usa en FP32 |
| Idiomas soportados | no disponible (entrada basada en texto de estado y opciones en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | `vllm-sr/d3` en revisión `62f07e54c6c3a5ff5f695107377edc43e1a86ea8` |
| Rango LoRA | 16 (alpha 32, dropout 0,1) |
| Pipeline | zero-shot-classification |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el backbone de `vllm-sr/d3`, que combina capas de atención con Gated DeltaNet (un mecanismo de atención lineal/estado recurrente) y proyecciones MLP en 64 capas de lenguaje. El LoRA se inserta únicamente en esas 64 capas de lenguaje (atención, Gated DeltaNet y MLP); el codificador de visión y la cabeza de lectura de códigos permanecen congelados. El adaptador se entrena desde cero, no continúa adaptadores anteriores. La tarea es de clasificación de opciones: el modelo recibe un texto de estado, un conjunto de preguntas con criterios y opciones, y un par de imágenes (vista superior y primer plano), y emite un código de opción.

Los datos de entrenamiento provienen de cinco datasets de RoboDojo: `robodojo-decision-sim` (liberación, monitor de paso, número de objeto, brazo; localización densa de objetos hasta 40 por episodio), `robodojo-sort-audit`, `robodojo-closedloop-decisions` (peticiones D1/D3 reconstruidas con verdad del simulador), `robodojo-closedloop-pick` (fotogramas tras un agarre: tipo de objeto y coincidencia con el del paso) y `robodojo-closedloop-prerelease` (fotogramas 5-15 pasos de entorno antes de una liberación, pregunta de localización). Se usan semillas de episodio 0-31 para entrenamiento (40.971 ítems), 32-35 para validación y 36-39 para test, con proporciones de batch del 35% / 35% / 5% / 15% / 10% respectivamente. En las decisiones de bucle cerrado D1 y D3 pesan mitad cada una y los errores registrados se muestrean 10 veces más a menudo. La pérdida es entropía cruzada sobre los códigos de opción con label smoothing 0,1, peso 2,0 en ítems D1/D3 cuya respuesta no es la etiqueta de avance, pesos de clase por frecuencia inversa (tope 5) y pesos específicos para la guarda de liberación (2,0 en liberaciones sobre cesta equivocada, 0,3 donde el objeto aún no está sobre el destino). Optimización con AdamW (pesos LoRA en FP32), lr 5e-5, warmup 3%, coseno, weight decay 0,01, batch efectivo 32, máximo 2 épocas con early stopping sobre NLL de validación; se selecciona el paso 750 de la semilla 0. La calibración ajusta una temperatura T sobre NLL de validación y fija τ por decisión como el umbral más bajo con ≥ 98% de precisión en ítems respondidos; para la guarda de liberación e identidad, el umbral más bajo en [0,50, 0,99] con tasa de falsa alarma ≤ 0,5% y ≤ 2% respectivamente.

## Capacidades

- Clasificación de decisión D1: determinar dónde ha caído un objeto liberado (etiqueta de paso tras el `task_map` del ítem).
- Monitor de paso D3: determinar si un paso en curso ha terminado.
- Comprobaciones de estado de clasificación: cesta mixta, ubicación de una categoría y clasificación completa.
- Identidad del objeto sostenido: qué tipo de objeto ha agarrado el robot y si coincide con el objeto del paso actual (`match` / `other`).
- Guarda de liberación: localización del objeto sostenido justo antes de abrir la pinza, para bloquear liberaciones sobre la cesta equivocada.
- Localización densa de objetos y elección de brazo (brazo izquierdo/derecho).
- Salida calibrada: probabilidades con temperatura ajustada y umbrales τ para delegar en un planificador mayor.
- Entrada multimodal: texto de estado, preguntas con criterios y opciones, y pares de imágenes (vista superior y primer plano).
- No soporta tool calling, agentes multi-paso ni generación de texto libre; su función es responder preguntas de opción cerrada.

## Casos de uso

- Clasificación robótica en bucle cerrado: el adaptador responde a las preguntas D1/D3 que el agente plantea tras cada acción, permitiendo que el robot bimanual avance en la tarea `classify_objects` con verdad de estado fiable (99,7% en D3 de bucle cerrado).
- Guarda de seguridad en la liberación: antes de abrir la pinza, el modelo localiza el objeto sostenido (98,9% de acierto) y bloquea la liberación si la probabilidad de cestas no objetivo supera `dm_guard_tau`, evitando que el objeto caiga en la cesta equivocada.
- Verificación de identidad del objeto agarrado: tras un agarre, el modelo comprueba el tipo de objeto y si coincide con el del paso actual (95,3% en la pregunta `match`), lo que permite abortar o corregir el agarre antes de continuar.
- Auditoría de estado de la escena: comprobaciones de cesta mixta (97,0%), ubicación de categoría (98,8%) y clasificación completa (97,5%) para detectar errores de ordenación y disparar replanificación.
- Despliegue híbrido con planificador: el agente usa el adaptador como "system one" rápido y delega en un planificador mayor cuando la confianza cae por debajo de τ, reduciendo coste computacional en decisiones fáciles.
- Investigación en calibración de modelos de decisión: el repositorio incluye `calibration.json` con T y τ, lo que permite reproducir el esquema de abstención y comparar tasas de falsa alarma en validación.
- Evaluación comparativa de adaptadores robóticos: sirve como referencia para medir la mejora de un LoRA frente al modelo base en tareas de percepción y estado con semillas de test reservadas.

## Benchmarks y rendimiento

Resultados en el split de test (semillas de episodio 36-39), comparando el modelo base sin adaptador (zero-shot d3) con d3 + este adaptador:

| Decisión (ítems de test) | zero-shot d3 | d3 + este adaptador |
|---|---|---|
| D1 liberación: etiqueta de paso (214) | 93,0% | 100,0% |
| D1, ítems decision-sim (58) | 91,4% | 100,0% |
| D1, peticiones de bucle cerrado (156) | 93,6% | 100,0% |
| D3 monitor de paso: etiqueta de paso (635) | 98,4% | 99,7% |
| D3, ítems decision-sim (50) | 86,0% | 98,0% |
| D3, peticiones de bucle cerrado (585) | 99,5% | 99,8% |
| Localización de objeto (densa) (315) | 97,1% | 99,7% |
| Número de objeto (31) | 100,0% | 100,0% |
| Elección de brazo (50) | 92,0% | 94,0% |
| Sort-audit: cesta mixta (402) | 91,8% | 97,0% |
| Sort-audit: ubicación de categoría (1206) | 93,9% | 98,8% |
| Sort-audit: clasificación completa (402) | 95,0% | 97,5% |
| Objeto sostenido: qué tipo (234) | 82,1% | 99,1% |
| Objeto sostenido: ¿es el del paso? (149) | 62,4% | 95,3% |
| Guarda de liberación: localización antes de liberar (840) | 94,4% | 98,9% |
| sort_mixed_basket: macro sobre clases | 66,0% | 85,1% |

La información disponible se interrumpe en la fila `sort_catego` de la tabla original; no se han publicado más resultados en el material proporcionado. Las cifras de test se calcularon en lotes de 8; las llamadas de una en una difieren solo por padding bf16.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,9 GB, pero requiere cargar el backbone de `vllm-sr/d3` (tamaño no especificado en la información disponible).
- GPU recomendadas: el ejemplo de la model card usa `device="cuda:0"`; no se especifican modelos de GPU concretos.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño del modelo base, que no se documenta.
- Despliegue: el adaptador se carga con `peft.PeftModel.from_pretrained` sobre el runtime `d3_runtime.D3` del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las métricas de test se calcularon en lotes de 8.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-a2d-v4 | LoRA sobre `vllm-sr/d3` | no disponible | no disponible | Apache-2.0 | Hugging Face (solo adaptador) |
| d3-a2d-v3 | LoRA sobre `vllm-sr/d3` | no disponible | no disponible | no disponible | Hugging Face (adaptador previo) |
| d3-a2d-robodojo-lora | LoRA sobre `vllm-sr/d3` | no disponible | no disponible | no disponible | Hugging Face (adaptador previo) |
| d3-a2d-decision-sim-merged-lora | LoRA fusionado | no disponible | no disponible | no disponible | Hugging Face (adaptador previo) |

No se dispone de datos de benchmarks ni de especificaciones de los adaptadores anteriores en la información proporcionada, por lo que no es posible una comparación cuantitativa entre ellos. No se conocen modelos comparables de otros autores en la información disponible.

## Limitaciones y advertencias

- Solo se distribuye el adaptador; es imprescindible descargar el modelo base `vllm-sr/d3` en la revisión exacta `62f07e54c6c3a5ff5f695107377edc43e1a86ea8` para reproducir los resultados.
- El adaptador está entrenado para un dominio muy específico (robótica bimanual, entorno RoboDojo, tarea `classify_objects`); no es un modelo de propósito general y no debe usarse fuera de ese contexto.
- La calibración depende de aplicar correctamente la temperatura T = 0,65 y los umbrales τ de `calibration.json`; usarlo sin calibración invalida la garantía de que las respuestas erróneas tengan baja confianza.
- Los umbrales se fijan con criterios de validación (≥ 98% de precisión en ítems respondidos, falsa alarma ≤ 0,5% / ≤ 2%); no se garantiza el mismo comportamiento en distribuciones distintas a las semillas 32-35.
- El texto de estado, las opciones y el orden de las imágenes deben coincidir con los de los datasets de entrenamiento; desviarse de ese formato degrada el rendimiento.
- La información sobre sesgos, alucinación y comportamiento multilingüe no está disponible; el modelo responde a opciones cerradas, por lo que el riesgo de alucinación se limita a elegir una opción incorrecta con confianza alta.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `vllm-sr/d3` tiene su propia licencia (Apache-2.0 según la model card) que debe verificarse por separado.
- Las cifras de test se calcularon en lotes de 8; las inferencias de una en una pueden diferir ligeramente por padding bf16.
- Un ítem de la tabla de resultados original está truncado en la información disponible; no se debe asumir que la lista de benchmarks es completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/d3-a2d-v4
- Modelo base: https://huggingface.co/vllm-sr/d3
- Revisión del modelo base: https://huggingface.co/vllm-sr/d3/tree/62f07e54c6c3a5ff5f695107377edc43e1a86ea8
- Adaptador previo v3: https://huggingface.co/geonmin-kim/d3-a2d-v3
- Adaptador previo robodojo-lora: https://huggingface.co/geonmin-kim/d3-a2d-robodojo-lora
- Adaptador previo decision-sim-merged-lora: https://huggingface.co/geonmin-kim/d3-a2d-decision-sim-merged-lora
- Dataset robodojo-decision-sim: https://huggingface.co/datasets/geonmin-kim/robodojo-decision-sim
- Dataset robodojo-sort-audit: https://huggingface.co/datasets/geonmin-kim/robodojo-sort-audit
- Dataset robodojo-closedloop-decisions: https://huggingface.co/datasets/geonmin-kim/robodojo-closedloop-decisions
- Dataset robodojo-closedloop-pick: https://huggingface.co/datasets/geonmin-kim/robodojo-closedloop-pick
- Dataset robodojo-closedloop-prerelease: https://huggingface.co/datasets/geonmin-kim/robodojo-closedloop-prerelease
