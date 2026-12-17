# Maestro948/creditpilot-experimental-lora

## Resumen

CreditPilot Experimental LoRA es un adaptador PEFT (LoRA) experimental publicado por Maestro948 sobre el modelo base `togethercomputer/gpt-oss-20b-bf16`, un transformer de 20.000 millones de parámetros de la familia GPT-OSS. El adaptador se entrenó con la herramienta Adaption AutoScientist (identificador `adaption_gpt_oss_20b_ai_orchestration_plans_de96e45e`) para la tarea de planificación de tareas asistidas por IA: elegir y organizar trabajo realizado con IA o con métodos convencionales cuando existen restricciones de presupuesto, créditos, plazos, calidad y requisitos obligatorios.

El propósito declarado es generar planes que identifiquen necesidades del usuario, expliquen qué herramientas podrían resolverlas, estimen costes incrementales solo cuando los datos lo permiten y señalen información faltante, preservando los requisitos obligatorios y contemplando alternativas sin IA. Conviene subrayar que el propio autor presenta estos objetivos como metas de diseño no verificadas del adaptador publicado.

Su relevancia es limitada y de carácter experimental: el repositorio tiene 0 descargas y 0 likes, no se ha ejecutado ningún benchmark formal (CreditBench está en borrador) y la única métrica disponible es un gráfico de win-rate del panel de Adaption (70 % adaptado frente a 30 % base) sin verificación independiente del tamaño de muestra, los prompts ni la rúbrica de evaluación. Se trata de un adaptador LoRA, no de un modelo autónomo ni de una aplicación terminada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer GPT-OSS; rango 64, alpha 128, dropout 0,05 |
| Parametros totales | No disponible para el adaptador; el modelo base GPT-OSS-20B tiene 20.000 millones |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT, 0,2 GB) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 64 con alpha 128 y dropout 0,05, entrenado durante 8 épocas con una tasa de aprendizaje de 0,00015 mediante Adaption AutoScientist. El adaptador se aplica sobre `togethercomputer/gpt-oss-20b-bf16`, un modelo transformer de 20.000 millones de parámetros de la familia GPT-OSS en precisión bf16, que debe obtenerse por separado y cuya disponibilidad y compatibilidad el autor declara no haber verificado.

El conjunto de entrenamiento consta de 1.000 filas aumentadas con ejemplos de propósito general y sintéticos. La inspección realizada por el autor detectó ejemplos no relacionados y al menos un ejemplo que sustituía un modelo obligatorio, y el conjunto completo no ha sido auditado de forma independiente. El repositorio incluye el checkpoint y los ficheros del tokenizador, pero la reproducción completa exige los datos de entrenamiento exactos, la partición, las versiones de software, los prompts de evaluación y las semillas aleatorias, que no están todos verificados. No se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio ajuste LoRA.

## Capacidades

- Generación de planes de tareas asistidas por IA con estimación de costes incrementales cuando los datos de entrada lo permiten.
- Identificación de requisitos obligatorios y solicitud de autorización antes de sustituir herramientas o modelos exigidos.
- Señalización explícita de información faltante cuando no es posible estimar costes esenciales.
- Consideración de alternativas convencionales o híbridas (sin IA) cuando resultan adecuadas.
- Replanificación tras uso real o fallo, conservando el trabajo ya completado y planificando las etapas restantes.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües o modos especiales: no disponible en la información proporcionada.

## Casos de uso

- Planificación de proyectos con presupuesto cerrado: el adaptador puede estructurar un plan que estime costes a partir de tarifas suministradas por el usuario y marque como desconocidos los importes no calculables, útil en equipos que necesitan visibilidad de gasto antes de ejecutar tareas.
- Orquestación de pipelines con herramientas obligatorias: en flujos donde ciertos modelos o servicios están impuestos por política, el adaptador está diseñado para preservar esos requisitos y pedir autorización antes de cambiarlos, lo que encaja en entornos con cumplimiento interno.
- Replanificación tras fallos en producción: si una etapa falla o consume más créditos de lo previsto, el adaptador puede rehacer el plan conservando lo ya completado y reorganizando las etapas restantes.
- Evaluación de necesidad de IA: para decidir si una tarea requiere un modelo o puede resolverse con automatización convencional, el adaptador contempla explícitamente enfoques híbridos o sin IA, reduciendo coste innecesario.
- Asistencia a equipos de operaciones con plazos ajustados: el adaptador puede organizar trabajo bajo restricciones de deadline y calidad declaradas, generando un plan priorizado que el equipo revisa antes de ejecutar.
- Prototipado de agentes de planificación: como punto de partida experimental para investigadores que quieran evaluar adaptadores LoRA de planificación sobre GPT-OSS-20B, siempre con verificación manual de costes y resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es el gráfico de win-rate del panel de Adaption (70 % adaptado frente a 30 % base) sobre un conjunto derivado de los datos de entrenamiento, sin tamaño de muestra, prompts ni rúbrica verificados de forma independiente. CreditBench está en borrador y no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende íntegramente del modelo base GPT-OSS-20B, que en bf16 requiere del orden de 40 GB de VRAM más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; para el modelo base de 20B en bf16 serían necesarias GPU de clase A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; un modelo de 20B en bf16 no cabe en GPU de consumo de 24 GB sin cuantización, y no se documentan opciones de cuantización para este adaptador.
- Opciones de despliegue: no disponibles; el repositorio es un adaptador PEFT en safetensors, por lo que el despliegue requiere cargar el modelo base y aplicar el adaptador con la librería PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de planificación de tareas sobre GPT-OSS-20B) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA experimental, no un modelo autónomo ni una aplicación terminada; requiere el modelo base `togethercomputer/gpt-oss-20b-bf16`, cuya disponibilidad y compatibilidad no han sido verificadas por el autor.
- El conjunto de entrenamiento de 1.000 filas contiene ejemplos no relacionados y al menos un ejemplo que sustituía un modelo obligatorio; no ha sido auditado de forma independiente.
- Las salidas pueden contener costes incorrectos, recomendaciones sin respaldo o requisitos omitidos; el autor advierte explícitamente de que deben verificarse todos los precios, aritmética, capacidades de herramientas y resultados.
- No debe usarse el modelo para hacer cumplir límites de gasto.
- El win-rate del 70 % frente al 30 % procede de una evaluación derivada del propio conjunto de entrenamiento, sin verificación independiente del tamaño de muestra, los prompts, la rúbrica ni la incertidumbre; no es un resultado de CreditBench ni una prueba de fiabilidad en producción.
- La reproducibilidad completa no está garantizada: faltan datos de entrenamiento exactos, partición, versiones de software, prompts de evaluación y semillas verificadas.
- Sesgos conocidos, riesgo de alucinación específico, limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Maestro948/creditpilot-experimental-lora
- Kaggle: https://www.kaggle.com/models/srujansreekanthmakam/creditpilot-experimental-lora
- Adaptive Intelligence Challenge: https://hackculture.io/hackathons/adaptive-intelligence-challenge
- Modelo base: https://huggingface.co/togethercomputer/gpt-oss-20b-bf16
