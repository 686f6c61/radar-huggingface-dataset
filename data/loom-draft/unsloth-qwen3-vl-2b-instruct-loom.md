# loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-VL-2B-Instruct-GGUF`, en concreto la cuantizacion `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una conversión de formato orientada al runtime Loom para GPUs AMD (ROCm/hrx-system), con foco declarado en Strix Halo.

El modelo subyacente es Qwen3-VL-2B-Instruct, un modelo vision-language de 2.000 millones de parametros de la familia Qwen3-VL, capaz de procesar imagen y texto. La aportacion de este repositorio es el empaquetado para Loom: permite servir el GGUF mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), con un preset de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Es relevante ahora porque documenta el estado incipiente del ecosistema Loom para AMD: el propio autor advierte de que se trata de un runtime en borrador (`Draft runtime`) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir, y porque incluye una comparativa medida frente a llama.cpp ROCm en Strix Halo. La licencia es MIT y el pipeline declarado es `image-text-to-text`, aunque el runtime Loom todavia no soporta entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Qwen3-VL, vision-language) |
| Parametros totales | 2B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); el GGUF base admite hasta 65.536 en llama.cpp segun los argumentos de la comparativa |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El paquete no modifica el checkpoint: el autor indica explicitamente que se genera a partir del GGUF sin modificar `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf` mediante la herramienta `loom-port` (solo el generador, sin LLM en el bucle).

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: los programas `.loom` se generaron con `loom-port` en el commit `c78994a957`, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: el modelo subyacente Qwen3-VL la soporta, pero el runtime Loom la marca como no soportada (`❌ not supported by Loom (the upstream model has it)`).
- Tool calling / function calling: estado `?`, no determinado.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Razonamiento multi-paso y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Entrada o salida de audio: no aplicable.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con el preset incluido, de modo que un equipo con APU Strix Halo puede exponer un endpoint compatible con OpenAI en `127.0.0.1:8080` sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens por peticion, el modelo puede resumir o responder preguntas sobre documentos extensos (hasta ~32k tokens medidos en prefill) en entornos sin conexion a la nube.
- Evaluacion de runtimes alternativos a llama.cpp: el repositorio incluye una metodologia reproducible (mismos prompts, mismo runner, medianas de 6 sesiones) que sirve para comparar el rendimiento de Loom frente a llama.cpp ROCm en tareas de decode y prefill.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` permite incorporar el modelo a un servidor local gestionado, util para prototipos de asistentes en escritorio.
- Experimentacion con cuantizacion Q4_K_XL en hardware de gama integrada: al tratarse de un GGUF de 2B en cuantizacion mixta de 4 bits, es adecuado para validar calidad y latencia en equipos con memoria unificada limitada.
- Base para pipelines de vision-language en el futuro: aunque Loom no soporta imagen hoy, el checkpoint subyacente es `image-text-to-text`, por lo que el paquete puede servir como referencia para cuando el runtime anada esa capacidad.
- Benchmark de infraestructura en CI: el autor enlaza una ejecucion de GitHub Actions (DevLab Dispatch) que puede replicarse para medir regresiones de rendimiento del runtime.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1411` en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Los valores son medianas de 6 sesiones; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 143,5 | +1 % |
| Decode tok/s, contexto 2k | 125,3 | +5 % |
| Decode tok/s, contexto 32k | 38,3 | -11 % |
| Prefill tok/s, documento 1k | 6039,3 | +20 % |
| Prefill tok/s, documento 2k | 6200,0 | +28 % |
| Prefill tok/s, documento 8k | 4506,5 | +15 % |
| Prefill tok/s, documento 16k | 3551,5 | +18 % |
| Prefill tok/s, documento 32k | 2676,8 | +26 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Condiciones de medida: llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1`, sin ajuste de parametros en ninguno de los dos motores, sin drafting en ambos, medicion el 2026-12-18 en el runner X2-LA03-S03-D02 con hrx-loom `loom-serve` del commit `c78994a957` (hrx-system `4804a02`). El roofline no se calculo. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF de 2B en cuantizacion UD-Q4_K_XL, por lo que el peso ronda el orden de 1-1,5 GB en disco, pero el paquete reserva un pool fijo (`--pool_backing=fixed`) cuyo tamano no se detalla.
- GPU objetivo: AMD Strix Halo (APUs con memoria unificada) mediante ROCm/hrx-system y el backend `amdgpu://`. Las medidas se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- GPU NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte CUDA.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo; no hay datos para GPUs consumer NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilando desde el commit de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. llama.cpp solo aparece como referencia de comparativa, no como opcion de despliegue de este paquete.
- Latencia y throughput: 143,5 tok/s de decode en prompt corto, 125,3 tok/s a 2k de contexto, 38,3 tok/s a 32k, y prefill entre 2.676,8 y 6.200 tok/s segun longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` | 2B | 40.960 tokens (preset Loom) | `.loom` + `model.json`, runtime Loom (AMD ROCm) | MIT | Runtime en borrador, sin soporte de imagen en Loom |
| `unsloth/Qwen3-VL-2B-Instruct-GGUF` | 2B | hasta 65.536 en llama.cpp (segun argumentos de la comparativa) | GGUF, llama.cpp / otros | MIT (heredada) | Checkpoint base sin modificar; soporta imagen en el modelo |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 2B | 65.536 | GGUF, llama.cpp ROCm | MIT | Referencia de rendimiento: Loom gana en prefill (+15 a +28 %) y pierde en decode a 32k (-11 %) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: el autor advierte de que los programas provienen de `loom-port c78994a957` y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin entrada de imagen: aunque el pipeline declarado es `image-text-to-text` y el modelo subyacente soporta vision, Loom no la soporta en este paquete.
- Tool calling y muestreo: marcados como no determinados (`?`), por lo que no se recomienda asumir su funcionamiento en produccion sin validacion previa.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como `❌ no evidence` en la model card; no hay verificacion publicada frente a la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente; el rendimiento con 4 streams no se midio.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-11 %), relevante para cargas de generacion larga.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 2B en cuantizacion de 4 bits, cabe esperar precision limitada en tareas de razonamiento complejo.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime y la ausencia de pruebas de correccion desaconsejan su uso en produccion sin evaluacion propia.
- Nota sobre la busqueda web: los resultados devueltos corresponden a Loom (la aplicacion de grabacion de pantalla) y a la marca de ropa Loom, no al runtime Loom para AMD; no aportan informacion tecnica util sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50331184903
