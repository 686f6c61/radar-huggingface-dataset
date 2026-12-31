# maurovidal/parametro-golfo-minigolfo-bx-b4-soap-alpha2d-0p5-s101

## Resumen

`parametro-golfo-minigolfo-bx-b4-soap-alpha2d-0p5-s101` es un checkpoint de investigación publicado por el usuario maurovidal en Hugging Face, correspondiente a la campaña experimental "Bx" y en concreto a la variante B4, entrenada con el optimizador SOAP-4096 combinado con AdEMAMix auxiliar y una variante SOAP-AdEMAMix 2D con α=0,5. Se trata de un modelo de lenguaje de pequeño tamaño (el repositorio ocupa 0,4 GB en safetensors, lo que sugiere un modelo del orden de cientos de millones de parámetros o menos) orientado a experimentación sobre optimizadores y a evaluación en lenguas peninsulares (español, catalán, gallego y euskera).

El checkpoint final es `ck_100`, auditado a un horizonte común de 7.480 pasos, 478,72 millones de tokens y 2,982e17 FLOPs totales (modelo + optimizador + QK). El resultado principal reportado es un BPB ponderado de 1,0896 en `spanislm_bpb_heldout` v1.2 en FP32 con `prefix_token_id=1`, desglosado en ES 0,9775, CA 1,0900, GL 1,1480 y EU 1,2552, con 0 QK-Clips. Según el autor, B4 es el ganador de la campaña frente a B0 (1,0911), B1 (1,0943), B2 (1,0976) y B3 (1,0974).

Su relevancia es acotada pero clara: no es un modelo de producción, sino un artefacto reproducible para estudiar el efecto de optimizadores SOAP/AdEMAMix en el entrenamiento de modelos pequeños multilingües del ámbito peninsular. La model card no documenta arquitectura, pipeline, idiomas soportados ni detalles de despliegue más allá de los datos de entrenamiento y evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamaño de repo: 0,4 GB en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en FP32 según la evaluación reportada) |
| Idiomas soportados | no disponible en la model card; la evaluación cubre ES, CA, GL y EU |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo (tipo de transformer, número de capas, dimensiones, mecanismo de atención ni tokenizador). Lo que sí documenta es el régimen de entrenamiento: campaña "Bx", variante B4, con SOAP-4096 como optimizador principal, AdEMAMix auxiliar y una configuración SOAP-AdEMAMix 2D con α=0,5, semilla 101. El horizonte auditado es de 7.480 pasos, 478,72 millones de tokens y 2,982e17 FLOPs totales contabilizando modelo, optimizador y QK, con un presupuesto declarado ≤ 3,0e17 FLOPs.

La innovación destacable es metodológica, no arquitectónica: comparar variantes de optimizador (B0 a B4) bajo un mismo presupuesto de cómputo y medir el impacto con una métrica común de bits por byte ponderada por lengua. El autor reporta 0 QK-Clips en el checkpoint final, lo que sugiere que se monitorizó la norma de las matrices QK durante el entrenamiento. No se documenta el dataset de entrenamiento, su composición, ni si hubo fases de ajuste (RLHF, DPO o SFT).

## Capacidades

- Generación de texto autoregresiva: es un modelo de lenguaje, aunque la model card no detalla tareas concretas evaluadas más allá de la perplejidad en bits por byte.
- Modelado de lenguaje en español, catalán, gallego y euskera: la métrica `spanislm_bpb_heldout` v1.2 reporta resultados separados para ES, CA, GL y EU.
- Evaluación con prefijo: la evaluación usa `prefix_token_id=1`, lo que indica soporte de condicionamiento por prefijo en el pipeline de medida.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación sobre optimizadores: reproducir la comparativa B0-B4 con SOAP-4096 y AdEMAMix bajo un presupuesto fijo de FLOPs (≤ 3,0e17) para validar qué configuración converge mejor en modelos pequeños. El checkpoint B4 es el punto de partida documentado como ganador.
- Evaluación comparativa de modelos pequeños en lenguas peninsulares: usar `spanislm_bpb_heldout` v1.2 en FP32 con `prefix_token_id=1` para obtener una línea base reproducible en ES, CA, GL y EU y comparar contra otros checkpoints de la misma campaña.
- Estudio de estabilidad de entrenamiento: el dato de 0 QK-Clips a 7.480 pasos permite analizar la dinámica de las matrices QK con SOAP-AdEMAMix 2D α=0,5 frente a otras variantes.
- Prototipado de pipelines de evaluación de BPB ponderado: el modelo sirve como sujeto de prueba para implementar y depurar la métrica ponderada por lengua antes de aplicarla a modelos mayores.
- Experimentos de ablación de semilla: al estar etiquetado con semilla 101, encaja en una matriz de semillas para medir varianza entre ejecuciones del mismo optimizador.
- Docencia y formación en entrenamiento de LLM: un checkpoint de 0,4 GB con métricas auditadas y licencia Apache-2.0 es manejable en laboratorios con recursos limitados para ilustrar el efecto de los optimizadores.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la métrica `spanislm_bpb_heldout` v1.2 (FP32, `prefix_token_id=1`), en bits por byte (menor es mejor):

| Modelo / variante | BPB ponderado | ES | CA | GL | EU | QK-Clips |
|---|---|---|---|---|---|---|
| B0 | 1,0911 | no disponible | no disponible | no disponible | no disponible | no disponible |
| B1 | 1,0943 | no disponible | no disponible | no disponible | no disponible | no disponible |
| B2 | 1,0976 | no disponible | no disponible | no disponible | no disponible | no disponible |
| B3 | 1,0974 | no disponible | no disponible | no disponible | no disponible | no disponible |
| B4 (este checkpoint) | 1,0896 | 0,9775 | 1,0900 | 1,1480 | 1,2552 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un repositorio de 0,4 GB en safetensors, la inferencia en FP32 requeriría del orden de 0,8-1,0 GB de VRAM contando pesos y overhead de activaciones para contextos cortos; en FP16/BF16, aproximadamente la mitad. Es una estimación basada en el tamaño del repo, no un dato publicado.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargar los pesos, pero no hay datos de latencia ni de throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no está confirmado en la model card.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con cargadores estándar de Hugging Face Transformers, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni existe versión GGUF publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parametro-golfo-minigolfo-bx-b4-soap-alpha2d-0p5-s101 | no disponible (repo 0,4 GB) | no disponible | BPB ponderado 1,0896 (ES/CA/GL/EU) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| B0 (misma campaña) | no disponible | no disponible | BPB ponderado 1,0911 | no disponible | no disponible como repo independiente en la información dada |
| B1 (misma campaña) | no disponible | no disponible | BPB ponderado 1,0943 | no disponible | no disponible como repo independiente en la información dada |
| B2 (misma campaña) | no disponible | no disponible | BPB ponderado 1,0976 | no disponible | no disponible como repo independiente en la información dada |
| B3 (misma campaña) | no disponible | no disponible | BPB ponderado 1,0974 | no disponible | no disponible como repo independiente en la información dada |

No se dispone de datos de modelos externos comparables (mismo tamaño o misma tarea) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia campaña Bx.

## Limitaciones y advertencias

- Ausencia de documentación: la model card no especifica arquitectura, tokenizador, longitud de contexto, datos de entrenamiento ni hiperparámetros completos, lo que impide reproducir el entrenamiento solo con la información publicada.
- Modelo de investigación, no de producción: 0 descargas y 0 likes, sin pipeline declarado ni guía de uso; no hay evidencia de instrucción, alineamiento o ajuste conversacional.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño entrenado con ~479 M tokens, la generación libre de texto largo probablemente degrada rápido, aunque no hay datos que lo confirmen.
- Cobertura lingüística: la evaluación se limita a ES, CA, GL y EU; el rendimiento en otras lenguas es desconocido y el BPB en euskera (1,2552) es notablemente peor que en español (0,9775).
- Licencia: Apache-2.0 permite uso comercial, pero al no haber documentación de entrenamiento no se puede verificar la procedencia de los datos ni posibles obligaciones adicionales.
- Métrica única: el rendimiento solo está caracterizado por BPB en un conjunto heldout propio (`spanislm_bpb_heldout` v1.2); no hay benchmarks de tareas downstream, por lo que no se puede extrapolar calidad en código, matemáticas o razonamiento.
- Fecha de creación inusual (2026-12-31) en los metadatos del repositorio; conviene verificar la integridad y el origen del artefacto antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-bx-b4-soap-alpha2d-0p5-s101
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
