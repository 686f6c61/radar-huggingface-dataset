# loom-draft/HauhauCS-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom

## Resumen

`loom-draft/HauhauCS-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf`, publicado por el usuario HauhauCS. Su proposito no es definir un modelo nuevo, sino empaquetar un GGUF ya existente (una variante sin censura de un modelo de la familia Gemma 4 con cuantizacion QAT y, segun el nombre, con cabeza MTP) para su ejecucion en el runtime Loom sobre GPU AMD con ROCm.

El paquete esta orientado a hardware AMD Strix Halo y se distribuye bajo licencia MIT. El autor lo marca explicitamente como "draft runtime": los programas generados dependen de una revision concreta de `loom-port` (`85a695125d`) y de `ROCm/hrx-system` (`cffb8e5e85`), y no son servibles con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

Su relevancia es acotada pero concreta: ofrece una via reproducible para servir un modelo de 26B totales y 4B activos (segun nomenclatura A4B, que sugiere arquitectura MoE) en un APU AMD, con mediciones de rendimiento frente a llama.cpp ROCm en el mismo equipo. El repo tiene un tamano de 0.0 GB y 139 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre del checkpoint base indica A4B, coherente con MoE de 26B totales y 4B activos; no confirmado en la documentacion) |
| Parametros totales | 26B (segun nomenclatura del nombre del modelo) |
| Parametros activos | 4B (segun nomenclatura A4B; no confirmado) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuto con `-c 65536` en los benchmarks |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un Gemma 4 de 26B parametros totales con 4B activos (patron MoE) y una cabeza MTP (multi-token prediction) mencionada en el nombre del checkpoint. El sufijo "QAT" indica quantisation-aware training, y "Uncensored" sugiere un ajuste fino que elimina o relaja los filtros de rechazo del modelo original. No hay datos sobre tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO.

El paquete Loom en si no entrena nada: es un artefacto de compilacion generado por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (`cffb8e5e85`), con backports de runtime. Incluye kernels generados para ejecutar el GGUF en GPU AMD mediante el runtime `loom-serve`, con opciones de espera activa de finalizacion (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). La decodificacion especulativa se marca como no aplicable porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Hasta 4.096 tokens de salida por peticion.
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream la soporta.
- Entrada y salida de audio: no soportada por Loom, aunque el modelo upstream la soporta.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Decodificacion especulativa: no aplicable en esta configuracion.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta medido y optimizado para este hardware, con un preset que fija contexto de 40.960 tokens y pool de memoria estatico, lo que permite servir el modelo en un equipo de escritorio sin GPU dedicada.
- Chat conversacional de un solo usuario: con 58-62 tokens/s de decodificacion en contexto corto y 43,8 tokens/s a 32k de contexto, es adecuado para asistentes interactivos de uso personal o de laboratorio.
- Procesamiento de documentos largos: el prefill sostenido de 859-1.536 tokens/s permite analizar documentos de hasta 32k tokens en un tiempo razonable (del orden de decenas de segundos por documento de 32k).
- Evaluacion comparativa de runtimes: el paquete incluye mediciones detalladas frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar el rendimiento de Loom frente a llama.cpp en el mismo GGUF y el mismo equipo.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan ese protocolo, con `model: google/gemma-4-26B-A4B-it`.
- Experimentacion con modelos sin censura: al tratarse de una variante "Uncensored" del checkpoint base, es util en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin los filtros de rechazo del original.
- Prototipado de despliegue en Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita probar el flujo de distribucion de modelos Loom en un entorno gestionado.

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismos prompts. Valores en tokens por segundo; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 62,3 | +3 % |
| Decodificacion, contexto 2k | 58,0 | +11 % |
| Decodificacion, contexto 32k | 43,8 | +0 % |
| Prefill, documento 1k | 1.499,8 | +9 % |
| Prefill, documento 2k | 1.536,2 | +8 % |
| Prefill, documento 8k | 1.402,8 | -3 % |
| Prefill, documento 16k | 1.146,1 | -8 % |
| Prefill, documento 32k | 859,2 | -13 % |
| 4 streams, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y una muestra para el resto), sin ajuste fino de parametros en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, Loom con espera activa de finalizacion. Medido el 2026-12-20 en el runner X2-LA03-S04-D04. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. No se calcularon techos de roofline.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con runtime ROCm. Las mediciones se realizaron en runners DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 26B parametros ocupa del orden de 14-16 GB, pero el paquete no publica la cifra exacta ni el consumo del pool fijo.
- GPU recomendadas: Strix Halo es el hardware de referencia. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete esta pensado para APU AMD con memoria unificada; no se documenta soporte en GPU NVIDIA ni en GPU AMD discretas.
- Despliegue: `loom-serve` (recompilado desde el commit `85a695125d` de `loom-port` mientras no se publique una version de `hrx-loom` que incluya esa revision) o Lemonade mediante `lemonade pull`. La version publicada de `hrx-loom` 0.3.0 no sirve estos programas.
- Latencia y throughput: 62,3 tok/s de decodificacion en contexto corto y 43,8 tok/s a 32k; prefill de 1.499,8 tok/s en documentos de 1k y 859,2 tok/s en documentos de 32k.
- Concurrencia: una peticion simultanea; el rendimiento con 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma4-26B-A4B QAT Uncensored, Q4_K_M, Loom) | 26B totales / 4B activos (segun nombre) | 40.960 tokens en preset Loom | Loom (GGUF empaquetado) | MIT | Solo runtime Loom sobre AMD Strix Halo; draft runtime |
| Checkpoint base HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP | 26B totales / 4B activos (segun nombre) | No disponible | GGUF | MIT (segun este paquete) | Mismo modelo sin empaquetar; ejecutable en llama.cpp y otros motores GGUF |
| llama.cpp ROCm con el mismo GGUF | 26B totales / 4B activos | 65.536 tokens (`-c 65536`) | GGUF | MIT (del modelo) | Referencia de rendimiento en las mediciones; ligeramente por debajo en decodificacion y prefill corto, por encima en prefill largo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas requieren `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Solo una peticion concurrente: no es adecuado para cargas de servidor con multiples usuarios simultaneos.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si los soporta; esas capacidades se pierden en este paquete.
- Tool calling y modo de razonamiento no determinados: no hay evidencia de que funcionen en este runtime.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence"; no hay comparacion de tokens greedy ni de log-probs frente a llama.cpp.
- Decodificacion especulativa no disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Prefill mas lento que llama.cpp en documentos largos: -8 % a 16k y -13 % a 32k.
- Modelo "Uncensored": al haberse relajado los filtros de rechazo del modelo original, el riesgo de generar contenido inapropiado o no alineado es mayor; requiere supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad del modelo en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue.
- Tamano del repo de 0,0 GB: el paquete no incluye los pesos en el repositorio, por lo que la descarga depende de los artefactos referenciados por `loom-fetch`.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla de forma independiente en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom
- Checkpoint base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50561256570
