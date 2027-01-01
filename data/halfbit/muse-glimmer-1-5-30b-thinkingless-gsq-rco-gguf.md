# halfbit/Muse-Glimmer-1.5-30B-Thinkingless-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless-GSQ-RCO-GGUF es una build cuantizada en GGUF (formato IQ3_S, 13,91 GB) que fusiona la edición "Thinkingless" de Ash-Eriga sobre el modelo base Muse-Glimmer-1.5-30B con la cuantización GSQ-RCO de ISTA-DASLab. El objetivo de la edición Thinkingless es reducir la verbosidad del modo de razonamiento: el modelo genera entre un 21 % y un 26 % menos de tokens por respuesta en HumanEval+ y MBPP+, y responde entre un 24 % y un 26 % más rápido que la build base, manteniendo la misma puntuación en HumanEval+ (93,9 %) a costa de una ligera caída en MBPP+ (77,2 % frente a 79,9 %).

El modelo tiene 27.854.794.240 parámetros totales según los metadatos del Hub y una ventana de contexto operativa de 65.536 tokens en la configuración recomendada por el autor. Es relevante ahora porque propone un compromiso explícito entre coste de inferencia y calidad en tareas de código, con una guía clara de cuándo usar esta build (preguntas puntuales con presupuesto de cómputo ajustado) y cuándo no (tareas de agente largas y multi-paso, donde el modelo base resolvió 25 de 30 tareas frente a 21 de 30 de esta edición).

La ficha describe únicamente lo documentado en la model card y los metadatos del repositorio; los datos no disponibles se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del pipeline text-generation y del ecosistema Muse-Glimmer; detalles de capas y atención no disponibles) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuración recomendada (`-c 65536`); `--max-context 64K` en Splash |
| Tipos de cuantización | GGUF IQ3_S (build distribuida, 13,91 GB); el repo base de ISTA-DASLab ofrece más cuantizaciones GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); compatible con draft DFlash y mmproj en GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (número de capas, atención, dimensiones) ni sobre el entrenamiento del modelo base Muse-Glimmer-1.5-30B en la documentación proporcionada. Lo que sí está documentado es el proceso de construcción de esta build: se trata de un merge de un LoRA (la edición Thinkingless de Ash-Eriga, publicada como adaptador de 475 KB) sobre la cuantización IQ3_S de ISTA-DASLab (GSQ-RCO), pensado para aplicaciones que no pueden cargar adaptadores LoRA en tiempo de ejecución. La model card indica que la edición Thinkingless deja intactos los pesos de visión, por lo que los ficheros `mmproj` de ISTA-DASLab siguen siendo compatibles.

La innovación principal es la reducción del coste de razonamiento: la edición está diseñada para los niveles de esfuerzo `high` y `xhigh`, y en esos niveles reduce significativamente la longitud del bloque de pensamiento. El autor advierte que en `low` y `medium` esta edición obtiene peores resultados en problemas de código difíciles. La model card hace referencia a dos preprints (arXiv:2604.18556 y arXiv:2605.00649) relacionados con el modelo base y la cuantización GSQ-RCO, aunque su contenido no se detalla en la información disponible.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento explícito mediante etiquetas think, con control del presupuesto de pensamiento (`--reasoning-effort high` o `xhigh`; `--thinking-token-budget 32768` en Splash).
- Generación de código: evaluado en HumanEval+ (pass@1 del 93,9 %) y MBPP+ (pass@1 del 77,2 %).
- Resolución de tareas de agente multi-paso y tareas con verificación estricta (95 de 96 tareas estrictas superadas en la evaluación del autor; 21 de 30 tareas de agente).
- Capacidad de visión: compatible con los ficheros `mmproj` de ISTA-DASLab, aunque requiere una versión de llama.cpp con soporte de visión para Muse Glimmer 1.5 (no estaba disponible en el commit `3ea58b1` probado por el autor).
- Compatibilidad con OpenAI API (`/v1`) a través de `llama-server`, lo que habilita integración con clientes y orquestadores estándar.
- Decodificación especulativa mediante el draft DFlash de ISTA-DASLab (`--spec-type draft-dflash`, hasta 15 tokens de borrador) y el draft INT4 de Meta para Splash.
- Idiomas soportados: no disponible.

## Casos de uso

- Autocompletado y generación de funciones con presupuesto de latencia ajustado: al reducir un 21-26 % los tokens por respuesta y entre un 24 % y un 26 % el tiempo de respuesta (27,8 s frente a 36,8 s en HumanEval+), esta build es adecuada para asistentes de código interactivos donde cada consulta es puntual y el tiempo de espera importa.
- Herramientas de CI/CD para revisión de código: el modelo mantiene el 93,9 % de pass@1 en HumanEval+ y un servidor compatible con OpenAI (`llama-server --jinja`), lo que permite conectarlo a pipelines que ya consumen endpoints `/v1`.
- Evaluación y benchmark reproducibles en un solo fichero de 13,91 GB: útil para laboratorios que replican resultados de razonamiento en entornos sin GPU de gran memoria, con cuantización IQ3_S y soporte de decodificación especulativa DFlash.
- Prototipado de asistentes conversacionales de razonamiento con control de temperatura y esfuerzo: los niveles `high` y `xhigh` exponen un dial de compromiso entre longitud de pensamiento y calidad, útil para calibrar coste por consulta en producción.
- Análisis de imágenes en entornos de bajo presupuesto de memoria: con los ficheros `mmproj` de ISTA-DASLab (por ejemplo, Q8_0) la build conserva la capacidad de visión, siempre que la versión de llama.cpp incorporada soporte visión para Muse Glimmer 1.5.
- Despliegue en local con Splash y draft INT4: la combinación documentada (`splash serve` con `--max-context 64K` y `--thinking-token-budget 32768`) sirve para entornos que necesitan contexto largo y presupuesto de razonamiento acotado.
- Tareas con verificación estricta tipo unit tests: los 95 de 96 aciertos en tareas estrictas sugieren utilidad en generación de código con validación automática y respuestas cortas.

## Benchmarks y rendimiento

Resultados publicados por el autor de la build (pass@1, una muestra por problema, nivel de esfuerzo `high`), comparados con la build base IQ3_S de ISTA-DASLab:

| Métrica | Base IQ3_S (13,44 GB) | Thinkingless (esta build, 13,91 GB) | Diferencia |
|---|---|---|---|
| HumanEval+ | 93,9 % | 93,9 % | 0 |
| MBPP+ | 79,9 % | 77,2 % | −2,6 ± 1,3 puntos (McNemar, p = 0,08) |
| Tareas estrictas | 94/96 | 95/96 | +1 |
| Tareas de agente | 25/30 | 21/30 | −4 (muestra pequeña) |
| Tokens por respuesta | — | −21 % a −26 % | — |
| Segundos por respuesta (HumanEval+ / MBPP+) | 36,8 / 39,6 | 27,8 / 29,3 | −24 % a −26 % |

El autor indica que la diferencia en MBPP+ es borderline: la build Thinkingless falló 18 problemas que la base resolvió y acertó 8 que la base falló. No hay datos de MMLU, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero IQ3_S ocupa 13,91 GB, por lo que la inferencia requiere aproximadamente 14-16 GB de VRAM con la mayor parte de las capas en GPU (`-ngl 99`), más memoria para el contexto de 65.536 tokens (cache KV adicional según el nivel de cuantización de la cache).
- GPU recomendadas: no hay lista explícita en la documentación; por tamaño de fichero, encaja en GPU de 16 GB o más (por ejemplo, RTX 4080/4090 en consumer, o A100/H100 en entorno de servidor). No se indican modelos concretos recomendados.
- Compatibilidad con GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM para el fichero completo en GPU; con menos VRAM sería necesario repartir capas entre CPU y GPU (parámetro `-ngl`), con la penalización de latencia correspondiente.
- Opciones de despliegue documentadas: llama.cpp (`llama-server`, probado en release 1.2.0) con `--jinja`, `--reasoning-effort high` y contexto de 65.536; Splash 1.9.3 con draft INT4 de Meta; decodificación especulativa con el draft DFlash de ISTA-DASLab. La integración con vLLM, TGI u Ollama no está documentada en la model card.
- Latencia y throughput: medidos por el autor en su entorno (Splash 1.9.3 con draft INT4): 27,8 s por respuesta en HumanEval+ y 29,3 s en MBPP+, frente a 36,8 s y 39,6 s de la build base. No se publican tokens por segundo ni latencias por hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Thinkingless GSQ-RCO IQ3_S) | 27,85B | 65.536 | HumanEval+ 93,9 %, MBPP+ 77,2 %, agente 21/30 | Apache 2.0 | GGUF 13,91 GB en Hugging Face |
| Muse-Glimmer-1.5-30B GSQ-RCO IQ3_S (ISTA-DASLab) | no disponible | 65.536 (configuración documentada) | HumanEval+ 93,9 %, MBPP+ 79,9 %, agente 25/30 | Apache 2.0 (según modelo base) | GGUF 13,44 GB |
| Ash-Eriga Muse-Glimmer-1.5-30B-Thinkingless (quants ordinarios) | no disponible | no disponible | no comparado por el autor | no disponible | 14 tamaños de cuantización; LoRA de 475 KB |
| Muse-Glimmer-1.5-30B (modelo base sin cuantizar) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No hay datos en la información proporcionada para comparar con otros modelos de la misma categoría (mismo tamaño o misma tarea) fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; dado que el modelo base y sus datos de entrenamiento no están descritos en la información disponible, no puede evaluarse el sesgo.
- Riesgo de alucinación: no se publican mediciones específicas. El modelo emite razonamiento intermedio en etiquetas think, y el autor advierte que el pensamiento cuenta dentro del límite de `max_tokens`, por lo que un presupuesto insuficiente puede truncar la respuesta final.
- Pérdida de calidad en tareas de agente: el autor resuelve 21 de 30 tareas frente a 25 de 30 de la base y recomienda no usar esta build para trabajo de agente largo; la muestra es pequeña y el propio autor advierte de la incertidumbre.
- Caída en MBPP+: 2,6 puntos por debajo de la base, con p = 0,08, considerada borderline; no puede descartarse una pérdida real pequeña.
- Niveles de esfuerzo: la edición está pensada para `high` y `xhigh`; en `low` y `medium` su autora midió puntuaciones inferiores en problemas de código difíciles.
- Visión: requiere una versión de llama.cpp con soporte de visión para Muse Glimmer 1.5; el commit probado (`3ea58b1`) no lo tenía y solo se comprobó una imagen con el mmproj Q8_0 en Splash.
- Idiomas: no se especifican los idiomas soportados; no puede asumirse cobertura multilingüe más allá de lo que indique el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero la información sobre la procedencia y licencias del modelo base y del LoRA original no está detallada en la documentación proporcionada; conviene verificar antes de producción.
- Frecuencia de actualización del repositorio: creado y actualizado el 31 de diciembre de 2026, con 0 descargas y 1 me gusta; la validación por la comunidad es mínima, por lo que conviene reproducir los resultados antes de adoptarlo.

## Enlaces

- [Hugging Face: halfbit/Muse-Glimmer-1.5-30B-Thinkingless-GSQ-RCO-GGUF](https://huggingface.co/halfbit/Muse-Glimmer-1.5-30B-Thinkingless-GSQ-RCO-GGUF)
- [Modelo base Thinkingless de Ash-Eriga](https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless)
- [Cuantizaciones GSQ-RCO de ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF)
- [Adaptadores LoRA de Thinkingless (475 KB)](https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless-GGUF/tree/main/adapters)
- [Cuantizaciones ordinarias de Thinkingless de Ash-Eriga](https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless-GGUF)
- [Draft INT4 de Meta para Splash](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant)
- [Ficheros mmproj de ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main)
- Preprint arXiv:2604.18556 (referenciado en los tags; no disponible su contenido)
- Preprint arXiv:2605.00649 (referenciado en los tags; no disponible su contenido)
