# loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom

## Resumen

Qwen-Qwen2.5-Coder-3B-Instruct-loom es un paquete de despliegue para AMD Loom del checkpoint GGUF Qwen/Qwen2.5-Coder-3B-Instruct-GGUF (cuantizacion Q4_K_M), generado con la herramienta loom-port sin intervencion de un LLM en el proceso. No se trata de un modelo nuevo ni de un fine-tune: es el mismo Qwen2.5-Coder-3B-Instruct de Alibaba, empaquetado como programas `.loom` y una tarjeta `model.json` para ejecutarse sobre el runtime hrx-system de ROCm en GPUs AMD (en concreto, Strix Halo).

El modelo subyacente es un transformer decoder-only de 3.000 millones de parametros especializado en generacion de codigo, con una ventana de contexto de 32.768 tokens y licencia MIT. Su relevancia ahora radica en que demuestra una via alternativa de inferencia en GPUs AMD integradas (APU Strix Halo) con mejoras medidas frente a llama.cpp ROCm: hasta un 43 % mas de velocidad de prefill y un 4 % mas de decode en prompt corto.

Es un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) |
| Parametros totales | 3B (3.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado en formato Loom) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (qwen2.5-coder-3b-instruct-q4_k_m.gguf) empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base; los datos de arquitectura y entrenamiento corresponden a Qwen2.5-Coder-3B-Instruct de Alibaba, que no se detallan en la model card proporcionada. Lo que si describe la card es la capa de despliegue: loom-port genera programas `.loom` (kernels compilados) a partir del GGUF sin modificarlo, dirigidos al runtime hrx-system de ROCm. El paquete incluye un preset de ejecucion con `max_tokens` de 4.096, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

No hay decodificacion especulativa: el GGUF no incluye cabecera MTP y no existe drafter publicado para este modelo exacto. Tampoco se aplica modo de razonamiento ni esfuerzo de razonamiento (marcados como no aplicables). El servidor expone una API compatible con OpenAI (`/v1/chat/completions`) con una sola peticion concurrente.

## Capacidades

- Generacion de texto y codigo (modelo base especializado en codigo: Qwen2.5-Coder).
- Ventana de contexto de 32.768 tokens por peticion.
- API compatible con OpenAI en `/v1/chat/completions`.
- Tool calling: estado "no determinado" en la model card.
- Muestreo (sampling): estado "no determinado".
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (preset `max_tokens`).

## Casos de uso

- Asistente de codigo en IDE sobre equipos con APU AMD Strix Halo: el paquete sirve un endpoint compatible con OpenAI en local, con 32.768 tokens de contexto suficientes para incluir varios ficheros y el historial de la conversacion, y con decode de 92-96 tokens/s medido en ese hardware.
- Autocompletado y generacion de fragmentos en editor: la velocidad de decode medida (96,5 tok/s en prompt corto, 92,2 tok/s tras 2k de contexto) permite respuestas interactivas en un modelo de 3B cuantizado a Q4_K_M.
- Procesamiento de documentos largos en local: el prefill medido de 1.632,7 tok/s con prompts de 32k tokens hace viable resumir o analizar documentos extensos dentro de la ventana de contexto en una APU.
- Evaluacion de runtimes alternativos en AMD: el paquete incluye metodologia y resultados comparativos frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), por lo que sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp en el mismo GGUF y las mismas prompts.
- Despliegue con Lemonade: la card documenta `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom` como via de instalacion (con la salvedad del runtime en borrador).
- Integracion en pipelines internos sin salida a la nube: al ejecutarse en local sobre GPU AMD con licencia MIT, es apto para entornos donde el codigo no puede enviarse a APIs externas.
- Prototipado de kernels y validacion de portabilidad: los programas `.loom` generados por loom-port permiten probar la generacion de kernels desde un GGUF conocido antes de portar modelos mayores.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 96,5 | +4 % | no disponible |
| Decode tok/s, contexto 2k | 92,2 | +2 % | no disponible |
| Decode tok/s, contexto 32k | no medido | no medido | no disponible |
| Prefill tok/s, documento 1k | 4514,6 | +41 % | no disponible |
| Prefill tok/s, documento 2k | 4101,7 | +43 % | no disponible |
| Prefill tok/s, documento 8k | 3301,2 | +32 % | no disponible |
| Prefill tok/s, documento 16k | 2461,1 | +17 % | no disponible |
| Prefill tok/s, documento 32k | 1632,7 | +3 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no disponible |

Notas de metodologia: valores medianos de 6 sesiones (3 muestras para prefill_8k, 4 para decode_2k, 1 para el resto); sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Medicion del 2026-12-20 en runner X2-LA03-S03-D03, Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). Roofline no calculado.

Estado de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 3B, lo que tipicamente ronda los 2 GB de pesos, pero la card no publica la cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en AMD DevLab Dispatch runners a 85 W.
- Compatibilidad: el runtime es especifico de ROCm/hrx-system; no se mencionan GPU NVIDIA ni consumer GPU de otras marcas.
- Despliegue: `loom-serve` (compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom`), con la advertencia de que hrx-loom 0.3.0 y Lemonade publicados aun no sirven este paquete.
- Opciones de inferencia alternativas: llama.cpp ROCm puede servir el mismo GGUF (usado como referencia en el benchmark).
- Throughput medido: 96,5 tok/s decode en prompt corto, 92,2 tok/s tras 2k de contexto, 4514,6 tok/s de prefill con 1k y 1632,7 tok/s con 32k.
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-3B-Instruct-loom | 3B | 32.768 | MIT | `.loom` + GGUF Q4_K_M, runtime Loom (ROCm) | Paquete de despliegue; rendimiento medido frente a llama.cpp ROCm |
| Qwen/Qwen2.5-Coder-3B-Instruct-GGUF | 3B | 32.768 (segun modelo base) | MIT | GGUF, llama.cpp / Ollama / vLLM | Checkpoint original sin empaquetar; referencia del benchmark |
| llama.cpp ROCm `llamacpp-rocm/b1412` sirviendo el mismo GGUF | 3B | 65.536 configurado (`-c 65536`) | MIT (del modelo) | GGUF, llama.cpp | Motor de comparacion; margen de Loom: +2 a +4 % decode, +3 a +43 % prefill |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion proporcionada para ninguno de los modelos.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Tool calling y muestreo sin determinar: la card los marca como "not determined", por lo que no se debe asumir soporte en produccion.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Salida maxima de 4.096 tokens por preset: insuficiente para tareas que requieran respuestas muy largas.
- Hardware restringido: solo documentado para AMD Strix Halo con ROCm/hrx-system; no hay datos para otras GPU.
- Idiomas no disponibles: la card no declara cobertura linguistica.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al modelo base Qwen2.5-Coder-3B-Instruct.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y del runtime hrx-system/ROCm por separado.
- Repositorio de 0,0 GB y 115 descargas: paquete reciente y poco validado por la comunidad (0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50632581716
