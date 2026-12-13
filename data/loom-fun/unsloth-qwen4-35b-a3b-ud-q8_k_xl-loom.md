# loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantización `UD-Q8_K_XL`. Lo publica el usuario `loom-fun` y su función es servir el modelo Qwen4-35B-A3B (arquitectura MoE, 35 mil millones de parámetros totales y 3 mil millones activos por token, según la nomenclatura del nombre) sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" mediante el runtime `loom-serve` del ecosistema Loom (ROCm/hrx-system). El paquete se generó con el flujo `loom-skills`.

La relevancia de esta ficha es operativa: el autor aporta mediciones de rendimiento comparadas con llama.cpp ROCm sobre el mismo GGUF y el mismo runner, con decodificación especulativa MTP y presets de contexto que llegan a 1.048.576 tokens. Es, por tanto, un artefacto de inferencia y una referencia de rendimiento en GPUs integradas AMD, no una nueva versión del modelo.

El modelo subyacente es multimodal (pipeline `image-text-to-text`) y admite modo de razonamiento opcional, aunque no se dispone de la model card original de Qwen4-35B-A3B en la información proporcionada, por lo que muchos datos de entrenamiento y benchmarks aparecen como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el nombre del modelo; detalles no disponibles |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens con el preset `chat-1m`; preset por defecto no especificado |
| Tipos de cuantización | GGUF `UD-Q8_K_XL` (unsolth dynamic quant, 2 shards); borrador MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |
| Pipeline | image-text-to-text (visión + texto) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (ROCm, `amdgpu://`) |
| Decodificación especulativa | MTP (multi-token prediction), profundidad de borrador 2 en Loom |
| Descargas / likes | 1552 / 0 |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base: no se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí describe es la arquitectura de despliegue. Se sirve el GGUF `UD-Q8_K_XL` (cuantización dinámica de Unsloth en dos shards) mediante `loom-serve`, con un preset de chat y un preset `chat-1m` que reserva memoria para peticiones de hasta 1.048.576 tokens con `--pool_backing=elastic` y `--memory_bytes=110000000000` (110 GB). El preset por defecto usa `--pool_backing=fixed`, que compromete el pool de memoria por adelantado.

La innovación técnica destacable es la integración de decodificación especulativa mediante un modelo borrador MTP (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) con profundidad de borrador 2 y una puerta de decisión que activa o desactiva el drafting según la carga (en el escenario de 4 streams aceptó el 66 % de los tokens propuestos). El servidor también permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), configuración usada en todas las mediciones del autor.

## Capacidades

- Generación de texto conversacional multi-turno servida por API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), por lo que se le supone entrada visual; el alcance exacto no está documentado en la información disponible.
- Modo de razonamiento opcional: la petición de ejemplo desactiva el pensamiento con `chat_template_kwargs: {"enable_thinking": false}`, lo que implica que el modelo soporta etiquetas think y modo thinking activable.
- Decodificación especulativa MTP para acelerar la generación.
- Contexto extremo de hasta 1.048.576 tokens en el preset `chat-1m`.
- Servicio concurrente: el autor mide 4 streams en paralelo con agregación de throughput.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue local en estaciones con APU Strix Halo: usar `lemonade pull loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom` para tener un asistente multimodal en una máquina sin GPU discreta, aprovechando los 58-60 tok/s de decodificación medidos.
- Análisis de documentos muy largos: con el preset `chat-1m` se pueden enviar peticiones de hasta 1.048.576 tokens; el autor documenta una petición de 1.048.488 tokens completada en 940 s, adecuada para resumir o extraer información de corpus completos.
- Procesamiento por lotes con concurrencia moderada: los 4 streams agregados a 122,9-127,2 tok/s permiten servir varias conversaciones simultáneas en un solo nodo para prototipos o entornos de desarrollo de equipo.
- Asistente con entrada de imágenes: al ser un modelo image-text-to-text, encaja en flujos de descripción de capturas, extracción de texto de imágenes o preguntas sobre documentos escaneados, siempre que se valide la calidad visual del checkpoint base.
- Razonamiento con modo thinking controlable: pipelines que necesitan trazas de razonamiento pueden activar el modo thinking y desactivarlo en consultas simples para reducir latencia.
- Evaluación comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismas prompts, útil para decidir el stack de inferencia en hardware AMD.
- Integración en aplicaciones vía API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar el modelo a frameworks existentes sin adaptadores propios.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1397` con el mismo GGUF, runner y prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, sampling recomendado | 59,8 | +108 % | 97 % |
| Decode tok/s, prompt corto, greedy | 59,1 | +104 % | 96 % |
| Decode tok/s, contexto 2k, sampling recomendado | 50,0 | +83 % | 92 % |
| Decode tok/s, contexto 2k, greedy | 65,4 | +117 % | 90 % |
| Decode tok/s, contexto 32k, sampling recomendado | 53,7 | — | 93 % |
| Decode tok/s, contexto 32k, greedy | 55,9 | +108 % | 94 % |
| Prefill tok/s, documento 1k | 1945,3 | +142 % | 34 % |
| Prefill tok/s, documento 2k | 2387,8 | +176 % | 32 % |
| Prefill tok/s, documento 8k | 2574,5 | +175 % | 38 % |
| Prefill tok/s, documento 16k | 2422,8 | +176 % | 39 % |
| Prefill tok/s, documento 32k | 2336,0 | +195 % | 45 % |
| 4 streams, decode agregado, sampling recomendado | 122,9 | +70 % | 48 % |
| 4 streams, decode agregado, greedy | 127,2 | +64 % | 49 % |
| Tokens borrador aceptados (speculative decoding) | 69 % | n/a | n/a |

Además, el preset `chat-1m` midió 58,3 tok/s de decode, 57,4 tok/s a 32k de contexto y 126,1 tok/s con 4 streams (run 47728693157). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada; el preset `chat-1m` reserva 110 GB (`--memory_bytes=110000000000`), lo que exige la configuración de mayor memoria de la plataforma.
- El preset por defecto con `--pool_backing=fixed` compromete el pool de memoria por adelantado; hay que dimensionarlo según la VRAM/memoria unificada disponible.
- Al ser un GGUF Q8_K_XL de 35B totales, el peso de los pesos ronda varias decenas de GB; no se indica la cifra exacta en la información disponible.
- GPU recomendadas: el paquete está pensado para `amdgpu://` (ROCm) en Strix Halo; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`), `loom-fetch` para descargar el paquete y Lemonade como cliente de instalación alternativa.
- Throughput medido: 58-66 tok/s de decode en un stream, 122,9-127,2 tok/s agregados en 4 streams, prefill de 1945-2574 tok/s según longitud del documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, Loom) | 35B totales / 3B activos | hasta 1.048.576 | MIT | Hugging Face (loom-fun) | Optimizado para Strix Halo con loom-serve y MTP |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | MIT (según este paquete) | Hugging Face (unsloth) | Mismo checkpoint GGUF sin empaquetar; compatible con llama.cpp |
| llama.cpp ROCm b1397 (runtime) | n/a | según `-c` (medido con 65536) | MIT | GitHub | Referencia de rendimiento del autor; 83-195 % más lento en las métricas medidas |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un paquete de despliegue, no un modelo nuevo: cualquier limitación de calidad, sesgo o alucinación proviene del checkpoint Qwen4-35B-A3B subyacente, del que no se aporta documentación.
- Los benchmarks miden rendimiento, no calidad: no hay resultados de MMLU, HumanEval ni similares que permitan evaluar la precisión del modelo.
- Las mediciones proceden de runners de AMD DevLab que difieren entre sesiones; los márgenes dentro de ±3 % se consideran empate según el propio autor.
- El preset `chat-1m` requiere 110 GB de memoria y una petición de contexto máximo tardó 940 s, por lo que no es apto para cargas interactivas de baja latencia.
- El paquete está orientado a Strix Halo con ROCm; no se documenta funcionamiento en CUDA ni en GPUs discretas convencionales.
- La licencia MIT se declara en este paquete, pero conviene verificar los términos del modelo base y de los pesos originales antes de uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos ni robustez multilingüe.
- El repositorio tiene 0 likes y pocas señales de validación comunitaria; trátese como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente de instalación): https://lemonade-server.ai/docs/guide/install/
- Run de referencia DevLab Dispatch 47728693157: https://github.com/loom-fun/loom-skills/actions/runs/47728693157
