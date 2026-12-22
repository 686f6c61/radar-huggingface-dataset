# loom-draft/bartowski-j4n4_Vex-35B-A3B-CyberAgent-loom

## Resumen

`loom-draft/bartowski-j4n4_Vex-35B-A3B-CyberAgent-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF`, en concreto la cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` contra el runtime `ROCm/hrx-system`, sin ningun LLM en el bucle de generacion. No es un modelo nuevo: es una reempaquetadura del GGUF original para ejecutarlo sobre GPUs AMD mediante el runtime Loom.

El modelo subyacente es un Mixture-of-Experts de 35B de parametros totales con 3B activos (segun la nomenclatura `35B-A3B`), afinado por `CyberAgent` sobre una base llamada `j4n4_Vex`. La relevancia de este paquete es que ofrece una via de ejecucion optimizada para hardware AMD (en concreto Strix Halo) con una API compatible con OpenAI (`/v1/chat/completions`), compitiendo en rendimiento con llama.cpp ROCm en el mismo GGUF.

Es importante senalar que se trata de un "draft runtime": los programas publicados dependen de una revision concreta de `loom-port` (`85a695125d`) y no funcionan con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los artefactos no estan materializados en el repo o que la informacion de tamano no es fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun nomenclatura `35B-A3B`; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Pipeline | no disponible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un Mixture-of-Experts con 35B de parametros totales y 3B activos por token, segun la nomenclatura `35B-A3B`. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimension de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El nombre `CyberAgent` indica que el afinado procede de CyberAgent, y `j4n4_Vex` parece ser la base sobre la que se afino, pero no hay mas informacion al respecto.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime: Loom ejecuta el GGUF sin modificarlo mediante kernels generados por `loom-port`, con soporte de espera activa en completados de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete no incluye cabecera MTP ni drafter para decodificacion especulativa, por lo que esta tecnica no esta disponible en este checkpoint.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset de Loom.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Soporte de tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` en `127.0.0.1:8080` y expone un endpoint compatible con OpenAI, lo que permite sustituir directamente un cliente OpenAI por este servidor en un entorno local sin nube.
- Procesamiento de documentos largos de hasta 40k tokens: el preset admite 40.960 tokens por peticion, adecuado para resumir o extraer informacion de informes extensos en una sola pasada, aunque con una unica peticion concurrente.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1414` sobre el mismo GGUF y el mismo runner, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Prototipado de agentes con MoE de 3B activos: al activar solo 3B parametros por token, el coste por token es bajo frente a un modelo denso de 35B, lo que lo hace viable para iteraciones rapidas en una GPU de consumo o en un equipo con memoria unificada.
- Integracion en pipelines de CI/CD como servidor de inferencia de referencia: al ser un paquete autocontenido con un `model.json` y un comando de arranque concreto, se puede versionar y desplegar de forma reproducible en runners con GPU AMD.
- Generacion de codigo y asistencia tecnica en local: el modelo es un afinado de CyberAgent sobre una base MoE, lo que sugiere uso en tareas de asistencia, aunque el soporte de tool calling no esta confirmado y habria que validarlo antes de integrarlo en un IDE.
- Uso experimental en investigacion de runtimes: al ser un "draft runtime" con gates de correccion sin evidencia, es adecuado para quien quiera contribuir a la validacion de Loom (tests de kernel, comparacion greedy frente a llama.cpp, KL frente a la matematica exacta del modelo).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D01), limite de potencia 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1414` con el mismo GGUF y los mismos prompts. Mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 56,8 | +2 % |
| Decode tok/s, contexto 2k | 55,4 | -1 % |
| Decode tok/s, contexto 32k | 43,6 | -10 % |
| Prefill tok/s, documento 1k | 1378,1 | -3 % |
| Prefill tok/s, documento 2k | 1558,9 | +10 % |
| Prefill tok/s, documento 8k | 1588,5 | +8 % |
| Prefill tok/s, documento 16k | 1384,6 | +4 % |
| Prefill tok/s, documento 32k | 1150,5 | -1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Argumentos de llama.cpp ROCm usados: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate segun la metodologia del autor. Roofline no calculado. Medicion del 2026-12-22, Linux, `hrx-loom` `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`).

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (memoria unificada), segun las mediciones del autor en runners DevLab Dispatch.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B de parametros totales suele requerir del orden de 18-22 GB de memoria, pero este dato no figura en la informacion proporcionada.
- GPU recomendadas: AMD Strix Halo; no se han publicado mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el runtime Loom esta orientado a `amdgpu://` y no se documenta soporte para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` y `loom-fetch`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput: decode de 56,8 tok/s en prompt corto y 43,6 tok/s a 32k de contexto; prefill entre 1150 y 1588 tok/s segun longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion concurrente en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j4n4_Vex-35B-A3B-CyberAgent (Q4_K_M, Loom) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | Decode 56,8 tok/s en prompt corto (Strix Halo) | MIT | Paquete Loom publicado; draft runtime |
| j4n4_Vex-35B-A3B-CyberAgent (GGUF original, llama.cpp ROCm) | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | Referencia de comparacion; Loom queda entre -10 % y +10 % segun metrica | MIT (heredada) | GGUF publico en `bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF` |
| Otros MoE de ~30-35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de calidad para comparar con alternativas de la misma categoria; la unica comparativa disponible es de rendimiento de runtime frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- Draft runtime: los programas publicados no funcionan con `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay validacion publicada de que la salida de Loom coincida con la de llama.cpp o con la matematica exacta del modelo.
- Concurrencia limitada a 1 peticion concurrente en el preset publicado, lo que restringe su uso en produccion con trafico paralelo.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y muestreo no determinados: no deben asumirse en produccion sin validacion previa.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 configurados en llama.cpp.
- Licencia MIT: permite uso comercial, pero el modelo base y el afinado tienen sus propias condiciones que deben verificarse en el repositorio original.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo o seguridad para este modelo.
- Repositorio con 0 descargas, 0 likes y tamano de 0.0 GB: los artefactos pueden no estar materializados o la publicacion ser reciente; conviene verificar antes de depender de el.
- Mediciones de rendimiento realizadas en runners DevLab que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-j4n4_Vex-35B-A3B-CyberAgent-loom
- Modelo base GGUF: https://huggingface.co/bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50982784732
