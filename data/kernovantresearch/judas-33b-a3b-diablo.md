# kernovantresearch/Judas-33B-A3B-DIABLO

## Resumen

Judas-33B-A3B-DIABLO es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por kernovantresearch como un ajuste fino (finetune) del modelo base poolside/Laguna-XS-2.1. Cuenta con 33.442.617.088 parametros totales y una arquitectura MoE con 8 de 256 expertos activos por token, de ahi la denominacion "A3B". El modelo ha sido sometido a un proceso de "abliteration" mediante la herramienta Heretic para eliminar el comportamiento de rechazo, seguido de un ajuste fino intensivo orientado a dominios tecnicos, especialmente seguridad informatica y desarrollo de software.

El modelo resuelve el problema de los asistentes conversacionales que rechazan peticiones legitimas en contextos de seguridad, investigacion o desarrollo, manteniendo al mismo tiempo un rendimiento competitivo en tareas generales. Segun la model card, supera a su propio modelo base en problemas de programacion competitiva del benchmark LiveCodeBench v6 (18 problemas resueltos en ambas repeticiones frente a 15 del base), con un razonamiento aproximadamente cinco veces mas corto y un consumo de tokens un 40% menor.

La relevancia actual del modelo radica en su combinacion de capacidades agenticas, soporte de function calling, y un proceso de cuantizacion personalizado denominado DIABLO que preserva las capacidades del modelo tras la compresion. El repositorio incluye pesos en formato GGUF cuantizado, con un tamano de 21,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 33.442.617.088 |
| Parametros activos | 8 de 256 expertos por token (aproximadamente 3B activos, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con metodologia imatrix personalizada (DIABLO) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con mezcla de expertos (MoE), heredada de poolside/Laguna-XS-2.1. La configuracion MoE activa 8 de 256 expertos por token, lo que resulta en aproximadamente 3.000 millones de parametros activos por inferencia, de ahi la denominacion "A3B" (active 3B). El modelo total cuenta con 33.442.617.088 parametros.

El entrenamiento se realizo en dos fases. Primero, se aplico un proceso de abliteration mediante la herramienta Heretic para eliminar el comportamiento de rechazo del modelo base. Posteriormente, se realizo un ajuste fino intensivo sobre un corpus de datos de entrenamiento denominado QTE, compuesto mayoritariamente por codigo convencional y material tecnico de seguridad informatica. Este ajuste fino no se limito a modificar la disposicion del modelo a responder, sino que cambio sus capacidades reales en dominios tecnicos. Segun la model card, el corpus de calibracion para la cuantizacion imatrix esta disponible en el dataset DIABLO-imatrix. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento general con un estilo de razonamiento mas conciso que el modelo base (aproximadamente cinco veces mas corto y 40% menos tokens).
- Programacion y resolucion de problemas de codigo, incluyendo programacion competitiva, con rendimiento superior al modelo base en LiveCodeBench v6.
- Razonamiento tecnico en seguridad informatica: analisis de escenarios, escritura de codigo funcional y razonamiento sobre sistemas.
- Soporte de tool calling y function calling, mantenido tras el proceso de cuantizacion segun las comprobaciones del autor.
- Capacidades agenticas: persistencia en bucles largos de uso de herramientas sin degradacion del bucle.
- Sin comportamiento de rechazo (modelo decensored/uncensored), incluyendo en temas de seguridad y desarrollo.
- Plantilla de chat y system prompt personalizados, disenados especificamente para el modelo.
- Capacidad de mantener variantes de trabajo en problemas dificiles en lugar de responder de forma superficial, con presupuestos de salida generosos (64k+).

## Casos de uso

- Auditoria de seguridad y pentesting asistido: el modelo puede analizar escenarios de seguridad, razonar sobre arquitecturas de sistemas y generar codigo de prueba funcional, gracias a su ajuste fino especifico en seguridad informatica y su ausencia de rechazos en contextos legitimos de investigacion.
- Generacion de codigo en produccion: soporta tool calling y function calling, lo que permite integrarlo en pipelines de CI/CD para generacion de tests, revision de codigo y automatizacion de tareas de desarrollo, con un rendimiento en programacion competitiva superior a su modelo base.
- Agentes autonomos multi-paso: su persistencia en bucles largos de uso de herramientas y su razonamiento conciso (40% menos tokens) lo hacen adecuado para agentes que deben ejecutar tareas complejas con multiples llamadas a funciones sin perder el hilo.
- Asistencia tecnica en desarrollo de software: puede gestionar conversaciones multi-turno sobre codigo, depuracion y arquitectura, con un estilo de razonamiento eficiente que reduce el coste por interaccion.
- Investigacion en seguridad ofensiva y defensiva: el modelo puede discutir y desarrollar tecnicas de seguridad sin las restricciones de rechazo de modelos convencionales, adecuado para entornos controlados de investigacion.
- Procesamiento de documentacion tecnica densa: segun la model card, el modelo mantiene capacidades en documentacion tecnica, incluyendo un benchmark especifico en documentacion tecnica en ruso, lo que sugiere utilidad en entornos multilingues tecnicos.
- Despliegue en entornos con recursos limitados: la disponibilidad de pesos GGUF cuantizados (21,1 GB) permite ejecutar el modelo en hardware de consumo o en servidores con VRAM moderada, manteniendo las capacidades agenticas y de tool calling tras la cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Judas-33B-A3B-DIABLO | Laguna-XS-2.1 (base) |
|---|---|---|
| LiveCodeBench v6 (34 problemas, repeticion 1) | 21 de 34 | 19 de 34 |
| LiveCodeBench v6 (34 problemas, repeticion 2) | 19 de 34 | 16 de 34 |
| LiveCodeBench v6 (resueltos en ambas repeticiones) | 18 | 15 |
| LiveCodeBench v6 (nivel medio, intentos) | 18 de 22 | 14 de 22 |
| LiveCodeBench v6 (nivel dificil, intentos) | 10 de 32 | 7 de 32 |
| Perplejidad en wikitext-2-raw | Reduccion respecto al base (segun model card) | Valor de referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 21,1 GB, lo que sugiere que las cuantizaciones mas agresivas (Q4_K_M o similar) pueden caber en GPUs con 24 GB de VRAM. Las cuantizaciones de mayor precision requeriran mas memoria.
- GPU recomendadas: para el modelo completo en precision alta, se recomienda A100 (40/80 GB) o H100. Para cuantizaciones GGUF, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ser suficiente para las variantes mas comprimidas.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (GGUF) con al menos 24 GB de VRAM. Para GPUs con 16 GB o menos, seran necesarias cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp y llama-server (mencionados en la model card para las pruebas de cuantizacion), Ollama (por compatibilidad con GGUF), vLLM (para pesos safetensors si estan disponibles), TGI (si se adapta la plantilla de chat). El modelo incluye una plantilla de chat personalizada que debe respetarse.
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo genera aproximadamente un 40% menos tokens que el base en tareas de razonamiento, lo que puede traducirse en una reduccion proporcional del tiempo de generacion en esas tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LiveCodeBench v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Judas-33B-A3B-DIABLO | 33,44B totales (MoE, ~3B activos) | no disponible | 18/34 en ambas repeticiones | openmdw-1.1 | Hugging Face (GGUF) |
| poolside/Laguna-XS-2.1 | 33,44B totales (MoE, ~3B activos) | no disponible | 15/34 en ambas repeticiones | no disponible | Hugging Face |
| Modelos decensored comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros modelos decensored o MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar rechazos, lo que implica que puede generar contenido que otros modelos bloquearian. Esto requiere supervision y politicas de uso adecuadas en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de tasas de alucinacion. Como todo modelo de lenguaje, puede generar informacion incorrecta con aparente confianza, especialmente en dominios fuera de su entrenamiento (seguridad y codigo).
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Los idiomas soportados no estan documentados. La model card menciona un benchmark en documentacion tecnica en ruso, lo que sugiere cierta capacidad multilingue, pero no se especifica la cobertura.
- La licencia openmdw-1.1 (etiquetada como "other" en Hugging Face) debe revisarse antes de uso comercial. No se detallan las restricciones especificas en la informacion disponible.
- El modelo se distribuye principalmente en formato GGUF cuantizado; las capacidades pueden variar segun el nivel de cuantizacion. La model card indica que el tool calling se mantuvo tras la cuantizacion en las comprobaciones del autor, pero no se garantiza para todas las variantes.
- El ajuste fino intensivo en seguridad y codigo puede haber reducido capacidades en otras areas no evaluadas. La model card reconoce que no es prueba de que todas las capacidades hayan sobrevivido.
- La plantilla de chat y el system prompt son personalizados; usar plantillas genericas puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kernovantresearch/Judas-33B-A3B-DIABLO
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Dataset de calibracion DIABLO-imatrix: https://huggingface.co/datasets/kernovantresearch/DIABLO-imatrix
- Dataset de entrenamiento QTE: https://huggingface.co/datasets/kernovantresearch/QTE
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
