# dryson/redmask-coder

## Resumen

`dryson/redmask-coder` es un adaptador LoRA de ajuste por instrucciones (instruction-tuned) publicado por el usuario dryson dentro de su línea de asistentes de programación «redmask». No es un modelo completo: es un adaptador PEFT que debe cargarse sobre un modelo base que el autor no publica de forma explícita en la model card. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo la librería `peft`, con la etiqueta de pipeline `text-generation`.

El adaptador se entrenó con QLoRA de 4 bits sobre 89.617 ejemplos de instrucción procedentes de conjuntos de escenas 3D de Three.js, escenas Kawaii 3D ThreeJS, datos de instrucción de Python y el dataset `dryson/zet-1-data-v4`. Su interés práctico es acotado: sirve para especializar un modelo base (no identificado) en generación de código, con énfasis en Three.js y Python, y el autor no reclama ninguna puntuación de benchmark propia para el adaptador.

Al tratarse de un adaptador sin modelo base nombrado, sin licencia declarada y sin idiomas especificados, su evaluación para producción exige localizar primero el checkpoint base y verificar los términos de uso de este, algo que la ficha no puede resolver con la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer no identificado; se ajustan proyecciones de atención y MLP del modelo de lenguaje |
| Parámetros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; el tamaño del modelo base no se publica) |
| Parámetros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Entrenado en QLoRA 4-bit NF4 con doble cuantización; el adaptador se distribuye en safetensors. La cuantización de inferencia depende del modelo base |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32, alpha 64 y dropout 0,05, entrenado con QLoRA de 4 bits (NF4 con doble cuantización) sobre una única GPU NVIDIA T4. El ajuste se aplicó únicamente a las proyecciones de atención y MLP del modelo de lenguaje; los componentes de visión quedaron excluidos del entrenamiento del adaptador, lo que sugiere que el modelo base podría tener capacidad multimodal, aunque el autor no lo confirma.

Los datos de entrenamiento son 89.617 ejemplos de instrucción procedentes de conjuntos públicos de escenas 3D de Three.js, escenas Kawaii 3D ThreeJS, datos de instrucción de Python y `dryson/zet-1-data-v4`, publicados en el dataset `dryson/redmask-coder-data`. La model card no indica el número de tokens totales, la composición porcentual del dataset ni si se aplicaron etapas de RLHF, DPO u otro alineamiento posterior. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, modos de razonamiento, etc.).

## Capacidades

- Generación de texto y de código orientada a instrucciones, con especialización declarada en Three.js y Python.
- Generación de escenas 3D de Three.js a partir de descripciones, según el origen de los datos de entrenamiento.
- Generación de código Python a partir de instrucciones, según los datos de instrucción de Python incluidos en el dataset.
- Hereda las capacidades del modelo base (razonamiento, matemáticas, multilingüismo, tool calling, agentes), pero la model card no documenta ninguna de ellas de forma específica.
- No se documenta soporte de visión en el adaptador: los componentes de visión quedaron excluidos del entrenamiento.
- No se documenta modo de razonamiento, etiquetas think, ni capacidades de audio.

## Casos de uso

- Generación de escenas Three.js: el adaptador está entrenado con datos de escenas 3D de Three.js y escenas Kawaii 3D ThreeJS, por lo que puede usarse para producir código de escena a partir de una descripción textual, siempre que se cargue sobre el modelo base adecuado.
- Asistencia de código Python en el editor: los datos de instrucción de Python permiten usar el adaptador para completar y explicar fragmentos de código dentro de un flujo de autocompletado o chat de programación.
- Prototipado de demos 3D en el navegador: útil para generar rápidamente esqueletos de escenas Three.js que luego se refinan a mano en un proyecto web.
- Ajuste incremental sobre un modelo base existente: al ser un adaptador PEFT de 0,2 GB, permite especializar un checkpoint ya desplegado en código sin reentrenar el modelo completo.
- Evaluación experimental de QLoRA en hardware modesto: el entrenamiento se realizó en una sola T4, por lo que el flujo (NF4, rango 32, alpha 64) es reproducible en GPUs de gama de entrada.
- Base para experimentos de investigación sobre adaptadores de código: el dataset de 89.617 ejemplos y el adaptador están publicados, lo que permite reproducir o ampliar el ajuste.
- No se recomienda su uso en producción sin antes identificar el modelo base, verificar su licencia y validar el comportamiento en las tareas concretas, dado que el autor no reclama resultados de benchmark para el adaptador.

## Benchmarks y rendimiento

La model card incluye tablas de evaluación con `lm-evaluation-harness` (0.4.14.dev0) en una única NVIDIA T4, pero el propio autor aclara que **este repositorio es un adaptador LoRA, no un modelo independiente, y no fue evaluado directamente**; las tablas se ofrecen solo como contexto de otros modelos de la línea. Se reproducen a continuación tal como aparecen.

Tareas principales (n=100 por tarea, `acc_norm`):

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |

Tareas ampliadas (n=50 por tarea):

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl ↓ |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |

Notas del autor sobre las evaluaciones: no se ejecutaron TerminalBench ni DeepSWE (requieren Docker y un endpoint externo de modelo, no disponibles en el entorno de Colab usado); tampoco se ejecutaron GSM8K ni HumanEval (el primero es demasiado lento en la cuota de T4 disponible y el segundo requiere ejecución de código en sandbox). No se realizó ningún benchmark con muestra completa; con muestras pequeñas, el error estándar ronda 0,04-0,07 y las diferencias inferiores a 0,05 no son significativas. En todos los modelos independientes se usó fp16, salvo `redmask-coder-merged`, cargado en 4-bit NF4. Los resultados crudos están en el dataset `dryson/model-benchmarks`.

No se han publicado resultados de benchmarks específicos del adaptador `dryson/redmask-coder` en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base, que no se identifica. El adaptador en sí ocupa 0,2 GB en disco.
- El entrenamiento se realizó en una única NVIDIA T4 con QLoRA de 4 bits, lo que indica que el flujo de ajuste cabe en una GPU de gama de entrada con al menos 16 GB de VRAM (la T4 tiene 16 GB).
- GPU recomendadas: no disponibles; el autor solo documenta la T4 para entrenamiento y evaluación. Para inferencia, la GPU necesaria vendrá determinada por el tamaño y la cuantización del modelo base.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el modelo base; el adaptador por sí solo no es ejecutable.
- Opciones de despliegue: carga mediante la librería `peft` (según la model card, «cargar el modelo base en 4-bit con el loader preferido y adjuntar este adaptador»). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar este adaptador con alternativas de la misma categoría, ya que no se identifica el modelo base ni se publican métricas propias del adaptador. Las únicas referencias disponibles son los modelos de la misma línea del autor que aparecen en las tablas de benchmark, sin información de parámetros, contexto ni licencia:

| Modelo | ARC-e | HellaSwag | PIQA | Parámetros | Contexto | Licencia |
|---|---:|---:|---:|---|---|---|
| redmask-1-flash | 0,80 | 0,68 | 0,84 | No disponible | No disponible | No disponible |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 | No disponible | No disponible | No disponible |
| redmask-1.0 | 0,29 | 0,28 | 0,50 | No disponible | No disponible | No disponible |
| dryson/redmask-coder (adaptador) | No evaluado | No evaluado | No evaluado | Adaptador de 0,2 GB | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: no puede ejecutarse por sí solo y requiere cargar un modelo base que el autor no publica por petición expresa.
- Sin modelo base identificado no se puede verificar la licencia efectiva del conjunto (modelo base + adaptador), ni los términos de uso comercial.
- La licencia del repositorio no está declarada en la información disponible.
- No se declaran idiomas soportados; el comportamiento multilingüe depende del modelo base.
- El autor no reclama ninguna puntuación de benchmark para el adaptador; las tablas de la model card corresponden a otros modelos de la línea y no deben atribuirse a este repositorio.
- Las evaluaciones realizadas usan muestras pequeñas (n=50 o n=100), con error estándar de 0,04-0,07; las diferencias menores de 0,05 no son significativas.
- No se ejecutaron GSM8K, HumanEval, TerminalBench ni DeepSWE, por lo que no hay evidencia publicada de rendimiento en matemáticas, generación de código evaluada ni tareas de agente.
- Los componentes de visión quedaron excluidos del entrenamiento del adaptador, por lo que no se debe esperar mejora en tareas visuales.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben asumirse los del modelo base y los derivados de los datos de entrenamiento (escenas 3D, Python y `zet-1-data-v4`).
- El repositorio tiene 69 descargas y 0 likes, sin señales de adopción ni mantenimiento comunitario.
- Para producción, es imprescindible identificar el modelo base, revisar su licencia y validar el adaptador en las tareas objetivo antes de desplegarlo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/dryson/redmask-coder
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/redmask-coder-data
- Resultados crudos de benchmark: https://huggingface.co/datasets/dryson/model-benchmarks
- Herramienta de evaluación citada: https://github.com/EleutherAI/lm-evaluation-harness
