# local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare

## Resumen

Inkling-2-Mini Jetson Nano Flare es un runtime empaquetado y cuantizado del modelo multimodal `thinkingmachines/Inkling-2-Mini`, preparado por `local-inference-lab` para ejecutarse nativamente en NVIDIA Jetson Orin (arquitectura `SM87` / `ga10b`). No es un modelo nuevo, sino una distribucion lista para servir que combina pesos preempaquetados, kernels CUDA compilados para SM87 y grafos CUDA capturados, todo servido desde Rust directamente sobre la API del driver CUDA (`libcuda.so.1`), sin interprete de Python, PyTorch, `libcudart` ni compilacion en tiempo de ejecucion.

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) con bucles ("looped transformer"): 24 capas fisicas que ejecutan 48 visitas logicas, 128 expertos enrutados con top-8 por token, atencion hibrida (ventana deslizante local de 1.024 tokens y atencion global) y un vocabulario de 200.058 tokens. Incluye ademas una torre de vision de 23 capas (ViT) y un borrador especulativo DSpark de 3 capas con cabecera de Markov recurrente de rango 256.

La relevancia de esta ficha esta en el objetivo de despliegue: cabe en una Jetson Orin Nano de 8 GB de memoria unificada con una huella fija de aproximadamente 6,37 GiB, algo que frameworks de servicio basados en Python (vLLM, SGLang, Transformers) no consiguen por el sobrecoste de sus propios runtimes. Los expertos MoE se han entrenado mediante destilacion con conciencia de cuantizacion (QAD) a ternario, no mediante cuantizacion post-entrenamiento, y el resto de componentes se empaqueta en Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (24 capas fisicas, 48 visitas logicas), atencion hibrida local/global, torre de vision ViT de 23 capas, borrador especulativo DSpark de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | 128 expertos enrutados con top-8 por token (numero absoluto de parametros activos no disponible) |
| Longitud de contexto | Ventana local de 1.024 tokens en 40 visitas locales y 8 visitas de atencion global; longitud maxima total no disponible |
| Tipos de cuantizacion | Expertos MoE ternarios `{-1, 0, +1}` en bloques de 128 pesos (`1,75` bits/peso, 28 bytes por bloque); proyecciones de atencion, embeddings, cabecera LM, borrador DSpark y torre de vision en Q4_0; cache KV global en INT4 grupo-16 para claves y FP8 E4M3 para valores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos preempaquetados propietarios del runtime Flare/Hyperflare (no GGUF, no safetensors estandar, no vLLM, no SGLang, no Transformers) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con bucles: las capas `0..5` se ejecutan una vez, las capas `6..17` se recorren en tres pasadas con compuertas de mensaje entre pasadas de rango 64, y las capas `18..23` se ejecutan una vez, sumando 48 visitas logicas sobre 24 capas fisicas. La mezcla de expertos cuenta con 128 expertos enrutados y top-8 por token. La atencion es hibrida: 40 visitas usan ventana deslizante local de 1.024 tokens y 8 visitas usan atencion global, ambas con sesgo de posicion relativa y convoluciones cortas de kernel 4. El vocabulario valido es de 200.058 tokens. La torre de vision es un ViT de 23 capas con parches nativos de 20x20 fusionados 2x2 en celdas de 40x40 tokens, y el borrador especulativo DSpark de 3 capas opera en bloque de 8 con cabecera de Markov recurrente de rango 256.

La innovacion principal esta en el proceso de cuantizacion: los expertos MoE ternarios se han obtenido mediante destilacion con conciencia de cuantizacion (QAD) contra el modelo profesor en precision completa, en lugar de cuantizacion post-entrenamiento. Los pesos de los expertos se entrenan en una base Walsh-Hadamard de 128 (`fwht_128`) y se almacenan en el formato binario `block_ptq1_0` de grupos de 128 pesos. El resto de componentes (proyecciones de atencion, embeddings, cabecera LM, borrador y vision) se cuantiza a Q4_0. La torre de vision reduce sus pesos de 607,03 MiB en BF16 a 174,34 MiB en Q4_0, con una similitud coseno media de aproximadamente 0,995 frente a la referencia BF16 en PyTorch.

## Capacidades

- Generacion de texto y razonamiento estructurado con bloques de pensamiento controlados mediante el parametro `reasoning_effort`.
- Comprension de imagenes: hasta 4.096 parches nativos (1.024 tokens de vision, por ejemplo 1280x1280, 1600x960 o 1920x840) y hasta 4 imagenes o 2.048 tokens de vision por peticion.
- Llamada a herramientas mediante `TML_JSON` con el renderizador y parser nativo `TMLv0`.
- Decodificacion especulativa DSpark con hasta 7 tokens borrador por ronda y anchos adaptativos 1, 2, 4 y 8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think gestionado por el runtime Helios.
- Servicio nativo en Rust sobre CUDA Driver API, sin Python ni PyTorch en tiempo de ejecucion.

## Casos de uso

- Inferencia multimodal en el borde: el modelo procesa imagenes y texto en una Jetson Orin Nano de 8 GB, adecuado para inspeccion visual en campo, robotica o dispositivos sin conectividad.
- Asistentes con razonamiento estructurado en dispositivos: el modo de pensamiento con `reasoning_effort` permite ajustar la profundidad de razonamiento segun la latencia disponible en el dispositivo.
- Automatizacion con llamada a herramientas: el soporte `TML_JSON` permite integrar el modelo en flujos que consultan APIs o ejecutan acciones, con el parser nativo del runtime.
- Procesamiento de documentos con imagen: la ventana de vision de hasta 1.024 tokens por imagen y 4 imagenes por peticion cubre capturas, formularios o fotografias de documentos.
- Despliegue en flotas de dispositivos Jetson: la huella fija de aproximadamente 6,37 GiB y los grafos CUDA capturados facilitan un servicio determinista y de arranque rapido en hardware embebido.
- Prototipado de agentes multi-paso en el borde: la decodificacion especulativa DSpark reduce el coste por token en tareas de varios pasos con contexto local de 1.024 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: huella fija de aproximadamente 6,37 GiB (6.427 MiB de pesos, 58 MiB de pool de captura de grafos CUDA, 19,8 MiB de E/S y 9,6 MiB descartables) antes del estado de continuacion y la cache KV.
- Memoria unificada: en Jetson Orin Nano de 8 GB hay 8.192 MiB totales y aproximadamente 7.654 MiB libres en la configuracion `jetson-orin-slim`.
- GPU objetivo: NVIDIA Jetson Orin (`SM87` / `ga10b`), una sola GPU (`tp1`). Tambien cabe en Jetson AGX Orin de 32 GB y 64 GB.
- GPU de consumo: no aplica; el runtime esta compilado exclusivamente para SM87 de Jetson Orin.
- Despliegue: exclusivamente mediante el runtime Flare/Hyperflare. No hay planes de soporte para GGUF, vLLM, SGLang ni Transformers.
- Kernels y grafos: 318 kernels en 156 modulos y 10 grafos capturados (`prefill128`, `vision4096`, `speculative1x{1,2,4,8}`, `resume1`, `init1`, `restore1`, `snapshot1`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Jetson Nano Flare | no disponible (MoE 128 expertos, top-8) | Local 1.024 + global | Apache 2.0 | Solo runtime Flare/Hyperflare en Jetson Orin SM87 | Cuantizacion ternaria QAD + Q4_0, vision y DSpark |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Pesos completos en Hugging Face | Modelo base en precision completa del que deriva esta distribucion |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona en NVIDIA Jetson Orin (`SM87` / `ga10b`); no es portable a GPUs de escritorio ni a otros aceleradores.
- No hay soporte previsto para GGUF, vLLM, SGLang ni Transformers, lo que limita la integracion con ecosistemas estandar.
- La cuantizacion ternaria de los expertos y Q4_0 del resto introduce perdida de precision; la similitud coseno de la vision es de aproximadamente 0,995 frente a BF16, pero no se documenta la degradacion en texto.
- La ventana de atencion local es de 1.024 tokens, lo que limita el contexto efectivo en tareas de contexto largo.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el runtime depende de componentes de NVIDIA (Hyperflare/Helios) cuyos terminos deben verificarse por separado.
- Es una vista previa experimental ("experimental preview"); no se recomienda para produccion sin validacion adicional.
- El estado de continuacion y la cache KV consumen memoria adicional sobre los 6,37 GiB fijos, lo que puede agotar los aproximadamente 7.654 MiB libres en Orin Nano de 8 GB con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de preparacion para Jetson: https://github.com/local-inference-lab/hyperflare-jetson-recipes
