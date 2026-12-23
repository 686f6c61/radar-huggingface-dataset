# flintglass/PrismTS-4B

## Resumen

PrismTS-4B es un adaptador LoRA (PEFT) de codigo abierto publicado por flintglass, entrenado sobre el modelo base Qwen/Qwen3.5-4B y especializado en generacion de TypeScript 5.7 estricto y Node.js 22. Su proposito es resolver un problema muy concreto: que un modelo de 4B parametros produzca codigo que pase `tsc --strict --noUncheckedIndexedAccess` y las pruebas de `node --test` sin intervencion humana, algo que el modelo base apenas consigue de forma zero-shot.

El adaptador se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y un repo de 0,2 GB, lo que refleja que solo contiene los pesos del LoRA y no el modelo completo. El autor publica ademas una version GGUF independiente para Ollama, llama.cpp y LM Studio.

Su relevancia actual radica en la eficiencia: segun la model card, con 4B parametros alcanza un 57,20% de Pass@1 en su benchmark interno de TypeScript estricto, frente al 1,60% del base sin ajustar y en linea con modelos frontier de 27B a 120B parametros evaluados en el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/PEFT sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo safetensors; existe version GGUF publicada aparte |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del base y anade adaptadores de bajo rango. El entrenamiento se realizo sobre el dataset flintglass/PrismTS-Hard-Corpus, compuesto por tareas sinteticas de TypeScript 5.7 estricto de modulo unico, verificadas automaticamente con `tsc --strict --noUncheckedIndexedAccess` y `node --test`.

El checkpoint final se selecciono estrictamente por rendimiento en validacion (n=300, epoca 2). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el bucle de verificacion por ejecucion: cada ejemplo se valida contra el compilador y el runner de tests reales antes de considerarse correcto, lo que reduce el ruido de etiquetas en tareas de codigo.

## Capacidades

- Generacion de codigo TypeScript 5.7 con modo estricto (`strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`) y prohibicion de `any` y `@ts-ignore`.
- Generacion de codigo Node.js 22 con pruebas unitarias ejecutables via `node --test`.
- Razonamiento de tipo estructural y tipado estricto en modulos TypeScript de un solo archivo.
- Capacidades heredadas del base Qwen/Qwen3.5-4B (generacion de texto general en ingles), aunque el ajuste esta orientado a TypeScript.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos TypeScript estrictos en pipelines de CI: el modelo produce archivos que se validan con `tsc --strict` antes de integrarse, reduciendo el ciclo de correccion manual en repos con configuracion estricta.
- Creacion de utilidades Node.js con tests unitarios: al entrenarse con `node --test`, puede generar funcion y prueba en una sola pasada, util para scaffolding de librerias pequenas.
- Migracion de JavaScript a TypeScript estricto: el adaptador tiende a anadir anotaciones y guardas de nulidad que satisfacen `noUncheckedIndexedAccess`, lo que acelera la conversion de modulos legacy.
- Asistente local de codigo en estaciones de trabajo sin GPU de datacenter: con 4B parametros y version GGUF, cabe en portatiles y permite autocompletado o generacion de funciones sin salida a la nube.
- Generacion de pruebas adversariales para revision de codigo: el modelo puede producir casos limite que luego se ejecutan con `node --test` para validar implementaciones existentes.
- Prototipado rapido de APIs Node.js: util para equipos que necesitan esqueletos tipados de endpoints o servicios pequenos antes de refinar manualmente.
- Evaluacion comparativa de modelos de codigo: su benchmark publico con `tsc` y `node --test` sirve como referencia reproducible para medir mejoras en tareas de tipado estricto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500), evaluados con `tsc 5.7.2` en modo estricto y `node v22.12.0 --test`:

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTS-4B (Trained, Ep 2) | 57,20% | 71,8% | 66,2% | 58,0% | 994,0 |
| Qwen/Qwen3.5-4B (Zero-Shot Base) | 1,60% | 4,8% | 2,8% | 2,0% | 1247,7 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (Frontier Zero-Shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (Frontier Zero-Shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

Ganancia neta frente al base identico: 1,60% a 57,20% (+55,60 puntos). Eficiencia de tokens frente al base: de 1247,7 a 994,0 (-20,3%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un base de 4B, el requisito real es el del modelo base mas el adaptador (0,2 GB adicionales).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; existe una version GGUF publicada aparte pensada para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue en equipos de consumo.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repo GGUF; para el adaptador PEFT en safetensors se requiere cargar el base Qwen/Qwen3.5-4B y aplicar el LoRA con librerias compatibles con PEFT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pass@1 strict TS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTS-4B (LoRA) | 4B (+ adaptador) | Especialista TypeScript estricto | 57,20% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B | 4B | Base generalista | 1,60% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | Generalista frontier | 59,20% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | Generalista frontier | 53,60% | no disponible | no disponible |

La comparativa se limita a los datos del benchmark interno del autor; no hay resultados independientes ni de benchmarks estandar publicados en la informacion disponible.

## Limitaciones y advertencias

- El entrenamiento y la evaluacion se realizan sobre tareas sinteticas de TypeScript de modulo unico; aplicaciones web reales con frameworks, APIs del DOM y monorepos multi-paquete pueden quedar fuera del dominio.
- El benchmark lo publica el propio autor y no se ha replicado de forma independiente en la informacion disponible.
- El modelo esta orientado unicamente al idioma ingles segun la metadata del autor.
- Existe riesgo de alucinacion en APIs o tipos que no aparezcan en el corpus de entrenamiento; la verificacion con `tsc` y `node --test` es imprescindible antes de produccion.
- Al ser un adaptador LoRA, no es un modelo autonomo: requiere cargar Qwen/Qwen3.5-4B y aplicar los pesos PEFT, lo que anade complejidad de despliegue frente a una version GGUF.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B, cuyos terminos no se detallan en la informacion proporcionada.
- No se han publicado datos sobre sesgos, contexto maximo ni rendimiento en tareas generales fuera de TypeScript.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTS-4B
- Version GGUF: https://huggingface.co/flintglass/PrismTS-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
