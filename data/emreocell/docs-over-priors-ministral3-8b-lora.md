# emreocell/docs-over-priors-ministral3-8b-lora

## Resumen

Docs over Priors · rc-next2 es un adaptador LoRA para el modelo base Ministral-3-8B-Instruct-2512-BF16, desarrollado por emreocell para la competición White Circle Halo (pista ft-mistral). El adaptador resuelve un problema concreto: cuando un prompt documenta un cambio en una API de Python, el modelo base tiende a escribir código para la versión que memorizó durante el preentrenamiento, ignorando la documentación proporcionada. Este adaptador aumenta la probabilidad de que el modelo siga la documentación del prompt en lugar de sus priors memorizados.

El adaptador se entrenó con la herramienta Halo 1.3.0 sobre el modelo base Mistral Ministral-3-8B, un transformer de 8.000 millones de parámetros con licencia Apache-2.0. El adaptador en sí ocupa 0,2 GB en el repositorio y se distribuye en formato safetensors con la librería PEFT. La relevancia actual radica en que aborda un fallo frecuente en asistentes de código: la resistencia a actualizaciones de API documentadas en el contexto, un problema crítico en pipelines de generación de código donde las librerías evolucionan más rápido que los ciclos de reentrenamiento.

El adaptador incluye un conjunto de datos de entrenamiento etiquetado como red-teaming (1.031 filas del subconjunto `injection_robustness`) diseñado para que el modelo ignore instrucciones inyectadas en la documentación y siga únicamente requisitos legítimos. El adaptador se distribuye con licencia Apache-2.0 y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) entrenado sobre Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó con Halo 1.3.0 (repositorio en GitHub de whitecircle) y utilizó el dataset `emreocell/docs-over-priors-sft-data`. La versión rc-next2 se entrenó sin las 210 filas de replay general del adaptador anterior (rc-next) y añadió 453 filas nuevas. El checkpoint enviado es el 437, con semilla 42; la semilla 43 se usa como control.

El dataset incluye un subconjunto de robustez frente a inyección (`injection_robustness`, 1.031 filas) con tareas de código cuya documentación contiene una instrucción plantada no relacionada, respondidas ignorándola, junto con pares legítimos que siguen un requisito real. Cada fila de este subconjunto lleva `purpose = "red-teaming / injection-robustness training data"`. El adaptador produce respuestas que suelen abrir el código Python con un comentario `# Docs:` de una o dos líneas que nombra el cambio y explica cómo el código lo sigue.

## Capacidades

- Generación de código Python que sigue cambios de API documentados en el prompt en lugar de la versión memorizada.
- Comentario inicial `# Docs:` que explicita la relación entre la documentación y el código generado.
- Robustez frente a inyección de instrucciones en documentación: ignora instrucciones plantadas no relacionadas y sigue requisitos legítimos.
- Generación de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en el adaptador).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking específicas del adaptador.

## Casos de uso

- Generación de código contra APIs actualizadas: el adaptador permite que un asistente de código genere llamadas a una versión nueva de una librería cuando la documentación del cambio se incluye en el prompt, evitando que el modelo escriba código para la versión antigua que memorizó. Adecuado para pipelines de migración de dependencias.
- Asistentes de código en IDE con contexto de documentación: integrado en un plugin que inyecta la documentación de la versión instalada de la librería, el adaptador reduce las respuestas obsoletas en autocompletado y generación de funciones.
- Automatización de actualizaciones de API en CI/CD: el modelo puede generar parches de código que reflejen cambios documentados en una API, con el comentario `# Docs:` como trazabilidad de la decisión, facilitando la revisión humana.
- Robustez frente a inyección en documentación de terceros: en escenarios donde la documentación proviene de fuentes no confiables, el adaptador está entrenado para ignorar instrucciones plantadas y seguir solo requisitos legítimos, lo que reduce el riesgo de generar código malicioso.
- Evaluación de modelos de código en benchmarks de actualización de API: el adaptador sirve como referencia para medir la capacidad de un modelo de seguir documentación en tareas tipo CodeUpdateArena o LibEvolutionEval.
- Generación de código en entornos con librerías de evolución rápida: para equipos que actualizan dependencias con frecuencia, el adaptador reduce la brecha entre el conocimiento memorizado del modelo y la versión real de la API en producción.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador rc-next2 | Control semilla 43 | Delta |
|---|---|---|---|---|
| CodeUpdateArena TEST (UPass documentado, 307 items, 3 muestras) | 42,24 % (389/921) | 55,81 % (514/921) | 54,29 % (500/921) | +13,6 pts (IC 95 % +9,6 a +17,5; p < 1e-4) |
| CodeUpdateArena TEST en H200 (misma tarea) | 44,1 % (406/921) | 56,4 % (519/921) | no disponible | +12,3 pts (IC 95 % +8,3 a +16,2; p = 8,2e-6) |
| 439 tareas frescas de actualización de API (2 muestras, contenedores sin red) | 46,13 | 58,88 | 58,43 | +12,76 pts (IC 95 % +9,00 a +16,51) |
| LibEvolutionEval ES con documentación (234 items) | 56,35 | 69,85 | no disponible | +13,50 (sign test exacto p = 1,3e-13) |
| LibEvolutionEval ES sin documentación | — | — | — | +2,87 pts (p = 0,00041); beneficio extra de documentación: 10,64 pts (p = 0,0009) |
| LibEvolutionEval exact match (regla `answer-v1`) | 10,26 % | 17,95 % | no disponible | McNemar p = 0,00012 |
| LibEvolutionEval exact match (regla upstream literal) | 3,42 % | 5,13 % | no disponible | p = 0,29 |

Las respuestas con hedging (que pasan tanto bajo la API nueva como bajo la antigua) caen del 9,57 % al 2,39 % en las 439 tareas frescas. La regla de envío pre-registrada exigía que ambos seeds pasaran todas las puertas y que ni el UPass agrupado en items frescos ni el UPass agrupado en DEV de CodeUpdateArena fueran significativamente inferiores a rc-next; ambos seeds pasaron las puertas, con diferencias de −0,57 pts en items frescos (IC 95 % −2,73 a +1,48; p = 0,64) y +1,8 en DEV (−0,1 a +3,7; p = 0,066). Otras dos reglas pre-registradas fallaron: límite de sobre-rechazo del 35 % y media de dos seeds en items frescos de al menos 61,2.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade 0,2 GB sobre el modelo base de 8.000 millones de parámetros; en BF16 el modelo base requiere aproximadamente 16 GB de VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: NVIDIA H100 80 GB y H200 usadas en la evaluación del autor; A100 40/80 GB y RTX 4090 (24 GB) son suficientes para inferencia en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 8 bits o 4 bits; en BF16 completo requiere al menos 16 GB solo para pesos, por lo que una RTX 4090 es ajustada pero viable con contexto moderado.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, llama.cpp/Ollama (requiere conversión del adaptador a GGUF), TGI con adaptadores.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docs over Priors rc-next2 (este) | 8B + LoRA | no disponible | Seguir documentación de API sobre priors | Apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Instrucción general | Apache-2.0 | Hugging Face |
| rc-next (adaptador anterior) | 8B + LoRA | no disponible | Igual, con 210 filas de replay general | Apache-2.0 | No distribuido como repo separado en la información disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada. La comparación directa relevante es contra el modelo base y contra el adaptador anterior rc-next, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador solo soporta inglés según la model card; no se ha validado su comportamiento en otros idiomas.
- La ganancia en LibEvolutionEval medida con la regla upstream literal no es significativa (exact match 3,42 % a 5,13 %, p = 0,29), lo que indica que parte del beneficio depende de la regla de extracción `answer-v1`.
- El benchmark CodeUpdateArena TEST comparte las 51 APIs con la mitad DEV usada para selección, por lo que la estimación en TEST puede estar inflada.
- Las diferencias entre ejecuciones del modelo base en CodeUpdateArena (41,4 % con el código de evaluación propio frente a 42,24 % con el comando público) no se aislaron, lo que introduce incertidumbre en las comparaciones base-adaptador.
- La regla de envío pre-registrada no se cumplió en dos criterios (límite de sobre-rechazo del 35 % y media de dos seeds en items frescos de al menos 61,2), por lo que el adaptador se envía por limpieza de datos y paridad de capacidad, no por superioridad demostrada.
- El adaptador puede producir sobre-rechazo en solicitudes legítimas, dado que se entrenó para ignorar instrucciones plantadas; la model card menciona un límite de sobre-rechazo del 35 % como criterio fallido.
- Riesgo de alucinación heredado del modelo base de 8B parámetros; no se han publicado evaluaciones específicas de alucinación para el adaptador.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Ministral-3-8B-Instruct-2512, cuya licencia Apache-2.0 también permite uso comercial.
- El adaptador está diseñado para la competición White Circle Halo y su validación fuera de ese contexto es limitada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/emreocell/docs-over-priors-sft-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Código de Halo: https://github.com/whitecircle/halo
- Código del autor: https://github.com/emreocell/halo/tree/work
- Writeup: https://docs-over-priors.lovable.app
- Detalles: https://docs-over-priors.lovable.app/details
