# loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom

## Resumen

Este repositorio contiene un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf` de mradermacher, que a su vez deriva del modelo Qwen2.5-VL-7B-Instruct de Alibaba Qwen. El paquete lo publica el usuario loom-draft y se ha producido con la herramienta loom-port (commit `85a695125d`), sin ningún LLM en el bucle de generación, para el runtime Loom de ROCm/hrx-system.

El objetivo no es un modelo nuevo, sino una compilación específica para GPUs AMD (en concreto Strix Halo) que permite servir el GGUF original mediante `loom-serve` o Lemonade con una API compatible con OpenAI. La relevancia actual es de nicho: ofrece una alternativa a llama.cpp en hardware AMD con mejor rendimiento en decodificación con contexto largo (hasta un +31 % en contexto de 32k tokens), aunque con prefill más lento y sin soporte de entrada de imagen pese a que el modelo base es multimodal.

El modelo subyacente es un transformer de 7B parámetros con ventana de contexto de 40.960 tokens en este paquete, cuantizado en Q4_K_M y distribuido bajo licencia MIT. Es un borrador (draft runtime) que requiere compilar `loom-serve` desde el commit indicado, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-VL-7B-Instruct, modelo base multimodal) |
| Parametros totales | 7B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`), derivado de GGUF |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo base sí la tiene) |

## Arquitectura y entrenamiento

El paquete no reentrena ni modifica el modelo: empaqueta el GGUF Q4_K_M de Qwen2.5-VL-7B-Instruct tal cual, generando kernels y programas Loom con loom-port. La arquitectura subyacente es la del transformer Qwen2.5-VL-7B-Instruct, un modelo de visión-lenguaje de 7B parámetros. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en la información disponible.

La innovación técnica de este repositorio es el propio runtime Loom: un compilador y servidor para GPUs AMD que genera kernels específicos para el hardware (Strix Halo) y expone una API compatible con OpenAI. El paquete se sirve con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (memoria reservada de antemano). No hay decodificación especulativa: el GGUF no tiene cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, útil para documentos largos.
- Máximo de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: no aplicable en este paquete.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen2.5-VL sí la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Servicio de chat sobre documentos largos en hardware AMD: con 40.960 tokens de contexto por petición, el modelo puede procesar informes, contratos o documentación técnica extensa y responder preguntas sobre ellos en un entorno Strix Halo sin GPU NVIDIA.
- Sustitución de llama.cpp en despliegues ROCm: el paquete ofrece decodificación más rápida que llama.cpp en contexto largo (+31 % en 32k tokens), por lo que encaja en aplicaciones donde la latencia de generación con contexto grande es crítica.
- Prototipado de asistentes conversacionales en local: la API compatible con OpenAI permite integrar el modelo en clientes y frameworks existentes sin cambiar el código de cliente, usando `curl` o cualquier SDK OpenAI.
- Evaluación de rendimiento en GPUs AMD: el paquete incluye benchmarks reproducibles contra llama.cpp ROCm, útil para equipos que comparan motores de inferencia en Strix Halo a 85 W.
- Procesamiento por lotes de una sola petición: con 1 petición concurrente y 4.096 tokens de salida, es adecuado para tareas secuenciales como resumen de documentos o generación de respuestas largas donde no se necesita paralelismo.
- Investigación sobre runtimes alternativos: al ser un draft runtime generado con loom-port, sirve para validar el ecosistema Loom y reportar problemas antes de que hrx-loom 0.3.0 lo soporte oficialmente.

## Benchmarks y rendimiento

Benchmarks publicados en la model card, medidos en AMD DevLab Dispatch Strix Halo a 85 W contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +3 % |
| Decode tok/s, contexto 2k | 45,8 | +4 % |
| Decode tok/s, contexto 32k | 28,4 | +31 % |
| Prefill tok/s, documento 1k | 1335,2 | -4 % |
| Prefill tok/s, documento 2k | 1124,4 | -20 % |
| Prefill tok/s, documento 8k | 521,4 | -59 % |
| Prefill tok/s, documento 16k | 297,5 | -74 % |
| Prefill tok/s, documento 32k | 159,5 | -83 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplica | No aplica |

Metodología: mediana de 3 sesiones; Loom con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino de parámetros en ninguno de los dos motores. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medido el 2026-12-20 en un runner X2-LA03-S04-D02. El roofline no se calculó.

## Requisitos de hardware

- VRAM estimada: no disponible en la información del paquete. El GGUF de origen es Q4_K_M de un modelo de 7B, por lo que el peso en memoria ronda los 4-5 GB, pero el paquete no publica cifras de VRAM.
- GPU recomendadas: AMD Strix Halo (el benchmark se midió en runners AMD DevLab Dispatch Strix Halo a 85 W). No se mencionan otras GPU.
- Cabe en GPU de consumo: no disponible; el único hardware validado es Strix Halo.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom`, aunque la versión publicada todavía no puede servirlo), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: decode de 47,9 tok/s con prompt corto, 45,8 tok/s a 2k de contexto y 28,4 tok/s a 32k; prefill de 1335,2 tok/s con 1k, 521,4 tok/s con 8k y 159,5 tok/s con 32k (Strix Halo a 85 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (GGUF de mradermacher) | 7B | 40.960 en este paquete | MIT | Hugging Face | Mismo checkpoint; se sirve con llama.cpp |
| Este paquete Loom | 7B | 40.960 | MIT | Hugging Face | Draft runtime; requiere loom-serve compilado |
| llama.cpp ROCm (motor, no modelo) | No aplica | Configurable (`-c 65536`) | MIT | GitHub | Referencia de comparación en los benchmarks |

La comparación directa es contra el mismo GGUF servido con llama.cpp ROCm: Loom gana en decode con contexto largo (+31 % a 32k) pero pierde en prefill (hasta -83 % a 32k). No se proporcionan comparativas con otros modelos de 7B en la información disponible.

## Limitaciones y advertencias

- Es un draft runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- La entrada de imagen no está soportada por Loom, aunque el modelo base Qwen2.5-VL sí la admite; se pierde la capacidad multimodal.
- Concurrencia limitada a 1 petición simultánea, lo que restringe el despliegue en producción con múltiples usuarios.
- Prefill significativamente más lento que llama.cpp en documentos largos (hasta -83 % a 32k tokens), lo que penaliza cargas de trabajo con prompts extensos.
- No hay tool calling, ni modo de razonamiento, ni decodificación especulativa.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- El muestreo (sampling) figura como "no determinado".
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados en el paquete; son riesgos heredados del modelo base Qwen2.5-VL-7B-Instruct, no evaluados aquí.
- La licencia MIT del paquete permite uso comercial, pero conviene verificar la licencia del modelo base y del GGUF de origen antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom
- GGUF de origen: https://huggingface.co/mradermacher/Qwen2.5-VL-7B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50601597844
