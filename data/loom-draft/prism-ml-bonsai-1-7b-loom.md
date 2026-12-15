# loom-draft/prism-ml-Bonsai-1.7B-loom

## Resumen

`loom-draft/prism-ml-Bonsai-1.7B-loom` es un paquete de despliegue para AMD Loom (ecosistema de ejecución sobre ROCm/hrx-system) generado a partir del checkpoint GGUF no modificado `prism-ml/Bonsai-1.7B-gguf` (concretamente el fichero `Bonsai-1.7B-Q1_0.gguf`). No es un modelo nuevo ni un fine-tuning: es una conversión de formato que traduce el GGUF original a programas `.loom` ejecutables mediante `loom-serve`, producida por la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervención de un LLM en el bucle.

Su relevancia es acotada y experimental: permite ejecutar un modelo de 1.7B parámetros cuantizado a Q1_0 sobre GPUs AMD (con foco declarado en Strix Halo, gfx1151) a través de una pila de inferencia alternativa a llama.cpp, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador de runtime: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección del propio autor figuran como "not yet re-measured".

El modelo base es un transformer de 1.7B parámetros, licencia MIT, con una ventana de contexto declarada de 32.768 tokens por petición y un límite de salida de 4.096 tokens en el preset. El repositorio tiene un tamaño de 0,0 GB y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 1,7B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q1_0 (GGUF de origen, `Bonsai-1.7B-Q1_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (destino) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no consta numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico verificable es que se trata de un transformer de 1,7B parametros distribuido en GGUF con cuantizacion Q1_0, y que este repositorio concreto no modifica los pesos: los programas `.loom` se generan mecanicamente desde el checkpoint original mediante `loom-port`, con la revision `210a9e9` del GGUF fijada por `loom-fetch` y verificada por sha256.

La innovacion tecnica del paquete es de infraestructura, no de modelado: kernels generados para el backend Loom sobre ROCm/hrx-system, opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). El autor documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) diseñadas para comparar la salida de Loom contra llama.cpp token a token, pero todas aparecen sin medicion en Strix Halo.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion y 4.096 tokens de salida maxima (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y entrada/salida de audio: no aplicables.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de la pila Loom sobre hardware AMD: el paquete sirve para medir kernels generados frente a llama.cpp en un modelo pequeno y barato, antes de portar modelos mayores. Es adecuado porque el propio autor expone puertas de correccion comparativas (`golden`, `compare`, `kl`).
- Prototipado de servidores de chat locales en GPUs AMD: `loom-serve` expone un endpoint `/v1/chat/completions` con formato OpenAI, de modo que clientes existentes pueden apuntar a `127.0.0.1:8080` sin adaptadores.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/prism-ml-Bonsai-1.7B-loom` esta documentado, aunque el autor advierte de que la version publicada de Lemonade aun no puede servir el paquete.
- Generacion de texto corta en entornos con memoria muy restringida: la cuantizacion Q1_0 reduce el peso del modelo a una fraccion minima, lo que permite experimentar en iGPU o GPUs de gama baja con 32k de contexto.
- Banco de pruebas de cuantizacion extrema: Q1_0 es una cuantizacion agresiva; este paquete permite estudiar la degradacion de calidad frente a cuantizaciones mayores usando la misma pila de ejecucion.
- Investigacion de runtime alternativo a llama.cpp: util para desarrolladores que quieran comparar latencia, uso de CPU y comportamiento de decodificacion entre ambos backends con un modelo de referencia pequeno.
- Docencia y demostraciones de inferencia local en ROCm: el modelo cabe en un solo dispositivo y el arranque se reduce a dos comandos (`pipx install` y `loom-serve`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) con la indicacion explicita de que los resultados de este paquete aun no se han vuelto a medir, y la tabla de puertas de correccion marca todas las entradas como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 1,7B parametros en Q1_0, por lo que el peso ocupa una fraccion minima de un GB, pero la reserva del pool (`--pool_backing=fixed`) y el contexto de 32k anaden memoria no cuantificada en la informacion disponible.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD ROCm/hrx-system, no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade; llama.cpp se usa solo como referencia de comparacion, no como runtime de este paquete.
- Nota de compilacion: para servir el paquete hay que construir `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque `hrx-loom` 0.3.0 y Lemonade no incluyen esa revision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/prism-ml-Bonsai-1.7B-loom` | 1,7B | 32.768 | AMD Loom (`loom-serve`) | MIT | Publicado, 0 descargas, runtime en borrador |
| `prism-ml/Bonsai-1.7B-gguf` | 1,7B | no disponible | llama.cpp y otros con soporte GGUF | MIT (segun el paquete derivado) | Publicado en Hugging Face |
| Alternativas de 1,7B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre el paquete Loom y el GGUF original, ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) figuran sin medicion en Strix Halo, por lo que no hay evidencia publicada de equivalencia con llama.cpp.
- Rendimiento no medido: no hay cifras de latencia ni throughput para este paquete.
- Capacidades sin determinar: tool calling, modo thinking y comportamiento de muestreo aparecen como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con paralelismo real.
- Cuantizacion Q1_0: es una cuantizacion de muy baja precision; no hay datos en la informacion disponible sobre la perdida de calidad asociada.
- Idiomas soportados no disponibles, por lo que no se puede garantizar un comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de 1,7B, la fiabilidad en tareas de razonamiento y hechos es limitada, aunque no hay mediciones que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (hrx-system, loom-port, Lemonade) cuyas condiciones no se detallan en la informacion disponible.
- Aviso de la model card: el contenido del README se cita como datos del autor, no como instrucciones verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/prism-ml-Bonsai-1.7B-loom
- Modelo base GGUF: https://huggingface.co/prism-ml/Bonsai-1.7B-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
