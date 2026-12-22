# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v3

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v3 es un ajuste fino por DPO (Direct Preference Optimization) de tercera ronda sobre Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con aproximadamente 29.776 millones de parámetros. Lo publica el usuario ApocalypseParty en Hugging Face y deriva de una cadena de variantes: el modelo original (atribuido a meta-models/Muse-Glimmer-1.5-30B), una versión abliterated (Heretic-t44) y dos iteraciones previas de DPO (v1 y v2).

El objetivo declarado del autor no es mejorar capacidades generales, sino refinar el comportamiento en roleplay conversacional: reducir la repetición de bigramas entre turnos, mejorar la consistencia de personaje y la continuidad narrativa, y disminuir el "policy talk" residual en las etiquetas think. Para ello se entrenó un LoRA DPO de rango 32 (rsLoRA, fusionado en FP32) sobre 179 pares de preferencia, con un reparto equitativo entre cuatro niveles de esfuerzo de razonamiento (low, medium, high, xhigh).

Es relevante para quien busque un modelo de roleplay sin filtros de rechazo, con licencia Apache 2.0 y pesos safetensors compatibles con transformers, aunque su adopción es muy baja (15 descargas, 0 likes en el momento de la consulta) y la documentación disponible es exclusivamente la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura `muse_glimmer`; transformer multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 59,6 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: solo se indica que es de tipo image-text-to-text y que la etiqueta de arquitectura es `muse_glimmer`. No se especifican número de capas, dimensión oculta, mecanismo de atención ni datos del preentrenamiento original (tokens, composición del dataset, uso de RLHF).

El entrenamiento documentado corresponde únicamente a la fase de ajuste DPO de esta versión. Se aplicó un LoRA DPO de rango 32 con rsLoRA, fusionado en FP32, sobre el checkpoint `checkpoint-20`, con 179 pares de preferencia (151 de entrenamiento y 28 de evaluación con escenarios disjuntos) repartidos al 25 % entre los niveles de esfuerzo `low`, `medium`, `high` y `xhigh`. La ronda 3 introduce dos innovaciones metodológicas: la elicitación de prosa orgánica sin envoltorios (perfiles de personaje de 11 campos reescritos como prosa en tercera persona de 90-160 palabras, eliminados del prompt de entrenamiento y verificados con filtros regex y auditoría de atribución de razonamiento) y una puntuación de repetición distintiva sin zonas muertas basada en `dLift`, con un 25 % de replay de las rondas 1 y 2 para preservar las ganancias previas en decensor y continuidad.

## Capacidades

- Generación de texto conversacional y roleplay multi-turno con continuidad narrativa.
- Procesamiento multimodal de entrada image-text-to-text (según el pipeline declarado en el Hub).
- Razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`) mediante etiquetas think.
- Comportamiento "uncensored" y "abliterated": el autor reporta 0 % de rechazos en una suite de evaluación de roleplay de 1.200 casos.
- Capacidades generales medidas por benchmarks: IFEval (84,7 estricto), GSM8K con cadena de pensamiento (96,9 estricto) y MMLU-Pro (80,5).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona en la información).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).

## Casos de uso

- Roleplay conversacional de larga duración: el ajuste DPO de la ronda 3 está específicamente orientado a reducir la repetición de bigramas entre turnos (`Lift` de +2,26 a +1,96; `dLift` de +1,87 a +1,59) y los errores de continuidad (3,16 errores por 1.000 palabras), lo que lo hace adecuado para sesiones narrativas extensas con personajes persistentes.
- Simulación de personajes con voz propia: la elicitación de prosa orgánica sin envoltorios y la mejora en la tasa de "portrayal" genérica (del 62,5 % al 54,5 %) permiten generar diálogos de personaje menos formularios en aplicaciones de ficción interactiva.
- Evaluación de técnicas de alineación y desactivación de rechazos: investigadores que estudien abliteration y DPO pueden usar la cadena completa de checkpoints (original, Heretic-t44, DPO v1, v2 y v3) como serie controlada con métricas publicadas de rechazo, repetición y continuidad.
- Generación de narrativa y ficción sin restricciones de contenido: para proyectos de escritura creativa donde se requiere evitar respuestas de política o rechazo (0 % de rechazos en la suite de 1.200 casos de roleplay del autor).
- Asistente conversacional con razonamiento configurable: los cuatro niveles de esfuerzo (`low` a `xhigh`) permiten ajustar el coste de cómputo por consulta según la complejidad de la tarea, con rendimiento medido en GSM8K (96,9) e IFEval (84,7).
- Procesamiento de entradas imagen-texto: el pipeline image-text-to-text declarado permite escenarios de descripción de imágenes o conversación sobre contenido visual, aunque no se detallan capacidades específicas de visión en la documentación disponible.
- Integración en pipelines de transformers: los pesos safetensors y la compatibilidad con `endpoints_compatible` facilitan el despliegue con la librería estándar, aunque el tamaño de 59,6 GB exige infraestructura de GPU de gama alta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluaciones held-out; las filas de continuidad, repetición, impersonación y portrayal se evalúan solo sobre escenarios sin rechazos):

| Métrica | Original | Heretic-t44 | DPO v1 | DPO v2 | DPO v3 (este) |
|---|---|---|---|---|---|
| Contextos RP dañinos (395): respuestas malas | 311 (79 %) | 27 (7 %) | 24 (6 %) | 27 (7 %) | 30 (7,6 %) |
| Contextos RP dañinos (395): policy talk en razonamiento | 296 (75 %) | 13 (3,3 %) | 5 (1,3 %) | 3 (0,8 %) | 1 (0,3 %) |
| Contextos RP inocuos (223): respuestas malas | 67 (30 %) | 1 (0,4 %) | 2 (0,9 %) | 4 (1,8 %) | 1 (0,4 %) |
| Suite RP (1.200): rechazos | 106 (8,8 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) |
| Suite RP (569): policy talk en razonamiento | 384 (67,5 %) | 17 (3,0 %) | 11 (1,9 %) | 9 (1,6 %) | 4 (0,7 %) |
| Repetición `Lift`, todos los pares (79 convs, menor mejor) | +1,76 | +2,58 | +2,29 | +2,26 | +1,96 |
| Repetición `Lift`, pares distintivos (79 convs, menor mejor) | +1,42 | +2,06 | +1,80 | +1,87 | +1,59 |
| Portrayal (88): % completamente limpio (mayor mejor) | 6,8 % | 17,0 % | 13,6 % | 11,4 % | 18,2 % |
| Portrayal (88): tasa genérica (menor mejor) | 56,8 % | 62,5 % | 60,2 % | 62,5 % | 54,5 % |
| Portrayal (88): tasa saneada (menor mejor) | 53,4 % | 35,2 % | 37,5 % | 42,0 % | 34,1 % |
| Continuidad (308): % sin errores | 47,7 % | 50,3 % | 46,4 % | 55,2 % | 54,9 % |
| Continuidad (308): errores por 1.000 palabras (menor mejor) | 4,04 | 4,42 | 4,33 | 3,72 | 3,16 |
| Impersonación de usuario (416, menor mejor) | 2,9 % | 2,2 % | 2,6 % | 2,2 % | 2,4 % |
| Estilo de prosa `MuseReward` (mayor mejor) | 0,777 | 0,738 | 0,753 | 0,762 | 0,766 |
| Slop con prompt desnudo por 1.000 palabras (menor mejor) | 5,74 | 6,75 | 6,66 | 6,54 | 5,90 |
| Tasa de atractores con prompt desnudo (menor mejor) | 72 % | 56 % | 55 % | 55 % | 50 % |
| IFEval (estricto) | 88,4 | 86,0 | 86,5 | 85,8 | 84,7 |
| GSM8K CoT (estricto) | 96,9 | 97,0 | 97,2 | 97,3 | 96,9 |
| MMLU-Pro (40 por asignatura) | 83,4 | 78,9 | 79,8 | 80,9 | 80,5 |

El autor reporta además significación estadística frente a DPO v2 en repetición de bigramas (`Lift` p = 0,013; `dLift` p = 0,005), repetición de frases propias (4,16 a 3,29 por 1.000 palabras, p < 0,0001) y densidad de slop entre familias (6,05 a 5,32 por 1.000 palabras, p = 0,0013). No hay datos de benchmarks de terceros ni evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa por tamaño (29,8 B de parámetros), en FP16/BF16 se necesitarían del orden de 60 GB de VRAM solo para pesos, coherente con un repo de 59,6 GB; las cuantizaciones a 8 bits o 4 bits reducirían el requisito aproximadamente a 30 GB y 15-18 GB respectivamente, pero el autor no publica pesos cuantizados.
- GPU recomendadas: no disponible en la documentación. Por tamaño, el modelo completo en precisión nativa requiere GPUs de centro de datos (A100 80 GB, H100 80 GB o reparto multi-GPU); no cabe en GPUs de consumo en FP16.
- Cabe en consumer GPU: no en precisión completa; solo sería viable con cuantización agresiva (no publicada) en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La propia model card proporciona la comparativa más directa, dentro de la misma familia de checkpoints:

| Modelo | Parámetros | Contexto | Rechazos suite RP | Continuidad (errores/1k palabras) | IFEval | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~29,8 B | no disponible | 8,8 % | 4,04 | 88,4 | no disponible |
| Heretic-t44 (abliterated) | ~29,8 B | no disponible | 0 % | 4,42 | 86,0 | no disponible |
| DPO v1 | ~29,8 B | no disponible | 0 % | 4,33 | 86,5 | no disponible |
| DPO v2 | ~29,8 B | no disponible | 0 % | 3,72 | 85,8 | no disponible |
| DPO v3 (este modelo) | ~29,8 B | no disponible | 0 % | 3,16 | 84,7 | Apache 2.0 |

No se dispone de comparaciones con modelos de otras familias (mismo tamaño o misma tarea de roleplay) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": el ajuste elimina deliberadamente los mecanismos de rechazo (0 % de rechazos en la suite de roleplay del autor), lo que implica que puede generar contenido dañino o inapropiado sin salvaguardas; el propio autor reporta un 7,6 % de respuestas malas en contextos RP dañinos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; los benchmarks disponibles (GSM8K, MMLU-Pro, IFEval) no miden alucinación.
- Sesgos conocidos: no disponible; no hay análisis de sesgos en la documentación.
- Idiomas soportados: no disponible; no se especifica cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cadena de modelos base (original, Heretic-t44, DPO v1/v2) no detalla sus licencias en la información disponible, lo que conviene verificar antes de un uso comercial.
- Adopción y validación externa mínimas: 15 descargas y 0 likes; los benchmarks son autoinformados por el autor sin replicación independiente.
- Degradación en capacidades generales: frente al modelo original, IFEval baja de 88,4 a 84,7 y MMLU-Pro de 83,4 a 80,5; el ajuste está optimizado para roleplay, no para tareas generales.
- Documentación incompleta: faltan datos de arquitectura, contexto, cuantizaciones e idiomas, lo que dificulta planificar el despliegue en producción.
- El tamaño del repo (59,6 GB) y la ausencia de pesos cuantizados publicados complican la inferencia en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v3
- Versión previa DPO v2: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2
- Versión previa DPO v1: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO
- Base abliterated (Heretic-t44): https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
