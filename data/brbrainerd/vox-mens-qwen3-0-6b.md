# brbrainerd/vox-mens-qwen3-0.6b

## Resumen

vox-mens-qwen3-0.6b es un adaptador QLoRA publicado por el usuario brbrainerd sobre el modelo base Qwen/Qwen3-0.6B, especializado en la generacion de codigo en Vox, un lenguaje de programacion propio del proyecto Vox Mens. El modelo forma parte de la linea "hub-and-spoke" de Vox Mens, donde el modelo base actua como hub y el adaptador como spoke especializado en un lenguaje concreto. Con 0,6 mil millones de parametros, es el escalon mas pequeno de la familia y esta pensado para maquinas con poca memoria, incluidos equipos sin GPU.

La relevancia de este checkpoint es acotada: la propia model card lo marca como "superseded" (reemplazado) por la linea Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B), y se conserva unicamente por compatibilidad hacia atras y como fallback. Aun asi, resulta util como referencia de como un adaptador pequeno puede corregir el comportamiento de un modelo base en un lenguaje de dominio especifico, y como ejemplo de evaluacion con un banco de pruebas propio (52 items held-out) y comprobaciones de regresion en modo thinking.

El adaptador se distribuye como repositorio de 0,1 GB bajo licencia Apache 2.0, con la libreria "vox" y pesos en formato de adaptador (no safetensors standalone en este repo legacy). El modelo base Qwen3-0.6B es un transformer denso de la familia Qwen3, con modo thinking y non-thinking, sobre el que se aplico QLoRA para especializarlo en sintaxis y semantica de Vox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador QLoRA |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador QLoRA; cuantizacion del base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador (libreria "vox"); no safetensors standalone en este repo |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre Qwen/Qwen3-0.6B, fijado a la revision c1899de289a04d12100db370d81485cdf75e47ca. Qwen3-0.6B es un transformer denso de la familia Qwen3, que incorpora modos de generacion "thinking" y "non-thinking". El adaptador se entrena con la libreria "vox" y se empaqueta como spoke dentro de la arquitectura hub-and-spoke de Vox Mens: el hub (Qwen3) aporta capacidades generales y el spoke (este adaptador) aporta el conocimiento del lenguaje Vox.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card menciona un corpus de entrenamiento verificado (vox-mens-data-vox-lang) y una suite de evaluacion (vox-mens-eval-vox-lang-bench) como parte del ecosistema, pero sin cifras concretas. El pico de memoria medido durante el entrenamiento del 0.6B es de 19443 MiB (peak_source: run_summary), y no se ha medido una cifra de memoria de servicio para este tamano. La etiqueta "gate-passed" indica que supero el umbral de calidad definido por el proyecto, y "superseded" que ha sido reemplazado por modelos posteriores.

## Capacidades

- Generacion de codigo en Vox: funciones, componentes de UI (pages, headings, state) y acciones, segun los ejemplos de la model card.
- Modo thinking y non-thinking heredados de Qwen3, con comprobaciones de regresion en modo thinking (gsm8k_think, math500_think, vox_think).
- Razonamiento aritmetico basico en modo thinking (accuracy 0,6172 en un slice de 128 items de gsm8k_think).
- Generacion de texto general en ingles.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles (language: en).
- No se documenta vision ni audio.

## Casos de uso

- Autocompletado de codigo Vox en editores: el adaptador esta disenado para "quick completions and short single-function edits", por lo que encaja en un plugin de editor que sugiera funciones cortas mientras se escribe, con latencia baja en CPU.
- Correccion de sintaxis en pipelines de CI para proyectos Vox: dado un fragmento que no parsea, el modelo puede proponer una version corregida, como ilustra el ejemplo de count_primes, donde el base fallaba y el adaptador pasa.
- Generacion de componentes de interfaz en Vox: el ejemplo page_index muestra que el adaptador produce componentes con state y view correctos, util para scaffolding de paginas en el framework Vox.
- Entornos con recursos muy limitados: al ser un modelo de 0,6B y estar pensado para "CPU-only boxes", sirve para demos locales, prototipos en portatiles sin GPU o contenedores con poca memoria.
- Fallback en produccion: la model card lo describe como "preserved for backwards compatibility and fallback pulls", de modo que puede actuar como respaldo cuando los modelos mayores de la linea no esten disponibles.
- Evaluacion comparativa de adaptadores: util como referencia para medir cuanto mejora un adaptador pequeno sobre el base en un lenguaje de dominio, con el banco de 52 items y las comprobaciones de regresion.
- Educacion y experimentacion: sirve para estudiar el patron hub-and-spoke y QLoRA en un caso real de especializacion linguistica con presupuesto minimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index de la model card (no verificados, "verified": false):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Vox code generation | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,3269 |
| Reasoning regression check (thinking mode) | gsm8k_think (128-item slice) | accuracy | 0,6172 |
| Reasoning regression check (thinking mode) | math500_think (128-item slice) | accuracy | 0,3203 |
| Reasoning regression check (thinking mode) | vox_think (128-item slice) | accuracy | 0,2422 |

Datos adicionales de la model card: de los 52 items del banco, el adaptador "fixes 14 and breaks 3". El modelo base falla en humaneval_vox_046_count_primes_up_to y page_index, mientras que el adaptador los resuelve; en cambio, el adaptador introduce errores de tipo en humaneval_vox_042_reverse_list, donde el base pasaba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; la model card indica que no se ha medido una cifra de memoria de servicio para el 0.6B. Por el tamano del base (0,6B), es plausible ejecutarlo en CPU o en GPUs de gama baja, pero no hay cifras publicadas.
- Pico de memoria de entrenamiento medido: 19443 MiB (peak_source: run_summary).
- GPU recomendadas: no especificadas en la informacion disponible; el modelo esta orientado explicitamente a "machines with very little memory, including CPU-only boxes".
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base, aunque no se confirma con cifras oficiales.
- Opciones de despliegue: la model card no detalla backends; se menciona la libreria "vox" y el ecosistema Vox Mens (index, playground, eval suite). No se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vox-mens-qwen3-0.6b | 0,6B | no disponible | pass@1 0,3269 en Vox held-out bench (52 items) | apache-2.0 | Hugging Face (legacy, superseded) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | falla ejemplos que el adaptador corrige; pasa reverse_list | apache-2.0 | Hugging Face |
| Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B) | 0,8B-27B | no disponible | no disponible | no disponible | Hugging Face (linea vigente) |

La comparativa con alternativas de la misma categoria fuera del ecosistema Vox no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "superseded": la model card recomienda usar la linea Vox Mens Qwen3.5 / Qwen3.8 en lugar de este adaptador, que se conserva solo por compatibilidad y fallback.
- Especializacion estrecha: esta entrenado para Vox y su uso fuera de ese lenguaje no esta documentado; el rendimiento en codigo general no se reporta.
- Solo ingles: el campo language declara unicamente "en".
- Riesgo de regresion: el adaptador rompe 3 de los 52 items del banco, incluido un caso de errores de tipo (reverse_list), por lo que puede degradar codigo que el base resolvia.
- Benchmarks no verificados: todos los resultados de la model-index tienen "verified": false y proceden del propio autor.
- Datos de entrenamiento incompletos: no se publican tokens, composicion del dataset ni detalles de alineacion (RLHF/DPO).
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de 0,6B, la fiabilidad en tareas largas o multi-paso es limitada, y la propia model card aconseja subir de tamano cuando "loses the thread of a multi-step task".
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe respetarse.
- Formato legacy: el repo contiene un adaptador de 0,1 GB, no un checkpoint standalone en safetensors; para pesos actuales hay que acudir al indice de Vox Mens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Indice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Referencia de modelos Vox Mens: https://voxlang.org/reference/mens-models/
