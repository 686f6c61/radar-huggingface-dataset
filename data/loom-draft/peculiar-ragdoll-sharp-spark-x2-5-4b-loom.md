# loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom

## Resumen

Sharp-Spark-X2.5-4B en formato Loom es un paquete de ejecución (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF original `peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF`, en su cuantización Q4_K_XL. No es un modelo nuevo ni un reentrenamiento: es una portabilidad del mismo GGUF al runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientada específicamente a Strix Halo (APU AMD con memoria unificada).

El interés del paquete es de infraestructura más que de modelado: demuestra el rendimiento de Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF. Según las mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, Loom obtiene 60,6 tok/s de decode en prompt corto (-12 % frente al mejor llama.cpp), 44,4 tok/s con 32k de contexto (-4 %) y entre 1954,7 y 2558,6 tok/s de prefill (+32 % a +39 % frente a llama.cpp). El contexto servido es de 40.960 tokens por petición, con una sola petición concurrente y 4.096 tokens máximos de salida.

El estado del proyecto es de borrador: los programas se generaron con el commit `85a695125d` de loom-port y requieren un `loom-serve` compilado desde ese mismo commit, ya que las versiones publicadas (hrx-loom 0.3.0 y Lemonade) todavía no pueden servirlos. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible); empaquetado como runtime Loom sobre GGUF |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF de origen); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Modelo base | peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |
| Descargas / likes | 133 descargas, 0 likes |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de atención, número de capas, dimensiones, uso de GQA o MLA) ni sobre su proceso de entrenamiento: no se indican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El nombre sugiere un modelo de 4B parámetros, pero no hay datos verificables en la información proporcionada.

Lo que sí está documentado es la capa de portabilidad: `loom-port` (commit `85a695125d`, sin LLM en el bucle) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El paquete se sirve con `loom-serve` y admite dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es la configuración usada en las mediciones), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, útil para documentos largos.
- Salida limitada a 4.096 tokens por respuesta en el preset incluido.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado; no se documenta el uso de etiquetas think.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación de rendimiento de runtimes AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo hardware; el autor publica el método completo (mediana de 3 sesiones, mismos prompts, mismos runners) y los datos brutos en `info.json`.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1954,7 tok/s a 32k, el modelo es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en una APU Strix Halo.
- Asistente conversacional de un solo usuario: la concurrencia de 1 petición y el decode de 60,6 tok/s en prompt corto encajan con un uso interactivo individual, no con servicio multiusuario.
- Desarrollo y depuración de kernels y runtime: los programas `.loom` generados permiten probar el stack hrx-loom/ROCm en Strix Halo antes de que las versiones estables lo soporten.
- Integración en Lemonade: el flujo documentado (`lemonade pull loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom`) permite desplegar el paquete desde el gestor de modelos de Lemonade una vez que la versión de hrx-loom incluya el commit necesario.
- Experimentación con cuantización Q4_K_XL en memoria unificada: al ser un GGUF de 4B en Q4, encaja en el presupuesto de memoria de una APU y permite medir el equilibrio entre calidad y velocidad en ese formato.
- Base para fine-tuning o portabilidad posterior: al ser un paquete MIT sobre un GGUF público, puede reutilizarse como punto de partida para generar nuevos paquetes Loom con `loom-port`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y mismo runner. Valores en tokens por segundo; margen calculado como (Loom / mejor llama.cpp - 1) × 100 %.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 60,6 | -12 % |
| Decode, contexto 2k | 58,9 | -7 % |
| Decode, contexto 32k | 44,4 | -4 % |
| Prefill, documento 1k | 2452,3 | +39 % |
| Prefill, documento 2k | 2551,4 | +37 % |
| Prefill, documento 8k | 2558,6 | +36 % |
| Prefill, documento 16k | 2229,2 | +32 % |
| Prefill, documento 32k | 1954,7 | +37 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para decode_2k y una para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguna de las filas de un stream. Medido el 2026-12-20 en el runner X2-LA05-S01-D05, Linux, con `loom-serve` del commit `85a695125d` de loom-port. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra explícita; el modelo es un GGUF de 4B en Q4_K_XL y el hardware de referencia es una APU AMD Strix Halo con memoria unificada, por lo que el peso ocupa unos pocos gigabytes y comparte memoria con el sistema.
- GPU recomendadas: AMD Strix Halo (ROCm). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el stack Loom/hrx-system está orientado a AMD y no se documenta soporte para GPUs NVIDIA.
- Despliegue: `loom-serve` (requiere compilarlo desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`) cuando la versión de hrx-loom lo soporte. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: 60,6 tok/s de decode en prompt corto, 44,4 tok/s a 32k de contexto, prefill de 1954,7 a 2558,6 tok/s según longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Aspecto | Sharp-Spark-X2.5-4B (Loom) | Sharp-Spark-X2.5-4B (llama.cpp ROCm) | Modelos 4B comparables |
|---|---|---|---|
| Parametros | 4B | 4B | no disponible |
| Contexto | 40.960 tokens | 65.536 configurado en el servidor de referencia | no disponible |
| Decode, prompt corto | 60,6 tok/s | ~68,9 tok/s (Loom -12 %) | no disponible |
| Prefill, 32k | 1954,7 tok/s | ~1426,8 tok/s (Loom +37 %) | no disponible |
| Licencia | MIT | MIT | no disponible |
| Disponibilidad | Paquete Loom en HF, runtime en borrador | GGUF público en HF | no disponible |

La comparación relevante es entre motores de inferencia sobre el mismo modelo y hardware, no entre modelos distintos. No se dispone de datos de otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `85a695125d` y no los pueden servir hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay validación publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens en el preset.
- Decode entre un 4 % y un 12 % más lento que llama.cpp ROCm; la ventaja de Loom está en el prefill.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no deben asumirse en producción.
- Sin soporte de imagen ni audio; decodificación especulativa no aplicable.
- Idiomas soportados no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Dependencia de hardware AMD Strix Halo y del stack ROCm/hrx-system; no hay ruta documentada para NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom
- Modelo base (GGUF): https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch run 50624720351): https://github.com/loom-fun/loom-port/actions/runs/50624720351
