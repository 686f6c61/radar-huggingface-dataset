# loom-fun/bartowski-Qwen2.5-0.5B-Instruct-loom

## Resumen

`loom-fun/bartowski-Qwen2.5-0.5B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen2.5-0.5B-Instruct-Q4_K_M.gguf`, publicado originalmente por bartowski. No es un modelo nuevo ni un fine-tune: es una distribucion optimizada del modelo Qwen2.5-0.5B-Instruct de Alibaba para ejecutarse sobre GPUs AMD concretas mediante el runtime `loom-serve` del ecosistema Loom (repositorio `ROCm/hrx-system`).

El modelo subyacente, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,49 mil millones de parametros con ventana de contexto de 32 768 tokens, entrenado para instrucciones y conversacion multilingue. Esta empaquetado en cuantizacion Q4_K_M, lo que reduce el peso a aproximadamente 400 MB y permite inferencia en hardware de gama baja o en iGPU con memoria unificada.

La relevancia de este paquete es fundamentalmente de infraestructura: demuestra el rendimiento de Loom frente a llama.cpp (ROCm y Vulkan) sobre AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB), con cifras de decode y prefill medidas. Para un desarrollador que quiera evaluar el modelo en si, conviene remitirse al checkpoint original de Qwen o al GGUF de bartowski; este repositorio aporta valor por el preset de serving y las mediciones comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 0,49 B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado); otras cuantizaciones disponibles en el repo base de bartowski |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: contiene el GGUF `Qwen2.5-0.5B-Instruct-Q4_K_M.gguf` de bartowski, generado con el flujo de trabajo `loom-skills`. La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,49 B de parametros con atencion causal estandar, contexto de 32 768 tokens y entrenamiento en dos fases (pre-entrenamiento en corpus multilingue y posterior ajuste por instrucciones, presumiblemente con RLHF/DPO, aunque la informacion proporcionada no detalla la composicion del dataset ni el numero de tokens).

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-serve` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria comprometido por adelantado). El paquete incluye dos presets, `chat` para Strix Halo (gfx1151) y `chat-r9700` para Radeon AI PRO R9700 (gfx1201). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta activa en las mediciones.

## Capacidades

- Generacion de texto conversacional multi-turno en el rango de los 0,5 B de parametros.
- Razonamiento basico y respuesta a instrucciones (modelo Instruct).
- Generacion de codigo y matematicas sencillas, limitada por el tamano del modelo.
- Soporte multilingue heredado del modelo base Qwen2.5 (idiomas concretos no disponibles en la informacion proporcionada).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Integracion con Lemonade mediante `lemonade pull loom-fun/bartowski-Qwen2.5-0.5B-Instruct-loom`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles (el modelo base no las incluye).

## Casos de uso

- Despliegue en iGPU AMD Strix Halo: el preset `chat` permite servir el modelo con `loom-serve` sobre Ryzen AI Max+ 395 con memoria unificada, util para prototipos locales sin GPU dedicada.
- Inferencia en Radeon AI PRO R9700: el preset `chat-r9700` esta pensado para esta GPU de 32 GB, apropiado para entornos de estacion de trabajo con ROCm.
- Evaluacion comparativa de runtimes: las tablas de rendimiento frente a llama.cpp ROCm y Vulkan permiten medir el coste/beneficio de Loom en prefill y decode antes de adoptarlo en produccion.
- Chatbot ligero de bajo coste: con ~400 MB en Q4_K_M y contexto de 32k, sirve para asistentes de documentacion o FAQ donde la latencia importa mas que la calidad del razonamiento.
- Clasificacion y extraccion de texto: tareas de etiquetado, resumen corto o extraccion de entidades sobre documentos de hasta 32k tokens en pipelines por lotes.
- Pruebas de integracion con Lemonade: validar el flujo `lemonade pull` y la API compatible con OpenAI antes de migrar a modelos mayores del mismo ecosistema.
- Benchmarking de hardware AMD: medir throughput de prefill (17 745 tok/s a 1k, 7 978 tok/s a 32k en Strix Halo) para dimensionar runners de CI o servicios internos.

## Benchmarks y rendimiento

Rendimiento de serving medido por el autor (no son benchmarks de calidad del modelo). Strix Halo (gfx1151, 216 GB/s, 59 TFLOP/s):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 308,3 | -5 % | 56 % |
| Decode tok/s, contexto 2k | 259,6 | -13 % | 50 % |
| Decode tok/s, contexto 32k | 158,4 | -12 % | 58 % |
| Prefill tok/s, documento 1k | 17 745,8 | +17 % | 23 % |
| Prefill tok/s, documento 2k | 18 579,3 | +19 % | 25 % |
| Prefill tok/s, documento 8k | 16 253,6 | +22 % | 29 % |
| Prefill tok/s, documento 16k | 12 286,2 | +24 % | 29 % |
| Prefill tok/s, documento 32k | 7 977,9 | +23 % | 28 % |
| 4 streams, decode agregado | 1 161,8 | +23 % | 57 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Los resultados de Radeon AI PRO R9700 (gfx1201) aparecen truncados en la informacion proporcionada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~400 MB para el GGUF Q4_K_M; el pool fijo de `loom-serve` reserva memoria adicional segun el preset.
- GPUs soportadas por los presets: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: cabe holgadamente en cualquier GPU con 2 GB o mas; el cuello de botella es el soporte de ROCm/Loom, no la memoria.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade, o llama.cpp/ROCm/Vulkan con el GGUF original de bartowski.
- Throughput medido en Strix Halo: 308 tok/s en decode corto y hasta 18 579 tok/s en prefill de 2k; 1 161 tok/s agregados con 4 streams.
- Latencia: no disponible de forma explicita; el autor mide tokens por segundo, no tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este paquete) | 0,49 B | 32 768 | MIT | GGUF + runtime Loom | Optimizado para AMD Strix Halo y R9700 |
| Qwen2.5-0.5B-Instruct (bartowski GGUF) | 0,49 B | 32 768 | MIT (modelo base) | GGUF para llama.cpp | Mismo checkpoint, sin preset Loom |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Apache 2.0 (modelo base Qwen2.5) | GGUF, safetensors | Mayor calidad a costa de mas VRAM |
| Llama 3.2 1B Instruct | 1,2 B | 128 000 | Llama 3.2 Community License | GGUF, safetensors | Contexto mayor, licencia mas restrictiva |

Los datos de rendimiento de calidad de los alternativas no se han proporcionado; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 0,5 B: capacidad de razonamiento, matematicas y codigo muy limitada; no apto para tareas que requieran precision alta.
- Riesgo elevado de alucinacion en preguntas factuales, coherente con su tamano.
- El paquete esta atado a hardware AMD concreto (gfx1151 y gfx1201); fuera de esos presets hay que usar el GGUF original con otro runtime.
- Las mediciones de rendimiento comparan sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y runners distintos; el propio autor advierte que no se re-midio llama.cpp para este paquete.
- La licencia MIT del repositorio aplica al empaquetado; conviene verificar la licencia del checkpoint base Qwen2.5 antes de uso comercial.
- Idiomas soportados no documentados en la informacion proporcionada; el multilingueismo del modelo base no esta garantizado por igual en todos los idiomas.
- Sin soporte de tool calling, agentes ni vision documentado; no disenado para flujos agenticos.
- Fecha de creacion del repositorio (2026-11-07) y actualizacion (2026-12-04) posteriores a la mayoria de referencias publicas; verificar vigencia del runtime `hrx-loom 0.3.0`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/bartowski-Qwen2.5-0.5B-Instruct-loom
- Modelo base (GGUF de bartowski): https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46554491538
- Run de medicion llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918533
