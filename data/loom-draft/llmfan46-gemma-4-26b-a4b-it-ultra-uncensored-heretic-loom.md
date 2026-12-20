# loom-draft/llmfan46-gemma-4-26B-A4B-it-ultra-uncensored-heretic-loom

## Resumen

`loom-draft/llmfan46-gemma-4-26B-A4B-it-ultra-uncensored-heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF` en cuantización Q4_K_M. No es un modelo nuevo: es un artefacto de portabilidad que adapta un modelo Gemma 4 de 26B de parámetros totales con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos) a la pila de ejecución Loom sobre GPUs AMD ROCm.

El objetivo del paquete es permitir la inferencia del GGUF original en hardware AMD Strix Halo mediante `loom-serve` o Lemonade, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). El modelo base es un fine-tune "uncensored/heretic" del Gemma 4 26B-A4B instruct, orientado a eliminar restricciones de contenido del modelo original.

Su relevancia radica en la publicación de mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con rendimiento de decodificación de 62,1 tok/s en prompt corto y 57,8 tok/s con 2k de contexto, así como en la ventana de contexto configurada de 40.960 tokens. El paquete está marcado explícitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` y no funciona con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Gemma 4, 26B totales / ~4B activos segun el nombre del checkpoint); detalles internos no disponibles |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | ~4B (segun sufijo A4B del nombre) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Gemma 4 26B-A4B en variante instruct, con arquitectura Mixture of Experts según la nomenclatura del checkpoint. El paquete Loom no modifica los pesos: contiene el mismo GGUF `gemma-4-26B-A4B-it-ultra-uncensored-heretic-Q4_K_M.gguf` traducido a programas `.loom` mediante `loom-port` (commit `85a695125d`), una herramienta que genera kernels y artefactos de ejecución sin intervención de un LLM en el bucle.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, proceso de alineación (RLHF/DPO) ni detalles del fine-tune "uncensored/heretic" aplicado por `llmfan46`. Tampoco se documentan innovaciones técnicas del modelo base más allá de lo que implica la arquitectura MoE. El paquete Loom sí documenta una innovación de despliegue: la espera activa de completions en GPU (`completion_spin_ns=4294967295`) y el uso de `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / thinking: no determinado; el paquete no expone control de esfuerzo de razonamiento.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y consumirlo vía API compatible con OpenAI, con 40.960 tokens de contexto para conversaciones largas.
- Procesamiento de documentos extensos en local: la ventana de 40.960 tokens y un prefill medido de 1.557,6 tok/s con documentos de 2k permiten resumir o extraer información de contratos, informes o documentación técnica sin salir del equipo.
- Evaluación de modelos sin censura para investigación: el fine-tune "uncensored/heretic" permite estudiar comportamientos del modelo sin filtros de seguridad, útil en estudios de alineación y seguridad, siempre con las cautelas legales y éticas correspondientes.
- Benchmarking de motores de inferencia en ROCm: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm, lo que lo convierte en una referencia para comparar el rendimiento de Loom en hardware AMD.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks existentes sin cambiar el código de integración, sustituyendo únicamente la URL base.
- Generación de código y texto técnico en entornos aislados: al ejecutarse completamente en local sobre ROCm, encaja en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Experimentación con cuantización Q4_K_M en GPUs de memoria unificada: el paquete está pensado para Strix Halo, donde la memoria compartida entre CPU y GPU permite cargar un modelo de 26B en Q4_K_M sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismos prompts (mediana de 3 sesiones, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,1 | +3 % |
| Decode tok/s, contexto 2k | 57,8 | +11 % |
| Decode tok/s, contexto 32k | 43,5 | -1 % |
| Prefill tok/s, documento 1k | 1522,8 | +7 % |
| Prefill tok/s, documento 2k | 1557,6 | +8 % |
| Prefill tok/s, documento 8k | 1418,4 | -4 % |
| Prefill tok/s, documento 16k | 1161,4 | -8 % |
| Prefill tok/s, documento 32k | 868,1 | -13 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección `kernel_tests` y `golden` figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explícita; un GGUF de 26B en Q4_K_M ronda los 15-16 GB de pesos, pero el paquete no publica la cifra exacta.
- GPU recomendadas: AMD Strix Halo con ROCm; no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas.
- GPU de consumo: el paquete está orientado a Strix Halo (memoria unificada); no se indica compatibilidad con RTX 4090 u otras consumer GPU.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`) o Lemonade; llama.cpp ROCm se usa como referencia comparativa, no como destino del paquete.
- Latencia y throughput: 62,1 tok/s de decode en prompt corto, 57,8 tok/s a 2k de contexto y 43,5 tok/s a 32k; prefill de 1.522,8 a 1.557,6 tok/s en documentos de 1k-2k, cayendo a 868,1 tok/s a 32k.
- Requisito de runtime: el paquete es "draft runtime"; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlo todavía. Es necesario compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 26B-A4B Q4_K_M, Loom) | 26B totales / ~4B activos | 40.960 tokens | MIT | Hugging Face, 195 descargas | Requiere `loom-serve` draft sobre ROCm |
| `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF` | 26B totales / ~4B activos | no disponible | MIT (heredada) | Hugging Face | GGUF de origen, ejecutable con llama.cpp |
| Gemma 4 26B-A4B-it (modelo upstream oficial) | 26B totales / ~4B activos | no disponible | licencia Gemma | Hugging Face | Modelo base sin fine-tune uncensored |
| llama.cpp ROCm `b1412` con el mismo GGUF | 26B totales / ~4B activos | configurado a 65.536 en el benchmark | MIT | GitHub | Referencia de rendimiento: Loom gana en decode corto y 2k, pierde en prefill largo |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete es un "draft runtime": no funciona con hrx-loom 0.3.0 publicado ni con Lemonade; requiere compilar `loom-serve` desde un commit específico de `loom-port`.
- Solo se ha validado en AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en otras GPUs.
- Las puertas de corrección `kernel_tests` y `golden` figuran como "sin evidencia", por lo que no hay garantía publicada de que los kernels generados produzcan salidas idénticas a la referencia de llama.cpp.
- El fine-tune "uncensored/heretic" elimina o reduce las restricciones de contenido del modelo original; esto implica riesgo de generar contenido dañino, sesgado o inapropiado y responsabilidad legal para quien lo despliegue.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Capacidades de visión y audio del modelo upstream no están disponibles en Loom.
- Tool calling, razonamiento y muestreo no están determinados en la documentación.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia MIT del paquete no necesariamente cubre los pesos del modelo base; conviene verificar la licencia del checkpoint de origen antes de uso comercial.
- El margen de rendimiento frente a llama.cpp es negativo en prefill de 8k a 32k (-4 % a -13 %), por lo que para cargas con documentos largos llama.cpp puede ser más adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/llmfan46-gemma-4-26B-A4B-it-ultra-uncensored-heretic-loom
- Modelo base GGUF: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run): https://github.com/loom-fun/loom-port/actions/runs/50579511105
