# flintglass/Gemma-4-E4B-PrismTS

## Resumen

Gemma-4-E4B-PrismTS es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`, especializado en generacion de TypeScript 5.7 estricto y Node.js 22. El adaptador se entrena sobre el corpus sintetico `flintglass/PrismTS-Hard-Corpus` (100% Apache-2.0) y se verifica mediante `tsc --strict --noUncheckedIndexedAccess` y `node --test`, lo que garantiza que las salidas compilan y pasan pruebas unitarias reales.

El modelo resuelve un problema concreto: los LLM genericos producen codigo TypeScript que a menudo no supera la comprobacion estricta de tipos ni las pruebas unitarias. Segun la model card, el adaptador eleva la tasa de aprobacion Pass@1 en el benchmark `hard_test` (n=500) del 5,60% del modelo base al 55,20%, una mejora de +49,60 puntos, reduciendo ademas el numero medio de tokens generados un 42,8% (de 1719,8 a 983,2).

El modelo se distribuye como adaptador LoRA en formato safetensors (repo de 0,3 GB), con una version GGUF independiente para Ollama, llama.cpp y LM Studio. La arquitectura subyacente es la del modelo Gemma-4 E4B "Edge" (4,5B parametros efectivos), con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4 E4B Edge, 4,5B parametros efectivos) con adaptador PEFT LoRA |
| Parametros totales | 4,5B efectivos (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (version GGUF disponible en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en `flintglass/Gemma-4-E4B-PrismTS-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA entrenado sobre `google/gemma-4-e4b-it`, un modelo de la familia Gemma-4 en configuracion E4B (Edge, 4,5B parametros efectivos). El adaptador se entrena exclusivamente sobre el dataset `flintglass/PrismTS-Hard-Corpus`, compuesto por tareas sinteticas de TypeScript 5.7 estricto de un solo modulo, verificadas con `tsc --strict --noUncheckedIndexedAccess` y `node --test`.

El checkpoint final se selecciona estrictamente sobre el conjunto de validacion (n=300, epoca 2). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la verificacion por ejecucion: cada ejemplo de entrenamiento y evaluacion se valida contra el compilador oficial de TypeScript y el runner de pruebas de Node.js, de modo que el adaptador aprende a producir codigo que compila y pasa tests reales, no solo texto sintacticamente plausible.

## Capacidades

- Generacion de codigo TypeScript 5.7 estricto: `strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`, sin `any` ni `@ts-ignore`.
- Generacion de codigo Node.js 22 con pruebas unitarias ejecutables mediante `node --test`.
- Razonamiento sobre tipos estrictos y correccion de errores de compilacion de TypeScript.
- Capacidades heredadas del modelo base Gemma-4 E4B (generacion de texto, razonamiento general), aunque el adaptador esta orientado a TypeScript.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos TypeScript estrictos en pipelines de CI: el adaptador produce codigo que se valida con `tsc --strict --noUncheckedIndexedAccess` y `node --test`, por lo que puede integrarse en un paso automatico de generacion y verificacion de codigo antes de abrir un pull request.
- Asistencia en migracion a TypeScript estricto: el modelo puede reescribir funciones JavaScript o TypeScript laxo para eliminar `any`, anadir tipos explicitos y cumplir `noUncheckedIndexedAccess`, reduciendo el trabajo manual de migracion.
- Generacion de pruebas unitarias con `node --test`: el modelo produce tests ejecutables para funciones y modulos, aprovechando que se entreno con verificacion por ejecucion.
- Correccion de errores de compilacion: dado un fragmento de codigo y el error de `tsc`, el modelo puede proponer una correccion que respete las reglas estrictas, util en editores y herramientas de desarrollo.
- Generacion de utilidades Node.js de un solo modulo: scripts, parsers y helpers que deben compilar sin dependencias externas y pasar tests, un escenario comun en automatizacion y tooling interno.
- Evaluacion comparativa de calidad de codigo: el benchmark `hard_test` (n=500) con `tsc 5.7.2` y `node v22.12.0` permite usar el modelo como referencia en estudios de calidad de generacion de codigo estricto.
- Despliegue local en Ollama, llama.cpp o LM Studio: la version GGUF independiente permite ejecutar el modelo en portatiles y estaciones de trabajo sin GPU de datacenter, para asistencia de codigo offline.

## Benchmarks y rendimiento

Resultados del benchmark oficial `hard_test` (n=500) con `tsc 5.7.2` (`strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`, cero `any`/`@ts-ignore`) y `node v22.12.0 --test`, segun la model card:

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismTS (Ep 2) | 55,20% | 71,2% | 67,0% | 56,4% | 983,2 |
| google/gemma-4-e4b-it (zero-shot) | 5,60% | 11,6% | 8,8% | 6,0% | 1719,8 |
| Gemma-4-31B-IT (zero-shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (zero-shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (zero-shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (zero-shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (zero-shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

Ganancia neta frente al modelo base identico: de 5,60% a 55,20% (+49,60 puntos). Eficiencia de tokens frente al base: de 1719,8 a 983,2 (-42,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un modelo base de 4,5B parametros efectivos, el requisito real depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada, aunque la existencia de una version GGUF para Ollama, llama.cpp y LM Studio sugiere despliegue local en equipos de consumo.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante `flintglass/Gemma-4-E4B-PrismTS-GGUF`; el adaptador LoRA en safetensors requiere cargar el modelo base `google/gemma-4-e4b-it` y aplicar el adaptador PEFT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-StrictTS Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismTS | 4,5B efectivos + LoRA | no disponible | 55,20% | apache-2.0 | Hugging Face (adaptador LoRA y GGUF) |
| google/gemma-4-e4b-it | 4,5B efectivos | no disponible | 5,60% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 59,20% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 53,60% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 46,80% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 43,80% | no disponible | no disponible |

La comparativa se limita al benchmark `hard_test` de la model card; no se dispone de datos de contexto, licencia ni disponibilidad de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluacion sobre datos sinteticos de un solo modulo: aplicaciones web reales con frameworks externos, APIs del DOM y monorepos multi-paquete pueden quedar fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el adaptador esta orientado a codigo verificable, pero no se han publicado metricas de alucinacion en texto general.
- Limitacion de idioma: solo ingles (en).
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse antes de uso en produccion.
- Caveat de produccion: al ser un adaptador LoRA, el despliegue requiere cargar el modelo base y aplicar el adaptador; la version GGUF es la opcion recomendada para inferencia local.
- El benchmark se limita a TypeScript 5.7 estricto y Node.js 22; no hay datos sobre otros lenguajes, frameworks o entornos de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTS
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTS-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; URL no proporcionada)
