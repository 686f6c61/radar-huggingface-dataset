# johnlockejrr/MiniCPM5-15B-A2.5B-loom

## Resumen

MiniCPM5-15B-A2.5B-loom es un paquete de inferencia empaquetado por johnlockejrr para ejecutar el modelo openbmb/MiniCPM5-15B-A2.5B sobre el runtime Loom de AMD (hrx-loom 0.3.0), orientado específicamente al hardware Strix Halo (APU AMD Ryzen AI Max+ 395 con Radeon 8060S). No es un modelo nuevo ni un fine-tune: redistribuye el GGUF oficial Q4_K_M de openbmb sin modificar, junto con la configuración necesaria para servirlo mediante loom-serve con una API compatible con OpenAI.

El modelo subyacente es un transformer MoE de 28 capas con enrutamiento top-16 más un experto compartido, 15 000 millones de parámetros totales y 2 500 millones activos, con atención con compuertas (gated attention) y modo de razonamiento activable. El paquete fija la ventana de contexto servida en 65 536 tokens por petición (frente a los 524 288 nativos del modelo), admite 4 peticiones concurrentes y hasta 4 096 tokens de salida.

Su relevancia práctica es acotada pero clara: permite ejecutar un MoE de 15B en una APU con memoria unificada, sin GPU dedicada, con rendimiento medido de 105,3 tok/s en decodificación con prompt corto y 43,4 tok/s a 32k de contexto. Es una alternativa para despliegues locales en equipos Strix Halo, no un modelo para servidores con GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 28 capas, top-16 + experto compartido, gated attention (arch GGUF `minicpm5_moe`) |
| Parámetros totales | 15B (según nombre del modelo) |
| Parámetros activos | 2,5B (según nombre del modelo) |
| Longitud de contexto | 524 288 nativos; 65 536 servidos por este paquete |
| Tipos de cuantización | Q4_K_M (única incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MiniCPM5-15B-A2.5B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base openbmb/MiniCPM5-15B-A2.5B: un transformer de mezcla de expertos con 28 capas, enrutamiento top-16 más un experto compartido y atención con compuertas. El paquete no altera los pesos; el GGUF se toma tal cual del repositorio oficial openbmb/MiniCPM5-15B-A2.5B-GGUF y se sirve mediante el runtime Loom (hrx-loom 0.3.0) sobre AMD ROCm/HIP para gfx1151 (Strix Halo).

No hay información disponible en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otros métodos de alineamiento. Tampoco se documentan innovaciones de entrenamiento específicas. La única particularidad técnica destacable del paquete es operativa: la configuración de `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), orientadas a reducir latencia en la APU.

## Capacidades

- Generación de texto en modo solo texto (sin entrada de imagen ni audio).
- Razonamiento con modo "thinking" activado por defecto y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`. No existe control de esfuerzo de razonamiento.
- Llamada a herramientas (tool calling) mediante el formato XML nativo de MiniCPM5 (`<function name=...><param name=...>`), con `call_format=minicpm5` y compatibilidad con el campo `tool_calls` de OpenAI.
- Flujos de agente multi-turno con reutilización de historial; el gate `agent` de la model card reporta renderizado exacto de prompt y llamadas válidas en `chat_verify`.
- Concurrencia de hasta 4 peticiones simultáneas.
- Salida máxima de 4 096 tokens por petición (límite del preset).
- Capacidades multilingües: no disponible (la model card no especifica idiomas).
- Sin decodificación especulativa, sin visión, sin audio, sin muestreo documentado (estado "not determined").

## Casos de uso

- Asistente local en estación de trabajo Strix Halo: el paquete está calibrado para una APU Ryzen AI Max+ 395 con 228 GB/s de ancho de banda; permite servir un MoE de 15B con API OpenAI-compatible sin GPU dedicada, ideal para entornos de desarrollo personales o prototipado.
- Atención al cliente con conversaciones largas: los 65 536 tokens de contexto servidos permiten mantener historiales extensos y documentación de referencia en una misma petición, con 4 hilos concurrentes para varios usuarios simultáneos.
- Procesamiento de documentos largos por lotes: el prefill medido (3 227 tok/s con documentos de 1k y 1 519 tok/s con 32k) hace viable resumir o extraer información de documentos de decenas de miles de tokens en equipos sin GPU discreta.
- Agentes con tool calling: el soporte del formato XML nativo de MiniCPM5 y la verificación del bucle multi-turno permiten construir agentes que invocan herramientas locales (ficheros, APIs internas, bases de datos) en un entorno controlado.
- Razonamiento asistido con modo thinking: útil para tareas de análisis, depuración o planificación donde interesa una cadena de razonamiento explícita; se puede desactivar para reducir latencia en tareas simples.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, el paquete y el modelo base pueden usarse comercialmente sin restricciones de atribución más allá de las habituales, siempre que se respete la licencia del runtime Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye mediciones de rendimiento del runtime Loom en Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, thinking desactivado, espera activa, sin drafting):

| Métrica | Loom | Roofline | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 105,3 | 144,8 | 73 % |
| Decode tok/s, contexto 2k | 90,7 | 139,7 | 65 % |
| Decode tok/s, contexto 32k | 43,4 | 91,5 | 47 % |
| Prefill tok/s, documento 1k | 3 227,4 | 9 312,2 | 35 % |
| Prefill tok/s, documento 2k | 3 231,8 | 8 879,2 | 36 % |
| Prefill tok/s, documento 8k | 2 779,2 | 6 942,3 | 40 % |
| Prefill tok/s, documento 16k | 2 179,7 | 5 378,1 | 41 % |
| Prefill tok/s, documento 32k | 1 519,1 | 3 707,4 | 41 % |
| 4 streams, decode agregado tok/s | 172,0 | 569,7 | 30 % |

El roofline se calcula con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W en gfx1151. No hay comparación con llama.cpp en esta tarjeta.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un MoE de 15B ocupa aproximadamente 9-10 GB de pesos; con el pool fijo y el contexto de 65 536 tokens, la memoria unificada necesaria es mayor, pero la model card no da una cifra exacta.
- GPU recomendadas: exclusivamente APUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 / Radeon 8060S) según la model card; no se documenta soporte para NVIDIA, Apple Silicon ni otras GPU AMD.
- GPU de consumo: no aplica en el sentido habitual; el paquete está pensado para memoria unificada de APU, no para VRAM de tarjeta gráfica dedicada.
- Opciones de despliegue: hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` y `loom-serve`; expone `/v1/chat/completions` compatible con OpenAI en el puerto 8080. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105,3 tok/s de decode con prompt corto, 43,4 tok/s a 32k de contexto, 172 tok/s agregados con 4 streams; prefill entre 1 519 y 3 232 tok/s según longitud del documento.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas concretas (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento y licencia. La model card no incluye comparaciones con otros modelos y no se dispone de benchmarks de calidad del modelo base. Como referencia estructural, el propio paquete se compara solo contra el roofline teórico de Strix Halo, no contra otros modelos.

## Limitaciones y advertencias

- Solo texto: no admite entrada de imagen ni de audio.
- Contexto servido limitado a 65 536 tokens por petición, muy por debajo de los 524 288 nativos del modelo; el paquete no permite aprovechar la ventana completa.
- Salida máxima de 4 096 tokens por petición (límite del preset).
- Concurrencia máxima de 4 peticiones; el rendimiento agregado cae al 30 % del roofline con 4 streams.
- Correctitud no verificada frente a llama.cpp: los gates `golden`, `compare`, `consistency`, `sampling` y `logits` figuran como "no evidence"; solo `kernel_tests` (65/65) y parte de `agent` tienen evidencia. No hay garantía de que la salida coincida token a token con la referencia de llama.cpp.
- El muestreo (temperatura, top_k, semilla) no está determinado según la model card.
- Sin decodificación especulativa, lo que limita el throughput en contextos largos.
- Dependencia fuerte del runtime Loom y del hardware Strix Halo; no hay evidencia de funcionamiento en otras plataformas.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingüe sin evaluarlo.
- Riesgo de alucinación y sesgos: no hay información específica del modelo base en la documentación proporcionada.
- Licencia Apache 2.0: uso comercial permitido, pero el paquete depende de hrx-loom, cuya licencia y condiciones no se detallan en la model card.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/johnlockejrr/MiniCPM5-15B-A2.5B-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Runtime Loom (hrx-loom): https://github.com/ROCm/hrx-system
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
