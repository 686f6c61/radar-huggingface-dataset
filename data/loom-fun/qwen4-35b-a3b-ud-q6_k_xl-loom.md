# loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y visión de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta no es el modelo original, sino un paquete de despliegue empaquetado por el usuario loom-fun bajo el identificador `loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom`, que contiene los programas `.loom` y la tarjeta `model.json` necesarios para servir el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF` (variante de cuantización `UD-Q6_K_XL`, dividida en dos ficheros) sobre hardware AMD.

El paquete está orientado al ecosistema Loom, un motor de inferencia para GPUs AMD (ROCm) y, en particular, para el chip AMD Ryzen AI Max+ 395 «Strix Halo». La model card reporta mediciones de rendimiento frente a llama.cpp ROCm b1397 y frente al motor Gufo, con decodificación especulativa basada en MTP (multi-token prediction) y decodificación activa de completados en GPU.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B (35B parámetros totales, 3B activos, capacidades multimodales imagen-texto); por otro, describe una receta de despliegue optimizada para hardware AMD de consumo con contexto de hasta 1.048.576 tokens, algo poco habitual en este segmento. La licencia del paquete es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; la model card no detalla la arquitectura interna) |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo, patrón MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (preset `chat-1m`; el preset `chat` por defecto no especifica longitud) |
| Tipos de cuantización | GGUF `UD-Q6_K_XL` (unsloth Dynamic Quant, dos ficheros); borrador MTP en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete `.loom` (programas + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B más allá de su naturaleza MoE (35B totales, 3B activos) y de su carácter multimodal imagen-texto (pipeline `image-text-to-text`). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es la capa de despliegue: el paquete Loom incluye decodificación especulativa mediante un cabezal MTP (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) con profundidad de borrador 2, y una compuerta de drafting que decide dinámicamente si activar la especulación según la carga. La model card reporta una tasa de aceptación de tokens borrador del 71 % en un solo stream y del 66 % en cuatro streams. El motor usa espera activa de completados en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo o elástico según el preset.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Modo de pensamiento opcional, desactivable mediante `chat_template_kwargs` con `enable_thinking: false` (etiquetas think en la plantilla).
- Decodificación especulativa con MTP integrada en el motor de servicio.
- Servicio de contexto largo: hasta 1.048.576 tokens por petición con el preset `chat-1m`.
- Servicio concurrente: la model card mide agregados de 4 streams en paralelo.
- Compatibilidad con API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con el preset `chat-1m` el modelo admite peticiones de hasta 1.048.576 tokens, lo que permite ingerir libros técnicos, expedientes completos o bases de código en una sola llamada sin troceado. La model card reporta que una petición de 1.048.488 tokens se completó en 854 s sobre Strix Halo.
- Asistente conversacional local en estación de trabajo AMD: el paquete se sirve con `loom-serve` sobre `amdgpu://` y un Ryzen AI Max+ 395, lo que permite desplegar un asistente con visión y contexto largo sin GPU dedicada.
- Procesamiento de capturas y documentos escaneados: al ser un modelo imagen-texto, puede recibir imágenes junto con instrucciones de texto para extracción de información o descripción de contenido visual.
- Atención al cliente automatizada multi-turno: la ventana de contexto de hasta 1M tokens permite mantener historiales de conversación muy largos y adjuntar documentación de producto sin perder el hilo.
- Servicio concurrente para equipos pequeños: con 4 streams agregados a 154,7 tok/s (muestreo recomendado) el paquete puede atender varias sesiones simultáneas en un único nodo Strix Halo.
- Evaluación comparativa de motores de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm b1397 y Gufo, útil para equipos que comparan stacks de serving sobre AMD.
- Prototipado de pipelines multimodales: la API compatible con OpenAI y la integración con Lemonade (`lemonade pull`) facilitan sustituir un endpoint remoto por uno local en fases de desarrollo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de rendimiento del motor de servicio sobre AMD DevLab Dispatch Strix Halo a 85 W:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 69,5 | +46 % | 87 % |
| Decode tok/s, prompt corto, greedy | 76,2 | +57 % | 86 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 67,5 | +59 % | 81 % |
| Decode tok/s, contexto 2k, greedy | 83,4 | +89 % | 79 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 71,9 | no disponible | 84 % |
| Decode tok/s, contexto 32k, greedy | 80,9 | +112 % | 84 % |
| Prefill tok/s, documento 1k | 2533,6 | +196 % | 34 % |
| Prefill tok/s, documento 2k | 2872,5 | +208 % | 39 % |
| Prefill tok/s, documento 8k | 3083,9 | +215 % | 45 % |
| Prefill tok/s, documento 16k | 2824,0 | +206 % | 46 % |
| Prefill tok/s, documento 32k | 2698,1 | +227 % | 52 % |
| 4 streams, decode agregado, muestreo recomendado | 154,7 | +69 % | 42 % |
| 4 streams, decode agregado, greedy | 159,9 | +54 % | 42 % |
| Tokens borrador aceptados (especulativa) | 71 % | n/a | n/a |

Mediciones adicionales del preset `chat-1m`: decode 76,5 tok/s, decode a 32k de contexto 79,3 tok/s, 4 streams 158,5 tok/s, y una petición de 1.048.488 tokens completada en 854 s. La metodología indica medianas de 1 a 3 sesiones, llama.cpp medido el 2026-12-06 y Loom el 2026-12-07, sin barrido de ajustes en ninguno de los dos motores.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 «Strix Halo» (GPU integrada AMD, memoria unificada). La model card no reporta VRAM dedicada.
- El preset `chat-1m` se sirve con `--pool_backing=elastic --memory_bytes=100000000000`, es decir, un pool de memoria de aproximadamente 100 GB.
- El preset `chat` usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- Cuantización `UD-Q6_K_XL` en dos ficheros GGUF; el tamaño exacto en disco no se indica en la información disponible.
- GPU recomendadas: la model card solo documenta AMD Strix Halo vía ROCm. Compatibilidad con A100, H100 o RTX 4090: no disponible.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), Lemonade (`lemonade pull`) y, como referencia comparativa, llama.cpp ROCm b1397.
- Throughput medido: 69,5 tok/s de decode en prompt corto con muestreo recomendado; 154,7 tok/s agregados con 4 streams; prefill de hasta 3083,9 tok/s en documentos de 8k.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada. La model card sí compara el motor Loom con otros dos motores de inferencia sobre el mismo checkpoint, que se recogen aquí como referencia de serving y no de modelo:

| Motor | Decode tok/s (prompt corto, greedy) | Decode tok/s (32k, greedy) | Prefill tok/s (8k) | Notas |
|---|---|---|---|---|
| Loom | 76,2 | 80,9 | 3083,9 | Paquete de esta ficha, espera activa, MTP profundidad 2 |
| llama.cpp ROCm b1397 | no disponible directamente (Loom reporta +57 %) | no disponible directamente (+112 %) | no disponible directamente (+215 %) | Mismo GGUF, misma máquina, medido el 2026-12-06 |
| Gufo | +2 % favorable a Loom | +18 % favorable a Loom | +55 % favorable a Loom | Borrador MTP activado |

Comparativa con modelos alternativos de parámetros o tarea similares: no disponible.

## Limitaciones y advertencias

- Esta ficha describe un paquete de despliegue, no el modelo original: las capacidades reales dependen del checkpoint `unsloth/Qwen4-35B-A3B-GGUF`, cuya model card no se incluye en la información disponible.
- Las mediciones de rendimiento se han tomado en un único tipo de hardware (Strix Halo a 85 W) y con una metodología declarada por el autor; no son extrapolables a otras GPUs.
- El contexto de 1M tokens requiere un pool de memoria de ~100 GB y el preset `chat-1m`; no está claro que el preset por defecto soporte esa longitud.
- El modo de pensamiento está activado por defecto en la plantilla; para desactivarlo hay que pasar `enable_thinking: false` explícitamente.
- Idiomas soportados: no disponibles. No se puede garantizar calidad multilingüe sin datos del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- La licencia MIT del paquete no implica necesariamente las mismas condiciones que el checkpoint base; conviene verificar la licencia de `unsloth/Qwen4-35B-A3B-GGUF` antes de uso comercial.
- La fecha de creación del paquete (2026-12-07) y el bajo número de descargas (213) sugieren poca validación comunitaria.
- Los resultados de búsqueda web sobre «Loom» corresponden a productos no relacionados (grabador de pantalla, marca de ropa); no aportan información técnica sobre este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom
- Checkpoint base GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución DevLab Dispatch (Loom, 2026-12-07): https://github.com/loom-fun/loom-skills/actions/runs/47724691973
- Ejecución DevLab Dispatch (llama.cpp, 2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47683490344
