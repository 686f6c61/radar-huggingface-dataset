# loom-draft/XHToken-Spark-X2.5-1.7B-loom

## Resumen

XHToken-Spark-X2.5-1.7B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `XHToken/Spark-X2.5-1.7B-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que permite ejecutar el modelo base Spark-X2.5-1.7B (1.700 millones de parámetros) sobre el runtime Loom de AMD, orientado a GPUs Strix Halo (APUs de AMD con memoria unificada). El paquete se generó con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso.

Su relevancia es acotada pero específica: ofrece una alternativa a llama.cpp ROCm para servir este GGUF en hardware AMD Strix Halo, con mejoras medidas en decodificación y, sobre todo, en prefill (procesamiento de prompts largos). El paquete se publica bajo licencia MIT, expone una API compatible con OpenAI (`/v1/chat/completions`) y soporta hasta 40.960 tokens de contexto por petición con una concurrencia de una sola petición.

Es importante señalar que se trata de un runtime en estado de borrador ("draft runtime"): las release públicas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y requiere compilar `loom-serve` desde el mismo commit de `loom-port`. Además, la model card no aporta evidencias de corrección (tests de kernels, comparación contra llama.cpp, KL divergence): todas las puertas de calidad figuran como "no evidence".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Spark-X2.5-1.7B; no se detalla en la información proporcionada) |
| Parámetros totales | 1,7 mil millones (1.7B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Spark-X2.5-1.7B: no se especifica si es un transformer denso, MoE, híbrido o SSM, ni se aportan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo único que se conoce es el tamaño (1,7B parámetros) y que el checkpoint original se distribuye en GGUF cuantizado Q4_K_M.

El artefacto publicado no modifica el checkpoint: `loom-port` traduce el GGUF a programas `.loom` y una tarjeta `model.json` que el runtime Loom de AMD ejecuta sobre GPUs Strix Halo. En las pruebas del autor se indica que el GGUF no incluye cabeza MTP (multi-token prediction) y que no hay drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. El runtime Loom se sirve con espera activa de completions GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto y conversación mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, útil para documentos largos.
- Salida máxima de 4.096 tokens (límite del preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la información disponible.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplica.
- Decodificación especulativa: no aplica (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat en equipos con APU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en el propio equipo, sin GPU dedicada, usando memoria unificada y el runtime Loom.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 4.990,6 tok/s en documentos de 32k, es adecuado para resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Asistente de desarrollo en local: un modelo de 1,7B cuantizado en Q4_K_M cabe en memoria unificada y puede usarse para autocompletado, explicación de fragmentos de código o generación de tests en un flujo de trabajo individual.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con OpenAI al servidor local para validar prompts y pipelines antes de migrar a un modelo mayor.
- Evaluación de rendimiento de runtimes en AMD: el paquete incluye benchmarks comparativos frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir decode y prefill en Strix Halo a 85 W.
- Clasificación y extracción de texto por lotes: con una única petición concurrente y salida limitada a 4.096 tokens, encaja en tareas de extracción estructurada o etiquetado de documentos cortos y medianos ejecutadas secuencialmente.
- Educación y experimentación con runtimes alternativos: útil para investigadores que quieran comparar Loom frente a llama.cpp con el mismo GGUF y los mismos prompts.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD Strix Halo (DevLab Dispatch, límite de 85 W), con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones.

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 134,7 | +17 % |
| Decode tok/s, contexto 2k | 128,8 | +10 % |
| Decode tok/s, contexto 32k | 90,4 | -1 % |
| Prefill tok/s, documento 1k | 7.053,3 | +56 % |
| Prefill tok/s, documento 2k | 7.443,8 | +69 % |
| Prefill tok/s, documento 8k | 7.133,6 | +61 % |
| Prefill tok/s, documento 16k | 6.025,5 | +49 % |
| Prefill tok/s, documento 32k | 4.990,6 | +41 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodología: llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin barrido de tuning en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate. La roofline no se calculó. Medición del 2026-12-20 en runner X2-LA03-S03-D07.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence".

## Requisitos de hardware

- VRAM/memoria estimada: un modelo de 1,7B en Q4_K_M ocupa aproximadamente 1 a 1,2 GB de pesos; el pool de memoria del preset se reserva de forma fija (`--pool_backing=fixed`), por lo que el consumo real depende del preset y del contexto configurado (hasta 40.960 tokens).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada). Los benchmarks se midieron en runners DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU consumer: el paquete está orientado a Strix Halo; no se indica soporte para NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`), `loom-fetch` para descargar el paquete, y Lemonade (aunque la versión publicada 0.3.0 de `hrx-loom` y Lemonade todavía no pueden servirlo según la model card).
- Latencia y throughput: decode de 134,7 tok/s en prompt corto, 128,8 tok/s a 2k y 90,4 tok/s a 32k; prefill entre 4.990,6 y 7.443,8 tok/s según longitud del documento.
- Requisito de build: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no haya una release de `hrx-loom` que incluya la revisión necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XHToken-Spark-X2.5-1.7B-loom (este) | 1,7B | 40.960 tokens | MIT | Paquete Loom (runtime en borrador) | Solo AMD Strix Halo vía Loom; sin evidencias de corrección |
| XHToken/Spark-X2.5-1.7B-GGUF (base) | 1,7B | no disponible | MIT (según el paquete) | GGUF público en Hugging Face | Ejecutable con llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm (motor, no modelo) | no aplica | configurable (65.536 en la comparativa) | MIT | Público | Referencia usada en los benchmarks; mismo GGUF |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las release públicas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencias de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con múltiples usuarios.
- Salida máxima de 4.096 tokens por petición (límite del preset).
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en producción.
- Idiomas soportados no disponibles: no hay información sobre cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de 1,7B, la fiabilidad factual será limitada.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base deben verificarse en su repositorio original.
- Hardware muy específico: solo se documenta ejecución en AMD Strix Halo; no hay soporte declarado para otras GPUs.
- Los benchmarks provienen de runners DevLab Dispatch que varían entre sesiones, y la roofline no se calculó.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-1.7B-loom
- Modelo base GGUF: https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50680490977
