# flintglass/PrismTS-4B-GGUF

## Resumen

PrismTS-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismTS-4B, un modelo especializado en generacion de codigo TypeScript 5.7 en modo estricto y Node.js 22, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. El modelo esta afinado para producir codigo que supera la verificacion de `tsc --strict` (con `noUncheckedIndexedAccess`, `noImplicitOverride` y sin `any` ni `@ts-ignore`) y las pruebas unitarias ejecutadas con `node --test`.

Su relevancia reside en el salto de rendimiento frente a su base: pasa de un 1,60% de Pass@1 en tareas TypeScript estrictas a un 57,20% tras el ajuste fino, acercandose a modelos frontera de 31B a 120B parametros en ese dominio concreto, con un consumo de tokens un 20,3% menor. Al estar cuantizado en Q4_K_M y empaquetado para llama.cpp y Ollama, se puede ejecutar en hardware de consumo.

La ficha se basa exclusivamente en la informacion publicada en el Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | flintglass/PrismTS-Hard-Corpus |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

PrismTS-4B-GGUF es un build GGUF Q4_K_M fusionado ("standalone merged") de flintglass/PrismTS-4B, que a su vez parte de Qwen/Qwen3.5-4B. La model card no detalla la arquitectura interna del modelo base (numero de capas, cabezas de atencion, dimensiones ocultas ni mecanismos de atencion), por lo que no se puede especificar mas alla de que se trata de un transformer de 4,2B parametros.

El ajuste fino se realizo sobre el dataset flintglass/PrismTS-Hard-Corpus, compuesto por tareas sinteticas de TypeScript 5.7 estricto de un solo modulo, verificadas mediante `tsc --strict --noUncheckedIndexedAccess` y `node --test`. El checkpoint publicado corresponde a la epoca 2, seleccionada estrictamente por rendimiento en el conjunto de validacion (n=300). No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo TypeScript 5.7 bajo configuracion `tsc --strict`, con `noUncheckedIndexedAccess` y `noImplicitOverride`, y sin `any` ni `@ts-ignore`.
- Generacion de pruebas unitarias y codigo compatible con `node --test` de Node.js 22.
- Razonamiento sobre tareas de programacion de un solo modulo con verificacion de ejecucion.
- Capacidades conversacionales (tag `conversational` en el Hub) y compatibilidad con endpoints.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Generacion asistida de codigo TypeScript estricto: el modelo produce modulos que compilan bajo `tsc --strict` en un 71,8% de los casos, lo que permite integrarlo en editores y extensiones de IDE para autocompletar o generar funciones con tipado estricto.
- Creacion de pruebas unitarias con `node --test`: genera suites de prueba para modulos Node.js 22 con una tasa de acierto en pruebas visibles del 66,2%, util como primer borrador en pipelines de desarrollo.
- Migracion de codigo JavaScript a TypeScript estricto: al estar entrenado especificamente en eliminacion de `any` y en comprobaciones estrictas, resulta adecuado para tareas de tipado de modulos existentes.
- Integracion en CI/CD como generador de parches: el modelo puede proponer correcciones de tipado que se validan automaticamente con `tsc --strict` antes de aceptarse, dado que la verificacion es determinista.
- Despliegue local en estaciones de trabajo de desarrollo: con cuantizacion Q4_K_M y 2,7 GB de repositorio, se ejecuta via Ollama (`ollama run hf.co/flintglass/PrismTS-4B-GGUF:Q4_K_M`) en equipos sin GPU dedicada o con GPU de consumo.
- Generacion de codigo en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo, del dataset y del base permite uso comercial sin restricciones de atribucion mas alla de las habituales.
- Evaluacion de modelos de codigo especializados: sirve como referencia para comparar tecnicas de ajuste fino de dominio sobre modelos base pequenos.

## Benchmarks y rendimiento

Evaluacion oficial con `tsc 5.7.2` (strict, noUncheckedIndexedAccess, noImplicitOverride, sin any ni @ts-ignore) y `node v22.12.0 --test` sobre `hard_test` (n=500):

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTS-4B (Trained, Ep 2) | 57,20% | 71,8% | 66,2% | 58,0% | 994,0 |
| Qwen/Qwen3.5-4B (Zero-Shot Base) | 1,60% | 4,8% | 2,8% | 2,0% | 1247,7 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (Frontier Zero-Shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (Frontier Zero-Shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

- Ganancia neta frente al base identico: de 1,60% a 57,20% (+55,60 puntos).
- Eficiencia de tokens frente al base: de 1247,7 a 994,0 (-20,3%).
- Los benchmarks se realizaron sobre el modelo PrismTS-4B (no necesariamente sobre el GGUF Q4_K_M; la model card no especifica si la cuantizacion afecta a las cifras).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con cuantizacion Q4_K_M (pesos de 4,2B parametros a ~4,5 bits por peso mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (comando oficial en la model card), y cualquier runtime compatible con GGUF. Compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pass@1 StrictTS | Licencia |
|---|---|---:|---:|---|
| PrismTS-4B-GGUF | 4,2B | TypeScript estricto + Node.js | 57,20% | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | ~4B | Proposito general | 1,60% | no disponible en la informacion |
| Gemma-4-31B-IT | 31B | Proposito general (zero-shot) | 59,20% | no disponible en la informacion |
| GPT-OSS-120B | 120B | Proposito general (zero-shot) | 53,60% | no disponible en la informacion |

La comparativa se limita al benchmark de TypeScript estricto publicado por el autor; no se dispone de datos de otros benchmarks (MMLU, HumanEval, GSM8K) ni de modelos comparables de 4B especializados en TypeScript. La longitud de contexto de los modelos comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino se realizo sobre tareas sinteticas de un solo modulo; aplicaciones web reales con frameworks externos, APIs del DOM y monorepos multipaquete pueden degradar el rendimiento.
- Idioma: solo ingles segun el campo `language`; no hay evidencia de soporte para otros idiomas.
- Riesgo de alucinacion en APIs y firmas de TypeScript o Node.js no cubiertas por el dataset sintetico.
- El benchmark se ejecuto sobre el modelo sin cuantizar (segun la model card); el rendimiento del GGUF Q4_K_M puede diferir ligeramente y no se reporta.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o ficheros largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Uso comercial: permitido bajo Apache-2.0, sin restricciones adicionales conocidas; el dataset tambien es Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validacion independiente de la comunidad.
- La model card no documenta soporte de tool calling ni de modo de razonamiento; no asumir estas capacidades en produccion sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTS-4B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/flintglass/PrismTS-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
