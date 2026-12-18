# loom-draft/MaziyarPanahi-Qwen3-0.6B-loom

## Resumen

MaziyarPanahi-Qwen3-0.6B-loom es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `Qwen3-0.6B.Q4_K_M.gguf` de MaziyarPanahi, que a su vez deriva de Qwen3-0.6B de Alibaba. No es un modelo nuevo ni un fine-tuning: es un artefacto de formato `.loom` (programas y una tarjeta `model.json`) producido con la herramienta `loom-port`, pensado para ejecutar inferencia sobre GPUs AMD Strix Halo con el servidor `loom-serve`.

El modelo subyacente es un transformer denso de 0,6 mil millones de parametros con una ventana de contexto de 40.960 tokens por peticion segun la configuracion del preset. Su relevancia es acotada: sirve para experimentar con el ecosistema Loom y comparar su rendimiento frente a llama.cpp ROCm en hardware Strix Halo, no como modelo de proposito general para produccion.

El paquete es un borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. La licencia declarada es MIT y el repo ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado como programas `.loom` para el runtime Loom |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun preset); salida maxima 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3-0.6B.Q4_K_M.gguf`); paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. El paquete Loom no modifica los pesos: toma el GGUF cuantizado en Q4_K_M y genera, mediante `loom-port` (sin LLM en el bucle), un conjunto de programas `.loom` y una tarjeta `model.json` que el runtime `loom-serve` interpreta sobre GPUs AMD (amdgpu). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO para Qwen3-0.6B en la informacion proporcionada.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila kernels especificos para el dispositivo y expone una API compatible con OpenAI (`/v1/chat/completions`). El preset admite opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La concurrencia esta limitada a 1 peticion simultanea y no hay decodificacion especulativa (no existe cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto y chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think en este empaquetado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: desplegar el paquete con `loom-serve` o Lemonade para medir throughput de decodificacion y prefill frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones.
- Pruebas de integracion de la API OpenAI-compatible: validar clientes que esperan `/v1/chat/completions` contra un backend AMD local antes de migrar a modelos mayores.
- Prototipado de asistentes conversacionales ligeros: con 0,6B y Q4_K_M, el modelo cabe en memoria compartida de iGPU y permite iterar en local sin GPU dedicada, aunque con calidad limitada.
- Procesado de documentos de hasta 32k tokens: el preset soporta 40.960 tokens de contexto; util para resumir o extraer informacion en entornos de desarrollo, no para produccion critica.
- Benchmarking de kernels generados: usar las metricas de `info.json` y las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) para auditar la fidelidad numerica del runtime frente a la referencia llama.cpp.
- Experimentacion con cuantizacion Q4_K_M en AMD: comparar latencia y calidad de salida de este empaquetado con el GGUF original servido por llama.cpp ROCm (`-ngl 99 -cram 0 -c 65536 -np 1`).
- Educacion y demos locales: ejecutar un chat basico en un equipo AMD con ROCm y `loom-serve` para ilustrar el flujo `loom-fetch` + `loom-serve`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF, runner y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 287,0 | +6 % |
| Decode tok/s, contexto 2k | 227,9 | +10 % |
| Decode tok/s, contexto 32k | 44,7 | -11 % |
| Prefill tok/s, documento 1k | 10.377,0 | -17 % |
| Prefill tok/s, documento 2k | 10.614,0 | -10 % |
| Prefill tok/s, documento 8k | 6.664,8 | -12 % |
| Prefill tok/s, documento 16k | 4.845,9 | +2 % |
| Prefill tok/s, documento 32k | 3.323,9 | +17 % |
| 4 streams, decode agregado tok/s | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: medianas de 6 sesiones (3 muestras para decode_32k y prefill_8k; 4 para decode_2k; 1 para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %; ruido de mismo runner ±3 %. Medido el 2026-12-17 en runner X2-LA03-S01-D06. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,6B en Q4_K_M el peso ronda unos cientos de MB, pero la model card no publica cifra de VRAM.
- GPU objetivo: AMD Strix Halo (iGPU con memoria unificada) mediante ROCm/hrx-system; los benchmarks se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA: no soportada por este paquete, que depende del backend amdgpu de Loom.
- Cabe en GPU consumer: si, en equipos AMD con Strix Halo; no hay datos para GPUs NVIDIA ni para otras iGPU.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-0.6B-loom`), y `loom-fetch` para descargar el paquete. llama.cpp ROCm se usa solo como referencia comparativa, no como via de despliegue de este paquete.
- Latencia y throughput: ver tabla de benchmarks (287 tok/s de decode en prompt corto; 44,7 tok/s a 32k de contexto; prefill entre 3.323 y 10.614 tok/s segun longitud).
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaziyarPanahi-Qwen3-0.6B-loom (este) | 0,6B | 40.960 tokens | 287 tok/s decode (Strix Halo, Q4_K_M) | MIT | Paquete Loom en HF; requiere `loom-serve` draft |
| MaziyarPanahi/Qwen3-0.6B-GGUF | 0,6B | no disponible en la informacion | Referencia llama.cpp ROCm en la misma tabla | MIT (heredada de Qwen3) | GGUF en HF, servible con llama.cpp |
| Qwen3-0.6B (original) | 0,6B | 32.768 tokens nativos en Qwen3 (no confirmado en la informacion) | no disponible | Apache 2.0 en el modelo original (no confirmado aqui) | Pesos en HF |
| llama.cpp ROCm `b1411` | n/a (runtime) | 65.536 configurado (`-c 65536`) | Base de comparacion: hasta +17 % en prefill 32k | MIT | Binarios y fuente en GitHub |

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Solo AMD: depende del backend amdgpu de Loom; no hay soporte para CUDA ni CPU en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; la fidelidad numerica frente a llama.cpp no esta verificada.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Modelo de 0,6B: calidad limitada para razonamiento complejo, codigo y matematicas; no apto para tareas de alta precision sin validacion.
- Sesgos, alucinacion y cobertura idiomatica: no hay datos publicados en la informacion proporcionada; deben asumirse los riesgos habituales de un modelo pequeno.
- Licencia MIT declarada en el paquete; el modelo base Qwen3 tiene su propia licencia que conviene verificar antes de uso comercial.
- Repo de 0,0 GB y 50 descargas: proyecto experimental con soporte comunitario minimo.
- Los resultados de la busqueda web sobre "Loom" corresponden a la herramienta de grabacion de video y a una marca de ropa, no al runtime de AMD; no son relevantes para esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-0.6B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50169533414
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-0.6B-loom/blob/main/info.json
