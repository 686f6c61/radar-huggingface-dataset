# loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado `gemma-4-31B-it-ARA-heretic.Q4_K_M.gguf` de mradermacher. El modelo subyacente es una variante "heretic" de Gemma 4 31B instruct, es decir, un ajuste fino orientado a eliminar o reducir los rechazos del modelo original (abliteración de comportamientos de negativa), cuantizado en Q4_K_M para su uso en hardware AMD.

El interés de este paquete es de infraestructura, no de modelado: demuestra la ejecución de un GGUF de 31B en GPUs AMD Strix Halo mediante el runtime Loom (sobre ROCm/hrx-system), con mediciones comparativas frente a llama.cpp ROCm que muestran mejoras de entre el 4 % y el 41 % en decodificación y prefill según el caso. La versión publicada corresponde a un runtime en borrador: los programas se generaron contra un commit concreto de `loom-port` y no pueden servirse todavía con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

El tamaño del repositorio (0,1 GB) indica que solo se distribuyen los artefactos de despliegue y la configuración, no los pesos completos del modelo, que deben obtenerse del checkpoint GGUF de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; familia transformer según nomenclatura, sin detalle en la información proporcionada) |
| Parámetros totales | 31B (según nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el modelo base declara soporte hasta 32k en las pruebas de rendimiento |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de referencia) y paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: se trata de una variante de Gemma 4 31B instruct identificada como "heretic", un tipo de ajuste fino que modifica el comportamiento de rechazo del modelo original. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

El componente técnico distintivo de este repositorio es el pipeline de portado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. El paquete incluye un preset de ejecución con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición según el preset de Loom, con 1 petición concurrente.
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la información disponible.
- Razonamiento o modo thinking: no determinado en la información disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Entrada o salida de audio: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un LLM de 31B en GPUs AMD Strix Halo: el paquete está pensado para servir el modelo con el runtime Loom en equipos con memoria unificada, donde un GGUF Q4_K_M de 31B cabe sin GPU dedicada de gran VRAM. Es el caso de uso principal y el único validado por el autor.
- Evaluación comparativa de runtimes en ROCm: las mediciones incluidas (decodificación de 11,4 tok/s en prompt corto, prefill de 385,4 tok/s en documento de 2k) permiten comparar Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF.
- Integración en pipelines con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de orquestación) sin adaptadores específicos, siempre que se acepte concurrencia de 1 petición.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 217,9 tok/s en documentos de 32k, es viable resumir o analizar contratos, informes o código extenso en una máquina de escritorio AMD.
- Experimentación con modelos "heretic" sin censura: la variante ARA-heretic está orientada a investigación sobre comportamiento de rechazo y alineación, por lo que el paquete sirve para reproducir experimentos de ablación en hardware AMD.
- Prototipado de agentes conversacionales de un solo hilo: el límite de 1 petición concurrente y 4.096 tokens de salida lo hace adecuado para asistentes interactivos, no para servicios de alto throughput.
- Validación de toolchains de portado: desarrolladores de Loom pueden usar este paquete como referencia de un port generado con `loom-port` y comprobar la compatibilidad con versiones concretas de `hrx-loom` y `loom-serve`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,4 | +4 % |
| Decode tok/s, contexto 2k | 10,9 | +9 % |
| Decode tok/s, contexto 32k | 9,3 | +8 % |
| Prefill tok/s, documento 1k | 375,3 | +41 % |
| Prefill tok/s, documento 2k | 385,4 | +34 % |
| Prefill tok/s, documento 8k | 345,8 | +24 % |
| Prefill tok/s, documento 16k | 288,9 | +17 % |
| Prefill tok/s, documento 32k | 217,9 | +8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 31B ocupa aproximadamente 18-20 GB de pesos, más overhead de contexto y pool fijo, por lo que se requiere memoria unificada o VRAM de al menos 24 GB.
- GPU objetivo: AMD Strix Halo (memoria unificada), validado en runners AMD DevLab Dispatch (X2-LA03-S02-D03) a 85 W.
- GPU NVIDIA: no soportada por este paquete, que depende de ROCm/hrx-system.
- Cabida en GPU de consumo: no hay datos para GPUs NVIDIA consumer; en AMD APU Strix Halo funciona según las mediciones del autor.
- Despliegue: `loom-serve` (compilado desde el commit de `loom-port` indicado), Lemonade (con la salvedad de que la versión 0.3.0 publicada no sirve estos programas) y `loom-fetch` para descarga.
- Latencia y throughput: 11,4 tok/s de decodificación en prompt corto y 375,3-385,4 tok/s de prefill en documentos de 1k-2k; el rendimiento cae a 9,3 tok/s de decode y 217,9 tok/s de prefill en contexto de 32k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Gemma 4 31B heretic Q4_K_M) | 31B | 40.960 tokens (preset) | MIT | Loom + GGUF | Runtime en borrador; solo AMD Strix Halo validado |
| mradermacher/gemma-4-31B-it-ARA-heretic-GGUF | 31B | no disponible | MIT (según este repo) | GGUF | Checkpoint de referencia, ejecutable con llama.cpp |
| Gemma 4 31B it (original) | 31B | no disponible | no disponible en esta información | safetensors/GGUF | Modelo upstream sin ajuste "heretic" |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 31B | 65.536 configurado (`-c 65536`) | MIT | GGUF | Referencia de rendimiento: 4-41 % por debajo de Loom en las métricas medidas |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `loom-port` `85a695125d` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay garantía de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens, insuficiente para servicios de alto throughput o generaciones muy largas.
- Sin soporte de imagen en Loom aunque el modelo upstream la admite.
- Tool calling y modo de razonamiento sin determinar.
- El ajuste "heretic" modifica el comportamiento de rechazo del modelo original; en producción conviene evaluar riesgos de contenido y cumplimiento antes de desplegarlo.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible.
- Licencia MIT declarada en este repositorio, pero la licencia del modelo base Gemma y del checkpoint de mradermacher no se detalla aquí; conviene verificarla antes de uso comercial.
- Hardware restringido a AMD con ROCm; no hay ruta documentada para NVIDIA ni para CPU.
- Los pesos no están incluidos en el repositorio (0,1 GB); hay que descargar el GGUF de referencia por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom
- Checkpoint GGUF de referencia: https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597433204
