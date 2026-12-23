# flintglass/PrismTS-9B-GGUF

## Resumen

PrismTS-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismTS-9B, un ajuste fino de Qwen/Qwen3.5-9B especializado en generacion de codigo TypeScript 5.7 estricto y Node.js 22. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0. El modelo esta disenado para producir modulos TypeScript que compilan con `tsc --strict` (incluyendo `noUncheckedIndexedAccess` y `noImplicitOverride`, sin `any` ni `@ts-ignore`) y que pasan tests ejecutados con `node --test`.

El problema que aborda es la baja tasa de exito de los modelos base al generar TypeScript estricto y ejecutable en un solo intento: el modelo base Qwen3.5-9B obtiene un 6,40% de Pass@1 en el benchmark propio del autor, mientras que PrismTS-9B alcanza un 56,20%, una mejora de 49,80 puntos. Ademas reduce el consumo medio de tokens de 1330,3 a 920,6 (-30,8%), lo que abarata la inferencia en pipelines de generacion de codigo.

Con 8.953.803.264 parametros (aproximadamente 9B), el modelo se distribuye como GGUF para su uso con llama.cpp y Ollama, con un tamano de repositorio de 5,7 GB. El entrenamiento y la evaluacion se realizaron sobre el corpus sintetico flintglass/PrismTS-Hard-Corpus, tambien Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer del modelo base, cuyos detalles internos (numero de capas, dimensiones, mecanismo de atencion) no se especifican en la informacion disponible. La distribucion publicada es un build GGUF fusionado y cuantizado en Q4_K_M, pensado para ejecucion local con llama.cpp y Ollama.

El entrenamiento se realizo sobre flintglass/PrismTS-Hard-Corpus, un corpus sintetico de tareas de TypeScript 5.7 estricto de modulo unico, verificadas mediante `tsc --strict --noUncheckedIndexedAccess` y `node --test`. El checkpoint publicado corresponde a la epoca 2, seleccionada estrictamente por rendimiento en validacion (n=300). No se dispone de datos sobre numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La evaluacion se hizo con `tsc 5.7.2` en modo estricto y `node v22.12.0 --test`, con tests visibles y tests ocultos adversariales.

## Capacidades

- Generacion de codigo TypeScript 5.7 estricto que compila con `tsc --strict`, `noUncheckedIndexedAccess` y `noImplicitOverride`, sin `any` ni `@ts-ignore`.
- Generacion de codigo Node.js 22 con tests ejecutables mediante `node --test`.
- Razonamiento de codigo de un solo intento (Pass@1) con verificacion de ejecucion.
- Reduccion del consumo de tokens frente al modelo base (-30,8% de media) en las tareas evaluadas.
- Conversacion (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de modulos TypeScript estrictos en pipelines de CI: el modelo puede producir funciones o modulos que se validan automaticamente con `tsc --strict` antes de fusionar, reduciendo el trabajo manual de correccion de tipos.
- Creacion de tests unitarios Node.js: dado un modulo, el modelo puede generar pruebas ejecutables con `node --test`, aprovechando su entrenamiento con verificacion de ejecucion.
- Asistente de codigo local en el IDE: al distribuirse como GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU de datacenter y ofrecer autocompletado o generacion de funciones TypeScript sin enviar codigo a la nube.
- Migracion de codigo JavaScript a TypeScript estricto: el modelo puede reescribir modulos con tipado estricto y anotaciones que satisfagan `noUncheckedIndexedAccess`.
- Evaluacion de calidad de codigo generado: el modelo sirve como generador de referencia en benchmarks internos de TypeScript estricto, comparando su tasa de compilacion y de tests superados.
- Prototipado rapido de utilidades Node.js: para scripts y librerias pequenas de un solo modulo, el modelo genera codigo con tests en una sola pasada con un consumo medio de ~920 tokens.
- Despliegue via Ollama: con `ollama run hf.co/flintglass/PrismTS-9B-GGUF:Q4_K_M` se integra en flujos de desarrollo locales o en servidores internos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Benchmark oficial del autor: TypeScript 5.7 (`tsc --strict`) + Node.js 22 (`node --test`), `hard_test`, n=500, con tests visibles y ocultos adversariales.

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTS-9B (entrenado, Ep 2) | 56,20% | 74,6% | 68,4% | 57,6% | 920,6 |
| Qwen/Qwen3.5-9B (base, zero-shot) | 6,40% | 14,8% | 9,2% | 8,2% | 1330,3 |
| Gemma-4-31B-IT (frontier, zero-shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (frontier, zero-shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (frontier, zero-shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (frontier, zero-shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (frontier, zero-shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

Ganancia neta frente al modelo base identico: 6,40% -> 56,20% (+49,80 puntos). Eficiencia de tokens frente al base: 1330,3 -> 920,6 (-30,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,7 GB, por lo que se requiere aproximadamente 6-8 GB de VRAM o memoria unificada para cargar los pesos, mas el espacio para la cache KV segun la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y para GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y al menos 8 GB de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismTS-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 StrictTS (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTS-9B-GGUF | ~9B | no disponible | 56,20% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 6,40% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 59,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 53,60% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 46,80% | no disponible | no disponible |

La comparativa se limita al benchmark del autor; no hay datos de contexto ni de otros benchmarks independientes para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluacion sobre datos sinteticos de un solo modulo: el autor advierte explicitamente que las aplicaciones web reales pueden implicar frameworks externos, APIs del DOM y monorepos multi-paquete, fuera de la distribucion de entrenamiento.
- Solo ingles: el modelo no esta entrenado ni evaluado para otros idiomas.
- Riesgo de alucinacion en APIs o firmas de librerias no presentes en el corpus sintetico.
- El benchmark es propio del autor (hard_test, n=500) y no ha sido replicado de forma independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; no se publican metricas del impacto de la cuantizacion en el rendimiento.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su soporte en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismTS-9B-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismTS-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
