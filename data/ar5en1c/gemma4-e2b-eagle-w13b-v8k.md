# Ar5en1c/gemma4-e2b-eagle-w13b-v8k

## Resumen

`Ar5en1c/gemma4-e2b-eagle-w13b-v8k` es un borrador especulativo (drafter) de tipo EAGLE entrenado por YouxAI Labs para acelerar la decodificacion del modelo objetivo `google/gemma-4-E2B-it-qat-mobile-transformers`, un checkpoint cuantizado con QAT pensado para ejecucion en navegador mediante WebGPU. No es un modelo generativo autonomo: es un componente auxiliar de 21,14 MiB que predice hasta 4 tokens futuros a partir de los estados ocultos de la capa de normalizacion final del modelo objetivo, con un vocabulario reducido de 8.192 filas sobre el vocabulario objetivo de 262.144 tokens.

El autor lo publica explicitamente como material de investigacion y advierte de que hoy es mas lento que la decodificacion simple en WebGPU: en un Apple M1 con Chrome 158 rinde entre 0,39x y 0,80x respecto a la decodificacion plana, porque una pasada de verificacion de 2 columnas cuesta unas 2,06x un paso simple y una de 4 columnas unas 3,47x. Aun asi, la tasa de aceptacion es alta (longitud media aceptada de 2,472 tokens) y la salida es exacta respecto a la decodificacion greedy, por lo que sirve como banco de pruebas para kernels de verificacion mas baratos.

Su relevancia actual es acotada pero tecnica: documenta con cifras reproducibles (hashes SHA-256, paridad WGSL/CPU, comparativa frente a un drafter anterior entrenado en bf16) el estado del arte de la decodificacion especulativa en un motor WebGPU propio, y fija un punto de partida para optimizar el coste de verificacion en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo EAGLE (drafter sobre estados ocultos del modelo objetivo); formato propietario EAGL1 |
| Parametros totales | no disponible (se indica tamano de fichero: 22.171.328 bytes, 21,14 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el modelo objetivo maneja un vocabulario de 262.144 tokens y el drafter hasta 4 pasos de borrador |
| Tipos de cuantizacion | Pesos de 4 bits con escalas f16 en grupos de 32 (group-32 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.eagl1` (formato propio EAGL1, ver `src/neuralDraft.ts`) |

Dimensiones internas del drafter: hidden 1536, intermedio 2048, 8.192 filas de borrador sobre un vocabulario objetivo de 262.144 tokens, con la fila 0 reservada para tokens fuera de vocabulario (se mapea a `<unk>`, id 3). VRAM tras carga en M1: 24.627.200 bytes.

## Arquitectura y entrenamiento

El drafter sigue el paradigma EAGLE: en lugar de predecir tokens directamente desde el texto, toma los estados ocultos de la normalizacion final del checkpoint objetivo `google/gemma-4-E2B-it-qat-mobile-transformers` (commit `dd693ff40353f057ca5f07e945ad867f4afbf2ec`, que es el que lee el motor WebGPU) y genera hasta 4 propuestas de token por paso. El vocabulario de borrador se restringe a 8.192 filas sobre las 262.144 del objetivo, lo que reduce el coste de la cabeza de salida, con una fila reservada para tokens fuera de vocabulario.

El entrenamiento es de autodestilacion desde el modelo objetivo QAT sobre 2.016 prompts publicos (442.650 tokens) repartidos en 8 dominios. La funcion de perdida combina rollout K=1..4 con KL suavizada (softcapped), 0,5 CE y 0,3 coseno, durante 41.616 pasos en una unica A100, y la exportacion se hace a 4 bits en grupos de 32. El autor declara que no se usaron datos privados ni de usuario. El motor de inferencia asociado es `gemma4-webgpu-engine` (codigo fuente Apache-2.0 en `Ar5en1c/youxai-webgpu`).

## Capacidades

- Prediccion especulativa de hasta 4 tokens por paso sobre el modelo objetivo Gemma 4 E2B QAT mobile.
- Verificacion exacta: en 84 de 84 ejecuciones en vivo (Apple M1, Chrome 158) los ids de token coincidieron por SHA-256 con la decodificacion greedy simple, con 0 errores de WebGPU.
- Paridad numerica entre el kernel WGSL y la implementacion CPU en 12 de 12 cadenas, con error relativo maximo en estados ocultos de 3,00e-6.
- Ejecucion en navegador via WebGPU (motor propio `gemma4-webgpu-engine`).
- No es un modelo conversacional: no genera texto, codigo ni razonamiento por si mismo; solo acelera (o, hoy, no acelera) la decodificacion del modelo objetivo.
- No dispone de tool calling, agentes, vision ni capacidades multilingues propias.
- Soporte de dominios evaluados: json, code_gen, tools, markdown, math, code_edit, prose y qa (como conjuntos de evaluacion, no como capacidades del drafter).

## Casos de uso

- Investigacion en decodificacion especulativa: el artefacto permite reproducir experimentos de aceptacion (alpha1, tau) frente al modelo objetivo QAT con hashes verificables, util para comparar variantes de drafter sin montar infraestructura propia.
- Desarrollo de kernels de verificacion WebGPU: dado que el cuello de botella esta en la pasada de verificacion (2,06x para 2 columnas, 3,47x para 4), este drafter sirve como banco de pruebas fijo para medir mejoras de kernel con una carga de aceptacion ya caracterizada (tau = 2,048 en K=4).
- Integracion en el motor `gemma4-webgpu-engine`: el formato EAGL1 y el codigo `src/neuralDraft.ts` permiten enchufar el drafter en el pipeline de inferencia en navegador y validar paridad WGSL/CPU en cadenas concretas.
- Evaluacion de cuantizacion y deriva numerica: el drafter se entreno sobre estados ocultos del checkpoint QAT mobile, por lo que sirve para estudiar como la cuantizacion del objetivo afecta a la aceptacion especulativa en distintos dominios.
- Reproducibilidad de resultados: los recibos de benchmark publicados (`ar5en1c.github.io/ai-receipts/`) y el SHA-256 del fichero permiten auditar resultados en un entorno M1/Chrome 158 concreto.
- Demostracion tecnica en navegador: la demo publica permite observar el comportamiento del motor WebGPU con y sin drafter, util para documentar el estado actual de la decodificacion especulativa en cliente.

## Benchmarks y rendimiento

Replay offline greedy sobre 8 dominios retenidos contra el objetivo QAT, comparado con un drafter anterior entrenado sobre caracteristicas bf16:

| Drafter | alpha1 | tau en K=4 |
|---|---:|---:|
| Anterior entrenado en bf16 (vocabulario 16K, 31,79 MiB) | 0,2002 | 1,252 |
| Este drafter (21,14 MiB) | 0,5738 | 2,048 |

Desglose de tau por dominio (K=4): json 2,887; code_gen 2,451; tools 2,183; markdown 1,926; math 1,841; code_edit 1,706; prose 1,661; qa 1,548. Tau mejoro en los 8 dominios frente al drafter anterior.

Rendimiento en vivo (Apple M1, Chrome 158): 0,39x a 0,80x respecto a la decodificacion simple. Coste de la pasada de verificacion en la ruta WebGPU actual de Gemma: aproximadamente 2,06x un paso simple para 2 columnas y 3,47x para 4 columnas. Longitud media aceptada: 2,472 tokens. Exactitud: 84/84 ejecuciones con ids identicos por SHA-256; paridad WGSL/CPU en 12/12 cadenas con error relativo maximo de 3,00e-6.

## Requisitos de hardware

- VRAM del drafter tras carga en M1: 24.627.200 bytes (unos 23,5 MiB); el fichero en disco ocupa 22.171.328 bytes (21,14 MiB).
- Requiere el modelo objetivo `google/gemma-4-E2B-it-qat-mobile-transformers` cargado en el mismo motor; el consumo dominante es el del objetivo, no el del drafter.
- Entorno validado: Apple M1 con Chrome 158 y WebGPU. No hay datos publicados para GPU de escritorio, A100, H100 ni RTX 4090.
- Despliegue: motor propio `gemma4-webgpu-engine` en navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en terminos absolutos; solo se publican ratios relativos (0,39x-0,80x frente a decodificacion simple) y costes relativos de verificacion (2,06x y 3,47x).
- Entrenamiento realizado en una unica A100 (41.616 pasos), dato relevante para reproducir el entrenamiento, no para inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Vocabulario de borrador | alpha1 | tau (K=4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este drafter (`gemma4-e2b-eagle-w13b-v8k`) | Drafter EAGLE sobre Gemma 4 E2B QAT | 21,14 MiB | 8.192 filas | 0,5738 | 2,048 | Apache-2.0 | Hugging Face + demo WebGPU |
| Drafter anterior bf16 del mismo autor | Drafter EAGLE sobre Gemma 4 E2B QAT | 31,79 MiB | 16K | 0,2002 | 1,252 | no disponible | no disponible |
| Modelo objetivo `google/gemma-4-E2B-it-qat-mobile-transformers` | Modelo generativo QAT mobile | no disponible | no aplica | no aplica | no aplica | no disponible en la informacion proporcionada | Hugging Face (Google) |

No se dispone de datos de otros drafters EAGLE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Advertencia explicita del autor: no usar este fichero para ganar velocidad. En el entorno medido es entre 0,39x y 0,80x mas lento que la decodificacion simple.
- El cuello de botella es la verificacion en WebGPU (2,06x para 2 columnas, 3,47x para 4); con tau = 2,048 no se amortiza el coste actual.
- Es un artefacto de investigacion, no un modelo listo para produccion: no genera texto por si mismo y depende de un checkpoint objetivo y un motor concretos.
- Acoplamiento fuerte al commit `dd693ff40353f057ca5f07e945ad867f4afbf2ec` del modelo objetivo; cambios en el checkpoint o en el motor pueden invalidar el drafter.
- Vocabulario de borrador reducido a 8.192 filas: los tokens fuera de ese subconjunto se mapean a `<unk>` (id 3), lo que limita la cobertura de dominios no representados en el entrenamiento.
- Entrenado solo con 2.016 prompts publicos (442.650 tokens) en 8 dominios; el comportamiento fuera de esos dominios no esta caracterizado.
- Validacion limitada a un unico entorno (Apple M1, Chrome 158); no hay datos de otros navegadores, sistemas operativos o GPU.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del drafter; al ser un componente de decodificacion exacta respecto al objetivo, la responsabilidad sobre sesgos y alucinaciones recae en el modelo base.
- La licencia declarada es Apache-2.0, la misma que el modelo base Gemma 4 E2B segun el autor; conviene verificar los terminos de uso del modelo objetivo de Google antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/gemma4-e2b-eagle-w13b-v8k
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Codigo del motor (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Demo en vivo: https://ar5en1c.github.io/youxai-webgpu/demo/
- Recibos de benchmark: https://ar5en1c.github.io/ai-receipts/
- YouxAI: https://youxai.app
- Write-up (quant-drift): https://github.com/Ar5en1c/youxai-webgpu/blob/main/research/quant-drift/README.md
