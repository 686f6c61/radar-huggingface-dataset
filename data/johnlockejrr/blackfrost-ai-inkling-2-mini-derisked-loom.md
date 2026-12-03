# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `Inkling-2-Mini-Derisked-UD-Q4_K_XL.gguf`, derivado de `Blackfrost-AI/Inkling-2-Mini-Derisked`. Lo publica el usuario `johnlockejrr` y no contiene pesos nuevos: empaqueta un GGUF ya existente para servirlo con `loom-serve` sobre GPUs AMD (en concreto, una APU Ryzen AI Max+ 395 "Strix Halo", gfx1151). La relevancia del artefacto es de infraestructura: demuestra cómo servir un modelo de mezcla de expertos cuantizado en hardware AMD integrado con decodificación especulativa y una API compatible con OpenAI.

El modelo subyacente es una mezcla de expertos (MoE), según se deduce de la metodología de roofline incluida en la model card, que asume que las cuatro secuencias concurrentes enrutan a los mismos expertos. El paquete está pensado para inferencia local en una APU con 228 GB/s de ancho de banda de memoria y 44 TFLOP/s sostenidos a 85 W. La licencia es Apache 2.0.

El valor práctico del paquete es doble: por un lado, ofrece un endpoint `/v1/chat/completions` con tool calling, modo de razonamiento configurable y decodificación especulativa DFlash activada por defecto; por otro, publica mediciones comparativas frente a llama.cpp ROCm en la misma máquina, con mejoras de +110 % en decodificación de contexto corto y +861 % en prefill de documentos de 8k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según la metodología de roofline del paquete; arquitectura del transformer base no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuración de servidor usada en las pruebas: `-c 32768`) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones del checkpoint base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint base `Inkling-2-Mini-Derisked-UD-Q4_K_XL.gguf`); paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base: la model card del paquete Loom no detalla número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo único que se puede afirmar con certeza es que se trata de un modelo de mezcla de expertos: la sección de roofline indica explícitamente que "the 4-stream ceiling of this mixture-of-experts model assumes the four streams route to the same experts".

La innovación técnica relevante está en la capa de despliegue, no en el modelo. El paquete incluye decodificación especulativa DFlash con profundidad 3, activada por defecto, usando como drafter `unsloth/Inkling-2-Mini-GGUF`. También incorpora un modo de razonamiento con niveles de esfuerzo (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`; por defecto `high`) y un backend de ejecución con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El checkpoint base se describe como "derisked", sin que la model card aclare qué implica ese término.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling en formato OpenAI (`tools` y `tool_calls`).
- Razonamiento con modo thinking activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Control granular del esfuerzo de razonamiento mediante `reasoning_effort` (siete niveles).
- Decodificación especulativa DFlash con profundidad 3 para acelerar la generación.
- Servicio multi-stream: soporta al menos 4 peticiones concurrentes con agregación de throughput.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Servicio local de chat en hardware AMD integrado: el paquete está optimizado para una APU Ryzen AI Max+ 395 con 228 GB/s de ancho de banda, lo que permite desplegar un MoE cuantizado en un equipo de sobremesa sin GPU discreta.
- Asistentes con razonamiento configurable: el parámetro `reasoning_effort` permite bajar a `minimal` o `none` en tareas simples y subir a `high` o `max` en problemas complejos, ajustando coste y latencia por petición.
- Procesamiento de documentos largos: el prefill medido de 2205,6 tok/s en documentos de 8k tokens hace viable resumir o extraer información de contratos, informes o artículos dentro de la ventana de 32k.
- Integración en pipelines con herramientas: el soporte de `tools` y `tool_calls` en formato OpenAI permite conectar el modelo a funciones externas (consultas a bases de datos, APIs internas) sin adaptadores propietarios.
- Atención al cliente multi-turno: la ventana de 32k tokens y el soporte de 4 streams concurrentes permiten gestionar varias conversaciones simultáneas con contexto acumulado.
- Prototipado rápido con clientes OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a `127.0.0.1:8080` sin cambios de código.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm, útil para decidir el stack de serving en hardware AMD.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, comparando contra llama.cpp ROCm `strix-llama.cpp/b13602` con el mismo GGUF y la misma máquina:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,9 | 48,1 | +110 % | 98,5 | 49 % |
| Decode tok/s, contexto 2k | — | — | — | 93,8 | — |
| Decode tok/s, contexto 32k | — | — | — | 78,0 | — |
| Prefill tok/s, documento 1k | — | — | — | 9583,4 | — |
| Prefill tok/s, documento 2k | — | — | — | 9283,9 | — |
| Prefill tok/s, documento 8k | 229,6 | 2205,6 | +861 % | 8991,6 | 25 % |
| Prefill tok/s, documento 16k | — | — | — | 8642,8 | — |
| Prefill tok/s, documento 32k | — | — | — | 8020,5 | — |
| 4 streams, decode agregado tok/s | 49,3 | 111,8 | +127 % | 379,1 | 29 % |
| Tokens draft aceptados (speculative decoding) | — | — | — | n/a | n/a |

Notas metodológicas: los valores son la mediana de una sesión (4 streams: mediana de 4); Loom usa DFlash profundidad 3 en las filas de un stream y llama.cpp no usa drafting; en las filas de 4 streams ambos motores van sin drafting; un margen dentro de ±3 % se considera empate. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- VRAM estimada: no disponible; el tamaño del repo es 0,0 GB (solo metadatos del paquete), y el GGUF real reside en el repositorio base.
- GPU recomendadas: APU AMD Strix Halo (gfx1151) según las pruebas publicadas; compatibilidad con GPUs discretas AMD no documentada.
- GPU de consumo: no hay datos sobre RTX 4090 u otras GPUs NVIDIA; el paquete está orientado a AMD (`--device=amdgpu://`).
- Despliegue: `loom-serve` con `hrx-loom>=0.3.0` (instalable vía `pipx install "hrx-loom[hf]>=0.3.0"`); el paquete se obtiene con `loom-fetch huggingface:...:chat --materialize=copy`.
- Latencia y throughput: 48,1 tok/s en decodificación de contexto corto y 2205,6 tok/s de prefill en documentos de 8k sobre el hardware de referencia; 111,8 tok/s agregados con 4 streams.
- Configuración de servidor: `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost-AI-Inkling-2-Mini-Derisked-loom | no disponible (MoE) | 32k | 48,1 tok/s decode; 2205,6 tok/s prefill 8k (Strix Halo) | Apache 2.0 | Hugging Face (paquete Loom) |
| llama.cpp ROCm (mismo GGUF) | no disponible (MoE) | 32k | 22,9 tok/s decode; 229,6 tok/s prefill 8k (Strix Halo) | Apache 2.0 (del modelo) | Motor de inferencia de código abierto |
| Checkpoint base `Blackfrost-AI/Inkling-2-Mini-Derisked` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa de rendimiento se limita al mismo modelo servido por dos motores distintos; no hay datos de calidad frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- No hay información sobre sesgos, composición del dataset ni evaluación de seguridad del modelo base.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; no se puede asumir un rendimiento correcto en castellano sin pruebas.
- El paquete está pensado para AMD Strix Halo; su funcionamiento en otras GPUs o en CPU no está documentado.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU de forma intensiva mientras hay trabajo en GPU, lo que afecta al rendimiento global del sistema.
- Algunas configuraciones de la model card son específicas de la versión 0.3.x de hrx-loom (por ejemplo, omitir `--parameter_mode=preload`, exclusivo de 0.2).
- La decodificación especulativa depende de un drafter externo (`unsloth/Inkling-2-Mini-GGUF`); su disponibilidad y compatibilidad deben verificarse.
- Los benchmarks publicados son de una única sesión y de un solo operador; no hay reproducciones independientes.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del checkpoint base antes de uso comercial.
- El repositorio tiene 0,0 GB: no contiene pesos, solo el paquete de despliegue; hay que descargar el GGUF desde el repositorio base.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom
- GGUF base: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Checkpoint original: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Drafter de decodificación especulativa: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio de hrx-system / Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
