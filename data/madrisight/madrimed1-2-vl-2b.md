# madrisight/madrimed1.2-VL-2B

## Resumen

MadriMed 1.2 VL 2B es un modelo de vision-lenguaje (VLM) multimodal especializado en imagenes medicas, desarrollado por Madrisight. Se construye mediante ajuste fino supervisado (SFT) y aprendizaje por refuerzo con GRPO sobre Qwen/Qwen3-VL-2B-Thinking, un modelo base compacto de 2.438.696.960 parametros con capacidad de razonamiento explicito. Su proposito es resolver tareas de comprension de imagenes clinicas (radiologia, patologia, CT, MRI, rayos X) y razonamiento diagnostico estructurado, un ambito donde los VLM genericos suelen alucinar hallazgos o inventar diagnosticos.

La version 1.2 se presenta como una mejora sustancial sobre madriMed-VL-2B, con incrementos notables en VQA-RAD y otras pruebas de evaluacion, y una reduccion declarada de alucinaciones, corrupcion de tokens y sesgo positivo en las respuestas. El entrenamiento incorpora puntuacion gradual de correccion y penalizaciones por integridad del razonamiento para forzar respuestas estructuradas en pasos (hallazgos clave, diagnostico diferencial, eliminacion de opciones, conclusion y eleccion final).

Su relevancia actual radica en su tamano reducido (2B parametros), que permite desplegarlo en hardware de consumo y en Apple Silicon via MPS, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers. Esta pensado para entornos de apoyo a la decision clinica, educacion medica y evaluacion tipo USMLE, aunque su uso en produccion clinica requiere validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (vision-lenguaje), con modo de razonamiento (thinking) |
| Parametros totales | 2.438.696.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo muestra ejemplo en float32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Thinking, un transformer multimodal que procesa imagenes y texto conjuntamente mediante un proyector visual y un decoder de lenguaje con capacidad de razonamiento paso a paso. Sobre esta base, Madrisight aplica un ajuste fino supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una tecnica que optimiza la politica del modelo comparando grupos de respuestas generadas y puntuandolas con una funcion de recompensa.

La innovacion declarada esta en el diseno de la recompensa: se emplea puntuacion gradual de correccion (no binaria) combinada con penalizaciones por integridad del razonamiento, lo que segun el autor reduce la corrupcion de tokens, las repeticiones y el sesgo hacia respuestas afirmativas observados en la version 1.0. El entrenamiento se realizo en Apple Silicon (MPS), un detalle poco habitual que la model card destaca. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque las etiquetas y benchmarks mencionados (VQA-RAD, SLAKE, MedXpertQA, MedMCQA, PathVQA) sugieren un corpus de VQA medica y preguntas clinicas de opcion multiple.

## Capacidades

- Comprension de imagenes medicas: radiologia, patologia e histopatologia, CT, MRI y rayos X, incluyendo mamografias.
- Respuesta a preguntas visuales (VQA) sobre imagenes clinicas con razonamiento estructurado.
- Razonamiento clinico en pasos: extraccion de hallazgos, diagnostico diferencial, eliminacion de opciones y conclusion final.
- Entrada multi-imagen: el ejemplo de la model card procesa dos imagenes en una misma consulta.
- Formato conversacional con roles de sistema y usuario mediante plantilla de chat.
- Capacidad de razonamiento explicito heredada del modelo base Thinking (etiquetas think en el modelo original).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: solo vision; audio no disponible.

## Casos de uso

- Apoyo a la decision clinica en radiologia: el modelo analiza radiografias o mamografias y genera un informe estructurado con hallazgos, diferencial y conclusion, util como segunda opinion en entornos de formacion.
- Educacion medica y preparacion de examenes tipo USMLE: responde preguntas de opcion multiple con justificacion paso a paso, lo que encaja con su entrenamiento en MedXpertQA y MedMCQA.
- Triaje asistido de imagenes de patologia: clasifica y describe hallazgos en laminas histopatologicas (PathVQA) para priorizar revision por especialistas.
- Investigacion en VQA medica: sirve como linea base ligera y reproducible para experimentos con VQA-RAD y SLAKE, al caber en hardware modesto.
- Generacion de descripciones de imagenes para historiales: convierte imagenes clinicas en texto estructurado que puede indexarse en sistemas de informacion hospitalaria.
- Prototipado en dispositivos de borde: su tamano de 2B y su ejecucion en Apple Silicon (MPS) permiten demos locales sin GPU dedicada, por ejemplo en portatiles de investigacion.
- Asistente de formacion para residentes: explica la eliminacion de cada opcion diagnostica con una frase basada en guias clinicas, segun el formato de prompt recomendado.

## Benchmarks y rendimiento

La model card menciona mejoras en VQA-RAD y en "la mayoria de los otros benchmarks de evaluacion", pero no publica cifras numericas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.438.696.960 parametros, en float32 se requieren aproximadamente 9,8 GB solo para pesos (coincide con el tamano del repo); en float16 unos 4,9 GB; en cuantizacion de 8 bits unos 2,4 GB y en 4 bits unos 1,2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8-10 GB para float16; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y superiores en float16; en cuantizacion 4 bits cabria en GPUs de 4-6 GB.
- Apple Silicon: la model card documenta ejecucion en MPS con dtype float32, por lo que un Mac con memoria unificada de 16 GB o mas es suficiente.
- Opciones de despliegue: transformers con Qwen3VLForConditionalGeneration (documentado); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MadriMed 1.2 VL 2B | 2,44B | no disponible | Apache 2.0 | VLM medico con GRPO | Hugging Face, transformers |
| Qwen3-VL-2B-Thinking (base) | ~2B | no disponible | no disponible en la informacion | VLM generalista con razonamiento | Hugging Face |
| madriMed-VL-2B (version 1.0) | ~2B | no disponible | no disponible en la informacion | VLM medico previo | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion persistente: aunque el autor afirma reducirlo, sigue siendo un modelo de 2B y no debe usarse como diagnostico autonomo.
- No es un dispositivo medico: la licencia Apache 2.0 permite uso comercial, pero no hay certificacion regulatoria ni validacion clinica externa publicada.
- Contexto maximo no documentado, lo que dificulta planificar conversaciones o series de imagenes largas.
- Entrenado en Apple Silicon con posible volumen limitado de datos; el autor no detalla el corpus ni el numero de tokens.
- El sesgo positivo y la corrupcion de tokens se citan como problemas de la version 1.0; su persistencia residual en 1.2 no esta cuantificada.
- El ejemplo de codigo usa trust_remote_code=True, lo que implica ejecutar codigo del repositorio y requiere revision de seguridad en produccion.
- Las etiquetas think del modelo base pueden aparecer en las salidas y deben gestionarse en el postprocesado.
- Uso previsto educativo y de investigacion; cualquier aplicacion clinica real exige supervision medica y validacion prospectiva.

## Enlaces

- Hugging Face: https://huggingface.co/madrisight/madrimed1.2-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Version anterior: https://huggingface.co/madrisight/madriMed-VL-2B
- Logo del autor: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/icon/madrisight_logo.png
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
