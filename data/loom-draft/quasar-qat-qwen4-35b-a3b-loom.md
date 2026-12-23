# loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom

## Resumen

QUASAR-QAT-Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-draft para ejecutar el checkpoint GGUF QUASAR-QAT/Qwen4-35B-A3B-GGUF, en concreto el fichero `Qwen4-35B-A3B-QUASAR-Q4_K_XL-00001-of-00002.gguf`, sobre GPUs AMD mediante el runtime Loom de ROCm/hrx-system. No es un modelo entrenado desde cero ni un fine-tune propio: los pesos son los del checkpoint GGUF referenciado, sin modificar, y el paquete aporta los programas generados con la herramienta loom-port (generador automático, sin LLM en el bucle) para que el runtime Loom pueda servirlos.

El interés del paquete es de infraestructura más que de modelado: demuestra la ejecución de un modelo MoE de 35B parámetros totales y 3B activos (según la nomenclatura A3B del checkpoint base) en un APU AMD Strix Halo con un límite de potencia de 85 W, con un rendimiento de decodificación declarado de 50,0 tok/s en prompt corto y 48,0 tok/s con 32k de contexto, un 11-15 % por encima de llama.cpp ROCm en esas mismas pruebas. El prefill, en cambio, es entre un 79 % y un 80 % más lento que llama.cpp en documentos de 1k a 32k tokens.

Se trata de un borrador de runtime: los programas se generaron contra una revisión concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de loom-port. La licencia declarada es MIT y el modelo tiene 76 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base con nomenclatura MoE, 35B totales / 3B activos; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | 35B (según el identificador del checkpoint base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el identificador del checkpoint base Qwen4-35B-A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); llama.cpp se ejecutó con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_XL (fichero GGUF de dos partes: `Qwen4-35B-A3B-QUASAR-Q4_K_XL-00001-of-00002.gguf`); no se listan otras cuantizaciones en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`) más `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Estilo OpenAI: `/v1/chat/completions` |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado para este modelo exacto) |
| Entrada de imagen | no soportada en Loom (el modelo upstream sí la tiene) |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del checkpoint base más allá de lo que sugiere su nombre (Qwen4-35B-A3B, es decir, una familia Qwen 4 con 35B parámetros totales y 3B activos, lo que implica un diseño de mezcla de expertos). No se publican número de capas, tipo de atención, dimensión de las cabezas, ni detalles del entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se documenta el proceso de cuantización QAT del checkpoint QUASAR-QAT, salvo que se trata de una cuantización Q4_K_XL etiquetada como QAT.

Lo que sí documenta este paquete es la capa de ejecución: los programas `.loom` se generaron con loom-port en el commit `85a695125d`, compilados contra ROCm/hrx-system en el commit `cffb8e5e85` con backports de runtime propios de loom-port. El runtime Loom expone la API de chat, fija el pool de memoria con `--pool_backing=fixed` y permite espera activa de finalizaciones de GPU con `completion_spin_ns=4294967295` (la configuración usada en las mediciones de rendimiento). No hay innovaciones de decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición en el preset Loom.
- Salida limitada a 4.096 tokens por petición (valor del preset `max_tokens`).
- Tool calling: estado no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: estado no determinado en la tarjeta del paquete.
- Effort de razonamiento: estado no determinado en la tarjeta del paquete.
- Muestreo: estado no determinado en la tarjeta del paquete.
- Concurrencia: 1 petición simultánea.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream sí la tiene.
- Audio: no aplicable.
- Multilingüismo: no disponible (no se declaran idiomas).

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el paquete está pensado para ejecutar un modelo de 35B totales en hardware AMD de consumo con 85 W de límite de potencia, con 50 tok/s de decodificación en prompt corto, suficiente para un chat interactivo de un solo usuario.
- Procesamiento de documentos largos con contexto de hasta 40k tokens: el modelo mantiene 48,0 tok/s de decodificación con 32k de contexto, lo que permite resumir o responder preguntas sobre documentos extensos en local, aunque el prefill a ~224 tok/s implica varios minutos para documentos de 32k tokens.
- Prototipado de aplicaciones con API OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080` sin adaptadores, útil para validar flujos de chat antes de migrar a un backend de producción.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología reproducible contra llama.cpp ROCm `llamacpp-rocm/b1412` en los runners DevLab Dispatch, por lo que sirve como base para medir el rendimiento de Loom frente a llama.cpp con el mismo GGUF y las mismas peticiones.
- Investigación sobre cuantización QAT en MoE: al ser un GGUF Q4_K_XL etiquetado como QAT con 3B parámetros activos, es un caso de estudio para analizar la degradación de calidad de cuantizaciones agresivas en modelos de mezcla de expertos.
- Despliegue de un asistente de código o razonamiento de un solo usuario en estación de trabajo Linux con GPU AMD: el modelo base Qwen4-35B-A3B es de propósito general, pero conviene validar antes las capacidades de tool calling y thinking, que la tarjeta deja como "no determinadas".

## Benchmarks y rendimiento

Mediciones del paquete en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y las mismas peticiones (mediana de 3 sesiones; Loom con espera activa):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 50,0 | +11 % | no calculado |
| Decode tok/s, contexto 2k | 49,2 | +11 % | no calculado |
| Decode tok/s, contexto 32k | 48,0 | +15 % | no calculado |
| Prefill tok/s, documento 1k | 223,9 | -79 % | no calculado |
| Prefill tok/s, documento 2k | 224,5 | -79 % | no calculado |
| Prefill tok/s, documento 8k | 223,2 | -80 % | no calculado |
| Prefill tok/s, documento 16k | 224,8 | -80 % | no calculado |
| Prefill tok/s, documento 32k | 224,0 | -79 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta del paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un GGUF Q4_K_XL de un modelo de 35B parámetros, por lo que el peso ronda el orden de 20 GB, pero la cifra exacta no se publica en la información disponible.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch (runner X2-LA03-S03-D04) con límite de potencia de 85 W.
- GPU consumer: el paquete está orientado a Strix Halo; no se documenta compatibilidad con NVIDIA ni con otras GPU AMD.
- Backend: ROCm/hrx-system, con `loom-serve` compilado desde el commit `85a695125d` de loom-port. No funciona con hrx-loom 0.3.0 publicado ni con Lemonade sin esa recompilación.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom`) o `loom-serve` directo (`loom-fetch huggingface:loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom:chat --output=Qwen4-35B-A3B` y `loom-serve --model=Qwen4-35B-A3B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`).
- Latencia y throughput: 50,0 tok/s de decode en prompt corto, 48,0 tok/s con 32k de contexto y ~224 tok/s de prefill en documentos de 1k a 32k tokens, con 1 petición concurrente.
- El paquete no sirve para llama.cpp, vLLM, TGI ni Ollama: los programas `.loom` son específicos del runtime Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUASAR-QAT-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 50,0 tok/s decode corto, ~224 tok/s prefill en Strix Halo 85 W | MIT | Paquete Loom en Hugging Face (76 descargas, 0 likes) |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF (checkpoint base) | 35B totales / 3B activos | no disponible | no disponible (es el mismo GGUF) | MIT (heredada en este paquete) | GGUF en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF | 35B totales / 3B activos | 65.536 tokens en la configuración del benchmark (`-c 65536`) | Decode ~11-15 % por debajo de Loom; prefill ~5x más rápido que Loom | MIT (llama.cpp) | Servidor local en AMD |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~35B con ~3B activos) en la información proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra el commit `85a695125d` de loom-port y ROCm/hrx-system `cffb8e5e85`; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la tarjeta, por lo que no hay garantía publicada de que la salida coincida con la de llama.cpp o con la matemática exacta del modelo.
- Prefill muy lento frente a llama.cpp: entre un 79 % y un 80 % por debajo en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Tool calling, razonamiento/thinking, effort de razonamiento y muestreo están marcados como "no determinados": no se deben asumir en producción sin validación propia.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Idiomas soportados no disponibles: no se declara cobertura multilingüe.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de propósito general, cabe esperar el comportamiento típico de un LLM, pero no hay evaluación publicada.
- Licencia MIT declarada por el paquete; conviene verificar la licencia del checkpoint base QUASAR-QAT/Qwen4-35B-A3B-GGUF antes de uso comercial.
- Hardware muy específico: solo se ha medido en AMD Strix Halo con ROCm; no hay datos de otros aceleradores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución del benchmark (DevLab Dispatch run 50627587355): https://github.com/loom-fun/loom-port/actions/runs/50627587355
- Fichero info.json con datos brutos de rendimiento: https://huggingface.co/loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom/blob/main/info.json
