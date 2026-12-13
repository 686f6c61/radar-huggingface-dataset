# loom-draft/unsloth-SmolLM2-135M-Instruct-loom

## Resumen

`loom-draft/unsloth-SmolLM2-135M-Instruct-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `SmolLM2-135M-Instruct-Q4_K_M.gguf` de Unsloth. Lo publica el usuario `loom-draft` dentro del ecosistema Loom, un runtime de inferencia para GPUs AMD desarrollado en el repositorio `ROCm/hrx-system`, y está generado con la herramienta `loom-next` sin intervención de ningún LLM en el proceso.

El interés del artefacto es la comparativa de rendimiento que incluye frente a llama.cpp ROCm sobre hardware AMD específico: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). El modelo subyacente, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parámetros de Hugging Face, pensado para tareas ligeras de generación de texto y experimentación con modelos pequeños.

La relevancia es, por tanto, instrumental: sirve para evaluar el rendimiento del runtime Loom en GPUs AMD de gama consumer y profesional, no para evaluar capacidades lingüísticas de alto nivel. El paquete tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y la licencia declarada es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2, según el checkpoint base; no detallado en la model card) |
| Parámetros totales | 135 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto nativo, citado en la metodología de benchmarks) |
| Tipos de cuantización | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |
| Modelo base | unsloth/SmolLM2-135M-Instruct-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.2.0 (`loom-fetch`, `loom-serve`) |
| Fecha de creación | 2026-11-19 |
| Última actualización | 2026-11-25 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni los datos de entrenamiento: se limita a empaquetar el checkpoint de Unsloth sin modificarlo. Por tanto, no hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo único que se puede afirmar con la información proporcionada es que se trata de un GGUF cuantizado en Q4_K_M del checkpoint `SmolLM2-135M-Instruct` de Unsloth, con contexto nativo de 8192 tokens.

La innovación técnica del paquete está en el runtime, no en el modelo. Loom sirve el GGUF mediante `loom-serve` con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU), `--pool_backing=fixed` (pool de memoria preasignado) y `--parameter_mode=preload`. La metodología de benchmarks indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible en ninguna de las dos filas de un solo stream.

## Capacidades

- Generación de texto conversacional: el paquete expone un endpoint compatible con `/v1/chat/completions` y el ejemplo de la model card envía un mensaje de rol `user` con contenido "Hello".
- Instrucción conversacional: el checkpoint base es la variante `-Instruct`, por lo que se espera seguimiento de instrucciones básico, aunque la model card no detalla su calidad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia multi-stream: el runtime soporta 4 peticiones paralelas con decodificación agregada, según la tabla de rendimiento.

## Casos de uso

- Evaluación comparativa de runtimes en GPUs AMD: servir este paquete con `loom-serve` y medir decodificación y prefill frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, replicando la metodología de la model card (mediana de 6 sesiones).
- Pruebas de integración de la API OpenAI-compatible: usar el endpoint `/v1/chat/completions` en `127.0.0.1:8080` para validar clientes y pipelines que esperan ese contrato antes de migrar a modelos mayores.
- Benchmark de prefill en documentos largos: con contexto de 8192 tokens, medir el procesamiento de prompts de 1k y 2k tokens (35 094,8 y 37 859,6 tok/s respectivamente en Strix Halo) para dimensionar cargas de resumen o extracción.
- Validación de concurrencia: lanzar 4 peticiones paralelas para reproducir la métrica agregada de decodificación (1993,9 tok/s en Strix Halo) y comprobar el comportamiento del pool de memoria con `--pool_backing=fixed`.
- Prototipado de asistentes conversacionales ligeros en local: al ocupar muy poca memoria en Q4_K_M, el modelo cabe holgadamente en las GPUs objetivo y permite iterar sobre la lógica de aplicación sin coste de infraestructura.
- Pruebas de regresión de despliegue: usar `loom-fetch ... --materialize=copy` para materializar el paquete en CI y verificar que el arranque de `loom-serve` funciona en gfx1151 y gfx1201.
- Docencia y demostraciones de cuantización GGUF: ilustrar el efecto de Q4_K_M y del contexto en el throughput con un modelo de 135 M de parámetros.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-25 en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D06), hrx-loom 0.2.0, frente a llama.cpp ROCm `llamacpp-rocm/b1374` con los mismos prompts y el mismo GGUF. Valores en tokens por segundo; mediana de 6 sesiones.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 414,0 | 507,2 | +23 % |
| Decode tok/s, contexto 2k | 365,0 | 353,3 | -3 % (empate) |
| Decode tok/s, contexto 32k | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 25 261,5 | 35 094,8 | +39 % |
| Prefill tok/s, documento 2k | 25 312,5 | 37 859,6 | +50 % |
| Prefill tok/s, documento 8k | n/a | n/a | n/a |
| Prefill tok/s, documento 16k | n/a | n/a | n/a |
| Prefill tok/s, documento 32k | n/a | n/a | n/a |
| 4 streams, decode agregado | 1265,3 | 1993,9 | +58 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de la metodología publicada: las filas de 8k, 16k y 32k se marcan como no aplicables porque el documento supera el contexto nativo de 8192 tokens del modelo; no se calculó roofline; llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se cronometra desde el cliente y llama.cpp desde su servidor. Para la Radeon AI PRO R9700 (gfx1201, 32 GB) la model card indica que los resultados "no se han vuelto a medir todavía". No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; un GGUF Q4_K_M de 135 M de parámetros ocupa del orden de 100 MB, aunque la model card no publica la cifra exacta. Cabe en cualquier GPU objetivo con amplio margen.
- GPUs validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan GPUs NVIDIA ni otras AMD.
- GPU consumer: sí, en las GPUs AMD integradas y dedicadas citadas; no hay datos para RTX 4090 u otras consumer NVIDIA en este paquete.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve` con `--device=amdgpu://`, `--pool_backing=fixed` y `--parameter_mode=preload`. El paquete es específico de Loom; para llama.cpp, vLLM, Ollama o TGI habría que usar el GGUF base de Unsloth, no este artefacto.
- Latencia y throughput: 507,2 tok/s de decodificación en prompt corto y hasta 37 859,6 tok/s de prefill en documentos de 2k en Strix Halo; 1993,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (SmolLM2-135M-Instruct Q4_K_M, Loom) | 135 M | 8192 | GGUF empaquetado para hrx-loom 0.2.0 | MIT | Hugging Face, 0 descargas |
| unsloth/SmolLM2-135M-Instruct-GGUF (base) | 135 M | 8192 (según checkpoint) | GGUF para llama.cpp y otros runtimes | MIT (según base) | Hugging Face |
| SmolLM2-135M-Instruct en llama.cpp ROCm | 135 M | 8192 | GGUF, `llamacpp-rocm/b1374` | MIT | Referencia de rendimiento en la propia model card |

No se dispone de datos de benchmarks de calidad para comparar capacidades con alternativas; la única comparación publicada es de throughput frente a llama.cpp en el mismo hardware.

## Limitaciones y advertencias

- El artefacto es un paquete de despliegue, no un modelo nuevo: cualquier limitación de SmolLM2-135M-Instruct se hereda sin cambios.
- Con 135 M de parámetros, la calidad de razonamiento, código y matemáticas es limitada; no es adecuado para producción de alta exigencia sin validación previa.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo de este tamaño.
- Contexto nativo de 8192 tokens: las pruebas de prefill con documentos de 8k, 16k y 32k no son aplicables y el rendimiento en contextos largos no está medido.
- Idiomas soportados: no disponibles; no se puede confirmar calidad en castellano.
- Sin soporte de decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Dependencia de hardware: solo se validan gfx1151 y gfx1201; los resultados para la R9700 no se han vuelto a medir.
- Dependencia de runtime: requiere hrx-loom 0.2.0 y el ecosistema Loom; no es directamente usable en vLLM, Ollama o TGI.
- Licencia MIT declarada, lo que permite uso comercial del paquete, pero conviene verificar la licencia del checkpoint base de Unsloth antes de redistribuir.
- Madurez: 0 descargas y 0 likes; sin pipeline declarado ni histórico de uso.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-SmolLM2-135M-Instruct-loom
- Checkpoint base: https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia de los benchmarks: https://github.com/loom-fun/loom-next/actions/runs/45718705032
