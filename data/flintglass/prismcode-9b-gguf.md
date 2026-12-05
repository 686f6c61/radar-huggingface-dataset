# flintglass/PrismCode-9B-GGUF

## Resumen

PrismCode-9B-GGUF es la coleccion de cuantizaciones GGUF del modelo PrismCode-9B, un modelo de lenguaje especializado en generacion de codigo Python desarrollado por flintglass. El modelo base se construye sobre Qwen/Qwen3.5-9B mediante un proceso de RLVR (Reinforcement Learning with Verifiable Rewards) con verificacion de ejecucion on-policy, es decir, el modelo se entrena generando codigo que se ejecuta y valida contra tests reales. Esta version GGUF esta pensada para su despliegue local con llama.cpp y Ollama.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y esta especializado en tareas de programacion en Python, con enfasis en problemas algoritmicos. Segun la model card, mejora a su base Qwen3.5-9B en HumanEval+ (82,93 %, +2,44 puntos), EvalPlus Macro (78,63 %, +0,95 puntos) y en el conjunto fuera de distribucion PrismCode-Hard (66,03 %, +4,07 puntos), ademas de reducir el consumo de tokens en un factor de 1,87x en problemas algoritmicos dificiles.

La relevancia de esta publicacion radica en que ofrece cuantizaciones verificadas (probadas con llama-cli antes de su publicacion) que permiten ejecutar un modelo de codigo afinado con RLVR en hardware de consumo, con tamanos que van desde los 5,7 GB de la Q4_K_M hasta los 9,8 GB de la Q8_0. La licencia Apache-2.0 facilita su uso comercial y su integracion en herramientas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en BF16 disponible por separado) |

## Arquitectura y entrenamiento

El modelo base PrismCode-9B parte de Qwen/Qwen3.5-9B y se afina mediante RLVR (Reinforcement Learning with Verifiable Rewards) con verificacion de ejecucion on-policy, un enfoque en el que las muestras de codigo generadas por el propio modelo se ejecutan y se validan contra tests para producir la senal de recompensa. El dataset de entrenamiento citado es flintglass/PrismCode-Hard-Corpus. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

La innovacion principal declarada es la combinacion de entrenamiento por refuerzo verificable con verificacion de ejecucion, que segun la model card produce mejoras en benchmarks de codigo y una reduccion del 1,87x en tokens generados en problemas algoritmicos dificiles, lo que se traduce en respuestas mas concisas y menor coste de inferencia. No se detallan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de codigo en Python, con especial enfasis en funciones limpias y problemas algoritmicos.
- Razonamiento orientado a la resolucion de problemas de programacion verificables.
- Generacion concisa: reduce el numero de tokens necesarios en problemas dificiles (1,87x menos segun la model card).
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multilingue limitado al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de codigo en el IDE local: con la cuantizacion Q4_K_M (~5,7 GB) el modelo cabe en portatiles con GPU de consumo y puede ofrecer autocompletado y generacion de funciones Python dentro de editores como VS Code o Neovim mediante llama.cpp u Ollama.
- Resolucion de problemas algoritmicos: el entrenamiento RLVR con verificacion de ejecucion lo hace adecuado para generar soluciones a ejercicios de entrevistas tecnicas y plataformas de practica, con respuestas mas concisas (menos tokens) en problemas dificiles.
- Generacion de utilidades y scripts Python: puede producir funciones autocontenidas como `merge_intervals` (ejemplo de la model card) para tareas de transformacion de datos, parsing o utilidades de linea de comandos.
- Prototipado rapido en entornos sin conectividad: al ejecutarse 100 % en local con llama.cpp u Ollama, permite generar codigo en maquinas aisladas o con requisitos de privacidad estrictos.
- Integracion en pipelines de CI/CD como generador de parches o tests: el modelo puede invocarse desde scripts para proponer correcciones o casos de prueba en Python, aunque requiere validacion posterior por su riesgo de alucinacion.
- Educacion y tutoria de programacion: puede explicar y generar soluciones paso a paso en ingles para estudiantes, con la ventaja de un modelo pequeno desplegable en laboratorios con hardware modesto.
- Evaluacion comparativa de modelos de codigo: sirve como referencia local para medir calidad frente a otros modelos en tareas Python, dado su rendimiento publicado en HumanEval+ y EvalPlus.

## Benchmarks y rendimiento

| Benchmark | PrismCode-9B | Base Qwen3.5-9B (delta) |
|---|---|---|
| HumanEval+ | 82,93 % | +2,44 puntos |
| EvalPlus Macro | 78,63 % | +0,95 puntos |
| PrismCode-Hard (OOD) | 66,03 % | +4,07 puntos |
| Eficiencia de tokens (problemas dificiles) | 1,87x menos tokens | no disponible |

No se han publicado en la informacion disponible los valores absolutos del modelo base ni resultados de otros benchmarks como MMLU o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB (Q4_K_M), 6,6 GB (Q5_K_M), 7,6 GB (Q6_K) y 9,8 GB (Q8_0), segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); 12 GB o mas para Q6_K/Q8_0 (RTX 4070 Ti, RTX 4080, RTX 4090); A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/flintglass/PrismCode-9B-GGUF:Q4_K_M`). No se documentan otras opciones como vLLM o TGI para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCode-9B-GGUF | ~8,95 B | no disponible | 82,93 % | Apache-2.0 | GGUF |
| Qwen3.5-9B (base) | ~9 B | no disponible | 2,44 puntos menos | Apache-2.0 | safetensors |
| Otras alternativas de codigo de ~7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base Qwen3.5-9B, del que se conocen las diferencias relativas pero no los valores absolutos. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en Python: aunque el modelo base es generalista, el afinado RLVR se centra en codigo Python, por lo que su rendimiento en otros lenguajes puede degradarse.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs inexistentes, imports erroneos o soluciones que no compilan; requiere validacion y tests en produccion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que limita la planificacion de casos con repositorios grandes.
- Licencia Apache-2.0: permite uso comercial, pero se hereda de Qwen3.5-9B y del modelo base; conviene revisar las condiciones de la licencia original de Qwen.
- Cuantizaciones: las versiones Q4_K_M y Q5_K_M introducen perdida de precision respecto al BF16, lo que puede afectar a tareas de codigo sensibles.
- Sin soporte documentado de tool calling ni agentes: no se debe asumir capacidad de function calling en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismCode-9B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismCode-9B
- Coleccion de cuantizaciones GGUF: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
