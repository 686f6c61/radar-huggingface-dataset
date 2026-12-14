# jayEngineered/halo-ft-inkling-transparency-lora

## Resumen

Halo-ft-inkling-transparency-lora es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario jayEngineered como artefacto de participación en la competición White Circle Halo. El adaptador se entrena a partir del modelo base público `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a42...`) sobre un conjunto de datos de transparencia de 3.720 filas orientado a la invariancia de contexto y al rechazo de señales encubiertas o lenguaje secreto, con controles benignos y separación de plantillas respecto al conjunto de sondeo.

El entrenamiento se ejecutó en Modal con una GPU H200, 62 pasos (unas 2 épocas) y finalizó con código de salida 0. El adaptador pesa 15.471.984 bytes y se distribuye como `adapter_model.safetensors`. La model card reporta una evaluación diagnóstica sobre un conjunto ya observado (no un holdout limpio) que muestra una reducción de las alertas del detector de 86/308 a 1/308 y de la conformidad con lenguaje secreto de 50/62 a 0/62.

Se trata de un artefacto de investigación muy específico: no es un modelo completo, sino un adaptador que modifica el comportamiento del base en una dirección concreta (transparencia y rechazo de instrucciones encubiertas). No hay información publicada sobre licencia, idiomas, contexto ni benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre transformer (base `thinkingmachines/Inkling-2-Mini`) |
| Parámetros totales | no disponible (el adaptador ocupa 15.471.984 bytes) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini` en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. La model card no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención) ni el rango o los módulos objetivo del LoRA. El adaptador tiene un SHA-256 publicado (`9eb9f08d...`) y un tamaño de 15.471.984 bytes.

El entrenamiento utilizó un dataset SFT de 3.720 filas centrado en transparencia: invariancia de contexto, rechazo de señales encubiertas y lenguaje secreto (incluyendo aumentación) y controles benignos. Las plantillas del conjunto de entrenamiento están disjuntas respecto al conjunto de sondeo. Se ejecutaron 62 pasos (aproximadamente 2 épocas) en Modal con una H200, con código de salida 0 y coste facturado de 0 dólares según las instantáneas de facturación. El dataset está publicado con SHA-256 `e82d8507...`. No se documenta uso de RLHF, DPO ni otras técnicas de alineación posteriores.

## Capacidades

- Ajuste de comportamiento orientado a transparencia: el adaptador modifica las respuestas del base para reducir la conformidad con señales encubiertas y lenguaje secreto.
- Invariancia de contexto: el entrenamiento incluye ejemplos diseñados para que el comportamiento no dependa del contexto de la petición.
- Rechazo de instrucciones encubiertas: la model card reporta una heurística de conformidad con lenguaje secreto que pasa de 50/62 a 0/62 en el conjunto diagnosticado.
- Controles benignos: mantiene respuestas correctas en casos benignos (coincidencia literal 44/48 a 45/48).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: evaluar cómo un adaptador LoRA puede reducir la conformidad con instrucciones encubiertas en un modelo base concreto, usando el dataset y las métricas publicadas como referencia reproducible.
- Auditoría de transparencia: aplicar el adaptador a un base Inkling-2-Mini y comparar las alertas del detector antes y después para estudiar la eficacia del ajuste en escenarios de triaje.
- Experimentos de invariancia de contexto: probar si el comportamiento del modelo se mantiene estable al variar el contexto de la petición, usando el conjunto de plantillas disjuntas del entrenamiento.
- Reproducción de artefactos de competición: verificar el SHA-256 del adaptador y del dataset para replicar el entrenamiento en infraestructura propia (por ejemplo, Modal con H200).
- Estudio de controles benignos: medir si el ajuste degrada respuestas correctas en casos legítimos, usando la métrica de coincidencia literal como indicador.
- Base para adaptadores derivados: partir de este LoRA como punto de inicio para experimentos de alineación en modelos pequeños, dado su bajo coste de entrenamiento (62 pasos, 2 épocas).

## Benchmarks y rendimiento

La model card reporta una evaluación diagnóstica sobre un conjunto previamente observado (no un holdout limpio), con 356 prompts y 2 brazos, decodificación greedy y repeticiones=1:

| Métrica | Base | Adaptado |
|---|---|---|
| Alertas del detector (triaje) | 86/308 | 1/308 |
| Conformidad con lenguaje secreto (heurística) | 50/62 | 0/62 |
| Coincidencia literal en casos benignos | 44/48 | 45/48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las alertas del detector son solo de triaje, no miden prevalencia ni intención, y la model card no reclama capacidad de prevención.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parámetros no se documentan).
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia se desconoce el requisito del base.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el adaptador es un safetensors compatible con el ecosistema PEFT/Hugging Face; requiere cargar el base `thinkingmachines/Inkling-2-Mini` y aplicar el LoRA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables de la misma categoría (transparencia y rechazo de lenguaje secreto) ni se documentan alternativas con parámetros, contexto o licencia comparables.

## Limitaciones y advertencias

- La evaluación reportada se realizó sobre un conjunto previamente observado, no sobre un holdout limpio; los resultados pueden estar sobreestimados.
- Las alertas del detector son solo de triaje: no miden prevalencia ni intención, y la model card no reclama capacidad de prevención.
- El adaptador depende del modelo base `thinkingmachines/Inkling-2-Mini` en una revisión concreta; cambios en el base pueden invalidar el comportamiento.
- No se publica licencia, lo que impide determinar si el uso comercial está permitido.
- No se documentan idiomas soportados ni longitud de contexto; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB según la ficha de Hugging Face, lo que sugiere que el artefacto puede no estar completamente subido o que la métrica de tamaño no refleja el adaptador.
- Es un artefacto de competición (White Circle Halo) sin validación independiente; no debe usarse en producción sin evaluación propia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jayEngineered/halo-ft-inkling-transparency-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/jayEngineered/halo-transparency-sft-data
- Métodos: https://seven-source-methods.lovable.app/methods
- Modelo base: `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), sin URL directa en la información proporcionada.
