# loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom` es un paquete de despliegue en formato Loom (`.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF`, en su cuantizacion `Q4_K_M`. El autor del paquete es `loom-draft` y la generacion se ha realizado con la herramienta `loom-port`, que traduce el GGUF a programas ejecutables para el runtime Loom de ROCm (`hrx-system`), sin intervencion de un LLM en el proceso.

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE (denominacion A3B, es decir, aproximadamente 3B de parametros activos por token), aunque la informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento. Su relevancia practica es acotada: se trata de un artefacto experimental de despliegue para GPU AMD Strix Halo, no de un modelo nuevo. El paquete sirve para ejecutar el GGUF mediante `loom-serve` o Lemonade en hardware AMD, y publica mediciones de rendimiento frente a llama.cpp ROCm.

La ficha debe leerse con cautela: la model card declara explicitamente que el runtime es un borrador (`draft runtime`) y que ni la version publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servir estos programas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominacion A3B del nombre del modelo); arquitectura interna no disponible |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun la denominacion A3B); no confirmado en la model card |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset Loom); llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unica cuantizacion empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF `Q4_K_M` dentro de un paquete Loom (`.loom` + `model.json`) |
| Pipeline | no disponible |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de 35B con arquitectura de mezcla de expertos (MoE) segun la nomenclatura `35B-A3B`, lo que implica 35B de parametros totales y del orden de 3B activos por token. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos, datos de entrenamiento, composicion del corpus ni si hubo fases de RLHF o DPO. La model card no documenta nada de esto.

La innovacion tecnica del artefacto no esta en el modelo sino en el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar el checkpoint, dirigidos al runtime `hrx-system` de ROCm (`cffb8e5e85`). El paquete incluye un preset de memoria con `--pool_backing=fixed` y una opcion `completion_spin_ns=4294967295` que activa espera activa en CPU para completiones de GPU. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no es aplicable.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en Loom.
- Salida limitada a 4.096 tokens por defecto en el preset.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / thinking mode: estado "not determined"; no se confirma soporte de etiquetas think.
- Reasoning effort: estado "not determined".
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream la tiene segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo: parametros "not determined".
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de rendimiento de Loom frente a llama.cpp en AMD Strix Halo: el paquete incluye mediciones reproducibles (decode y prefill a distintas longitudes de contexto) y sirve como banco de pruebas para comparar ambos motores con el mismo GGUF y las mismas prompts.
- Despliegue local en equipos con GPU AMD Strix Halo: mediante `loom-serve` con `--device=amdgpu://` se puede servir el modelo en local para tareas de chat con contexto de hasta 40k tokens, siempre que se compile el `loom-serve` del commit indicado.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/...` esta documentado, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Pruebas de correctitud de kernels generados: las puertas `kernel_tests`, `golden`, `compare` y `kl` estan definidas en la model card para validar los kernels generados frente a llama.cpp; el paquete es util como caso de prueba de esa cadena de verificacion.
- Experimentacion con empaquetado de GGUF a Loom: util para desarrolladores que quieran entender el formato `.loom` y el flujo `loom-port` -> `loom-fetch` -> `loom-serve`.
- Inferencia de un modelo MoE de 35B en una GPU de memoria unificada: con cuantizacion `Q4_K_M` y ~3B activos, el modelo cabe en Strix Halo y ofrece decodificacion de ~50 tok/s segun las mediciones publicadas.
- Servicio de chat de un solo hilo para prototipos: la API OpenAI-compatible permite conectar clientes existentes sin adaptadores, con la limitacion de una sola peticion concurrente.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (AMD Strix Halo, DevLab Dispatch runner X2-LA03-S03-D01, limite de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismas prompts):

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 50,6 | — | — |
| Decode tok/s, contexto 2k | 49,8 | — | — |
| Decode tok/s, contexto 32k | 49,7 | — | — |
| Prefill tok/s, documento 1k | 166,0 | -84 % | — |
| Prefill tok/s, documento 2k | 165,3 | -85 % | — |
| Prefill tok/s, documento 8k | 166,3 | -85 % | — |
| Prefill tok/s, documento 16k | 165,0 | -85 % | — |
| Prefill tok/s, documento 32k | 164,2 | -84 % | — |
| 4 streams, decode agregado tok/s | no medido | — | — |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: los valores son la mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para `decode_2k`, una muestra para el resto). Loom se sirve con el preset del paquete y espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Sin drafting en ninguna de las filas de un stream. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El roofline no se calculo. Medicion del 2026-12-20.

Resultado destacado: Loom iguala o supera ligeramente a llama.cpp en decodificacion (~50 tok/s estables hasta 32k de contexto) pero queda entre un 84 % y un 85 % por debajo en prefill, lo que lo hace poco adecuado para cargas con documentos largos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B de parametros totales en `Q4_K_M` (aproximadamente 4,5-5 bits por peso) el peso del modelo ronda los 19-22 GB, mas overhead de contexto; la model card no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (memoria unificada), unica plataforma medida y soportada por el runtime Loom de ROCm.
- GPU recomendadas: no disponible; el paquete esta dirigido a `amdgpu://` y no documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no confirmado; Strix Halo es un APU con memoria unificada, no una GPU discreta consumer.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), Lemonade (no funcional con la version publicada segun la model card), y llama.cpp ROCm como referencia de comparacion.
- Latencia y throughput: decodificacion ~50 tok/s y prefill ~165 tok/s segun las mediciones de la seccion anterior.
- Configuracion recomendada: `--pool_backing=fixed` y `completion_spin_ns=4294967295` para espera activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom` | 35B totales / ~3B activos | 40.960 en Loom | MIT | Paquete Loom para AMD Strix Halo | Runtime en borrador; prefill ~85 % por debajo de llama.cpp |
| `mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF` | 35B totales / ~3B activos | no disponible | MIT (heredada) | GGUF universal | Checkpoint base sin modificar; ejecutable en llama.cpp |
| llama.cpp ROCm `llamacpp-rocm/b1412` sirviendo el mismo GGUF | 35B totales / ~3B activos | 65.536 (`-c 65536`) | MIT | Multiplataforma | Referencia de rendimiento; mejor prefill que Loom |
| Otros modelos Qwen4 35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se han encontrado en la busqueda web modelos comparables adicionales; los resultados de busqueda corresponden a productos no relacionados (Loom de grabacion de video y la marca de ropa Loom).

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card indica que los programas provienen de `loom-port` `85a695125d` y que ni `hrx-loom` 0.3.0 publicado ni Lemonade pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit con Bazel.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la de llama.cpp.
- Prefill muy lento: entre un 84 % y un 85 % por debajo de llama.cpp en todas las longitudes medidas (1k a 32k), lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea.
- Sin soporte de imagen en Loom, pese a que el modelo upstream la soporta.
- Tool calling, razonamiento y parametros de muestreo sin determinar.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo de 35B con ~3B activos en cuantizacion `Q4_K_M`, cabe esperar degradacion respecto al modelo en precision completa, aunque no hay datos que lo cuantifiquen.
- Licencia MIT declarada en el paquete; la licencia del modelo upstream no se detalla, por lo que conviene verificar la del checkpoint base antes de uso comercial.
- El paquete solo esta validado en AMD Strix Halo; no hay evidencia de funcionamiento en otras GPU.
- La model card esta truncada en la seccion de correctitud, por lo que puede faltar informacion relevante.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50611655226
