# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF`, en su variante `Q4_K_M`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`) a partir del GGUF sin modificar; no es un modelo nuevo ni un fine-tune adicional, sino una portabilidad del checkpoint original al runtime Loom de AMD (ROCm/hrx-system).

El modelo subyacente es Qwen2.5-Coder-7B-Instruct en su version "abliterated" (un ajuste de direccion de rechazo que elimina las negativas del modelo instruct), con 7.000 millones de parametros y una ventana de contexto de 32.768 tokens por peticion. La relevancia de este paquete es de infraestructura: permite servir ese GGUF en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade, con un rendimiento medido superior a llama.cpp ROCm en decodificacion con contexto largo (hasta +30 % a 32k) y en prefill (+18 % a +25 %).

Es un artefacto en estado de borrador ("draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde el commit indicado, y las pruebas de correctitud (`kernel_tests`, `golden`, `compare`) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder); no se detalla en la informacion disponible |
| Parametros totales | 7B (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint subyacente es `Qwen2.5-Coder-7B-Instruct-abliterated`, un modelo de la familia Qwen2.5-Coder de 7.000 millones de parametros en arquitectura transformer decoder-only, sometido a un proceso de "abliteration" (modificacion de pesos para suprimir la direccion de rechazo) sobre la variante instruct. El paquete Loom no reentrena ni modifica el GGUF: `loom-port` genera programas `.loom` y una tarjeta `model.json` que describen como ejecutar ese mismo checkpoint en el runtime Loom.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones tecnicas del propio modelo (decodificacion especulativa, atencion lineal, etc.); de hecho, la model card indica que la decodificacion especulativa no aplica en este paquete porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y codigo: el checkpoint base es un modelo especializado en codigo de la familia Qwen2.5-Coder, orientado a generacion, completado y explicacion de codigo.
- Razonamiento y matematicas: capacidades heredadas del modelo instruct base; no se detallan en la informacion disponible.
- Tool calling / function calling: estado "not determined" en la tabla de features del paquete.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas de la ficha de Hugging Face figura como no disponible).
- Modo thinking: no aplica segun la model card ("reasoning / thinking: not applicable").
- Vision y audio: estado "not determined" para imagen y audio.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Concurrencia: 1 peticion concurrente.
- Tokens maximos de salida: 4.096 (preset `max_tokens`).

## Casos de uso

- Asistente de codigo en local sobre GPU AMD Strix Halo: el paquete permite servir el GGUF Q4_K_M con `loom-serve` o Lemonade en equipos con GPU integrada AMD, sin depender de CUDA, usando una API compatible con OpenAI.
- Autocompletado y generacion de codigo en editores: con 32.768 tokens de contexto por peticion, el modelo puede recibir archivos completos o varios ficheros de un proyecto y generar funciones o parches coherentes con el contexto.
- Procesamiento de documentos largos de codigo: el prefill medido de 1.113,5 tok/s a 32k tokens permite analizar repositorios o ficheros extensos en un tiempo razonable en hardware Strix Halo.
- Servicio de chat interno para equipos de desarrollo: el endpoint `/v1/chat/completions` permite integrarlo en herramientas internas con el mismo contrato que la API de OpenAI, con una sola peticion concurrente por instancia.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye mediciones comparativas frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir el rendimiento de Loom en decodificacion y prefill.
- Prototipado de pipelines de generacion de codigo sin restricciones de rechazo: al ser una variante abliterated, encaja en experimentos donde se quiere evitar que el modelo decline peticiones, siempre que el uso cumpla la licencia MIT y la normativa aplicable.
- Despliegue en entornos con memoria unificada: el formato Q4_K_M reduce la huella de memoria, lo que facilita ejecutar el modelo en equipos con memoria compartida entre CPU y GPU.

## Benchmarks y rendimiento

La model card incluye mediciones del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +2 % |
| Decode tok/s, contexto 2k | 45,7 | +4 % |
| Decode tok/s, contexto 32k | 28,5 | +30 % |
| Prefill tok/s, documento 1k | 1.781,2 | +24 % |
| Prefill tok/s, documento 2k | 1.779,5 | +25 % |
| Prefill tok/s, documento 8k | 1.583,2 | +20 % |
| Prefill tok/s, documento 16k | 1.392,6 | +20 % |
| Prefill tok/s, documento 32k | 1.113,5 | +18 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Notas de metodologia: sin drafting en ninguna de las dos partes; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %; medicion del 17-12-2026 en runner X2-LA03-S03-D04, Linux, `loom-serve` de loom-port `c78994a957`; roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint esta en cuantizacion Q4_K_M, lo que reduce la huella respecto a pesos de 16 bits, pero la model card no publica una cifra de memoria.
- GPU objetivo: AMD Strix Halo (ROCm/hrx-system); las mediciones se hicieron en runners AMD DevLab Dispatch.
- GPU consumer: el paquete esta orientado a GPUs AMD Strix Halo; no se documenta compatibilidad con NVIDIA ni con GPUs consumer de otras marcas.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom`) y, como alternativa para el mismo GGUF, llama.cpp ROCm.
- Nota de version: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: 47,9 tok/s en decodificacion con prompt corto, 45,7 tok/s a 2k y 28,5 tok/s a 32k; prefill de 1.781,2 tok/s con documento de 1k y 1.113,5 tok/s con 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom` | 7B | 32.768 tokens | 47,9 tok/s decode corto; 28,5 tok/s a 32k (Strix Halo) | MIT | Paquete Loom en Hugging Face (135 descargas) |
| `bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF` | 7B | 32.768 tokens (heredado del base) | No disponible | MIT | GGUF en Hugging Face |
| `Qwen2.5-Coder-7B-Instruct` (modelo original) | 7B | 32.768 tokens | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

El paquete Loom no aporta un modelo distinto, sino un runtime y unos programas generados para el mismo GGUF; la comparativa de calidad con otras variantes de Qwen2.5-Coder-7B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit de loom-port (`c78994a957`) que no esta incluido en hrx-loom 0.3.0 ni en Lemonade; sin compilar `loom-serve` desde ese commit no se pueden servir.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Variante abliterated: el modelo base ha sido modificado para suprimir el rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado o danoso; debe usarse con filtros y politicas de uso adecuadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de alucinacion en la informacion disponible.
- Concurrencia limitada: solo 1 peticion concurrente y 4.096 tokens maximos de salida en el preset.
- Idiomas: el campo de idiomas no esta disponible; no se puede confirmar el soporte multilingue.
- Tool calling, vision, audio y sampling: estado "not determined"; no deben asumirse en produccion.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del checkpoint base y de las dependencias del runtime.
- Hardware: orientado a AMD Strix Halo con ROCm; no hay datos de rendimiento en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50007877119
