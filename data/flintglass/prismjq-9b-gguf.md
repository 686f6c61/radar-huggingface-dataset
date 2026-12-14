# flintglass/PrismJQ-9B-GGUF

## Resumen

PrismJQ-9B-GGUF es la distribucion en formato GGUF del modelo PrismJQ-9B, desarrollado por Flintglass Labs, un modelo de lenguaje de 8.950 millones de parametros especializado en la generacion de expresiones `jq` para transformacion de JSON desde linea de comandos. El modelo parte de una base de 9B (identificada en los benchmarks como Qwen3.5-9B sin ajustar) sobre la que se ha aplicado un ajuste fino supervisado con el corpus propietario PrismJQ-Hard-Corpus, orientado a tareas de dificultad alta de manipulacion de JSON.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza una tarea concreta y medible (escribir filtros `jq` correctos) donde los modelos generalistas fallan con frecuencia. Segun la model card, el ajuste eleva la tasa de `jq` valido del 44,60% al 89,40% y el pass@1 en ejecucion del 19,00% al 57,60% respecto a la base sin ajustar, con una reduccion del 20,9% en tokens generados.

Esta publicacion GGUF esta pensada para inferencia local con llama.cpp, Ollama y agentes de terminal, con tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0). La licencia Apache-2.0 facilita su integracion en herramientas de DevOps y pipelines de automatizacion sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base no especificada en la informacion disponible; derivada de un modelo de 9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos originales en BF16 y adaptadores LoRA en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de aproximadamente 9B de parametros. El proceso de entrenamiento consistio en un ajuste fino mediante LoRA sobre el modelo base, seguido de la fusion de los adaptadores en pesos BF16, tal como indica la nota de evaluacion de la model card. El dataset de entrenamiento es el corpus propietario flintglass/PrismJQ-Hard-Corpus, compuesto por tareas de transformacion JSON de dificultad alta, aunque no se especifica el numero de tokens ni la composicion exacta del dataset.

El benchmark de evaluacion se realizo sobre 500 tareas con 1.500 ejecuciones JSON en precision BF16. Las cuantizaciones GGUF se validaron mediante pruebas de humo con `llama-cli`, sin reevaluacion completa de los benchmarks en formato cuantizado. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Generacion de expresiones `jq` para transformacion de JSON, tarea principal del modelo.
- Razonamiento orientado a tareas de linea de comandos y DevOps.
- Integracion con agentes de terminal y flujos de trabajo CLI.
- Generacion de texto conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de inferencia local via llama.cpp y Ollama.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Automatizacion de pipelines de CI/CD: el modelo puede generar filtros `jq` para extraer y transformar campos de artefactos JSON (resultados de tests, manifiestos de despliegue, informes de cobertura) dentro de scripts de integracion continua, reduciendo el tiempo de escritura manual de expresiones complejas.
- Procesamiento de logs estructurados en formato JSON: util para construir consultas `jq` que filtren y agreguen eventos en herramientas de observabilidad, aprovechando la alta tasa de `jq` valido (89,40%) para evitar errores en produccion.
- Asistentes de terminal para desarrolladores: integrable en agentes CLI que traduzcan peticiones en lenguaje natural a comandos `jq` ejecutables, con la ventaja de que el modelo genera respuestas mas cortas (80,8 tokens de media frente a 102,2 de la base).
- Transformacion de respuestas de APIs REST: generacion de filtros para normalizar payloads JSON de APIs antes de almacenarlos en bases de datos o sistemas de analitica.
- Formacion y documentacion tecnica: generacion de ejemplos de `jq` para manuales internos o tutoriales, con validacion automatica de sintaxis antes de publicar.
- Migracion de datos entre esquemas JSON: construccion de expresiones de mapeo entre estructuras JSON antiguas y nuevas en procesos de refactorizacion de servicios.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,29 GB) permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gama alta, manteniendo la especializacion en la tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismJQ-Hard (n = 500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` valido | Tokens medios |
|---|---:|---:|---:|---:|
| PrismJQ-9B (BF16) | 57,60% | 64,40% | 89,40% | 80,8 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 19,00% | 24,20% | 44,60% | 102,2 |

La model card indica una mejora de +38,60 puntos en pass@1 y una reduccion del 20,9% en tokens generados respecto a la base. Las cuantizaciones GGUF solo se validaron con pruebas de humo en `llama-cli`, por lo que no hay resultados de benchmark especificos para los formatos Q4_K_M, Q5_K_M y Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0, mas overhead de contexto KV cache.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ejecutar cualquier cuantizacion con contexto amplio. Una GPU de 8 GB puede ejecutar Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M; Q8_0 requiere al menos 12 GB para margen de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en PrismJQ-Hard | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismJQ-9B (BF16) | 8,95B | no disponible | 57,60% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B (aproximado) | no disponible | 19,00% | no disponible en esta ficha | Hugging Face |
| PrismJQ-9B-GGUF (Q4_K_M) | 8,95B | no disponible | no evaluado en GGUF | Apache-2.0 | Hugging Face |

La comparativa se limita a la base sin ajustar reportada por el autor; no se dispone de datos de otros modelos especializados en `jq` en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta optimizado para generacion de `jq` y puede rendir por debajo de modelos generalistas en tareas fuera de ese dominio.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Alucinacion: aunque la tasa de `jq` valido es del 89,40%, un 10,60% de las salidas no son expresiones validas, por lo que se recomienda validacion sintactica antes de ejecutar en produccion.
- Pass@1 del 57,60%: mas de cuatro de cada diez tareas no se resuelven correctamente en el primer intento, lo que exige reintentos o supervision humana en flujos criticos.
- Cuantizaciones no reevaluadas: los benchmarks corresponden a BF16; el rendimiento de Q4_K_M, Q5_K_M y Q8_0 no se ha medido formalmente, solo se han realizado pruebas de humo.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar su uso con documentos JSON extensos.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre exactitud de las salidas.
- Fecha de publicacion futura en los metadatos (diciembre de 2026): conviene verificar la vigencia y el soporte del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismJQ-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJQ-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
