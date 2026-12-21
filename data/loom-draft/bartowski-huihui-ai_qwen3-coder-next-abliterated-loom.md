# loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado Q4_K_M de `bartowski/huihui-ai_Qwen3-Coder-Next-abliterated`. El modelo subyacente es una variante "abliterated" (eliminación de rechazos mediante edición de pesos) de Qwen3-Coder-Next, orientada a generación de código, empaquetada para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom` y el stack ROCm/hrx-system.

El paquete está pensado para hardware AMD Strix Halo (APU con memoria unificada) y ofrece una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que demuestra la portabilidad de checkpoints GGUF a un runtime alternativo a llama.cpp con mediciones de rendimiento comparativas publicadas, aunque se trata de un "draft runtime" que requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

La información disponible no incluye detalles sobre el modelo base Qwen3-Coder-Next (parámetros, contexto original, datos de entrenamiento), por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Coder-Next; el paquete Loom no documenta la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (memoria unificada), runtime ROCm/hrx-system |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no está documentada en la información proporcionada. El paquete Loom se genera a partir del GGUF `huihui-ai_Qwen3-Coder-Next-abliterated-Q4_K_M.gguf` de bartowski, que a su vez deriva de una variante "abliterated" de Qwen3-Coder-Next publicada por huihui-ai. La técnica "abliterated" consiste en modificar los pesos del modelo para suprimir la dirección de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ciertas peticiones; no se dispone de detalles sobre el procedimiento exacto aplicado en esta variante.

`loom-port` (commit `85a695125d`) genera los programas `.loom` sin intervención de un LLM en el bucle, compilando kernels contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime. El paquete no incluye cabecera MTP (multi-token prediction) en el GGUF ni un drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. Tampoco hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y código: el modelo base es Qwen3-Coder-Next, orientado a tareas de programación, aunque el paquete Loom no documenta capacidades específicas verificadas.
- API compatible con OpenAI: expone `/v1/chat/completions` en el puerto 8080 mediante `loom-serve`.
- Contexto de 40.960 tokens por petición, con soporte medido de prompts de hasta 32k tokens en los benchmarks de prefill.
- Concurrencia limitada a 1 petición simultánea.
- Límite de salida de 4.096 tokens configurado en el preset.
- Tool calling / function calling: no determinado (marcado como "?" en la tarjeta).
- Modo de razonamiento / thinking: no aplicable según la tarjeta.
- Entrada de imagen y audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local sobre hardware AMD Strix Halo: el paquete permite servir el modelo cuantizado Q4_K_M con una API OpenAI-compatible, adecuado para entornos de desarrollo sin GPU NVIDIA donde se quiera un asistente de código con contexto de 40.960 tokens.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en el mismo hardware y con los mismos prompts, útil para equipos que evalúan Loom como backend de inferencia.
- Prototipado de agentes de código con ventanas de contexto largas: con 40.960 tokens de contexto y hasta 32k medidos en prefill, puede procesar documentos extensos o repositorios medianos en una sola petición, siempre que se acepte la limitación de 1 petición concurrente.
- Despliegue en estaciones de trabajo con APU AMD: al ejecutarse sobre memoria unificada de Strix Halo con `--pool_backing=fixed`, es una opción para entornos donde no hay VRAM dedicada suficiente.
- Experimentación con modelos "abliterated": útil para investigadores que estudian el efecto de la edición de pesos sobre el comportamiento de rechazo en modelos de código, con la advertencia de que no hay evidencias de correctitud publicadas.
- Integración vía Lemonade: el paquete se puede obtener con `lemonade pull`, lo que facilita su incorporación a flujos de trabajo que ya usan ese servidor, aunque con la limitación del runtime draft.

## Benchmarks y rendimiento

El paquete publica mediciones de rendimiento comparativas frente a llama.cpp ROCm en AMD DevLab Dispatch Strix Halo a 85 W:

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 44,1 | -18 % |
| Decode tok/s, contexto 2k | 43,0 | -18 % |
| Decode tok/s, contexto 32k | 33,8 | -24 % |
| Prefill tok/s, documento 1k | 739,7 | -20 % |
| Prefill tok/s, documento 2k | 800,4 | -17 % |
| Prefill tok/s, documento 8k | 773,7 | -23 % |
| Prefill tok/s, documento 16k | 772,2 | -17 % |
| Prefill tok/s, documento 32k | 680,8 | -18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: comparación contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts; Loom servido con espera activa (`completion_spin_ns=4294967295`); medianas de 3 sesiones; sin ajuste de parámetros en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-19 en un runner X2-LA05-S01-D07. El roofline no se calculó.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`) aparecen como "sin evidencia".

## Requisitos de hardware

- VRAM / memoria: no disponible de forma explícita; el paquete está orientado a AMD Strix Halo con memoria unificada y el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W. No hay datos para NVIDIA ni para GPUs discretas AMD.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull`). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decode de 44,1 tok/s con prompt corto y 33,8 tok/s a 32k de contexto; prefill entre 680,8 y 800,4 tok/s según el tamaño del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3-Coder-Next abliterated Q4_K_M) | no disponible | 40.960 tokens | 44,1 tok/s decode (prompt corto), 33,8 tok/s a 32k; ~18-24 % por debajo de llama.cpp ROCm | MIT | Hugging Face, runtime draft |
| llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF | no disponible | 65.536 tokens configurados (`-c 65536`) | Mejor que Loom en todas las filas medidas (referencia) | MIT (runtime) | Ampliamente disponible |
| GGUF base `bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF` | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos para comparar con otros modelos de código de tamaño similar (por ejemplo, variantes de Qwen2.5-Coder o DeepSeek-Coder) porque la información proporcionada no incluye sus especificaciones.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencias de correctitud: las puertas `kernel_tests`, `golden` y `compare` aparecen como "sin evidencia", por lo que no hay garantía de que la salida coincida con la referencia de llama.cpp.
- Modelo "abliterated": la supresión de rechazos puede aumentar la probabilidad de respuestas inapropiadas o inseguras; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni benchmarks de fidelidad para este checkpoint.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Sin soporte de tool calling confirmado (marcado como "no determinado").
- Sin decodificación especulativa (no hay cabecera MTP ni drafter para este modelo).
- Rendimiento entre un 17 % y un 24 % por debajo de llama.cpp ROCm en las métricas medidas; el margen se amplía a contextos largos (32k).
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3-Coder-Next y de la variante abliterated no se detalla en la información disponible; conviene verificar antes de uso comercial.
- Idiomas soportados no documentados.
- Medido únicamente en AMD Strix Halo a 85 W; no hay datos para otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-huihui-ai_Qwen3-Coder-Next-abliterated-loom
- GGUF base: https://huggingface.co/bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50530776267
