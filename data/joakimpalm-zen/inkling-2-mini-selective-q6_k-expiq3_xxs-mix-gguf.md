# Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix-GGUF

## Resumen

Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix es una cuantización selectiva en formato GGUF del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario Joakimpalm-Zen dentro de su ecosistema de herramientas Xyntetik Runner. El modelo base es un MoE con bucles (looped MoE) de 26.070.387.712 parámetros totales: 24 capas, 48 aplicaciones con las capas 6 a 17 repetidas 3 veces, 128 expertos por capa y 8 activos por token. Esta versión cuantizada ocupa 12,22 GB (12.224.115.776 bytes) y está diseñada para ejecutarse completa en una GPU CUDA de 16 GB con una ventana de contexto de 102.400 tokens.

La propuesta diferencial de esta ficha no es el modelo en sí, sino el método de cuantización: precisión selectiva por capa y por tensor. Conserva los 128 expertos de todas las capas y los stacks `down` en NVFP4 originales del editor en las capas 0 a 19 byte a byte, mientras que los 24 stacks `gate_up` se cuantizan a 3 bits IQ3_XXS con códigos y escalas de bloque elegidos contra las salidas reales de cada experto, no mediante redondeo estándar. El resultado declarado es una fidelidad alta frente a la referencia float32 (top-1 del 93,56 % en el gate sellado, KLD medio de 0,01763) con un tamaño que cabe en hardware de consumo.

Es relevante ahora porque demuestra que las cuantizaciones mixtas guiadas por importancia pueden acercarse a la fidelidad de formatos mucho más grandes con una fracción del espacio, y porque introduce un runner propio (Xyntetik Runner 1.24.0) que compite directamente con llama.cpp en el mismo archivo. La licencia es Apache 2.0 y el modelo es solo texto, sin torre de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (24 capas, 48 aplicaciones, capas 6-17 repetidas 3 veces) |
| Parámetros totales | 26.070.387.712 |
| Parámetros activos | 8 expertos de 128 por token (número de parámetros activos no disponible) |
| Longitud de contexto | 102.400 tokens (ruta CUDA de Runner 1.24.0) |
| Tipos de cuantización | Mixta selectiva: IQ3_XXS en los 24 stacks `gate_up`; NVFP4 original preservado en stacks `down` de capas 0-19; formato global Q6_K/expIQ3_XXS mix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12,22 GB; 12.224.115.776 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de bucles: 24 capas físicas que se aplican 48 veces, ya que las capas 6 a 17 se recorren tres veces. Cada capa contiene 128 expertos con 8 activos por token, lo que da un total de 26.070 millones de parámetros con un coste de cómputo por token mucho menor que un denso equivalente. El modelo base fue desarrollado por Thinking Machines Lab; los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es el proceso de cuantización en tres etapas. La etapa 1 es un comando de Runner que usa un `plan.json` publicado y una matriz de importancia cuyo sha256 se publica pero cuya matriz no; las etapas 2 y 3 (selección de códigos y escalas por experto, y mezcla selectiva de precisión) están descritas en la model card pero su código no es público todavía. El método elige los códigos y escalas de bloque de cada experto `gate_up` comparando contra las salidas reales del experto en entradas reales, en lugar de aplicar la regla de redondeo estándar. Los stacks `down` en NVFP4 de las capas 0 a 19 se conservan bit a bit. El resultado no es reconstruible byte a byte desde material público hoy, aunque la etapa 1 y los tensores no tocados por las etapas 2 y 3 sí son verificables con el sha256 registrado.

## Capacidades

- Generación de texto conversacional y de base, con pipeline declarado `text-generation` y tag `conversational`.
- Razonamiento multi-paso implícito en el diseño MoE con bucles, aunque no se documenta un modo de pensamiento explícito.
- Ejecución en llama.cpp (verificado en build `b12921`, commit `08dc1cea9`) y en Xyntetik Runner 1.24.0 o superior.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo tras una API compatible con OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles en la información proporcionada.
- Visión: no soportada (el archivo es solo texto, sin torre de visión).
- Audio: no soportado.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo cabe completo en una tarjeta CUDA de 16 GB con contexto de 102.400 tokens, lo que permite desplegar un MoE de 26B en una RTX 4090 o similar sin offloading a CPU. Adecuado para desarrolladores que quieren probar arquitecturas MoE grandes sin acceso a A100/H100.
- Servicio de chat con contexto largo: con 102.400 tokens de ventana se pueden mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada, útil para asistentes de documentación técnica.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar fidelidad de formatos mixtos frente a GGUF estándar (por ejemplo, el `Inkling-2-Mini-UD-IQ3_XXS.gguf` de unsloth) en tareas de investigación sobre compresión de modelos.
- Sustitución de llama.cpp en pipelines existentes: al cargar en llama.cpp y en Runner, se puede integrar en un endpoint compatible con OpenAI y migrar el backend sin cambiar la aplicación cliente.
- Investigación sobre pruning y cuantización: el modelo se enmarca en la colección "Pruning and Quantization Frontiers", por lo que es útil como caso de estudio reproducible (parcialmente) de precisión selectiva guiada por importancia.
- Prototipado de agentes sobre MoE: aunque el soporte de tool calling no está documentado, la ventana de contexto y la naturaleza MoE permiten experimentar con razonamiento multi-paso en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad frente a la referencia float32 del editor, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Métrica (frente a float32) | Texto bruto | Chat | Gate sellado (8 documentos, 20.792 posiciones) |
|---|---|---|---|
| Top-1 simple | 92,92 % | 95,73 % | 93,56 % (19.453) |
| KLD medio | 0,0326 | 0,0199 | 0,01763 |
| Top-1 con margen (>0,5 nats) | 98,94 % | 99,15 % | 99,42 % (14.827 de 14.914) |

Comparación de tamaño contra el archivo más cercano: supera a `unsloth/Inkling-2-Mini-UD-IQ3_XXS.gguf` (R = 0,7607, IC [0,7436, 0,7787], 8 de 8 documentos). No supera a 8 de los 15 archivos comparados, todos ellos de mayor tamaño; la mayor ratio es contra su propio archivo de 14,30 GB (R = 2,1288, IC [2,0660, 2,1919]).

Rendimiento de velocidad (Runner 1.24.0 vs llama.cpp, GPU CUDA 16 GB, `-c 102400`, K/V q8):

| Fase | Prompt 512 tokens | Prompt 98.304 tokens |
|---|---|---|
| Lectura de prompt (Runner / llama.cpp) | 0,17x | 0,24x |
| Decodificación (Runner / llama.cpp) | 0,74x | 0,75x |

En términos absolutos, leer 98.304 tokens tarda unos 8,5 minutos en Runner y unos 2 minutos en llama.cpp.

## Requisitos de hardware

- VRAM estimada: 12,22 GB de pesos más overhead de contexto; el archivo está diseñado para caber en 16 GB de VRAM con contexto de 102.400 tokens y K/V en q8.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para la ruta CUDA de Runner; A100/H100 no son necesarias pero acelerarían la lectura de prompt.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4080, 4090, 4060 Ti 16 GB, etc.).
- Opciones de despliegue: Xyntetik Runner 1.24.0 o superior (ruta CUDA opt-in con `RUNNER_INKLING2_CUDA=1`), llama.cpp (verificado en build `b12921`), y endpoints compatibles con OpenAI.
- Latencia y throughput: en Runner, lectura de prompt a 0,17x-0,24x de llama.cpp y decodificación a 0,74x-0,75x; llama.cpp es la opción más rápida en este archivo. Cifras absolutas de tokens/s no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (selective Q6_K/expIQ3_XXS) | 26,07B (MoE, 8/128 activos) | 102.400 | GGUF 12,22 GB | Apache 2.0 | Fidelidad top-1 93,56 % en gate sellado |
| unsloth/Inkling-2-Mini-UD-IQ3_XXS.gguf | 26,07B (MoE) | no disponible | GGUF (tamaño no disponible) | Apache 2.0 | R = 0,7607 a favor de este archivo (8/8 documentos) |
| Archivo propio de 14,30 GB (Xyntetik) | 26,07B (MoE) | no disponible | GGUF 14,30 GB | Apache 2.0 | R = 2,1288 en contra de este archivo (mayor fidelidad) |
| Inkling-2-Mini base (thinkingmachines) | 26,07B (MoE) | no disponible | safetensors / NVFP4 | Apache 2.0 | Referencia float32 del editor |

## Limitaciones y advertencias

- No es el modelo del editor: es una cuantización de terceros con pérdida de fidelidad respecto a la referencia float32 (top-1 del 93,56 % en el gate sellado, no 100 %).
- Solo texto: no incluye torre de visión, a diferencia de posibles variantes multimodales del modelo base.
- No reconstruible byte a byte desde material público hoy: la matriz de importancia no se publica (solo su sha256) y el código de las etapas 2 y 3 no es público.
- Runner es más lento que llama.cpp en este archivo, especialmente en lectura de prompt (0,17x-0,24x); para producción con prompts largos conviene usar llama.cpp.
- La ruta CUDA de Runner es opt-in (`RUNNER_INKLING2_CUDA=1`) y requiere la versión 1.24.0 o superior.
- Fidelidad desigual: 8 de los 15 archivos comparados (todos mayores) obtienen mejor KLD que este archivo, así que si la prioridad es máxima fidelidad hay que asumir más VRAM.
- El archivo aún no está en el roster de Runner ni tiene tier de validación asignado, por lo que el soporte a largo plazo no está garantizado formalmente.
- Idiomas soportados no documentados; riesgo de comportamiento inconsistente fuera del inglés si el modelo base no fue entrenado multilingüemente.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base, que no se detallan.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el dataset de entrenamiento del modelo base impide evaluar riesgos de sesgo o contaminación.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Inkling-2-Mini-selective-Q6_K-expIQ3_XXS-mix-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de unsloth (referencia): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Xyntetik Runner (repositorio): https://github.com/Joakimpalm-Zen/xyntetik-runner
- Documentación de modelos y conversión de Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner#models-and-conversion
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Colección Runner Releases: https://huggingface.co/collections/Joakimpalm-Zen/runner-releases-6aa98baaed03bba0e8a561ae
- Colección Pruning and Quantization Frontiers: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-pruning-and-quantization-frontiers-6aa98badc3307048c060ebe2
- Solicitar un modelo: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reportar resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
