# loom-draft/sergiogmn-Inkling-2-Mini-Cyber-loom

## Resumen

Inkling-2-Mini-Cyber (Q8_0) para AMD Loom es un paquete de despliegue en formato `.loom` (programas compilados y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `sergiogmn/Inkling-2-Mini-Cyber-GGUF`, concretamente el fichero `Inkling-2-Mini-Cyber-Q8_0.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom de ROCm/hrx-system.

No es un modelo nuevo ni un fine-tuning adicional: es una reempaquetadura de inferencia para GPU AMD (en concreto Strix Halo) que expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade. Su relevancia es de infraestructura: permite ejecutar un GGUF Q8_0 en hardware AMD con un runtime alternativo a llama.cpp ROCm, con mediciones publicadas de rendimiento frente a este último.

El paquete se publica como borrador de runtime: requiere una revisión concreta de `loom-port` (`85a695125d`, construida contra `hrx-system` `cffb8e5e85`) y no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve`. No hay información sobre la arquitectura interna, el tamaño paramétrico ni el dataset de entrenamiento del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un runtime Loom sobre un GGUF Q8_0; la arquitectura del modelo base no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` + `model.json` |
| Modelo base | sergiogmn/Inkling-2-Mini-Cyber-GGUF |
| Runtime | Loom (ROCm/hrx-system), `loom-serve` desde loom-port `85a695125d` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base (transformer, MoE, SSM u otra), ni el número de tokens de entrenamiento, ni si hubo RLHF/DPO. Lo único documentado es el formato de despliegue: el GGUF `Inkling-2-Mini-Cyber-Q8_0.gguf` se traduce mediante `loom-port` a programas `.loom` y una tarjeta `model.json`, generados sin intervención de un LLM en el bucle.

El runtime Loom introduce dos parámetros de ejecución relevantes: `completion_spin_ns=4294967295`, que activa espera activa (spin) para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elástica. Las mediciones publicadas usan la espera activa. No se documenta decodificación especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que todas las filas de benchmark de un solo stream se miden sin drafting.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con rendimiento medido en decodificación hasta 32k de contexto.
- Tool calling / function calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / thinking: marcado como "no aplicable" en el paquete Loom.
- Razonamiento con esfuerzo configurable (reasoning effort): "no determinado".
- Decodificación especulativa: "no aplicable" (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la model card.
- Entrada/salida de audio: "no aplicable".
- Muestreo (sampling): "no determinado".
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea; salida máxima de 4.096 tokens por preset.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar el GGUF Q8_0 en GPU AMD con `loom-serve` o Lemonade, usando el preset incluido, para cargas de un solo usuario donde el rendimiento de decodificación (29,8 tok/s en prompt corto, 26,9 tok/s a 2k y 19,1 tok/s a 32k) es suficiente para chat interactivo.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, mismo runner y mismos prompts; útil para decidir motor de inferencia en producción.
- Procesado de documentos largos de hasta 32k tokens: el paquete mide prefill de 59,1 tok/s a 32k y decodificación de 19,1 tok/s tras ese contexto, adecuado para resúmenes o preguntas sobre documentos extensos en un entorno de un solo stream.
- Integración con clientes OpenAI-compatibles: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier SDK o framework que hable el protocolo OpenAI sin adaptadores específicos.
- Prototipado de pipelines de agentes con contexto largo: aunque el tool calling no está determinado, el contexto de 40.960 tokens y la API estándar permiten probar flujos multi-turno y de recuperación aumentada antes de migrar a un runtime estable.
- Validación de cuantización Q8_0 en hardware AMD: comparar la salida del paquete Loom contra la referencia de llama.cpp sobre el mismo GGUF para detectar divergencias (la model card incluye gates de correctitud `kernel_tests`, `golden`, `compare` y `kl`, todos sin evidencia registrada en el momento de la publicación).
- Despliegue en entornos con límite de potencia: las mediciones se hicieron con runners AMD DevLab Dispatch Strix Halo a 85 W, un escenario representativo de equipos compactos o de borde con GPU integrada AMD.

## Benchmarks y rendimiento

Rendimiento de Loom frente a la mejor implementación de llama.cpp (ROCm o Vulkan), mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, medición del 2026-12-20:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 29,8 | -4 % | no calculado |
| Decode tok/s, contexto 2k | 26,9 | -1 % | no calculado |
| Decode tok/s, contexto 32k | 19,1 | +3 % | no calculado |
| Prefill tok/s, documento 1k | 305,4 | -50 % | no calculado |
| Prefill tok/s, documento 2k | 260,7 | -61 % | no calculado |
| Prefill tok/s, documento 8k | 181,3 | -73 % | no calculado |
| Prefill tok/s, documento 16k | 111,2 | -82 % | no calculado |
| Prefill tok/s, documento 32k | 59,1 | -89 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no calculado |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Notas metodológicas de la model card: comparación contra llama.cpp ROCm `llamacpp-rocm/b1413` con los argumentos `-ngl 99 -cram 0 -c 65536 -np 1`; Loom servido con espera activa; valores mediana de 3 sesiones (mediana de muestras por sesión: 3 muestras para `decode_2k`, una muestra para el resto); sin barrido de ajuste en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate por ruido del mismo runner. Roofline no calculado. Los runners varían entre sesiones. Fuente: DevLab Dispatch run 50638588477.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q8_0 y el preset Loom reserva un pool de memoria fijo (`--pool_backing=fixed`), pero no se publica la cifra de VRAM.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch, identificador X2-LA05-S01-D06), con el dispositivo configurado como `amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a AMD con ROCm/hrx-system, no se menciona soporte en NVIDIA ni en GPU consumer discretas.
- Límite de potencia de las mediciones: 85 W.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), o Lemonade (`lemonade pull loom-draft/sergiogmn-Inkling-2-Mini-Cyber-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no sirven estos programas.
- Latencia y throughput: decodificación de 29,8 tok/s en prompt corto, 26,9 tok/s a 2k y 19,1 tok/s a 32k; prefill de 305,4 tok/s a 1k, 260,7 tok/s a 2k, 181,3 tok/s a 8k, 111,2 tok/s a 16k y 59,1 tok/s a 32k. El prefill es entre un 50 % y un 89 % más lento que llama.cpp según el tamaño del documento.
- Concurrencia: 1 petición concurrente; el preset limita la salida a 4.096 tokens.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Cyber (Loom, Q8_0) | llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF | hrx-loom 0.3.0 / Lemonade publicados |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF Q8_0 directo | No pueden servir este paquete |
| Decode, prompt corto | 29,8 tok/s | ~4 % mejor (margen -4 %) | no aplicable |
| Decode, 32k | 19,1 tok/s | ~3 % peor (margen +3 %) | no aplicable |
| Prefill, 1k | 305,4 tok/s | ~2× mejor (margen -50 %) | no aplicable |
| Prefill, 32k | 59,1 tok/s | ~9× mejor (margen -89 %) | no aplicable |
| Contexto | 40.960 tokens por petición | 65.536 configurado (`-c 65536`) | no disponible |
| Licencia | MIT | MIT (hereda del modelo base) | MIT |
| Disponibilidad | Borrador de runtime, requiere compilación | Estable | No sirve este paquete |

No se dispone de datos para comparar con otros modelos de la misma categoría (mismo tamaño o misma tarea), porque no se publican parámetros ni benchmarks de calidad del modelo base.

## Limitaciones y advertencias

- Paquete en estado de borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Prefill entre un 50 % y un 89 % más lento que llama.cpp ROCm según el tamaño del documento, lo que penaliza cargas con prompts largos o procesado de documentos extensos.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset, insuficiente para servidores multiusuario o generaciones muy largas.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Entrada de imagen no soportada en Loom aunque el modelo upstream sí la soporta; audio no aplicable.
- Tool calling, reasoning effort y muestreo figuran como "no determinado": no hay garantía de que funcionen en producción.
- Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen sin evidencia registrada, por lo que no hay validación publicada de equivalencia numérica frente a la referencia de llama.cpp.
- Roofline no calculado y runners distintos entre sesiones: los márgenes de rendimiento tienen ruido de ±3 %.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma: no disponible; no se publica información sobre el modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado antes de desplegar.
- El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos no están alojados aquí sino resueltos por `loom-fetch`; conviene verificar la integridad de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/sergiogmn-Inkling-2-Mini-Cyber-loom
- Modelo base GGUF: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50638588477
