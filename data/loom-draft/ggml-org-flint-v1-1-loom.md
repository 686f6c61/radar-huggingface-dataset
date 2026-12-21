# loom-draft/ggml-org-Flint-v1.1-loom

## Resumen

Flint-v1.1-loom es un paquete de inferencia para AMD Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Flint-v1.1-Q4_K_M.gguf` del repositorio `ggml-org/Flint-v1.1-GGUF`, sin modificar los pesos. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), un generador de código que no emplea un LLM en el bucle. El objetivo es servir el modelo sobre GPUs AMD, en concreto Strix Halo, mediante el runtime `hrx-loom`/`loom-serve` y el servidor Lemonade.

El interés de esta ficha no reside en el modelo en sí (del que la información disponible no detalla arquitectura, número de parámetros ni datos de entrenamiento), sino en el paquete de ejecución: incluye mediciones de rendimiento frente a llama.cpp ROCm `b1412` sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con márgenes de entre +12 % y -8 % según la métrica. Es un artefacto en estado de borrador (draft runtime): la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

La licencia es MIT y el tamaño del repositorio es de 0,1 GB. La información disponible no incluye datos sobre idiomas soportados, pipeline declarado ni resultados de benchmarks de calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom); contexto de entrenamiento del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` + `model.json` |
| Modelo base | ggml-org/Flint-v1.1-GGUF (`Flint-v1.1-Q4_K_M.gguf`) |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Flint-v1.1 ni su proceso de entrenamiento: no se indica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO. Tampoco se documenta ninguna innovación técnica del modelo.

Lo que sí se documenta es la capa de ejecución: `loom-port` genera programas `.loom` a partir del GGUF sin modificar los pesos, dirigidos al runtime `hrx-loom` de ROCm. El paquete se sirve con `loom-serve` (compilado con Bazel desde `loom-port` commit `85a695125d`, contra `hrx-system` `cffb8e5e85`) o con Lemonade. La configuración de rendimiento recomendada usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva anticipada del pool de memoria en lugar de crecimiento elástico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, con mediciones de prefill hasta 32k tokens.
- Soporte de tool calling: no determinado en la información disponible.
- Modo de razonamiento / etiquetas think: no determinado en la información disponible.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingües: no disponible.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Muestreo: no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete está orientado a servir un endpoint OpenAI-compatible en hardware AMD de gama integrada, con 66,0 tok/s de decodificación en prompt corto y 62,3 tok/s con 2k de contexto, lo que permite uso interactivo de un solo usuario.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.727,3 tok/s en documentos de 8k y 1.284,4 tok/s en 32k, es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en una sola petición.
- Evaluación comparativa de runtimes de inferencia: las métricas publicadas frente a llama.cpp ROCm `b1412` (mismo GGUF, mismo runner, mismos prompts) lo convierten en un banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite integrar clientes existentes sin cambios de código, sustituyendo la URL base por `http://127.0.0.1:8080`.
- Despliegue en entornos con restricciones de memoria: la cuantización Q4_K_M y el pool de memoria fijo (`--pool_backing=fixed`) facilitan ejecutar el modelo en un dispositivo con memoria unificada limitada a 85 W de presupuesto energético.
- Integración en flujos de trabajo de desarrollo de kernels: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) para validar los kernels generados frente a la referencia de llama.cpp, útil para desarrolladores que trabajan en el runtime `hrx-loom`.

## Benchmarks y rendimiento

Mediciones de rendimiento del paquete Loom frente a llama.cpp ROCm `b1412` sobre AMD DevLab Dispatch Strix Halo a 85 W (mediana de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 66,0 | +8 % | no disponible |
| Decode tok/s, contexto 2k | 62,3 | +6 % | no disponible |
| Decode tok/s, contexto 32k | 44,0 | -8 % | no disponible |
| Prefill tok/s, documento 1k | 1709,9 | +6 % | no disponible |
| Prefill tok/s, documento 2k | 1767,9 | +12 % | no disponible |
| Prefill tok/s, documento 8k | 1727,3 | +7 % | no disponible |
| Prefill tok/s, documento 16k | 1483,8 | +3 % | no disponible |
| Prefill tok/s, documento 32k | 1284,4 | +1 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable | no aplicable |

Notas de metodología: los márgenes dentro de ±3 % se consideran empate; llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; no hubo barrido de ajuste en ninguno de los dos motores; el roofline no se calculó. Medición del 2026-12-19 en runner X2-LA05-S01-D08, Linux, `hrx-loom` `loom-serve` de `loom-port` `85a695125d` (`hrx-system` `cffb8e5`). Las cifras crudas y las fuentes están en `info.json` del repositorio.

Puertas de corrección (correctness):

| Puerta | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | sin evidencia |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | sin evidencia |
| `compare` | Salida greedy frente a la referencia de llama.cpp, token a token; cada divergencia es un empate cercano | sin evidencia |
| `kl` | Distancia de las probabilidades del siguiente token frente a la ejecución f32 del mismo GGUF, en miles de predicciones sobre documentos de 1-2k tokens y prompts cortos de chat: no más lejos que llama.cpp, admitiendo su propia variación | sin evidencia |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el repositorio ocupa 0,1 GB, correspondiente al paquete GGUF Q4_K_M).
- GPU recomendadas: AMD Strix Halo (medido en runners AMD DevLab Dispatch, límite de 85 W). No se documentan otras GPUs.
- GPU de consumo: no se indica compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado con Bazel desde `loom-port` commit `85a695125d`) y Lemonade (`lemonade pull loom-draft/ggml-org-Flint-v1.1-loom`). La versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía; hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: 66,0 tok/s de decode en prompt corto, 62,3 tok/s a 2k de contexto, 44,0 tok/s a 32k; prefill entre 1.284,4 y 1.767,9 tok/s según longitud del documento. Sin medición de 4 streams concurrentes.

## Comparativa con modelos similares

La información disponible no permite comparar Flint-v1.1-loom con otros modelos en términos de parámetros, contexto o calidad, porque no se documentan las características del modelo base. La única comparación publicada es de motor de inferencia sobre el mismo GGUF:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Mismo GGUF | Sí (Flint-v1.1-Q4_K_M) | Sí |
| Decode prompt corto | 66,0 tok/s | referencia (-8 % respecto a Loom) |
| Decode 2k | 62,3 tok/s | referencia (-6 % respecto a Loom) |
| Decode 32k | 44,0 tok/s | referencia (+8 % respecto a Loom) |
| Prefill 2k | 1767,9 tok/s | referencia (-12 % respecto a Loom) |
| Prefill 32k | 1284,4 tok/s | referencia (-1 % respecto a Loom) |
| Concurrencia | 1 petición | configurado con `-np 1` |
| Decodificación especulativa | no aplicable | no aplicable |

Modelos comparables de la misma categoría: no disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay validación publicada de que los kernels generados produzcan la misma salida que la referencia.
- Rendimiento inferior a llama.cpp en contexto largo: -8 % en decode a 32k tokens.
- Concurrencia limitada a una petición simultánea; no hay medición de 4 streams.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Capacidades no determinadas: tool calling, razonamiento/etiquetas think y muestreo no están verificados.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben revisarse por separado.
- Dependencia de hardware específico: las mediciones y el soporte documentado se limitan a AMD Strix Halo.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo de GPU en curso.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50554628478
