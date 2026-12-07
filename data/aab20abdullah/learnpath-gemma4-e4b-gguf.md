# aab20abdullah/learnpath-gemma4-e4b-gguf

## Resumen

LearnPath Gemma 4 E4B es un ajuste fino (fine-tuning) del modelo google/gemma-4-E4B-it de Google, especializado en la generacion de planes de estudio estructurados. Lo desarrolla el usuario aab20abdullah y resuelve un problema muy concreto: convertir un tema, un nivel, unas horas diarias y un numero de dias en un plan de aprendizaje en formato JSON, con habilidades ordenadas, dependencias entre ellas y consultas de busqueda para encontrar recursos gratuitos. El modelo forma parte de la aplicacion LearnPath (مسار), que funciona de forma totalmente local.

El modelo base Gemma 4 E4B-it es un transformer de aproximadamente 7.500 millones de parametros (7.518.069.290 segun los pesos en safetensors) con capacidad conversacional y de instrucciones. El ajuste se realizo con QLoRA de 4 bits sobre una unica GPU T4 de Kaggle, con LoRA de rango 16 y alpha 32, aplicado solo a las capas de lenguaje y calculando la perdida unicamente sobre las respuestas.

La relevancia actual es doble: por un lado, demuestra que un modelo de ~7,5B puede especializarse de forma fiable en una tarea estructurada con solo 5.701 ejemplos sinteticos; por otro, se distribuye en formato GGUF Q4_K_M (5,0 GB) compatible con Ollama, lo que permite ejecutarlo en CPU o en GPU de consumo sin depender de servicios en la nube. La licencia es Apache 2.0, aunque el modelo base remite a la licencia especifica de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 8k tokens (configurado en el Modelfile para la app); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el ajuste se entreno en 4 bits (QLoRA) |
| Idiomas soportados | Ingles (en), arabe (ar), turco (tr) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 10,7 GB); adaptadores LoRA entrenados sobre base de 4 bits |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de instrucciones. El ajuste fino se realizo con QLoRA sobre el modelo base cuantizado a 4 bits, usando Unsloth en una sola GPU Kaggle T4. La configuracion LoRA es r=16, alpha=32, aplicada exclusivamente a las capas de lenguaje, con la perdida calculada solo sobre las respuestas (loss on the answers only). El entrenamiento duro 708 pasos en 169 minutos y termino con una perdida de entrenamiento final de 0,198.

Los datos de entrenamiento son 5.701 ejemplos sinteticos generados por Gemma 4 26B-A4B ejecutandose localmente con llama.cpp: 2.700 de curriculum, 1.800 de ranking y 1.201 de intake. La distribucion por idioma es 1.911 en ingles, 1.901 en turco y 1.889 en arabe. Solo se conservaron los ejemplos que superaban las mismas comprobaciones automaticas usadas en la evaluacion, y se excluyeron los temas del conjunto de evaluacion. No se menciona RLHF ni DPO; el ajuste es supervisado sobre datos sinteticos filtrados.

## Capacidades

- Generacion de JSON estructurado para tres tareas concretas: intake (evaluacion de viabilidad del plan), curriculum (descomposicion en habilidades ordenadas con dependencias) y rank (seleccion de recursos de una lista numerada).
- Evaluacion de viabilidad temporal: calcula horas totales y emite advertencias si el presupuesto es demasiado pequeno o grande.
- Diseno de curriculos: genera habilidades con id en snake_case, nombre, horas estimadas, dependencias (solo de habilidades anteriores) y consulta de busqueda.
- Ranking de recursos: elige indices de una lista de candidatos numerados y nunca inventa enlaces.
- Multilingue en ingles, arabe y turco, con el idioma del aprendiz pasado como parametro (en, ar o tr).
- No es un modelo de chat general: esta disenado para los tres prompts exactos de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion de planes de estudio personalizados: la aplicacion recibe tema, nivel, horas diarias y dias, y el modelo produce un JSON con el plan diario y recursos gratuitos; es adecuado porque fue entrenado exactamente para esa entrada y devuelve JSON valido en el 100% de los ejemplos de intake.
- Asistente de aprendizaje offline: al ejecutarse en Ollama sobre CPU o GPU de consumo, permite generar curriculos sin conexion ni envio de datos a terceros, util en entornos con privacidad estricta.
- Motor de curriculos para plataformas educativas: el modelo descompone cualquier tema en habilidades ordenadas con dependencias, lo que permite construir grafos de aprendizaje y secuencias didacticas en produccion.
- Filtrado y ranking de recursos educativos: dado un conjunto de resultados de busqueda numerados, selecciona los mejores indices; se integra en pipelines que hacen la busqueda web y la comprobacion de enlaces con codigo convencional.
- Prototipado rapido de aplicaciones de planificacion: el formato JSON estricto y la plantilla de prompts fija facilitan la integracion en backends y la validacion automatica de esquemas.
- Soporte multilingue para aprendices arabohablantes y turcohablantes: el modelo genera nombres de habilidades y advertencias en el idioma del aprendiz, lo que amplia el alcance de la aplicacion a tres mercados linguisticos.
- Generacion de advertencias de viabilidad: en el intake, el modelo senala cuando el presupuesto de tiempo es irreal para el nivel solicitado, lo que ayuda a ajustar expectativas antes de generar el plan.

## Benchmarks y rendimiento

Evaluacion sobre 195 ejemplos retenidos: 75 temas nunca vistos en entrenamiento (25 en cada idioma: ingles, arabe y turco) para intake y curriculum, mas 45 listas de ranking con 2 recursos buenos ocultos entre 4 distractores. Decodificacion greedy, sin restriccion de esquema y con las mismas comprobaciones automaticas para ambos modelos. Un ejemplo pasa solo si se cumplen todas las comprobaciones: JSON valido y esquema, horas totales, idioma de nombres y advertencias, orden de dependencias, ausencia de URLs, numero de habilidades y seleccion exclusiva de recursos buenos. Medido sobre el modelo LoRA de 4 bits antes de la exportacion a GGUF.

| Tarea | Ejemplos | JSON valido: base → ajustado | Aprobados: base → ajustado |
|---|---|---|---|
| intake | 75 | 100% → 100% | 0% → 100% |
| curriculum | 75 | 100% → 100% | 87% → 95% |
| rank | 45 | 100% → 100% | 0% → 100% |
| total | 195 | no disponible | 33% → 98,0% |

El 0% del modelo base en intake y rank se debe principalmente a nombres de claves JSON incorrectos. Pasar el esquema como `format` de Ollama corrige las claves, por lo que en la aplicacion la ganancia se concentra en las comprobaciones de contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,0 GB; con overhead de contexto de 8k, se recomienda al menos 6-8 GB de VRAM para GPU o 8-10 GB de RAM para ejecucion en CPU.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; el autor indica que corre en CPU o GPU.
- Opciones de despliegue: Ollama (via Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF; el repo incluye un Modelfile con la plantilla de chat de Gemma 4 (thinking off, temperatura 0,3, contexto de 8k).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LearnPath Gemma 4 E4B (este) | 7,5B | 8k (configurado) | 98,0% de aprobados en 195 ejemplos de su tarea | Apache 2.0 | GGUF en Hugging Face, Ollama |
| google/gemma-4-E4B-it (base) | 7,5B | no disponible | 33% de aprobados en la misma evaluacion | Licencia Gemma 4 | Hugging Face |
| Alternativas generalistas de ~7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la categoria general.

## Limitaciones y advertencias

- Esta hecho para tres prompts concretos; no es un modelo de chat general y su rendimiento fuera de esas plantillas es menor.
- Las horas por habilidad pueden desviarse del presupuesto; la aplicacion las reescala para ajustarlas.
- Solo puede clasificar los resultados de busqueda que se le proporcionan; no busca ni verifica enlaces por si mismo.
- Riesgo de alucinacion en contenido fuera de la tarea: aunque el entrenamiento prohibe emitir URLs, no se documentan garantias absolutas.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del modelo base de Google, puede heredar sesgos de este.
- Limitaciones de idioma: solo se evaluo y entreno en ingles, arabe y turco; otros idiomas no estan soportados de forma fiable.
- Restricciones de licencia: el repo declara Apache 2.0, pero el modelo base remite a la licencia de Gemma 4 de Google, que puede imponer condiciones adicionales para uso comercial; conviene revisarla antes de produccion.
- El modelo fue entrenado y evaluado sobre el LoRA de 4 bits antes de la exportacion a GGUF; el rendimiento del archivo GGUF puede diferir ligeramente.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aab20abdullah/learnpath-gemma4-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
