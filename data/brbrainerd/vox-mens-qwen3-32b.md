# brbrainerd/vox-mens-qwen3-32b

## Resumen

Vox MENS Qwen3-32B es un adaptador QLoRA de tipo "spoke" que especializa el modelo base Qwen3-32B de Alibaba en la generacion de codigo del lenguaje de programacion Vox (vox-lang). Lo desarrolla el proyecto brbrainerd dentro de la iniciativa Vox Mens, un sistema de adaptadores por tamano ("rungs") que van desde modelos pequenos hasta este escalon de 32B, pensado para estaciones de trabajo unificadas de alta memoria y GPUs de estudio. El adaptador se publica con licencia Apache 2.0 y hereda la arquitectura del Qwen3-32B original.

El modelo resuelve un problema muy concreto: el Qwen3-32B base no genera codigo Vox sintacticamente valido ni semanticamente correcto, mientras que este adaptador corrige parte de esos fallos. Segun la model card, de los 52 items del benchmark held-out el adaptador arregla 14 y rompe 1, con un pass@1 de 0,3462 en generacion de codigo en modo no-thinking. Es, por tanto, un modelo de nicho orientado a desarrolladores que trabajan con Vox, no un modelo de proposito general.

Es relevante ahora por dos motivos. Primero, la model card lo marca explicitamente como "superseded": ha sido reemplazado por la linea Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B), y se conserva solo por compatibilidad hacia atras. Segundo, sirve como caso de estudio de como un adaptador pequeno sobre un modelo grande mejora sustancialmente una tarea de dominio estrecho, manteniendo las capacidades de razonamiento del modelo base en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B) con adaptador QLoRA |
| Parametros totales | 32B (modelo base); el adaptador QLoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA (entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador (libreria vox); tamano de repo 2,2 GB; safetensors no confirmado para este checkpoint |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre Qwen3-32B, un transformer decoder-only de 32 mil millones de parametros. El adaptador se entrena con la libreria "vox" y se distribuye como un "spoke" dentro de la arquitectura hub-and-spoke de Vox Mens: un modelo base compartido y adaptadores especializados por lenguaje o tarea. El entrenamiento se realizo sobre un corpus verificado de Vox (vox-mens-data-vox-lang) y se valido contra un banco de evaluacion especifico (vox-mens-eval-vox-lang-bench).

La innovacion principal no esta en la arquitectura, sino en el metodo de evaluacion y en el concepto de "gate": el adaptador solo se publica si supera una puerta de calidad (tag "gate-passed"), y la model card reporta tanto los items que arregla como los que rompe respecto al base. El pico de memoria de entrenamiento medido para este escalon es de 101.635 MiB (unos 99,3 GiB), lo que da una idea del hardware necesario para reproducir el entrenamiento. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de codigo en el lenguaje Vox (vox-lang): funciones, tests, componentes de UI y logica de control.
- Razonamiento en modo thinking: mantiene capacidades de matematicas y razonamiento del Qwen3-32B base.
- Generacion de tests con anotaciones `@test` y aserciones.
- Generacion de componentes de interfaz (`component`, `view`, `heading`).
- Soporte de tipos del lenguaje Vox: `int`, `list[int]`, `Result[Unit]`, `len()`, operador `is`.
- Capacidades multilingues: limitadas al ingles segun la metadata (language: en).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades especiales: modo thinking y modo no-thinking (el benchmark de codigo usa no-thinking; los de razonamiento usan thinking).

## Casos de uso

- Generacion de codigo Vox en produccion: el adaptador transforma descripciones en lenguaje natural en programas Vox validos, como demuestra el ejemplo de busqueda binaria, util para equipos que adopten vox-lang y necesiten acelerar el desarrollo.
- Generacion de tests automatizados: a partir de una descripcion, produce funciones `@test` con aserciones correctas (ejemplo `test_smoke`), adecuado para pipelines de CI que requieran cobertura de tests en Vox.
- Refactorizacion arquitectonica multi-archivo: segun la model card, este escalon de 32B esta dimensionado para "razonamiento profundo entre archivos" y refactorizaciones arquitectonicas, por lo que encaja en tareas de reestructuracion de bases de codigo Vox grandes.
- Sintesis multi-modulo: la model card indica que maneja "sintesis multi-modulo Vox sin cluster", util para generar modulos completos de una aplicacion Vox.
- Generacion de componentes de interfaz: el ejemplo `page_index` muestra que puede producir componentes con titulo y estructura de vista, aplicable a la generacion de pantallas en frameworks Vox.
- Razonamiento matematico en modo thinking: con un 94,53 % en gsm8k_think y 50 % en math500_think, sirve para tareas de calculo y verificacion dentro de flujos de desarrollo que requieran razonamiento paso a paso.
- Fallback y compatibilidad: al estar marcado como "superseded", su uso principal actual es como respaldo en sistemas que ya integraban este adaptador y aun no han migrado a la linea Qwen3.5/3.8.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,3462 |
| gsm8k_think (128 items) | accuracy | 0,9453 |
| math500_think (128 items) | accuracy | 0,5000 |
| vox_think (128 items) | accuracy | 0,9688 |

Ademas, la model card reporta que de los 52 items del held-out bench el adaptador arregla 14 y rompe 1 respecto al Qwen3-32B base. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-32B en FP16 requiere aproximadamente 64 GB, y en cuantizacion de 4 bits en torno a 18-20 GB (estimacion estandar para 32B, no confirmada en la informacion).
- Memoria de entrenamiento medida: 101.635 MiB (unos 99,3 GiB) de pico, segun `run_summary` de la model card.
- GPU recomendadas: la model card menciona "high-memory unified workstations and studio GPUs"; para el base en FP16 se necesitan A100 80GB o H100; en 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en consumer GPU: probablemente en RTX 4090/3090 solo con cuantizacion agresiva del base; no confirmado.
- Opciones de despliegue: la libreria es "vox" (propietaria del proyecto); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vox-mens-qwen3-32b | 32B (adaptador) | no disponible | pass@1 0,3462 en Vox held-out | apache-2.0 | Hugging Face (superseded) |
| Qwen3-32B (base) | 32B | no disponible | falla en Vox (no parsea / errores de tipo) | apache-2.0 | Hugging Face |
| Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B) | 0,8B-27B | no disponible | no disponible | no disponible | Hugging Face (linea actual) |

La comparativa mas directa es con el propio Qwen3-32B base: el adaptador mejora la generacion de codigo Vox (14 items arreglados frente a 1 roto) pero no es un modelo de proposito general competitivo. Frente a la linea sucesora Qwen3.5/3.8, este checkpoint queda obsoleto por diseno.

## Limitaciones y advertencias

- Modelo marcado como "superseded": el autor recomienda migrar a la linea Vox Mens Qwen3.5 / Qwen3.8; este adaptador solo se mantiene por compatibilidad.
- Pass@1 de solo 0,3462 en generacion de codigo Vox: mas de la mitad de los items del held-out bench no se resuelven correctamente.
- Rompe 1 de los 52 items que el base resolvia, por lo que la sustitucion no es monotona.
- Idiomas: solo ingles segun la metadata; no se garantiza soporte de castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no cuantificado para este adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-32B tiene sus propios terminos que deben respetarse.
- Dependencia de la libreria "vox": el adaptador no es un checkpoint safetensors + PEFT estandar (la model card remite a la linea sucesora para esos formatos), lo que puede complicar el despliegue en stacks convencionales.
- Resultados de benchmarks no verificados (`verified: false`): deben tomarse como declaraciones del autor.
- Longitud de contexto no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-32b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Indice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Referencia de modelos Vox Mens: https://voxlang.org/reference/mens-models/
- Documentacion del lenguaje Vox: https://voxlang.org/
