# flintglass/Gemma-4-E4B-PrismGraphQL

## Resumen

`flintglass/Gemma-4-E4B-PrismGraphQL` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass. Su objetivo es especializar un modelo pequeno de ~4.000 millones de parametros en la generacion de consultas GraphQL validas contra esquemas SDL, un dominio tecnico donde los modelos generalistas suelen fallar por errores de sintaxis, campos inexistentes o directivas mal aplicadas.

El adaptador se entrena exclusivamente sobre `flintglass/PrismGraphQL-Hard-Corpus`, un corpus 100 % sintetico con consultas GraphQL validadas contra tres fixtures y ejecutadas contra resolvers reales, repartidas en 14 dominios de API. La propuesta es relevante porque demuestra que un ajuste LoRA compacto (el repositorio ocupa solo 0,6 GB) puede superar en tareas de generacion de GraphQL a modelos frontera mucho mayores como GPT-OSS-120B o DeepSeek-V3.2 en el benchmark propio `PrismGraphQL-Hard`.

El modelo se distribuye bajo licencia Apache-2.0, esta orientado a generacion de texto conversacional en ingles y se ofrece tambien en formato GGUF para inferencia local con Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-E4B-IT) con adaptador PEFT LoRA |
| Parametros totales | ~4.000 millones en el modelo base (el adaptador LoRA es un subconjunto adicional; el tamano exacto del adaptador no esta disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio `Gemma-4-E4B-PrismGraphQL-GGUF`); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA SFT sobre `google/gemma-4-e4b-it`, un transformer decoder-only de la familia Gemma-4 con aproximadamente 4.000 millones de parametros. El adaptador se entrena exclusivamente sobre el dataset `flintglass/PrismGraphQL-Hard-Corpus`, un corpus 100 % sintetico generado por un pipeline dual con oraculo de ejecucion basado en `graphql-core`, que combina `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` para sintetizar consultas GraphQL. Cada consulta se valida contra el esquema SDL y se ejecuta contra resolvers reales sobre tres fixtures, cubriendo 14 dominios de API durante el entrenamiento.

El checkpoint seleccionado corresponde a la epoca 3, elegido estrictamente sobre `validation.jsonl` (300 tareas) con un mejor All-3 Pass@1 del 85,33 %. Las particiones de entrenamiento, validacion y test usan dominios de API estrictamente disjuntos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de consultas GraphQL validas contra esquemas SDL, incluyendo variables, directivas, tipos union e interfaz y valores nulos.
- Razonamiento sobre esquemas de API y seleccion correcta de campos y argumentos.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Especializacion en dominios de backend, API y schema (tags `graphql`, `api`, `backend`, `schema`).
- Capacidad de generalizacion a dominios de API no vistos durante el entrenamiento (evaluado sobre dos fixtures ocultas).
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de consultas GraphQL en herramientas de desarrollo: el modelo produce consultas validas contra un SDL dado, reduciendo errores de sintaxis y campos inexistentes en editores e IDEs con autocompletado GraphQL.
- Asistentes de API para equipos backend: integrado en un chatbot interno que traduce peticiones en lenguaje natural a consultas GraphQL ejecutables contra el esquema de la empresa.
- Generacion de tests y fixtures GraphQL: el modelo puede sintetizar consultas variadas (con directivas, variables y tipos union) para poblar suites de pruebas de un servidor GraphQL.
- Migracion y refactorizacion de esquemas: dado un esquema SDL modificado, el modelo adapta consultas existentes a los nuevos campos y tipos, aprovechando su entrenamiento con directivas y tipos complejos.
- Documentacion tecnica asistida: generacion de ejemplos de consultas para documentacion de API a partir de la descripcion del esquema.
- Pipelines de CI/CD para validacion de consultas: uso del modelo para proponer consultas de prueba que se validan con `graphql-core` antes de desplegar cambios en el esquema.
- Inferencia local en estaciones de trabajo: gracias a su tamano (~4B) y a la disponibilidad de GGUF, puede ejecutarse en portatiles o equipos sin GPU dedicada para tareas de asistencia GraphQL offline.

## Benchmarks y rendimiento

Evaluacion sobre `PrismGraphQL-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones GraphQL, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=512`, validacion SDL con `graphql-core` y ejecucion contra resolvers en la fixture visible y dos fixtures ocultas.

| Modelo | All-3-Fixture Pass@1 | Sample Exact | Hidden-2 Exact | Schema-Valid | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismGraphQL` (Ep 3) | 89,00 % | 91,60 % | 90,00 % | 95,60 % | 138,8 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 64,60 % | 67,80 % | 65,60 % | 82,00 % | 160,9 |
| `GPT-OSS-120B` | 81,60 % | 84,40 % | 82,60 % | 88,00 % | 287,7 |
| `DeepSeek-V3.2` | 81,00 % | 84,00 % | 83,00 % | 91,80 % | 150,7 |
| `Gemma-4-31B-IT` | 79,80 % | 81,80 % | 81,80 % | 94,80 % | 160,9 |
| `Qwen3.8-27B` | 78,60 % | 81,40 % | 80,00 % | 86,20 % | 152,0 |
| `Qwen3.6-35B-A3B` | 60,00 % | 62,00 % | 61,20 % | 68,40 % | 153,2 |

El adaptador mejora al modelo base en +24,40 puntos de Pass@1 y reduce la longitud media de salida un 13,7 %. Los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4B en precision completa se situa en el entorno de 8-10 GB, y en cuantizacion GGUF de 4 bits en torno a 2,5-3,5 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano del modelo base (~4B) y la existencia de GGUF, es previsible que quepa en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: PEFT + Transformers (cargando el adaptador sobre `google/gemma-4-e4b-it`), Ollama y llama.cpp mediante el repositorio GGUF `flintglass/Gemma-4-E4B-PrismGraphQL-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pass@1 en PrismGraphQL-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismGraphQL` | ~4B (base) + LoRA | Ajuste especifico GraphQL | 89,00 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-e4b-it` | ~4B | Modelo base generalista | 64,60 % | no disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | ~31B | Generalista grande | 79,80 % | no disponible en la informacion | Hugging Face |
| `openai/gpt-oss-120b` | ~120B | Frontera generalista | 81,60 % | no disponible en la informacion | Hugging Face |
| `deepseek/deepseek-v3.2` | no disponible | Frontera generalista | 81,00 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por un pipeline dual; el rendimiento en consultas GraphQL reales de produccion puede diferir del benchmark sintetico.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La evaluacion se realiza sobre un benchmark propio del autor (`PrismGraphQL-Hard`), lo que introduce un posible sesgo de seleccion de datos y metrica.
- Riesgo de alucinacion de campos, tipos o directivas en esquemas GraphQL muy alejados de la distribucion de entrenamiento (14 dominios de API sinteticos).
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas de contexto muy largas.
- Es un adaptador LoRA: requiere cargar el modelo base `google/gemma-4-e4b-it` para su uso con PEFT, o bien usar el repositorio GGUF independiente.
- La licencia Apache-2.0 del adaptador no necesariamente exime de las condiciones de uso del modelo base Gemma; conviene revisar los terminos de `google/gemma-4-e4b-it` antes de uso comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/Gemma-4-E4B-PrismGraphQL
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGraphQL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Modelo base Gemma-4-31B-IT (comparativa): https://huggingface.co/google/gemma-4-31b-it
