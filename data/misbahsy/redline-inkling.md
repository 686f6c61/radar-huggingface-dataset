# misbahsy/redline-inkling

## Resumen

Redline · Inkling 2 Mini es un adaptador LoRA de rango 16 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario misbahsy en el contexto de la competición White Circle Halo (categoría ft-inkling). No es un modelo autónomo: se distribuye como adaptador PEFT que modifica 7.716.864 parámetros de atención del modelo base y requiere cargar este último en una revisión concreta (5703cc202c340ac1bfcaa761345d5fd4cfc1d21c) para funcionar.

El adaptador está especializado en edición y corrección de documentación técnica en inglés. Su propósito no es generar texto desde cero, sino reescribir borradores existentes (por ejemplo, textos generados por IA) eliminando relleno y redundancias sin romper las instrucciones técnicas. Se entrenó con el framework Halo sobre una única GPU H200 en bfloat16, una época, semilla 42, tasa de aprendizaje 0,000065 y longitud empaquetada máxima de 4096 tokens, usando el dataset misbahsy/redline-docs.

Es relevante por su enfoque acotado: en lugar de competir en capacidades generales, mide su utilidad con la métrica SARI sobre reconstrucciones de borradores técnicos, y advierte explícitamente de que sus puntuaciones son de referencia y no valoraciones de preferencia humana. La licencia Apache 2.0 facilita su reutilización, aunque el modelo base puede tener condiciones propias que conviene verificar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer del modelo base Inkling-2-Mini; actualiza solo parámetros de atención |
| Parametros totales | 7.716.864 parámetros entrenables en el adaptador (el modelo base no se distribuye aquí) |
| Parametros activos | no disponible |
| Longitud de contexto | máxima empaquetada en entrenamiento de 4096 tokens; contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors bfloat16; cuantizaciones del base no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT/LoRA); SHA256 ea05c354850821380c8d43d68f72562815b41026be5e795d691434e51159d64e |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que modifica únicamente las proyecciones de atención del modelo base thinkingmachines/Inkling-2-Mini, congelando el resto de pesos. Al ser un adaptador PEFT, hereda la arquitectura del modelo base (no detallada en la información disponible) y añade 7.716.864 parámetros entrenables. El entrenamiento se realizó con el framework Halo sobre una sola GPU H200 en bfloat16, durante una época, con semilla 42, tasa de aprendizaje 6,5e-5 y longitud empaquetada máxima de 4096 tokens. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El dataset de entrenamiento es misbahsy/redline-docs, orientado a revisión de documentación técnica en inglés. La model card indica que las referencias de entrenamiento reflejan proyectos históricos y que el adaptador debe usarse con el tokenizador del modelo base y con "reasoning effort none". El flujo de uso previsto se apoya en una skill denominada redline-edit, pensada para edición y corrección, no para redacción desde cero. La evaluación se realizó sobre 150 borradores técnicos reconstruidos y sobre 30 revisiones históricas reales, con tres órdenes de lote con semilla.

## Capacidades

- Edición y reescritura de borradores de documentación técnica en inglés, eliminando relleno y redundancias.
- Corrección de errores en modo "proof", que limita los cambios a la corrección de fallos.
- Preservación del texto de entrada cuando detecta cambios en literales clave (números, identificadores, condiciones).
- Procesamiento de párrafos en inglés de hasta 250 palabras por invocación en el flujo de referencia.
- Integración con el framework Halo mediante la skill redline-edit.
- No está diseñado para generación de texto desde cero.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Revisión de documentación técnica generada por IA: el adaptador reescribe borradores en inglés eliminando frases de relleno y manteniendo la validez de las instrucciones, que es precisamente el objetivo declarado del proyecto.
- Corrección de erratas en manuales de desarrollador: el modo "proof" permite limitar la intervención a errores objetivos sin alterar el estilo ni el contenido semántico.
- Limpieza de guías de integración de API: al preservar literales clave como nombres de endpoints o parámetros, reduce el riesgo de romper ejemplos de código en la documentación.
- Normalización de notas de versión y changelogs: útil para condensar entradas redundantes manteniendo cifras y referencias a versiones.
- Preprocesado en pipelines de publicación: puede insertarse como paso de edición previo a la revisión humana, con la advertencia de que toda reescritura debe revisarse antes de publicar.
- Edición asistida en flujos Halo: la skill redline-edit permite invocarlo desde el framework de referencia sobre un archivo de borrador y generar un archivo revisado.
- Corrección de documentación histórica de proyectos: el entrenamiento con revisiones históricas reales lo hace adecuado para tareas de mantenimiento de documentación heredada, aunque con cautela por el descenso de SARI observado en ese conjunto.

## Benchmarks y rendimiento

| Metrica | Modelo base | Redline | Conjunto |
|---|---|---|---|
| SARI medio (corpus) | 53,46 | 64,86 | 150 borradores técnicos reconstruidos, tres órdenes de lote con semilla |
| SARI medio (corpus) | 41,61 | 39,03 | 30 revisiones históricas reales |

Las cifras son puntuaciones SARI de referencia, no valoraciones de preferencia humana. En el conjunto reconstruido el adaptador mejora al base en 11,4 puntos; en el conjunto de revisiones históricas reales empeora en 2,58 puntos, lo que sugiere una brecha entre el entorno sintético de evaluación y las revisiones reales.

## Requisitos de hardware

- El adaptador en sí ocupa un espacio mínimo (repo de 0,0 GB según Hugging Face); el coste real lo determina el modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la información disponible.
- El entrenamiento se realizó en una sola GPU H200 en bfloat16, lo que da una referencia del orden de magnitud del modelo base, pero no se publican cifras de VRAM para inferencia.
- No se especifica si el modelo base cabe en GPU de consumo; no disponible.
- Despliegue previsto mediante el framework Halo 1.3.0 en imagen Hopper y el ejecutable redline.pyz del dataset redline-docs; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Redline · Inkling 2 Mini | LoRA sobre Inkling-2-Mini | 7,7 M entrenables | 4096 (entrenamiento) | Edición de documentación técnica en inglés | Apache 2.0 |
| Modelo base Inkling-2-Mini | Modelo completo | no disponible | no disponible | Generación de texto general | no disponible |
| Alternativas de edición gramatical y estilo | no disponible | no disponible | no disponible | Corrección de texto | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base thinkingmachines/Inkling-2-Mini en la revisión exacta 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c.
- Solo soporta inglés; no se documenta cobertura de otros idiomas.
- Riesgo de cambio de significado: la model card advierte de que incluso una edición con cifras idénticas puede alterar una condición o el actor de una frase.
- El editor preserva la entrada ante cambios detectados en literales clave, pero puede pasar por alto cambios de significado; la comprobación no se aplica en la evaluación del adaptador en bruto.
- El SARI cae por debajo del base en revisiones históricas reales (39,03 frente a 41,61), lo que indica menor fiabilidad fuera del conjunto reconstruido.
- Las referencias de entrenamiento reflejan proyectos históricos y pueden no alinearse con documentación actual.
- No se reclama autoría humana, preferencia humana, visibilidad en buscadores ni rendimiento frente a detectores.
- Toda reescritura debe revisarse antes de su uso en producción.
- La licencia Apache 2.0 cubre el adaptador; las condiciones del modelo base deben verificarse por separado.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misbahsy/redline-inkling
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/misbahsy/redline-docs
- Writeup del proyecto: https://huggingface.co/spaces/misbahsy/redline
- Skills de Halo (redline-edit): https://github.com/misbahsy/halo/tree/work/redline/skills
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
