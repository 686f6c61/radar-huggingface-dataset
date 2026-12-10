# CMSManhattan/GemmaRoboticsTokenizer

## Resumen

GemmaRoboticsTokenizer es un tokenizer publicado por CMSManhattan (JiRack Technology) bajo licencia Apache 2.0, diseñado como extensión del tokenizer de Gemma 4 de Google. No se trata de un modelo de lenguaje completo, sino de un componente de tokenización: un vocabulario BPE de nivel de byte con un tamaño de 262.251 tokens que añade marcadores especiales orientados a robótica, embodiment, routing de mezcla de expertos (MoE) y Fill-In-the-Middle (FIM) para código. El repositorio ocupa 0,0 GB, lo que confirma que solo contiene los artefactos del tokenizer.

El problema que aborda es la falta de vocabularios especializados para pipelines que combinan control robótico, selección de dominio en sistemas RAG con MoE y generación de código asistida. El tokenizer incorpora etiquetas para acciones, trayectorias, sensores, estados de robot, así como marcas de routing por dominio (`__ROBOTICS__`, `__CODING__`, `__MEDICINE__`, etc.) y marcadores multimodales (imagen, vídeo, sonido, voz). Es relevante para equipos que quieran entrenar modelos desde cero sobre la arquitectura JiRack o adaptar modelos Gemma 4 a tareas de robótica y enrutamiento de conocimiento sin rediseñar el vocabulario.

La model card está redactada por el autor con un enfoque comercial (soluciones para banca y fintech, suscripciones a actualizaciones del tokenizer, precios fijos para FinTech) y menciona una recomendación de arrancar con ventana de contexto de 4K y escalar a 8K con datasets específicos. No se proporcionan pesos de modelo, solo el tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (byte-level BPE), compatible con la familia Gemma 4; no es un modelo de lenguaje |
| Parametros totales | no disponible (el repositorio solo contiene el tokenizer) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica al tokenizer; la model card recomienda inicializar el modelo asociado con 4K y escalar a 8K |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | multilingue (etiqueta `multilingual`; sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; artefactos de tokenizer (vocabulario y merges) en el repositorio |

## Arquitectura y entrenamiento

El componente es un tokenizer BPE de nivel de byte con un vocabulario de 262.251 entradas, `pad_token_id = 0` y `eos_token_id = 1`. Se declara compatible con los modelos Gemma 4 de Google y con el formato de chat ChatML. Sobre la base del tokenizer de Gemma 4, el autor añade tres bloques de tokens especiales: marcadores FIM procedentes de datasets de Microsoft (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`), un amplio conjunto de etiquetas de robótica y embodiment (acciones, trayectorias, articulaciones, sensores, pose, velocidad, fuerza, par, pinza, navegación, obstáculos, planificación, habilidades, IMU, lidar, cámara, profundidad, waypoints, colisión, agarre, parada de emergencia, calibración, etc.) y etiquetas de routing para sistemas RAG con MoE organizadas por dominio (`__SCIENCE__`, `__CODING__`, `__ROBOTICS__`, `__MEDICINE__`, lenguajes de programación, disciplinas académicas y sectores industriales).

No se detalla el corpus de entrenamiento del tokenizer, el número de tokens procesados ni si hubo etapas de RLHF o DPO (no aplicables a un tokenizer). La model card menciona que se necesitan aproximadamente 100.000 ejemplos para adaptar completamente las funciones de routing a un modelo de enrutamiento RAG, y recomienda consultar las reglas de modificación del tokenizer de Gemma. También indica compatibilidad con datasets de código de Microsoft BigCode (The Stack, StarCoder, NextCoder) y que el tokenizer está optimizado para código. La innovación principal es la inclusión nativa de etiquetas estructuradas para robótica y routing de dominio, lo que evita tener que añadir tokens especiales a posteriori y permite entrenar modelos con un vocabulario coherente para estas tareas.

## Capacidades

- Tokenización de texto multilingüe con vocabulario BPE de nivel de byte (262.251 tokens).
- Soporte nativo de marcadores FIM para tareas de infilling de código (compatible con datasets The Stack, StarCoder y NextCoder).
- Etiquetas de robótica y embodiment para representar acciones, trayectorias, estados de articulaciones, lecturas de sensores y comandos de control.
- Etiquetas multimodales (`<|image|>`, `<|video|>`, `<|sound|>`, `<|voice|>`, `<|listening|>`, `<|vision|>`).
- Etiquetas de estado de ánimo humano (`<|mood_happy|>`, `<|mood_sad|>`, `<|mood_angry|>`, `<|mood_neutral|>`).
- Etiquetas de routing por dominio para sistemas RAG con MoE (ciencia, código, medicina, gobierno, finanzas, ingeniería, robótica, energía, automoción, aviación, matemáticas, lenguajes de programación, humanidades, sectores industriales, etc.).
- Compatibilidad declarada con el formato de chat ChatML.
- No incluye capacidades de generación, razonamiento, tool calling ni agentes por sí mismo; estas dependen del modelo que utilice el tokenizer.

## Casos de uso

- Entrenamiento de modelos de robótica desde cero: el tokenizer proporciona un vocabulario unificado para acciones, sensores y estados, lo que permite entrenar políticas de manipulación o locomoción con un formato de secuencia consistente y sin tokens especiales ad hoc.
- Enrutamiento RAG en sistemas MoE: las etiquetas `__DOMINIO__` permiten que un modelo de routing clasifique consultas y seleccione el experto o índice adecuado; la model card sugiere unos 100.000 ejemplos para adaptar esta función.
- Generación de código asistida con FIM: los marcadores `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` habilitan tareas de infilling en pipelines de autocompletado y edición de código, alineados con datasets de BigCode.
- Modelos internos para banca y fintech: el autor propone usar el tokenizer junto con datasets propios para construir modelos soberanos con control de datos, orientados a instituciones financieras.
- Sistemas multimodales con anotación de modalidad: las etiquetas de imagen, vídeo, sonido y voz permiten estructurar conversaciones que alternan modalidades en un mismo formato de chat.
- Interacción humano-robot con contexto emocional: las etiquetas de estado de ánimo permiten etiquetar el tono del usuario en sistemas de asistencia o teleoperación.
- Investigación en representación de trayectorias y control: las etiquetas de pose, velocidad, fuerza, par y pinza facilitan la serialización de datos de robot en formato textual para entrenamiento supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizer, no procede evaluar MMLU, HumanEval ni GSM8K; no se aportan métricas de compresión, fertilidad ni cobertura de vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizer no requiere GPU y su huella en memoria es de unos pocos megabytes.
- GPU recomendadas: no aplica al tokenizer; el modelo que lo utilice determinará los requisitos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: sí, el tokenizer en sí se ejecuta en CPU; el modelo asociado dependerá de su tamaño.
- Opciones de despliegue: cualquier librería de tokenización compatible con Hugging Face Tokenizers (transformers, tokenizers), integrable en vLLM, TGI, llama.cpp u Ollama a través del modelo que lo use.
- Latencia y throughput: no disponibles; dependen del modelo y del hardware.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Etiquetas de robótica | Etiquetas de routing | FIM | Licencia |
|---|---|---|---|---|---|
| GemmaRoboticsTokenizer | 262.251 | Sí (amplio conjunto) | Sí (por dominio) | Sí | Apache 2.0 |
| Tokenizer original de Gemma 4 | no disponible en la información | No | No | No disponible | Términos de Gemma |
| Tokenizer de Llama 3 | no disponible en la información | No | No | No | Licencia de Llama |
| Tokenizer de Qwen 2.5 | no disponible en la información | No | No | No | Apache 2.0 (según versión) |

No se dispone de datos verificables de los tokenizers comparados en la información proporcionada; la tabla refleja únicamente lo declarado en la model card del modelo principal.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse por sí solo para inferencia; requiere un modelo compatible (Gemma 4 o arquitectura JiRack).
- La adaptación completa de las funciones de routing requiere aproximadamente 100.000 ejemplos según el autor; sin ese ajuste, las etiquetas de dominio pueden no aportar ventaja.
- El vocabulario ampliado (262.251 tokens) puede requerir redimensionar la capa de embeddings del modelo base; la model card menciona usar la función de resize sin adaptación, pero no detalla el procedimiento completo.
- La model card contiene afirmaciones comerciales (precios para FinTech, suscripciones) y enlaces a terceros que no están verificados; no deben interpretarse como garantías técnicas.
- No se documentan sesgos, cobertura lingüística real ni evaluación de calidad del vocabulario; el etiquetado como multilingüe no especifica idiomas.
- Riesgo de alucinación y sesgos: no aplica directamente al tokenizer, pero sí al modelo que lo utilice; el tokenizer puede heredar los sesgos del vocabulario base de Gemma.
- La licencia Apache 2.0 permite uso comercial del tokenizer, pero el uso de modelos Gemma 4 subyacentes está sujeto a los términos de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño de 0,0 GB sugiere que puede contener solo archivos de configuración; conviene verificar la integridad de los artefactos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/GemmaRoboticsTokenizer
- Sitio oficial del autor: http://www.cmsmanhattan.com
- Repositorio ROBOS: https://github.com/cmsmanhattan/ROBOS
- Tiangong (plataforma robótica): https://english.www.gov.cn/english.www.gov.cn/news/202411/13/content_WS673406e2c6d0868f4e8ece33.html
- Unitree G1: https://a.co/d/0e4A8YVc
- LimX Oli: https://www.limxdynamics.com/en/products/oli?channel=option_google_advertising__c-
- UBTrobot: https://www.ubtrobot.com/en/
- X-Humanoid: https://www.x-humanoid.com/detail/hskw.html
