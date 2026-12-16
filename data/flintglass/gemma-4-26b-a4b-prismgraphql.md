# flintglass/Gemma-4-26B-A4B-PrismGraphQL

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismGraphQL` es un adaptador LoRA de tipo PEFT (SFT) que afina el modelo instructivo `google/gemma-4-26b-a4b-it` para la generacion de consultas GraphQL validas contra esquemas y ejecutables por resolvers. Lo desarrolla el usuario de Hugging Face flintglass y se distribuye bajo licencia Apache-2.0, con un unico idioma declarado (ingles) y el pipeline de `text-generation`.

El problema que aborda es la generacion de GraphQL correcta en dominios de API poco frecuentes: consultas que no solo parsean, sino que respetan el SDL del esquema, aplican directivas, gestionan variables, nulos y tipos union/interface, y se ejecutan sin error en un resolver real. El entrenamiento se realiza exclusivamente sobre el corpus sintetico `flintglass/PrismGraphQL-Hard-Corpus`, con 14 dominios de API de entrenamiento y dominios de test disjuntos.

Su relevancia actual radica en que demuestra que un adaptador pequeno (0.3 GB de repositorio) sobre un modelo base abierto puede superar a modelos frontera de mayor tamano en una tarea estructurada y verificable por ejecucion: 91,40 % de Pass@1 en las tres fixture frente al 83,40 % del base sin afinar y al 81,60 % de GPT-OSS-120B. El modelo base es un MoE de 26B parametros totales con 4B activos, segun la nomenclatura del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del base `google/gemma-4-26b-a4b-it`); adaptador PEFT LoRA |
| Parametros totales | 26B (modelo base); el adaptador LoRA ocupa 0,3 GB en el repositorio |
| Parametros activos | 4B (segun la nomenclatura A4B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT: `adapter_model.safetensors`); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste supervisado (SFT) sobre `google/gemma-4-26b-a4b-it`, un transformer de mezcla de expertos con 26B parametros totales y 4B activos. El adaptador no modifica la arquitectura del base: se carga con `peft.PeftModel` sobre el modelo original y se puede fusionar para inferencia local en `ollama` o `llama.cpp` mediante la version GGUF publicada.

El entrenamiento usa exclusivamente el corpus sintetico `flintglass/PrismGraphQL-Hard-Corpus`, generado por un pipeline dual-model con oraculo de ejecucion `graphql-core` (los modelos generadores citados son `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). El corpus cubre 14 dominios de API de entrenamiento y los splits de evaluacion usan dominios estrictamente disjuntos. Cada consulta se valida contra tres fixture de esquema y se ejecuta en resolvers reales, incluyendo dos fixture ocultas con variables cambiadas, inversiones de directivas, nulos y tipos union/interface. El checkpoint seleccionado es la epoca 2, elegida por mejor Pass@1 en `validation.jsonl` (300 tareas, 89,33 % All-3 Pass@1). No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de consultas GraphQL validas contra un SDL, con validacion de esquema.
- Manejo de variables, directivas, valores nulos y tipos union/interface.
- Generacion de consultas ejecutables por resolvers reales, no solo sintacticamente correctas.
- Especializacion en 14 dominios de API de backend (esquemas de servicio).
- Generacion de texto conversacional y `text-generation` (pipeline declarado).
- Soporte multilingue: solo ingles declarado.
- Tool calling, modo thinking, vision, audio y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion automatica de clientes GraphQL: el adaptador produce consultas que pasan validacion SDL y ejecucion en resolver, util para generar codigo de cliente a partir de un esquema sin intervencion manual.
- Asistentes de desarrollo para APIs GraphQL: integrado en un IDE o chatbot de backend, sugiere consultas correctas dado un esquema y variables, reduciendo errores de sintaxis y de seleccion de campos.
- Testing de esquemas y resolvers: genera consultas de prueba que ejercitan directivas, nulos y tipos union/interface, aprovechando que el modelo fue entrenado con oraculo de ejecucion.
- Migracion y refactor de APIs: al estar entrenado en 14 dominios, puede adaptarse a esquemas nuevos mediante few-shot o ajuste adicional, generando consultas equivalentes entre versiones de un esquema.
- Automatizacion de integracion con gateways GraphQL: el modelo puede generar consultas para pipelines de CI/CD que validan cambios de esquema, con 98 % de validez de esquema reportada.
- Educacion y documentacion tecnica: explica o genera ejemplos de consultas GraphQL complejas (fragmentos, directivas, variables) para documentacion de API.
- Prototipado rapido de backends: permite obtener consultas funcionales en dominios poco comunes donde los modelos generalistas fallan (Qwen3.6-35B-A3B obtiene 60 % de Pass@1 en la misma evaluacion).

## Benchmarks y rendimiento

Evaluacion sobre `PrismGraphQL-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones GraphQL, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=512`, validacion SDL con `graphql-core` y ejecucion en resolver sobre una fixture visible y dos ocultas.

| Modelo | All-3-Fixture Pass@1 | Sample Exact | Hidden-2 Exact | Schema-Valid | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismGraphQL` (Ep 2) | 91,40 % | 93,00 % | 92,40 % | 98,00 % | 138,6 |
| `google/gemma-4-26b-a4b-it` (base sin afinar) | 83,40 % | 85,60 % | 84,40 % | 97,00 % | 166,0 |
| `GPT-OSS-120B` | 81,60 % | 84,40 % | 82,60 % | 88,00 % | 287,7 |
| `DeepSeek-V3.2` | 81,00 % | 84,00 % | 83,00 % | 91,80 % | 150,7 |
| `Gemma-4-31B-IT` | 79,80 % | 81,80 % | 81,80 % | 94,80 % | 160,9 |
| `Qwen3.8-27B` | 78,60 % | 81,40 % | 80,00 % | 86,20 % | 152,0 |
| `Qwen3.6-35B-A3B` | 60,00 % | 62,00 % | 61,20 % | 68,40 % | 153,2 |

El adaptador mejora al base en 8,00 puntos de Pass@1 y reduce el numero medio de tokens generados un 16,5 %. Los baselines frontera se evaluaron zero-shot sin ajuste sobre el corpus.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es un MoE de 26B totales y 4B activos, por lo que la inferencia en precision completa requiere cargar los 26B (del orden de decenas de GB) y las cuantizaciones GGUF reducen el requisito proporcionalmente.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, encajan GPU de datacenter (A100, H100) para precision completa y GPUs consumer de gama alta con cuantizacion GGUF.
- Cabe en GPU consumer: solo mediante las cuantizaciones GGUF del repositorio `flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF`; niveles concretos no disponibles.
- Opciones de despliegue: `transformers` + `peft` para el adaptador LoRA; `ollama` y `llama.cpp` para la version GGUF fusionada. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; el benchmark reporta 138,6 tokens medios por respuesta, un 16,5 % menos que el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (PrismGraphQL-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismGraphQL` | 26B MoE (4B activos) + LoRA | no disponible | 91,40 % | Apache-2.0 | HF (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B MoE (4B activos) | no disponible | 83,40 % | no disponible | HF |
| `Gemma-4-31B-IT` | 31B | no disponible | 79,80 % | no disponible | HF |
| `Qwen3.8-27B` | 27B | no disponible | 78,60 % | no disponible | HF |
| `Qwen3.6-35B-A3B` | 35B MoE (3B activos) | no disponible | 60,00 % | no disponible | HF |

La comparativa se limita a los datos de la evaluacion del autor; no hay datos de contexto ni de licencias de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: el corpus se genero con un pipeline dual-model y oraculo de ejecucion, por lo que la distribucion puede no cubrir patrones de esquemas reales fuera de los 14 dominios de API entrenados.
- Evaluacion sobre dominios no vistos: aunque el test usa 4 dominios disjuntos, la generalizacion a esquemas de produccion muy distintos no esta garantizada.
- Solo ingles declarado: no hay soporte multilingue documentado.
- Riesgo de alucinacion: el 2 % de consultas no validas en esquema (98 % Schema-Valid) implica que en produccion conviene mantener validacion SDL y ejecucion en resolver como gate.
- Licencia Apache-2.0 del adaptador: permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia no detallada en la informacion disponible y debe verificarse antes de uso comercial.
- Repositorio de 0,3 GB: contiene solo el adaptador LoRA, no los pesos completos; para inferencia local es necesario el base o la version GGUF.
- Sin datos de contexto maximo, latencia ni throughput: no apto para planificacion de capacidad sin medir en el entorno objetivo.
- Sin datos de sesgos, seguridad o filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGraphQL
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
