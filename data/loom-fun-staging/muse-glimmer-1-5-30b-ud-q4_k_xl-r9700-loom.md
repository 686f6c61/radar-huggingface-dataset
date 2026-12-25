# loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom es un paquete de despliegue para el runtime Loom (e cosistema HRX/ROCm) del checkpoint GGUF `unsloth/Muse-Glimmer-1.5-30B-GGUF`, concretamente la cuantizacion UD-Q4_K_XL. Lo publica el espacio `loom-fun-staging` y no contiene pesos nuevos: empaqueta el GGUF sin modificar junto con programas `.loom` y una tarjeta `model.json` generados con el flujo `loom-skills` sobre una GPU AMD Radeon AI PRO R9700.

El interes de esta publicacion no es el modelo en si, sino la comparativa de rendimiento frente a llama.cpp ROCm (build `llamacpp-rocm/b1414`) sobre el mismo GGUF, la misma maquina y los mismos prompts: Loom alcanza 115,7-117,2 tok/s de decodificacion (margen de +38 % a +66 % frente al mejor llama.cpp) y 1840-1996 tok/s de prefill en documentos de 1k a 32k tokens (+47 % a +50 %), con decodificacion especulativa mediante DFlash y una tasa de aceptacion del 41 %.

La ficha es relevante para quienes vayan a desplegar modelos GGUF de unos 30B en hardware AMD Radeon R9700 (gfx1201, 32 GB, 613 GB/s, 191 TFLOP/s de pico segun la roofline declarada) y quieran comparar el rendimiento de Loom frente a la ruta ROCm convencional. No se proporcionan datos de arquitectura, parametros activos, idiomas ni contexto nativo del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo distribuye un GGUF del modelo base; la model card no describe la arquitectura) |
| Parametros totales | no disponible (el nombre del modelo indica 30B; no se confirma en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como especificacion del modelo; en las pruebas se evalua decodificacion con ~32k tokens de contexto y llama.cpp se arranca con `-c 65536` |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF cuantizado del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (paquete Loom con programas `.loom` y `model.json`; no se publican safetensors en este repo) |

Datos adicionales del paquete: repositorio de 0,0 GB, 294 descargas, 0 likes, creado el 2026-12-21 y actualizado el 2026-12-22. Tags declarados: `loom`, `loom-serve`, `gguf`, `radeon-r9700`, `speculative-decoding`, `dflash`, `base_model:unsloth/Muse-Glimmer-1.5-30B-GGUF`, `license:mit`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base (tipo de transformer, atencion, posibles componentes MoE, datos de entrenamiento, tokens vistos, composicion del corpus ni si hubo RLHF/DPO). Lo unico documentado es que el checkpoint es un GGUF cuantizado en formato UD-Q4_K_XL publicado por Unsloth y que este repositorio lo redistribuye sin modificar dentro de un paquete Loom.

La aportacion tecnica de esta publicacion es de runtime, no de modelado: se usa decodificacion especulativa con un drafter DFlash (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, de la misma familia de checkpoints de Unsloth) con profundidad de borrador 15, una compuerta (`drafting gate`) que decide cuando se activa el borrador (uso efectivo en el escenario de 4 flujos, con aceptacion del 46 %) y dos ajustes de ejecucion: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva previa del pool de memoria en lugar de crecimiento elastico). En el paquete tambien aparece la capacidad `reasoning_effort` con niveles como `low` en la API de chat.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions` en `127.0.0.1:8080`).
- Ajuste de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (en los ejemplos se usa `low`).
- Decodificacion especulativa con drafter DFlash (profundidad de borrador 15; 41 % de tokens aceptados en la medicion de un flujo; 46 % en el escenario de 4 flujos).
- Servicio de multiples flujos concurrentes: el benchmark reporta 4 flujos con 263,3 tok/s agregados.
- Procesamiento de prompts largos: prefill medido de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Capacidad de copiar documentos largos en la salida en ciertos prompts de 2k (comportamiento observado en el benchmark, no una capacidad deseada).
- Soporte de tool calling, agentes, vision, audio, capacidades multilingues o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat autohospedado en estacion de trabajo con Radeon R9700: arrancar con `loom-serve` (o `lemonade pull`) y exponer el endpoint compatible con OpenAI en `127.0.0.1:8080` para integrarlo en clientes existentes; el paquete ya incluye la configuracion optimizada medida en 115,7-117,2 tok/s de decodificacion.
- Analisis de documentos de hasta 32k tokens: el prefill de 1916-1996 tok/s en documentos de 8k a 32k permite ingerir documentacion extensa antes de responder, algo adecuado para resumenes y preguntas sobre contratos, informes o codigo de gran tamano.
- Atencion a varios usuarios simultaneos: el rendimiento agregado de 263,3 tok/s con 4 flujos (la compuerta de borrador se activa con 46 % de aceptacion) lo hace apto para equipos pequenos o entornos de desarrollo compartidos.
- Evaluacion comparativa de runtimes en AMD: el paquete sirve como referencia reproducible para contrastar Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma GPU, incluyendo las metricas de roofline (41 % del techo en decodificacion a prompt corto, 38-55 % en el resto de filas).
- Generacion de codigo o asistencia de programacion en local: por tamano (30B segun el nombre) y licencia MIT es un candidato para asistentes de autocompletado en IDE sin salida a la nube, siempre que la tarea no requiera contexto por encima de lo validado (32k tokens).
- Regresion de rendimiento en CI de infraestructura de inferencia: los jobs `devlab-perf` documentados (runs de DevLab Dispatch con fuente en `loom-skills`) permiten automatizar mediciones de prefill y decodificacion y detectar regresiones al actualizar runtime.
- Despliegue offline en hardware AMD de 32 GB: el paquete evita tener que convertir ni ajustar el GGUF; basta `loom-fetch` y `loom-serve`, util en escenarios sin acceso a servicios en la nube.

## Benchmarks y rendimiento

Mediciones del autor frente a llama.cpp ROCm (`llamacpp-rocm/b1414`), mismo GGUF, misma maquina (AMD Radeon AI PRO R9700, DevLab Dispatch) y mismos prompts, el 2026-12-22:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 115,7 | +61 % | 41 % |
| Decodificacion tok/s, contexto ~2k | 116,5 | +38 % | 38 % |
| Decodificacion tok/s, contexto ~32k | 117,2 | +66 % | 38 % |
| Prefill tok/s, documento 1k | 1840,3 | +47 % | 49 % |
| Prefill tok/s, documento 2k | 1937,5 | +49 % | 52 % |
| Prefill tok/s, documento 8k | 1996,5 | +49 % | 55 % |
| Prefill tok/s, documento 16k | 1990,1 | +50 % | 55 % |
| Prefill tok/s, documento 32k | 1916,9 | +50 % | 55 % |
| 4 flujos, decodificacion agregada tok/s | 263,3 | +83 % | 68 % |
| Decodificacion especulativa, tokens aceptados | 41 % | n/a | n/a |

Notas metodologicas declaradas: valores medianos de 3 sesiones (en `decode_2k`, 2 muestras por sesion; en el resto, una muestra); Loom medido por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; DFlash con profundidad 15 en ambos; llama.cpp arrancado con `-ngl 99 -cram 0 --spec-type draft-dflash --spec-draft-model ... --spec-draft-n-max 15 -ngld 99 -c 65536 -np 1`. Los margenes dentro de +-3 % se consideran empate. En `decode_2k` solo son validos 2 de los 4 prompts estandar porque en los otros dos el modelo copia el documento (con los 4 prompts: Loom 253,2 tok/s, llama.cpp 197,2 tok/s). En el escenario de 4 flujos, la carga base de llama.cpp fue la variante con borrador; la variante sin borrador dio 107,1 tok/s.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU de referencia: AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM, 613 GB/s de ancho de banda, 191 TFLOP/s de pico). Todas las mediciones del paquete se hicieron en esa tarjeta.
- VRAM estimada: no disponible de forma explicita; el paquete esta construido para una GPU de 32 GB con cuantizacion Q4_K_XL.
- GPU recomendadas: la unica validada en la informacion es la Radeon AI PRO R9700. No hay datos de otras GPU AMD ni de GPU NVIDIA (el paquete es especifico de Loom con backend AMD y el tag `radeon-r9700`).
- Cabida en GPU de consumo: no disponible (no hay mediciones en RTX 4090 u otras tarjetas consumer).
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, instalable con pipx) o Lemonade (`lemonade pull loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom`). La comparativa usa llama.cpp ROCm como alternativa para el mismo GGUF.
- Memoria y ajustes de ejecucion: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU).
- Rendimiento esperado: 115,7-117,2 tok/s de decodificacion en un flujo y 263,3 tok/s agregados en 4 flujos; 1840-1996 tok/s de prefill segun longitud del documento; margen frente a llama.cpp ROCm de +38 % a +83 % segun la fila.
- Requisitos de memoria en el primer arranque: el repo pesa 0,0 GB y no detalla el tamano del GGUF; no disponible.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom | no disponible (30B segun el nombre) | no disponible (probado hasta 32k) | 115,7-117,2 tok/s dec.; 1840-1996 tok/s prefill; 263,3 tok/s en 4 flujos | MIT | Loom / Lemonade, repo Hugging Face `loom-fun-staging/...` |
| GGUF base `unsloth/Muse-Glimmer-1.5-30B-GGUF` (mismo peso, en llama.cpp ROCm) | no disponible | no disponible | 38-66 % por debajo de Loom en decodificacion y ~47-50 % en prefill segun la comparativa | MIT | llama.cpp ROCm (`b1414`) y otros motores GGUF |
| Drafter DFlash `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` | no disponible | no disponible | 41 % de tokens aceptados (1 flujo), 46 % (4 flujos) | no disponible | Incluido en `unsloth/Muse-Glimmer-1.5-30B-GGUF` |
| Otras alternativas de 30B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La busqueda web no devolvio informacion sobre modelos comparables; los resultados encontrados corresponden a Loom (la herramienta de grabacion de video), no al runtime. Por tanto no se ofrece comparativa de calidad ni de modelos de la misma categoria.

## Limitaciones y advertencias

- Repositorio sin contenido visible (0,0 GB) en el momento de la consulta; conviene verificar que los artefactos `.loom` y `model.json` estan realmente descargables.
- Los pesos son un GGUF cuantizado UD-Q4_K_XL; se espera perdida de precision frente al checkpoint sin cuantizar, pero no se publican evaluaciones de calidad que la cuantifiquen.
- Todos los datos de rendimiento proceden de un unico tipo de acelerador (Radeon AI PRO R9700, gfx1201) y de jobs `devlab-perf` con runners que cambian entre sesiones; no son extrapolables a otros entornos.
- La comparativa frente a llama.cpp se hizo sin barrido de ajuste en ninguno de los dos motores; los margenes dentro de +-3 % se consideran empate y las cifras de llama.cpp dependen de su build y de los argumentos indicados.
- En `decode_2k` dos de los cuatro prompts provocan que el modelo copie el documento; es un comportamiento del modelo observado, no un fallo del paquete, pero afecta a la validez de las metricas.
- El ajuste `completion_spin_ns=4294967295` consume CPU durante la inferencia; en maquinas compartidas puede penalizar al resto de procesos.
- El paquete esta orientado a Loom y AMD; no hay soporte declarado para CUDA, vLLM, TGI, Ollama ni llama.cpp en el mismo formato.
- No hay informacion sobre idiomas, sesgos, riesgo de alucinacion ni sobre comportamientos en contexto superior a 32k; la ventana maxima real no se documenta.
- Licencia MIT en el modelo y en el paquete segun los tags; cualquier dependencia o drafter incluido con licencia distinta deberia revisarse, pero no se detalla.
- Modelo en estado de staging (`loom-fun-staging`), 0 likes y 294 descargas; no cuenta con validacion comunitaria.
- Las etiquetas de razonamiento del modelo no se mencionan en la documentacion disponible; solo se expone el parametro `reasoning_effort`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Run de referencia DevLab Dispatch 51049645655: https://github.com/loom-fun/loom-skills/actions/runs/51049645655/job/157618327351
- Run de referencia (medicion de aceptacion DFlash): https://github.com/loom-fun/loom-skills/actions/runs/51049645655/job/157618327249
- Portal del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (guia de instalacion): https://lemonade-server.ai/docs/guide/install/
- `info.json` con datos brutos de rendimiento y roofline: no disponible como URL directa; se referencia como archivo dentro del repositorio.
