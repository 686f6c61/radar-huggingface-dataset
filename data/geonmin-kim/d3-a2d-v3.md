# geonmin-kim/d3-a2d-v3

## Resumen

d3-a2d-v3 es un adaptador LoRA sobre el modelo base vllm-sr/d3, desarrollado por el usuario geonmin-kim. Está especializado en la toma de decisiones de bajo nivel (lo que el autor denomina "system-one") para un robot bimanual que clasifica objetos en tres cestas dentro del entorno simulado RoboDojo. El adaptador responde a preguntas concretas del agente: dónde ha caído un objeto liberado (D1), si un paso en ejecución ha terminado (D3) y comprobaciones de estado a nivel de escena (cesta mezclada, ubicación de una categoría, clasificación completada).

La relevancia del modelo reside en su enfoque de calibración: el adaptador está entrenado para que las respuestas erróneas vengan acompañadas de baja confianza, de modo que el agente pueda delegar la decisión a un planificador de mayor tamaño cuando la confianza cae por debajo de un umbral tau. Se distribuye únicamente el adaptador (0,4 GB), no los pesos completos, que deben descargarse del modelo base en una revisión concreta.

El adaptador se apoya en el modelo base vllm-sr/d3, que combina capas de atención con Gated DeltaNet y un codificador de visión, e incorpora un adaptador LoRA de rango 16 sobre las 64 capas del modelo de lenguaje. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base y los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base vllm-sr/d3 (transformer con atención, Gated DeltaNet, MLP y codificador de visión) |
| Parametros totales | no disponible (solo se distribuye el adaptador; rango LoRA 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en FP32; modelo base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base vllm-sr/d3 en la revisión `62f07e54c6c3a5ff5f695107377edc43e1a86ea8`. El LoRA tiene rango 16, alpha 32 y dropout 0,1, y se inserta en las 64 capas del modelo de lenguaje (atención, Gated DeltaNet y proyecciones MLP); el codificador de visión y la lectura de código permanecen congelados. Los pesos LoRA se entrenan en FP32.

Los datos de entrenamiento proceden de tres conjuntos: `robodojo-decision-sim` (liberación, monitor de paso, número de objeto y brazo; localización densa de objetos con un máximo de 40 por episodio), `robodojo-sort-audit` y `robodojo-closedloop-decisions` (peticiones D1/D3 de bucle cerrado reconstruidas con la verdad del simulador). Se usan semillas de episodio 0-31 para entrenamiento (30.349 ítems), 32-35 para validación y 36-39 para test. La pérdida es entropía cruzada sobre los códigos de opción con label smoothing 0,1, peso 2,0 en ítems D1/D3 cuya respuesta no es la etiqueta de avance y pesos de clase por frecuencia inversa (tope 5) en las decisiones de auditoría. La optimización usa AdamW con lr 5e-5, warmup del 3%, coseno, weight decay 0,01, batch efectivo 32 y como máximo 2 épocas con parada temprana por NLL de validación; se seleccionó el paso 750 de la semilla 1.

La calibración se realiza ajustando una temperatura T = 0,63 sobre la NLL de validación y definiendo un umbral tau por decisión como el menor umbral con al menos el 98% de precisión en los ítems de validación respondidos.

## Capacidades

- Clasificación zero-shot de decisiones discretas mediante opciones con criterios definidos.
- Localización de objetos liberados (D1) sobre imágenes de la escena.
- Monitorización de pasos en ejecución (D3) para determinar si una tarea ha terminado.
- Comprobaciones de estado a nivel de escena: cesta mezclada, ubicación de categoría y clasificación completa.
- Estimación de confianza calibrada para delegación a un planificador mayor.
- Procesamiento multimodal: acepta texto de estado e imágenes (vista superior y primer plano).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a decisiones puntuales dentro de un bucle de agente, no a razonamiento autónomo.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Clasificación de objetos en robótica bimanual: el adaptador responde a preguntas de tipo elección sobre la escena para que el robot decida en qué cesta colocar cada objeto, usando las imágenes y el texto de estado del entorno.
- Monitorización de pasos en tareas de manipulación: determina si un paso en ejecución ha terminado (D3), lo que permite al agente avanzar en la secuencia sin esperas innecesarias.
- Verificación de estado de clasificación: comprueba si una cesta contiene objetos mezclados o si la clasificación ha finalizado, habilitando transiciones de fase en el plan del robot.
- Delegación calibrada a un planificador mayor: cuando la confianza de la decisión cae por debajo del umbral tau, el agente transfiere la decisión a un modelo de mayor tamaño, reduciendo errores en producción.
- Localización de objetos tras la liberación: identifica dónde ha caído un objeto liberado (D1) para corregir la trayectoria o confirmar el resultado de una acción.
- Auditoría offline de episodios simulados: el adaptador puede evaluar decisiones D1/D3 reconstruidas a partir de vídeo de episodios, útil para validar políticas antes de desplegarlas en el simulador.
- Selección de brazo en tareas bimanuales: responde a preguntas sobre qué brazo debe actuar en cada paso, con una precisión del 100% en el conjunto de test.

## Benchmarks y rendimiento

Resultados en el split de test (semillas de episodio 36-39), comparando el modelo base zero-shot con el modelo más este adaptador:

| Decision (items de test) | d3 zero-shot | d3 + adaptador |
|---|---|---|
| D1 release: step label (214) | 93,0% | 100,0% |
| D1, decision-sim (58) | 91,4% | 100,0% |
| D1, closed-loop (156) | 93,6% | 100,0% |
| D3 step monitor: step label (635) | 98,4% | 99,7% |
| D3, decision-sim (50) | 86,0% | 100,0% |
| D3, closed-loop (585) | 99,5% | 99,7% |
| object location (dense) (315) | 97,1% | 100,0% |
| object number (31) | 100,0% | 100,0% |
| arm choice (50) | 92,0% | 100,0% |
| sort-audit: mixed basket (402) | 91,8% | 96,3% |
| sort-audit: category location (1206) | 93,9% | 98,5% |
| sort-audit: sorting complete (402) | 95,0% | 98,0% |
| sort_mixed_basket: macro over classes | 66,0% | 85,7% |
| sort_category_location: macro over classes | 84,0% | 95,0% |
| sort_complete: macro over classes | 83,9% | 95,5% |

Umbrales tau tras aplicar T y precisión de los ítems respondidos:

| Decision | tau | test: respondidos | test: precisión de respondidos |
|---|---|---|---|
| D1 release: step label | 0,8444 | 100,0% | 100,0% |
| D3 step monitor: step label | 0,7232 | 100,0% | 99,7% |
| sort-audit: mixed basket | 0,9921 | 0,5% | 100,0% |
| sort-audit: category location | 0,4179 | 100,0% | 98,5% |
| sort-audit: sorting complete | 0,5026 | 99,8% | 98,0% |

Comprobaciones de aceptación offline: ECE 0,001 (D1 0,007, D3 0,002, n=955); 0 errores con p >= tau; 100% de acierto en decision-sim y closed-loop; 85,7% / 95,0% / 95,5% en las tres macro de sort-audit. En benchmarks públicos de elección múltiple con el mismo harness: RealWorldQA 83,2% -> 83,2%, CV-Bench 87,9% -> 88,8%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,4 GB y debe cargarse junto con el modelo base vllm-sr/d3, cuyo tamaño no se especifica en la información disponible.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `device="cuda:0"`.
- ¿Cabe en GPU consumer? no disponible, al depender del tamaño del modelo base.
- Opciones de despliegue: el ejemplo oficial usa el runtime propio `d3_runtime` con `peft.PeftModel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las cifras de test se calcularon en lotes de 8 y las llamadas individuales difieren solo por el padding en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-a2d-v3 | no disponible (adaptador LoRA r16) | no disponible | Decisiones robóticas calibradas sobre vllm-sr/d3 | Apache-2.0 | Hugging Face |
| d3-a2d-robodojo-lora | no disponible | no disponible | Adaptador previo del mismo autor | no disponible | Hugging Face |
| d3-a2d-decision-sim-merged-lora | no disponible | no disponible | Adaptador previo fusionado del mismo autor | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para una única familia de tareas simuladas y un único diseño de mesa; solo se ha evaluado con renderizado del simulador.
- Las peticiones de bucle cerrado en entrenamiento y evaluación se reconstruyeron a partir de vídeo de episodios, por lo que el ruido de compresión difiere del de fotogramas en vivo.
- El éxito de tareas en bucle cerrado no se ha medido todavía para este adaptador.
- La decisión `sort-audit: mixed basket` presenta un umbral tau muy alto (0,9921), lo que hace que solo se responda el 0,5% de los ítems; el resto se delega al planificador.
- Riesgo de alucinación: no cuantificado en la información disponible; la calibración mitiga el riesgo de respuestas erróneas con alta confianza, pero no lo elimina.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles; el adaptador se ha entrenado con textos de estado en el entorno simulado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, sujeto a las condiciones del modelo base y de los datos de entrenamiento; consultar el archivo NOTICE.
- Para producción es necesario aplicar la temperatura T = 0,63 y los umbrales tau del archivo `calibration.json`; sin ellos, la calibración no es válida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/d3-a2d-v3
- Modelo base: https://huggingface.co/vllm-sr/d3
- Dataset de simulación de decisiones: https://huggingface.co/datasets/geonmin-kim/robodojo-decision-sim
- Dataset de auditoría de clasificación: https://huggingface.co/datasets/geonmin-kim/robodojo-sort-audit
- Dataset de decisiones en bucle cerrado: https://huggingface.co/datasets/geonmin-kim/robodojo-closedloop-decisions
- Adaptador previo: https://huggingface.co/geonmin-kim/d3-a2d-robodojo-lora
- Adaptador previo fusionado: https://huggingface.co/geonmin-kim/d3-a2d-decision-sim-merged-lora
