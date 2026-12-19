# infosave/Hy4-flash-Fast-Code-cmf

## Resumen

Hy4-flash-Fast-Code-cmf es una version podada y cuantizada del modelo MoE tencent/Hy4-flash, publicada por el usuario infosave. El autor reduce el modelo original de 512 expertos enrutados por capa a 256, conservando intacto el router y los sesgos de seleccion, y empaqueta el resultado en archivos CMF para cortiq, un motor de inferencia escrito en Rust sin Python ni frameworks de ML. El objetivo es claro: hacer que un modelo MoE de gran tamano pueda ejecutarse con velocidad util en tarjetas de 12 a 24 GB de VRAM, sacrificando una fraccion pequena de calidad.

La ficha se centra en el uso para generacion de codigo: el autor informa de un pass@1 de 92,7 % en HumanEval para la variante q4 (frente a 93,9 % del modelo completo) y una perplexity de 9,63 en codigo nuevo (frente a 8,42). Con 108,8 GB de archivo de pesos, el modelo no cabe en una GPU de consumo, pero la estrategia de tiers en memoria permite mantener en la tarjeta los expertos calientes y residenciar el resto en RAM, alcanzando 32,6 tok/s con un limite de 12 GB en una RTX PRO 6000.

Es relevante ahora porque demuestra una via practica de despliegue de MoE grandes sin depender de stacks Python, y porque el metodo de poda (seleccion por energia en lugar de por frecuencia de uso) esta documentado con datos comparativos. La informacion disponible sobre arquitectura base, contexto y datos de entrenamiento es limitada: el modelo card no los detalla y solo se refiere al modelo base tencent/Hy4-flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de tencent/Hy4-flash); 512 expertos enrutados por capa en el modelo base, 256 tras la poda; router de 16 expertos activos por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el router selecciona 16 de 512 expertos en el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (4 bits en expertos enrutados y en proyecciones de atencion, experto compartido y latentes en la variante q4); variante con tronco a 8 bits; cabeza de salida a 8 bits |
| Idiomas soportados | en, ru, zh |
| Licencia | tencent-hy-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | CMF (formato propio de cortiq); tamano del repo 220,5 GB |

## Arquitectura y entrenamiento

El modelo es una version podada del MoE tencent/Hy4-flash. Cada capa del modelo base contiene 512 expertos enrutados de los que el router selecciona 16 por token. La poda elimina 256 expertos por capa, seleccionados por energia: para cada experto se calcula la suma de (peso multiplicado por la norma de su salida) al cuadrado sobre un conjunto de calibracion de 89 677 tokens (32 768 de codigo Python de Magicoder, una tarea larga de programacion en three.js con respuestas del modelo completo y respuestas del propio modelo podado). Con ese criterio se conservan los 256 expertos de mayor energia, lo que deja un 5,4 % de la salida enrutada de cada capa sin cubrir, frente al 8,6 % que dejaria seleccionar los 256 expertos mas elegidos por frecuencia.

La innovacion tecnica clave es que el router se mantiene integro con los pesos y sesgos del modelo completo: si el router elige un experto eliminado, esa seleccion no aporta nada y las selecciones restantes conservan sus pesos, en lugar de renormalizar sobre los expertos supervivientes. El autor justifica esta decision con datos: los expertos de Hy4-flash no se sustituyen bien entre si, y una poda convencional empeora la perplexity en codigo nuevo de 8,97 a 9,75. Ademas, la variante q4 cuantiza a 4 bits la atencion, el experto compartido y las proyecciones latentes, mientras que la variante base las mantiene a 8 bits; ambas conservan la cabeza de salida a 8 bits, el router, las tablas Engram y las hyper-connections tal como se publicaron. No se dispone de informacion sobre el entrenamiento original de Hy4-flash (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y codigo, con enfasis en codigo (Python, Rust y JavaScript segun los conjuntos de evaluacion del autor).
- Razonamiento con modo de pensamiento desactivable mediante la bandera `--no-think` en cortiq (etiquetas think en el modelo base).
- Ejecucion de tareas de programacion de formato largo: el autor evalua la generacion de una pagina HTML interactiva con three.js de 6 400 a 8 900 tokens.
- Multilingue en ingles, ruso y chino.
- Inferencia con decodificacion greedy documentada; no se mencionan tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Autocompletado y generacion de codigo en IDE o CLI: el modelo alcanza 92,7 % de pass@1 en HumanEval y puede servirse con `cortiq serve` para integrarse en flujos de desarrollo locales con GPU de 12 a 24 GB.
- Generacion de funciones Rust y Python en pipelines de CI: el autor valida con perplexity sobre codigo Rust (4,43 en la variante q4) y HumanEval, lo que permite usarlo como generador de parches o tests en entornos con GPU limitada.
- Prototipado de paginas web interactivas: la evaluacion de una pagina three.js de miles de tokens muestra que puede producir artefactos HTML/JS completos, util para demos y prototipos con revision humana.
- Despliegue en servidores sin Python: al ejecutarse con cortiq (Rust, CUDA 12.x en tiempo de ejecucion), encaja en entornos donde no se quiere mantener un stack de ML en Python.
- Investigacion sobre poda de MoE: el modelo y su metodo documentado sirven como referencia reproducible para estudiar seleccion de expertos por energia frente a frecuencia.
- Inferencia en estaciones de trabajo con 16-24 GB de VRAM: con el tier de RAM para expertos enrutados, se obtienen 39,8 tok/s (16 GB) y 49,5 tok/s (24 GB) en una RTX PRO 6000, adecuado para uso interactivo individual.
- Evaluacion comparativa de cuantizacion: las dos variantes (tronco 4 bits y 8 bits) permiten medir el compromiso entre velocidad y calidad en codigo.

## Benchmarks y rendimiento

| Modelo | Perplexity codigo nuevo | Perplexity Rust | HumanEval pass@1 |
|---|---:|---:|---:|
| hy4-flash-fast-code-q4.cmf | 9,63 | 4,43 | 92,7 % |
| hy4-flash-fast-code.cmf | 8,97 | 4,22 | 93,3 % |
| Poda simple de los mismos 256 expertos | 9,75 | 4,31 | no disponible |
| q4tp completo (512 expertos) | 8,42 | 3,92 | 93,9 % |

Perplexity medida en ventanas de 512 tokens sobre el grafo de prompt de la tarjeta: 16 ventanas de codigo escrito despues del lanzamiento del modelo y 8 de codigo Rust. HumanEval: 164 problemas via `cortiq serve`, greedy, sin modo de pensamiento.

Rendimiento en RTX PRO 6000 Blackwell (96 GB), 48 nucleos de CPU, 176 GB de RAM, backend CUDA, `cortiq run --greedy --no-think`, 256 tokens tras un prompt de 1 000 tokens de WikiText-2:

| Limite de VRAM | hy4-flash-fast-code-q4.cmf (cortiq 0.9.8) | Modelo completo (cortiq 0.9.7) |
|---:|---:|---:|
| 96 GB (completo) | 67,4 tok/s | 48,0 tok/s |
| 24 GB | 49,5 tok/s | 11,9 tok/s |
| 16 GB | 39,8 tok/s | 8,9 tok/s |
| 12 GB | 32,6 tok/s | no disponible |

En tareas largas de codigo (pagina three.js de 6 400-8 900 tokens), la variante de 8 bits produjo 2 paginas funcionales de 4 ejecuciones, frente a 6 de 6 del modelo completo.

## Requisitos de hardware

- VRAM: el archivo q4 ocupa 108,8 GB y el de tronco 8 bits 111,7 GB; no cabe completo en GPU de consumo. Con `CMF_GPU_VRAM_MB` se limita la tarjeta y los expertos enrutados se residencian en RAM (tier de host), manteniendo en GPU los expertos calientes; las tablas Engram se leen de la cache de paginas.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) es la plataforma de referencia del autor; con 24, 16 y 12 GB se obtienen 49,5, 39,8 y 32,6 tok/s respectivamente. No se publican datos para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo puede ejecutarse con 12-24 GB de VRAM siempre que el host tenga RAM suficiente para el tier de expertos (el autor uso 176 GB de RAM en su banco de pruebas).
- Despliegue: cortiq 0.9.8 o superior compilado con `--features cuda` (requiere libnvrtc y libcublas de CUDA 12.x en tiempo de ejecucion, no el toolkit en compilacion). Vulkan, DX12 y Metal leen los archivos en host y son lentos segun el autor. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 67,4 tok/s con 96 GB; 49,5 con 24 GB; 39,8 con 16 GB; 32,6 con 12 GB (RTX PRO 6000, greedy, sin modo de pensamiento, 256 tokens generados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy4-flash-fast-code-q4.cmf (este) | no disponible (MoE, 256 expertos/capa) | no disponible | HumanEval 92,7 %; ppl codigo 9,63 | tencent-hy-license | Hugging Face, formato CMF |
| hy4-flash-fast-code.cmf | no disponible (MoE, 256 expertos/capa) | no disponible | HumanEval 93,3 %; ppl codigo 8,97 | tencent-hy-license | Hugging Face, formato CMF |
| tencent/Hy4-flash (q4tp completo) | no disponible (MoE, 512 expertos/capa) | no disponible | HumanEval 93,9 %; ppl codigo 8,42 | tencent-hy-license | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La poda elimina el 5,4 % de la salida enrutada de cada capa en tokens de validacion; la perplexity en codigo nuevo empeora de 8,42 a 9,63 (variante q4) y la tasa de exito en tareas largas de codigo baja de 6/6 a 2/4 en la variante de 8 bits.
- El modelo solo declara soporte para ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- Requiere el motor cortiq (Rust) y archivos CMF; no hay conversion a GGUF ni soporte documentado en vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El backend CUDA es el unico con rendimiento documentado; Vulkan, DX12 y Metal leen los pesos en host y son lentos.
- El despliegue en GPU de menos de 108,8 GB depende de la RAM del host y de la cache de paginas para los expertos enrutados y las tablas Engram; no se documentan requisitos minimos de RAM.
- La licencia tencent-hy-license (etiquetada como "other") no detalla en la informacion disponible las restricciones de uso comercial; debe revisarse el archivo LICENSE antes de produccion.
- El modelo card no documenta sesgos, riesgo de alucinacion ni longitud de contexto; no hay datos de seguridad o evaluaciones de robustez.
- El repositorio tiene 627 descargas y 1 like, y el autor es un usuario individual (infosave), no Tencent; la variante no esta respaldada oficialmente por el desarrollador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Hy4-flash-Fast-Code-cmf
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio CMF: https://github.com/infosave2007/cmf
- Paquete cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Imagen de ejemplo (pagina acuario en three.js): https://huggingface.co/infosave/Hy4-flash-Fast-Code-cmf/resolve/main/assets/aquarium_fast_code.png
