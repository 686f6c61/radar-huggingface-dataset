# loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3VL-2B-Instruct-Q4_K_M.gguf` del modelo Qwen3-VL-2B-Instruct de Qwen. No es un modelo nuevo: es una conversión del GGUF original a un formato de programas `.loom` más una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle).

El objetivo es ejecutar Qwen3-VL-2B-Instruct cuantizado en Q4_K_M sobre GPUs AMD Strix Halo (APUs con memoria unificada) mediante el servidor `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La relevancia actual es de infraestructura: ofrece una alternativa a llama.cpp ROCm en hardware AMD con mejoras de rendimiento en prefill y decode de contexto corto, aunque con limitaciones importantes (runtime en estado draft, sin soporte de imagen en Loom y sin evidencia de tests de correctitud).

El modelo base tiene 2B parámetros, arquitectura transformer multimodal (visión-lenguaje) y licencia MIT. En este paquete, la entrada de imagen no está soportada por el runtime Loom, por lo que se usa únicamente como modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), modelo base Qwen3-VL-2B-Instruct |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (según preset de Loom); el GGUF base soporta más, no confirmado en esta ficha |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no disponibles en este paquete |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base. Se sabe que Qwen3-VL-2B-Instruct es un transformer multimodal de 2B parámetros de la familia Qwen3-VL, pero los detalles de dataset, número de tokens, fases de RLHF/DPO o innovaciones concretas no están disponibles en la información proporcionada.

Lo relevante de este repositorio es la capa de despliegue: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar el checkpoint, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El runtime usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que consume CPU mientras hay trabajo en GPU. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición.
- Salida de hasta 4.096 tokens por respuesta (límite del preset).
- Concurrencia de una sola petición simultánea.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / thinking: no aplicable en este paquete (sin modo thinking declarado).
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo base upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined".
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone `/v1/chat/completions`, permitiendo integrar un chatbot en aplicaciones de escritorio o prototipos sin depender de la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre documentos extensos (hasta ~32k tokens de prompt, donde el benchmark muestra 2.680 tok/s de prefill y 38,9 tok/s de decode).
- Evaluación de rendimiento en hardware AMD: el repositorio incluye benchmarks frente a llama.cpp ROCm (b1412) en runners DevLab Dispatch a 85 W, útil para comparar motores de inferencia en Strix Halo.
- Prototipado de pipelines de inferencia con API OpenAI: al ser compatible con `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes para pruebas de integración.
- Generación de texto en entornos con memoria unificada y presupuesto térmico limitado (85 W): la cuantización Q4_K_M reduce el peso del modelo y el runtime fijo el pool de memoria.
- Benchmarking de motores de inferencia: el paquete sirve como caso de prueba reproducible (mismos prompts, mismo GGUF) para comparar Loom frente a llama.cpp en prefill y decode.

## Benchmarks y rendimiento

Datos medidos en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D01), Linux, límite de 85 W, comparando Loom (loom-serve desde loom-port `85a695125d`) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 151,9 | +8 % |
| Decode tok/s, contexto 2k | 132,1 | +9 % |
| Decode tok/s, contexto 32k | 38,9 | -10 % |
| Prefill tok/s, documento 1k | 6.025,8 | +20 % |
| Prefill tok/s, documento 2k | 6.249,1 | +24 % |
| Prefill tok/s, documento 8k | 4.435,6 | +13 % |
| Prefill tok/s, documento 16k | 3.527,6 | +18 % |
| Prefill tok/s, documento 32k | 2.680,4 | +25 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología resumida: medianas de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores; sin drafting en ninguna fila. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Roofline no calculado. Fuente: DevLab Dispatch run 50635981853.

No hay benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible explícitamente. El modelo base es de 2B parámetros en Q4_K_M, por lo que el peso de los pesos es de aproximadamente 1,5-2 GB; el pool de memoria de Loom se reserva de forma fija (`--pool_backing=fixed`), pero el tamaño exacto no está documentado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer: no confirmada para otras GPU; el runtime apunta a `amdgpu://`.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom`), `loom-fetch` para descargar el paquete.
- Latencia y throughput: ver tabla de benchmarks (decode 151,9 tok/s en prompt corto; prefill 6.025,8 tok/s en 1k).
- Nota: la versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen3-VL-2B-Instruct-loom (este) | 2B | 40.960 tokens (preset Loom) | MIT | Paquete Loom desde GGUF Q4_K_M | Runtime draft, sin imagen en Loom |
| Qwen/Qwen3-VL-2B-Instruct-GGUF (base) | 2B | no disponible en esta ficha | MIT | GGUF | Checkpoint original; soporta imagen |
| llama.cpp ROCm (b1412) con el mismo GGUF | 2B | 65.536 (`-c 65536`) | MIT (modelo) | GGUF | Motor de referencia en los benchmarks |

No se dispone de comparativas con otros modelos de 2B (p. ej. familias alternativas) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 y Lemonade publicados no los sirven aún. Requiere compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.
- Entrada de imagen no soportada por Loom, aunque el modelo base upstream sí la tiene; en este paquete es un modelo solo de texto.
- Concurrencia limitada a 1 petición simultánea; no apto para cargas con múltiples usuarios concurrentes.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Decode en contexto 32k es un 10 % más lento que el mejor llama.cpp; el beneficio de Loom se concentra en prefill y contexto corto.
- Tool calling y sampling no determinados; no asumir su funcionamiento en producción.
- Sin datos de idiomas soportados ni de sesgos; el modelo base es de Qwen y no se documenta aquí su comportamiento multilingüe.
- Licencia MIT del paquete y del modelo base; verificar términos del runtime Loom/ROCm para uso comercial.
- Los benchmarks se midieron en runners concretos de DevLab Dispatch; los runners varían entre sesiones y el margen de ruido es de ±3 %.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50635981853
