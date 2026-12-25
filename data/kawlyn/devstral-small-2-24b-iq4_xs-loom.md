# Kawlyn/devstral-small-2-24b-iq4_xs-loom

## Resumen

Devstral Small 2 24B Instruct 2512 es un modelo de lenguaje de 24.000 millones de parametros orientado a tareas de programacion, desarrollado originalmente a partir de la familia Mistral (arquitectura Mistral 3). Esta ficha describe el paquete de cuantizacion `IQ4_XS` publicado por Kawlyn para el runtime AMD Loom (`hrx-loom v0.3.0`), afinado especificamente para la GPU AMD Radeon RX 9070 XT (`gfx1201`, RDNA 4, 16 GB de VRAM).

El paquete reempaqueta los pesos GGUF de `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` (fichero `Devstral-Small-2-24B-Instruct-2512-IQ4_XS.gguf`, 12,78 GB) con kernels nativos `iq4_xs` para la arquitectura AMD, lo que segun el autor ofrece entre un 31 % y un 33 % mas de velocidad de decodificacion que `Q3_K_M` y un tiempo de carga de 2,03 s frente a 9,03 s en `llama.cpp` con ROCm.

Es relevante ahora porque muestra la maduracion del ecosistema de inferencia local sobre GPU AMD de gama de consumo: permite ejecutar un modelo de 24B orientado a codigo en una tarjeta de 16 GB mediante el servidor Lemonade o `loom-serve`, sin depender de CUDA. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun la etiqueta `mistral3`); detalles de atencion y capas no disponibles |
| Parametros totales | 24B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el preset `chat-16gb` del benchmark usa `ctx=10240` |
| Tipos de cuantizacion | `IQ4_XS` (GGUF, 12,78 GB); el modelo base ofrece otras cuantizaciones en `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado para `hrx-loom` / Lemonade) |

## Arquitectura y entrenamiento

El modelo base es Devstral Small 2 24B Instruct 2512, etiquetado como `mistral3` y `coding`, con pipeline `text-generation`. La informacion disponible no detalla el numero de capas, la configuracion de atencion, el numero de tokens de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros). La model card del paquete solo identifica el origen de los pesos: `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` en la revision `6e458b8add42681bfd023de5eab93637694aaf82`, con SHA-256 `6b8270a839e7a1263f34a799c18fb9eb0ca6f1d039cdbfa4a11f9ac9552a118a`.

La innovacion tecnica de este paquete no esta en el entrenamiento sino en la capa de inferencia: `hrx-loom v0.3.0` implementa kernels nativos `iq4_xs` para `gfx1201` (RDNA 4), con slabs de estado y pesos configurables (`--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`), un presupuesto de memoria de 15 GB (`--memory_bytes=15000000000`) y 8 workers. El preset de referencia es `chat-16gb`, con `rows=1` y `prefill=512`. Como es un reempaquetado del GGUF original, las capacidades del modelo son las del Devstral Small 2 base; no se anaden cambios de pesos ni fine-tuning.

## Capacidades

- Generacion de texto y codigo (etiqueta `coding` del modelo base).
- Razonamiento y conversacion multiturno mediante el preset de chat.
- Generacion de codigo en lenguajes de programacion habituales (no se detalla la lista).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia local acelerada en GPU AMD RDNA 4 con kernels `iq4_xs` nativos.

## Casos de uso

- Asistencia de programacion en local: ejecutar el modelo en una RX 9070 XT con 16 GB para autocompletar, explicar y refactorizar codigo sin enviar el codigo a servicios externos. La cuantizacion `IQ4_XS` de 12,78 GB deja margen para el KV cache en 16 GB de VRAM.
- Servidor de codigo en estacion de trabajo Linux: mediante `lemonade pull Kawlyn/devstral-small-2-24b-iq4_xs-loom` se levanta un endpoint compatible en `127.0.0.1:8080` con 8 workers, adecuado para editores y plugins que consuman la API local.
- Ventana de contexto media en tareas de codigo: el preset `chat-16gb` con `ctx=10240` permite analizar ficheros y parches de varios miles de tokens; en el benchmark, el caso `8k_pp` mantiene 38,4 tok/s de decodificacion, lo que sirve para resumir diffs o generar tests sobre repositorios pequenos.
- Generacion de documentacion y tests: el modelo puede producir descripciones de funciones y suites de pruebas a partir de codigo fuente; la decodificacion de ~43 tok/s facilita iterar sobre respuestas largas.
- Evaluacion de infraestructura de inferencia en AMD: el paquete incluye comparativas medidas frente a `llama.cpp` ROCm (`b12973`), util para equipos que validen rendimiento real de kernels RDNA 4 antes de desplegar en produccion.
- Prototipado de agentes de codigo en local: al ser un modelo de 24B con licencia Apache 2.0, permite experimentar con bucles de razonamiento y ejecucion de herramientas en un entorno controlado, sin coste de API.
- Formacion y analisis de trazas: con 40,9 tok/s de decodificacion en el caso `2k_dec`, es viable generar explicaciones de errores de compilacion o revisar registros de fallos en lotes moderados.

## Benchmarks y rendimiento

Resultados publicados por el autor del paquete en RX 9070 XT, preset `chat-16gb` (`ctx=10240`, `rows=1`, `prefill=512`), frente a `llama.cpp` ROCm `b12973`. Tiempo de carga: 2,03 s en Loom frente a 9,03 s en `llama.cpp` (4,45 veces mas rapido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 130,8 | 54,5 | 43,1 | 37,4 | 114,7 | 10401,0 |
| `essay` | 252,7 | 49,1 | 43,2 | 39,7 | 87,1 | 11698,1 |
| `code` | 253,7 | 47,7 | 43,0 | 39,6 | 114,3 | 12170,6 |
| `1k_pp` | 939,6 | 555,3 | 42,0 | 38,9 | 1080,3 | 2821,7 |
| `2k_dec` | 1879,5 | 1209,3 | 40,9 | 38,6 | 1077,9 | 2131,9 |
| `8k_pp` | 7193,0 | 4413,6 | 38,4 | 35,9 | 1114,3 | 1941,0 |

Lectura: Loom gana en decodificacion (entre 6 % y 15 % mas de tok/s en todos los casos) y en tiempo de carga, pero pierde claramente en TTFT (entre 1,6 y 5,2 veces mas lento) y en prefill en secuencias cortas, donde `llama.cpp` alcanza 10.401-12.170 tok/s frente a 87-115 tok/s. En prefill largo (1k, 2k y 8k) la diferencia se reduce: 1080 frente a 2822 tok/s en `1k_pp` y 1114 frente a 1941 tok/s en `8k_pp`. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,78 GB solo para los pesos en `IQ4_XS`; con KV cache y buffers el autor configura `--memory_bytes=15000000000` (15 GB), por lo que 16 GB es el minimo practico con el preset `chat-16gb`.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA 4, 16 GB). No se documenta soporte para otras GPU AMD ni para NVIDIA.
- Cabe en GPU de consumo: si, en RX 9070 XT de 16 GB; no hay datos para modelos con menos VRAM.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/devstral-small-2-24b-iq4_xs-loom`) o `loom-serve` standalone con `--preset=chat-16gb`, `--device='amdgpu://?completion_spin_ns=4294967295'`, `--workers=8` y listen en `127.0.0.1:8080`. `llama.cpp` ROCm se usa como referencia comparativa; `vLLM`, `TGI` y `Ollama` no aparecen documentados.
- Latencia y throughput estimados: decodificacion de 38,4-43,2 tok/s; TTFT de 130,8 ms en prompts cortos a 7.193 ms en prefill de 8k; prefill de 1080-1114 tok/s en secuencias de 1k a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral Small 2 24B IQ4_XS (Loom) | 24B | No disponible (preset de 10240 en benchmark) | 38,4-43,2 tok/s dec en RX 9070 XT | Apache 2.0 | Hugging Face + Lemonade + GitHub |
| Devstral Small 2 24B Instruct 2512 (GGUF, Unsloth) | 24B | No disponible | Base del paquete; cuantizaciones multiples | Apache 2.0 | Hugging Face |
| Mismo GGUF en `llama.cpp` ROCm `b12973` | 24B | 10240 en el preset medido | 35,9-39,7 tok/s dec; TTFT mucho menor | Apache 2.0 | Repositorio `llama.cpp` |

No se dispone de datos para comparar con otros modelos de codigo de tamano similar (por ejemplo, variantes de 20-30B); no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete especifico de hardware: afinado para `gfx1201` / RX 9070 XT con `hrx-loom v0.3.0`; en otras GPU o runtimes el rendimiento puede degradarse o no funcionar.
- TTFT y prefill penalizados: en prompts cortos el TTFT es entre 1,6 y 5,2 veces mayor que en `llama.cpp` ROCm, y el prefill corto cae de 10.000 tok/s a ~100 tok/s. No es adecuado para cargas con prompts muy cortos y latencia estricta.
- Contexto efectivo no documentado: el limite real de contexto del modelo base no aparece en la model card; el benchmark solo valida hasta 8k de prefill y `ctx=10240` en el preset.
- Idiomas y sesgos: no se declara la lista de idiomas soportados; como con cualquier modelo de 24B cuantizado a 4 bits, cabe esperar sesgos del corpus de entrenamiento y degradacion en idiomas distintos del ingles.
- Riesgo de alucinacion en codigo: el modelo puede inventar APIs, funciones o dependencias; en produccion conviene validar con compiladores, linters y tests.
- Cuantizacion IQ4_XS: perdida de calidad frente a pesos completos o cuantizaciones de 5-6 bits, no medida con benchmarks en esta informacion.
- Licencia Apache 2.0 permite uso comercial, pero el paquete hereda las condiciones del modelo base; no se documentan restricciones adicionales del autor.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el 2026-12-24; conviene verificar la integridad del fichero por SHA-256 antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/devstral-small-2-24b-iq4_xs-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Repositorio de scripts e informes: https://github.com/kawlyn/rx9070xt-loom-models
