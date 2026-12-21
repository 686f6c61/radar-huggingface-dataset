# loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

Qwen2.5-Coder-7B-Instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `qwen2.5-coder-7b-instruct-q4_k_m.gguf` de Qwen/Qwen2.5-Coder-7B-Instruct-GGUF. Lo publica el usuario loom-draft dentro del ecosistema Loom, un stack de inferencia para GPUs AMD basado en ROCm/hrx-system, y su objetivo es servir ese modelo de 7B en hardware AMD Strix Halo con un runtime propio (loom-serve) que expone una API compatible con OpenAI.

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en generacion de codigo e instrucciones, con una ventana de contexto de 32.768 tokens en el modelo original (el preset de este paquete fija 40.960 tokens por peticion). El paquete no modifica pesos: es una reempaquetado de inferencia, por lo que las capacidades del modelo son las del checkpoint Qwen original, mientras que lo diferencial aqui es el motor de ejecucion y los datos de rendimiento medidos en Strix Halo.

Es relevante ahora porque Loom es un runtime emergente para acelerar LLMs en GPUs AMD integradas de gran ancho de banda, y este paquete publica una comparativa directa frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, mostrando ventajas de decodificacion en contexto largo (+30 % a 32k tokens) pero penalizaciones claras en prefill con documentos largos (-83 % a 32k). El paquete se marca explicitamente como "draft runtime": requiere compilar loom-serve desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct, checkpoint GGUF Q4_K_M) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom; 32.768 tokens en el modelo Qwen2.5-Coder-7B-Instruct original |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint incluido en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: reempaqueta el GGUF `qwen2.5-coder-7b-instruct-q4_k_m.gguf` de Qwen2.5-Coder-7B-Instruct en un formato Loom compuesto por programas `.loom` y una tarjeta `model.json`, generado con la herramienta loom-port (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime de loom-port. La generacion se hizo con loom-port "the generator alone, no LLM in the loop", es decir, sin participacion de un LLM en el proceso de portado.

El modelo subyacente Qwen2.5-Coder-7B-Instruct es un transformer decoder-only de 7B parametros especializado en codigo, con ventana de contexto de 32.768 tokens en el checkpoint original. El preset Loom configura 40.960 tokens por peticion, `max_tokens` de 4.096 y 1 peticion concurrente. El runtime Loom destaca por dos opciones de ejecucion: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). No hay datos sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa (el GGUF no tiene cabecera MTP ni hay drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto e instrucciones con el modelo Qwen2.5-Coder-7B-Instruct subyacente.
- Especializacion en generacion de codigo y tareas de programacion (heredada del checkpoint Qwen2.5-Coder).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion segun el preset Loom (32.768 en el modelo original).
- Maximo de 4.096 tokens de salida (`max_tokens` del preset).
- Concurrencia: 1 peticion concurrente.
- Tool calling: no determinado en la model card.
- Sampling: no determinado en la model card.
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.

## Casos de uso

- Asistente de programacion local en equipos con GPU AMD Strix Halo: el paquete sirve Qwen2.5-Coder-7B-Instruct a traves de una API OpenAI-compatible, de modo que editores e IDEs que ya hablan ese protocolo pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de integracion.
- Autocompletado y generacion de codigo en contexto largo: con 40.960 tokens por peticion, el modelo puede recibir repositorios o ficheros extensos como contexto; conviene tener en cuenta que el prefill cae a 158,9 tok/s en documentos de 32k, por lo que la primera respuesta sera lenta en prompts muy largos.
- Revision de codigo y explicacion de ficheros completos: el modelo acepta documentos de hasta 32k-40k tokens; para documentos de 8k-16k el prefill medido es de 521,1 y 296,1 tok/s respectivamente, aceptable para uso interactivo no critico.
- Chat multi-turno de asistencia tecnica: la decodificacion se mantiene en 45,9 tok/s con contexto de 2k y 28,4 tok/s a 32k, suficiente para conversaciones interactivas con historial largo.
- Despliegue en entornos con restricciones de licencia: la licencia MIT del paquete y del modelo base permite uso comercial sin restricciones de atribucion mas alla de la licencia MIT.
- Pruebas de rendimiento y portado de modelos a Loom: el paquete incluye datos de benchmark frente a llama.cpp ROCm en el mismo GGUF y runner, util para evaluar si Loom conviene en cargas de decodificacion (donde gana hasta +30 % en contexto largo) frente a cargas de prefill (donde pierde hasta -83 %).
- Integracion via Lemonade: el paquete se puede traer con `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom`, aunque la model card advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servirlo todavia.

## Benchmarks y rendimiento

Datos medidos en AMD DevLab Dispatch Strix Halo runners a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner, job y prompts. Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| decode tok/s, prompt corto | 48,0 | +3 % | — |
| decode tok/s, contexto 2k | 45,9 | +4 % | — |
| decode tok/s, contexto 32k | 28,4 | +30 % | — |
| prefill tok/s, documento 1k | 1343,6 | -4 % | — |
| prefill tok/s, documento 2k | 1097,9 | -21 % | — |
| prefill tok/s, documento 8k | 521,1 | -59 % | — |
| prefill tok/s, documento 16k | 296,1 | -74 % | — |
| prefill tok/s, documento 32k | 158,9 | -83 % | — |
| 4 streams, decode agregado | no medido | — | — |
| decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodologia de la model card: el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de +-3 % se considera empate. La roofline no se calculo. Medido el 2026-12-20 en un runner AMD Strix Halo (X2-LA03-S04-D02), Linux, con `loom-serve` del commit `85a695125d` de loom-port (hrx-system `cffb8e5`).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el checkpoint es Q4_K_M de 7B, pero la model card no publica cifras de VRAM).
- GPU recomendadas: AMD Strix Halo (es el hardware de los benchmarks); el runtime usa `--device=amdgpu://`, por lo que requiere GPU AMD con ROCm/hrx-system.
- Cabe en GPU consumer: no disponible; el paquete esta orientado a GPUs AMD integradas Strix Halo con ROCm, no a GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, pero la model card advierte que la version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`); Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom`, con la misma advertencia de version); `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: decodificacion de 48,0 tok/s en prompt corto, 45,9 tok/s a 2k y 28,4 tok/s a 32k; prefill de 1343,6 tok/s en 1k hasta 158,9 tok/s en 32k (Strix Halo, 85 W).
- Concurrencia: 1 peticion concurrente; no hay datos de 4 streams (fila sin medir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-loom (este paquete) | 7B | 40.960 (preset Loom); 32.768 original | MIT | Hugging Face, runtime Loom draft | Paquete de inferencia para AMD Strix Halo; requiere loom-serve del commit `85a695125d` |
| Qwen2.5-Coder-7B-Instruct (GGUF original) | 7B | 32.768 | MIT | Hugging Face, llama.cpp, Ollama, vLLM | Mismo checkpoint sin reempaquetar; sirve en cualquier runtime GGUF |
| llama.cpp ROCm (como motor, no modelo) | — | 65.536 configurado en el benchmark | MIT | Ampliamente disponible | En el mismo GGUF y runner, gana en prefill (-4 % a -83 % para Loom) y pierde en decode a 32k (+30 % para Loom) |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, otros coders de 7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit concreto.
- Solo GPU AMD: el despliegue usa `--device=amdgpu://` y ROCm/hrx-system; no hay soporte documentado para NVIDIA u otros aceleradores.
- Concurrencia limitada a 1 peticion concurrente; la fila de 4 streams no se midio.
- Prefill penalizado en documentos largos: -59 % a 8k, -74 % a 16k y -83 % a 32k frente a llama.cpp, lo que afecta a cargas con prompts muy largos.
- Tool calling y sampling: no determinados en la model card.
- Decodificacion especulativa no aplicable: el GGUF no tiene cabecera MTP ni hay drafter publicado para este modelo.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay verificacion publicada de que los kernels generados coincidan con la referencia de llama.cpp.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion proporcionada; son los del modelo Qwen2.5-Coder-7B-Instruct subyacente.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct (tambien MIT segun la model card).
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en fp16/bf16; no hay datos de evaluacion de calidad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50632584129
