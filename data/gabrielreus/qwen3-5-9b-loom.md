# GabrielReus/Qwen3.5-9b-loom

## Resumen

Qwen3.5-9b-loom es un paquete de despliegue para el runtime AMD Loom (hrx-loom) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-GGUF` en formato Q4_K_M. Lo publica el usuario GabrielReus y su propósito no es ofrecer un modelo nuevo, sino un artefacto listo para servir el modelo Qwen3.5-9B sobre GPUs AMD Radeon de la clase gfx1201 con 16 GB de VRAM (RX 9070 XT, RX 9070), generado con el flujo de trabajo loom-skills.

El paquete incluye programas `.loom` y una tarjeta `model.json`, y se sirve mediante `loom-serve` o a través de Lemonade con un único comando (`lemonade pull`). Expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, modo de razonamiento opcional (desactivado por defecto) y decodificación especulativa DFlash de profundidad 3 con el drafter `magnitudedev/Qwen3.5-9B-DFlash-GGUF`.

Su relevancia radica en el rendimiento medido frente a llama.cpp ROCm sobre la misma máquina y el mismo GGUF: hasta un 73 % más de velocidad de decodificación en prompt corto (133,8 tok/s) y hasta un 217 % más de prefill en documentos de 32k tokens, con una tasa de aceptación del 69 % en los tokens propuestos por el drafter. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un contenedor de despliegue; el modelo base es Qwen3.5-9B) |
| Parametros totales | 9B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 87.040 tokens nativos; el paquete sirve hasta 131.072 tokens por petición en gfx1201 de 16 GB con `--memory_bytes=32000000000` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-9B ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada. El paquete publicado no modifica los pesos: empaqueta el GGUF `Qwen3.5-9B-Q4_K_M.gguf` de `unsloth/Qwen3.5-9B-GGUF` para el runtime Loom.

La innovación técnica del paquete es de despliegue: integra decodificación especulativa DFlash con profundidad 3 (activada por defecto) usando el drafter `magnitudedev/Qwen3.5-9B-DFlash-GGUF`, y permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) para reducir latencia. El servidor admite hasta 4 streams paralelos y ajusta el presupuesto de memoria mediante `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes`.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento opcional: desactivado por defecto, se activa con `chat_template_kwargs: {"enable_thinking": true}` (etiquetas think).
- Decodificación especulativa DFlash (profundidad 3) activada por defecto.
- Servicio multi-stream: hasta 4 peticiones paralelas con decodificación agregada de 315,7 tok/s.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada de audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: servir el modelo con `loom-serve` en una RX 9070 XT de 16 GB para chat interactivo con baja latencia (133,8 tok/s en prompt corto), sin depender de CUDA ni de servicios en la nube.
- Procesamiento de documentos largos: el paquete sirve hasta 131.072 tokens por petición en gfx1201 de 16 GB, lo que permite resumir, extraer información o responder preguntas sobre documentos de decenas de miles de tokens con prefill de 4.737–5.433 tok/s.
- Integración en pipelines con tool calling: la API compatible con OpenAI (`tools`/`tool_calls`) permite conectar el modelo a funciones externas (búsqueda, cálculo, acceso a bases de datos) desde clientes que ya hablan el protocolo de OpenAI.
- Evaluación comparativa de runtimes en AMD: usar el paquete como referencia reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con metodología documentada en la model card.
- Despliegue con Lemonade: `lemonade pull GabrielReus/Qwen3.5-9b-loom` permite levantar el servicio en un solo paso para prototipos y demos locales.
- Razonamiento con modo thinking bajo demanda: activar `enable_thinking` solo en consultas que requieran razonamiento multi-paso, manteniendo el modo rápido para el resto del tráfico.
- Servicio concurrente para varios usuarios: con 4 streams paralelos y 315,7 tok/s agregados, es adecuado para equipos pequeños que comparten una única GPU.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 370 + Radeon RX 9070 XT (gfx1201, 16 GB), SlimbookOS 24.0, frente a llama.cpp ROCm con el mismo GGUF y la misma máquina:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 133,8 | +73 % | 109 % |
| Decode tok/s, contexto 2k | 143,4 | no medido | 118 % |
| Decode tok/s, contexto 32k | 100,5 | no medido | 98 % |
| Prefill tok/s, documento 1k | 4.946,6 | +93 % | 35 % |
| Prefill tok/s, documento 2k | 5.257,5 | +111 % | 38 % |
| Prefill tok/s, documento 8k | 5.432,9 | +125 % | 40 % |
| Prefill tok/s, documento 16k | 5.185,6 | +167 % | 40 % |
| Prefill tok/s, documento 32k | 4.737,2 | +217 % | 39 % |
| 4 streams, decode agregado tok/s | 315,7 | no medido | 68 % |
| Tokens draft aceptados (especulativa) | 69 % | no aplica | no aplica |

Notas de metodología: Loom usa DFlash profundidad 3 en las filas de un stream; llama.cpp ROCm sin drafting. Los 4 streams se midieron sin drafting en ambos motores. El roofline se estima con 640 GB/s de ancho de banda efectivo y 195 TFLOP/s. Los valores por encima del 100 % del roofline indican que la estimación queda por debajo de lo medido. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: clase 16 GB (gfx1201: RX 9070 XT, RX 9070). El paquete se sirve con `--memory_bytes=32000000000` como presupuesto de memoria del pool.
- GPU recomendadas: AMD Radeon RX 9070 XT y RX 9070 (gfx1201). Los archivos del paquete son los mismos en cualquier GPU, pero las mediciones son de gfx1201.
- GPU consumer: sí, en GPUs AMD de 16 GB de la clase indicada. No hay datos para GPUs NVIDIA ni para GPUs AMD de menor VRAM.
- Despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`) o Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 133,8 tok/s en prompt corto, 143,4 tok/s a 2k de contexto y 100,5 tok/s a 32k; prefill de 4.737–5.433 tok/s según longitud; 315,7 tok/s agregados con 4 streams.
- Ajustes relevantes: `completion_spin_ns=4294967295` para espera activa (consume CPU mientras hay trabajo en GPU); `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib` como tamaños de slab.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9b-loom (este paquete) | 9B (Q4_K_M) | 87.040 nativos; hasta 131.072 por petición en 16 GB | 133,8 tok/s decode corto; +73 % vs llama.cpp ROCm | MIT | Hugging Face, runtime Loom |
| unsloth/Qwen3.5-9B-GGUF | 9B (GGUF) | no disponible | no disponible | no disponible | Hugging Face |
| magnitudedev/Qwen3.5-9B-DFlash-GGUF | drafter para decodificación especulativa | no disponible | 69 % de tokens aceptados como drafter | no disponible | Hugging Face |

No hay datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo nuevo: la calidad de salida depende íntegramente de Qwen3.5-9B en cuantización Q4_K_M, con la pérdida de precisión asociada a esa cuantización.
- La entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tiene.
- Las mediciones de rendimiento son de una única sesión (mediana de 1 sesión; 4 muestras para decode_2k, una muestra para el resto), por lo que la variabilidad no está caracterizada.
- El margen frente a llama.cpp compara configuraciones distintas (Loom con DFlash, llama.cpp sin drafting), lo que favorece a Loom en las filas de un stream.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en GPU; puede no ser adecuada en equipos con CPU limitada o compartida.
- El roofline es una estimación (640 GB/s efectivos) y algunas mediciones lo superan, lo que indica que el techo modelado es conservador.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT declarada.
- El paquete está orientado a GPUs AMD gfx1201 de 16 GB; no hay datos de funcionamiento en otras GPUs.
- El número de descargas (30) y likes (0) indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GabrielReus/Qwen3.5-9b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-9B-DFlash-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
