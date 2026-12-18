# loom-draft/bartowski-google_gemma-4-E2B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-E2B-it-loom` es un paquete de despliegue en formato Loom (`.loom` programs y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF cuantizado `google_gemma-4-E2B-it-Q4_K_M.gguf` publicado por bartowski, que a su vez deriva del modelo instruct `google/gemma-4-E2B-it` de Google. No se trata de un modelo nuevo ni de un fine-tuning: el checkpoint subyacente se distribuye sin modificar y lo que anade este repositorio es el artefacto de ejecucion especifico para el runtime Loom de AMD (proyecto ROCm/hrx-system), orientado a GPUs AMD Strix Halo.

El modelo base es un Gemma 4 de la variante E2B en version instruct, es decir, un modelo de la familia Gemma 4 de Google con aproximadamente 2 mil millones de parametros efectivos segun la nomenclatura E2B, disenado para ejecucion en hardware de consumo y semi-profesional. La relevancia de este paquete concreto es de infraestructura: permite servir el GGUF Q4_K_M en el stack Loom con una API compatible con OpenAI (`/v1/chat/completions`) y con mejoras de rendimiento en decodificacion frente a llama.cpp ROCm en el mismo hardware, segun las mediciones publicadas por el autor.

El repositorio tiene un alcance muy acotado: 55 descargas, 0 likes, creado el 15 de diciembre de 2026 y actualizado el 17 de diciembre de 2026, con un tamano de repo de 0,0 GB en el momento de la consulta. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de Google; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B, sin cifra oficial en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (runtime Loom / ROCm hrx-system) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El paquete Loom es un artefacto de portabilidad generado automaticamente por `loom-port` (commit `c78994a957`) a partir del GGUF `google_gemma-4-E2B-it-Q4_K_M.gguf` de bartowski, sin bucle de LLM en la generacion ("the generator alone, no LLM in the loop"). El checkpoint subyacente se distribuye sin modificar.

El detalle tecnico relevante de este repositorio no es el modelo sino el runtime: los programas `.loom` se compilan contra ROCm/hrx-system (revision `4804a0259e`) con backports de runtime de loom-port. El autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas; hasta que una release de hrx-loom incluya esa revision, es necesario compilar `loom-serve` desde el mismo commit de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

No se documenta en la informacion disponible si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones. De hecho, la tabla de rendimiento indica explicitamente que la decodificacion especulativa no aplica (`n/a`) porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens configurada en el preset.
- Concurrencia limitada a 1 peticion simultanea en la configuracion publicada.
- Tool calling: estado "not determined" en la tabla de features del autor; no hay confirmacion de soporte.
- Razonamiento / modo thinking: estado "not determined"; no se confirma soporte.
- Sampling: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI-compatible en `http://127.0.0.1:8080/v1/chat/completions`, lo que permite integrarlo como backend de aplicaciones de chat sin adaptar el cliente.
- Evaluacion de rendimiento de runtimes en hardware AMD: el repositorio incluye mediciones comparativas frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W, util para decidir entre motores de inferencia en despliegues ROCm.
- Procesamiento de documentos largos de hasta 32k tokens: las mediciones de prefill cubren documentos de 1k, 2k, 8k, 16k y 32k tokens, con una ventana de 40.960 tokens por peticion, adecuada para resumen o Q&A sobre textos extensos en local.
- Prototipado de asistentes de codigo o texto en un solo flujo: con 1 peticion concurrente y 4.096 tokens de salida, encaja en escenarios de un unico usuario o tareas batch secuenciales, no en servicios multi-cliente.
- Integracion en pipelines de CI o pruebas de regresion de runtimes: el autor publica gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensados para validar la fidelidad numerica del runtime Loom frente a llama.cpp y frente a una ejecucion f32 de referencia.
- Despliegue experimental en estaciones de trabajo con GPU AMD: para equipos con Strix Halo donde se quiera evitar CUDA y usar el stack ROCm/hrx-system con un modelo de ~2B cuantizado en Q4_K_M.
- Evaluacion de cuantizacion Q4_K_M en un modelo instruct pequeno: util para medir el impacto de la cuantizacion en calidad y velocidad antes de pasar a modelos mayores.

## Benchmarks y rendimiento

El autor publica mediciones de throughput comparando Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D03, limite de 85 W) y los mismos prompts. Valores medianos de 3 sesiones; margen frente al mejor llama.cpp calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 105,8 | +12 % |
| Decode tok/s, contexto 2k | 102,5 | +8 % |
| Decode tok/s, contexto 32k | 86,0 | +18 % |
| Prefill tok/s, documento 1k | 4.662,3 | -43 % |
| Prefill tok/s, documento 2k | 4.879,4 | -44 % |
| Prefill tok/s, documento 8k | 4.703,7 | -41 % |
| Prefill tok/s, documento 16k | 3.859,3 | -42 % |
| Prefill tok/s, documento 32k | 2.923,1 | -36 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia relevantes: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; no hubo barrido de tuning en ninguno de los dos motores; la decodificacion especulativa esta desactivada en ambas partes porque no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto. Un margen dentro de +-3 % se considera empate. La roofline no se calculo. Medicion realizada el 2026-12-17; fuente: DevLab Dispatch run 49995585391.

En la seccion de correccion, los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" (sin evidencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de la familia E2B (~2B), lo que en la practica suele situarse en el rango de pocos GB, pero el autor no publica una cifra concreta.
- GPU objetivo declarada: AMD Strix Halo, ejecutada en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `c78994a957`), Lemonade (`lemonade pull loom-draft/bartowski-google_gemma-4-E2B-it-loom`) y la API OpenAI-compatible en el puerto 8080. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decode de 105,8 tok/s en prompt corto, 102,5 tok/s a 2k de contexto y 86,0 tok/s a 32k; prefill entre 2.923,1 y 4.879,4 tok/s segun longitud del documento.
- Concurrencia: 1 peticion concurrente en la configuracion publicada.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, no de modelos entre si. Como referencia estructural, el paquete se apoya en el checkpoint `google_gemma-4-E2B-it` de Google, pero no se incluyen especificaciones ni benchmarks de ese modelo base en la informacion disponible para construir una tabla comparativa fiable.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-E2B-it (base upstream) | no disponible | no disponible | no disponible | no disponible | no disponible |
| bartowski/google_gemma-4-E2B-it-GGUF | no disponible | no disponible | no disponible | no disponible | en Hugging Face |
| Este paquete Loom (Q4_K_M) | ~2B (segun nomenclatura E2B, sin cifra oficial) | 40.960 tokens | decode 86-105,8 tok/s en Strix Halo | MIT | en Hugging Face |

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `c78994a957` y las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Alcance de hardware muy restringido: el paquete esta generado y medido para AMD Strix Halo con ROCm/hrx-system; no se documenta funcionamiento en NVIDIA, Apple Silicon ni CPU.
- Concurrencia de 1 peticion: no es adecuado para servicios multi-cliente sin cambios en el preset.
- Modalidades recortadas: la entrada de imagen y de audio no esta soportada por Loom aunque el modelo upstream si las tenga.
- Tool calling, razonamiento y sampling sin determinar: no hay confirmacion de que funcionen en este paquete.
- Sin evidencia de correccion numerica: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que la fidelidad frente a llama.cpp o frente a una ejecucion f32 no esta verificada.
- Prefill mas lento que llama.cpp: entre un 36 % y un 44 % por debajo del mejor llama.cpp en todas las longitudes de documento medidas, lo que penaliza cargas con prompts muy largos.
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo, por lo que no se puede acelerar la decodificacion por esa via.
- Mediciones con ruido: el propio autor fija el umbral de empate en +-3 % por ruido del mismo runner, y los runners varian entre sesiones.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Gemma de Google no se detalla en la informacion proporcionada; conviene verificar los terminos del modelo upstream antes de uso comercial.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al tratarse de un modelo de ~2B cuantizado en Q4_K_M, cabe esperar las limitaciones tipicas de esa escala, aunque no hay datos publicados que lo confirmen.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Repositorio de muy baja adopcion (55 descargas, 0 likes) y tamano de repo de 0,0 GB en la consulta, lo que sugiere que los artefactos pueden no estar completamente subidos o que el paquete es minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-E2B-it-loom
- Checkpoint GGUF base (bartowski): https://huggingface.co/bartowski/google_gemma-4-E2B-it-GGUF
- Proyecto Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/49995585391
- Fichero de metricas en bruto: `info.json` dentro del repositorio de Hugging Face
