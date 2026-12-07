# flintglass/Inkling-2-Mini-PrismCode-v2-GGUF

## Resumen

Inkling-2-Mini-PrismCode-v2 es un modelo de generacion de codigo en Python desarrollado por Flintglass Labs, obtenido mediante un proceso de RLVR (Reinforcement Learning with Verifiable Rewards) sobre el modelo base Apache-2.0 `thinkingmachines/Inkling-2-Mini`. La version aqui documentada es la cuantizacion GGUF publicada por el mismo autor para su ejecucion con llama.cpp y Ollama, e incluye el proyector multimodal de vision (mmproj) del modelo original.

El modelo resuelve el problema de la generacion de codigo Python fiable en entornos locales: segun la model card, alcanza un 89,63 % en EvalPlus Strict HumanEval+ (una mejora de 8,53 puntos respecto al base) y un 67,93 % en el benchmark out-of-distribution PrismCode-Hard, lo que representa un salto de 42,66 puntos frente al modelo base. Ademas, reduce el consumo de tokens en aproximadamente un 45 % respecto al base, lo que abarata la inferencia en produccion.

Con 26.070.385.152 parametros (aproximadamente 26 mil millones), el modelo se distribuye en tres ficheros GGUF: Q4_K_M (17 GB), Q6_K (22 GB) y el proyector de vision BF16 (613 MB). Su licencia Apache-2.0 y su compatibilidad con endpoints estandar lo hacen apto tanto para prototipado local como para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini de thinkingmachines; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor sugerido en el quickstart con `--ctx-size 16384`; el maximo nativo no se especifica) |
| Tipos de cuantizacion | Q4_K_M, Q6_K y proyector de vision BF16 (mmproj) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas o composicion del dataset). Lo que si se documenta es el proceso de ajuste: un entrenamiento RLVR (Reinforcement Learning with Verifiable Rewards) "pure on-policy" con verificacion de ejecucion sobre tareas de codigo Python, denominado PrismCode v2. Este enfoque refuerza al modelo con recompensas obtenidas al ejecutar el codigo generado contra tests, lo que explica las mejoras en benchmarks de ejecucion como EvalPlus.

La version v2 mejora sobre la v1 del mismo autor en HumanEval+ (+1,83 puntos) y en Macro (+1,18 puntos), y ademas reduce el numero de tokens generados en aproximadamente un 45 % respecto al base. El modelo conserva el proyector multimodal de vision del Inkling-2-Mini original, distribuido por separado como `mmproj-Inkling-2-Mini-BF16.gguf` para su uso con `--mmproj` en llama.cpp.

## Capacidades

- Generacion de codigo en Python, con enfasis en correccion funcional verificada por ejecucion.
- Razonamiento de codigo orientado a resolver problemas de programacion competitiva y tareas tipo HumanEval.
- Capacidad multimodal de vision heredada del modelo base, disponible cargando el proyector mmproj (613 MB).
- Generacion de texto conversacional (pipeline text-generation, tag `conversational`).
- Compatibilidad con endpoints estandar (`endpoints_compatible`).
- Soporte de plantillas Jinja en llama.cpp (`--jinja`), lo que habilita el formato de chat.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo de razonamiento explicito (thinking): no documentado en la informacion disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse como copilot local para autocompletar y generar funciones Python, ejecutandose con Q6_K (22 GB) en estaciones de trabajo con 24 GB de VRAM o Apple Silicon con memoria unificada.
- Generacion de tests unitarios: dado que fue entrenado con verificacion por ejecucion, es adecuado para producir casos de prueba que se validan automaticamente en pipelines de CI/CD.
- Resolucion de problemas de codigo en local sin conexion: la cuantizacion Q4_K_M (17 GB) permite desplegarlo en portatiles de gama alta y equipos con GPU consumer, manteniendo la privacidad del codigo.
- Migracion y refactorizacion de scripts Python: su ventana de 16.384 tokens permite procesar modulos de tamano medio en una sola pasada.
- Analisis de capturas de pantalla o diagramas de codigo: cargando el proyector mmproj, el modelo puede recibir imagenes junto al texto, util para transcribir pseudocodigo o revisar interfaces.
- Evaluacion automatizada de candidatos o ejercicios de programacion: el modelo puede generar soluciones de referencia y compararlas con las respuestas de estudiantes mediante ejecucion de tests.
- Prototipado rapido de APIs y scripts de automatizacion en entornos de desarrollo con Ollama, usando `ollama run hf.co/flintglass/Inkling-2-Mini-PrismCode-v2-GGUF:Q4_K_M`.

## Benchmarks y rendimiento

| Benchmark | Modelo base | v1 | v2 (este modelo) | Delta vs base |
|---|---|---|---|---|
| EvalPlus Strict HumanEval+ | 81,10 % (inferido de +8,53) | 87,80 % (inferido de +1,83) | 89,63 % | +8,53 pts |
| EvalPlus Strict Macro | 80,23 % (inferido de +4,27) | 83,32 % (inferido de +1,18) | 84,50 % | +4,27 pts |
| PrismCode-Hard (OOD) | 25,27 % | no disponible | 67,93 % | +42,66 pts |
| Tokens generados | referencia | no disponible | ~45 % menos | reduccion del 45 % |

Los valores del base y de v1 se han derivado de los deltas indicados en la model card; no se han publicado de forma explicita en la informacion disponible. Los resultados corresponden a 910 tareas ejecutadas en vivo segun el autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para Q4_K_M y 22 GB para Q6_K; el proyector mmproj anade 613 MB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K; A100 o H100 para despliegues de mayor concurrencia; Apple Silicon con memoria unificada de 24 GB o superior.
- Cabe en GPU consumer: si, en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) usando Q4_K_M; Q6_K requiere el mismo rango pero con menos margen.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; el modelo base admite `transformers`. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que Q4_K_M "runs fast" en 24 GB de VRAM, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ (Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismCode-v2 | ~26 B | 16.384 (sugerido) | 89,63 % | Apache-2.0 | GGUF en HF |
| Inkling-2-Mini (base) | ~26 B (misma familia) | no disponible | 81,10 % (derivado) | Apache-2.0 | HF |
| Inkling-2-Mini-PrismCode v1 | ~26 B (misma familia) | no disponible | 87,80 % (derivado) | Apache-2.0 | HF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- El modelo esta especializado en Python; su rendimiento en otros lenguajes de programacion no esta documentado y podria degradarse.
- Solo declara soporte de ingles; el uso en castellano u otros idiomas no esta validado.
- La ventana de contexto de 16.384 tokens es la sugerida en el quickstart, no necesariamente el maximo nativo; contextos mayores podrian degradar la calidad.
- Riesgo de alucinacion en APIs, librerias o firmas de funciones no vistas durante el entrenamiento; conviene validar el codigo generado con tests.
- Los benchmarks proceden del propio autor (Flintglass Labs) y no se han replicado de forma independiente en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base pertenece a thinkingmachines; conviene revisar los terminos del base por si anaden restricciones.
- El repositorio GGUF registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- El proyector de vision debe descargarse y cargarse por separado; sin el, las capacidades multimodales no estan disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df22279effee35bee9a6
- Modelo original de thinkingmachines: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; URL no incluida en la informacion disponible)
