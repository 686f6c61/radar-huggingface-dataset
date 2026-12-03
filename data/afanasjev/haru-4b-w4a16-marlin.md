# afanasjev/Haru-4B-W4A16-Marlin

## Resumen

Haru-4B W4A16 (GPTQ, Marlin) es una compilación cuantizada a 4 bits de los pesos del modelo de diálogo hablado full-duplex higurashi-ai/Haru-4B, publicada por el usuario afanasjev. El modelo base resuelve el problema de la conversación por voz en tiempo real: cada 133 ms (7,5 Hz) recibe un frame de audio del usuario y emite un frame de audio propio junto con texto, manteniendo escucha y habla simultáneas. Esta variante reduce el peso en disco de 10,54 GB a 5,47 GB y el tiempo por frame en una DGX Spark de 66-67 ms a 37 ms, lo que permite cumplir el presupuesto de tiempo real de 133 ms con margen.

La cuantización afecta únicamente a las capas lineales del backbone de texto (Qwen3.5-4B, con atención lineal Gated DeltaNet intercalada), mientras que la cabeza de audio MeanFlow, el códec acústico VibeVoice y las proyecciones de audio se mantienen en bf16. Con 5.270 millones de parámetros totales y licencia Apache 2.0, está pensada para servirse con vLLM-Omni mediante el plugin `haru_vllm`, no con el paquete PyTorch original.

Su relevancia es práctica: demuestra que una cuantización W4A16 bien calibrada sobre las propias sesiones de voz del modelo conserva la dinámica de turnos (99,78% de acuerdo en PAD/EOP frente al 99,94% del bf16) y evita el colapso del flujo de texto que produce una cuantización naive round-to-nearest.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: LLM Qwen3.5-4B (32 capas, 3 capas de atención lineal Gated DeltaNet por cada capa de atención completa, hidden size 2560) + cabeza de audio MeanFlow + códec acústico VibeVoice |
| Parámetros totales | 5.270.000.897 (4.206 M LM, 363 M cabeza MeanFlow, 687 M códec, 13 M proyecciones de audio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A16 (pesos INT4 simétricos, grupo de 128, activaciones bf16); GPTQ con actorder estático, damping 0,01, block size 128; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores empaquetados `weight_packed` / `weight_scale` / `weight_shape` en las capas cuantizadas) |

## Arquitectura y entrenamiento

El modelo base es un sistema de diálogo hablado full-duplex compuesto por cuatro bloques: un backbone de texto Qwen3.5-4B de 32 capas con atención lineal Gated DeltaNet intercalada (tres capas lineales por cada capa de atención completa), una cabeza de audio MeanFlow de 363 M parámetros, un códec acústico VibeVoice a 24 kHz (3200 muestras por latente) y proyecciones de entrada de audio. Opera a 7,5 frames por segundo, produciendo simultáneamente audio y texto en cada frame.

Esta compilación no reentrena el modelo: aplica GPTQ con llm-compressor 0.15.0 sobre 190 capas lineales del LM (2.692 M parámetros cuantizados), calibrado con las propias entradas de sesión de voz de Haru. La calibración es determinante: una cuantización round-to-nearest sin datos degradaba el flujo de texto a fragmentos incoherentes en ejecución real, mientras que GPTQ sobre datos de sesión reduce la KL de 1,02 a 0,0079. El escaneo de sensibilidad mostró que la mayor parte de la pérdida se concentraba en la atención lineal de la capa 0 y en la capa 31, que se mantienen en bf16 a un coste de 0,2 GiB; sin ellas la perplejidad subía de 11,0 a 105 con cuantización completa. También se conservan en bf16 las proyecciones `in_proj_b` / `in_proj_a`, el embedding atado de 248.320 tokens, las normas, `conv1d`, `A_log` y `dt_bias`.

## Capacidades

- Diálogo hablado full-duplex: escucha y habla simultáneamente, con un frame de audio de entrada y otro de salida cada 133 ms.
- Generación de voz a voz con salida de texto alineada por frame.
- Gestión de turnos conversacionales mediante señales PAD/EOP (detección de actividad y fin de turno).
- Conversación multi-turno en tiempo real sobre WebSocket dúplex.
- Soporte multilingüe en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo mantiene escucha y habla simultáneas, lo que permite interrupciones naturales del usuario sin cortes, adecuado para líneas de soporte telefónico.
- Asistentes de voz embebidos en aplicaciones: el checkpoint de 5,47 GB y 5,42 GiB en memoria de GPU cabe en aceleradores de gama media y permite desplegar un asistente conversacional completo con un solo modelo.
- Subtitulado y transcripción conversacional: al emitir texto alineado con cada frame de audio, sirve para generar transcripciones sincronizadas de diálogos en vivo.
- Prácticas de conversación con feedback hablado: útil para entrenamiento de idiomas o simulación de entrevistas, con respuesta vocal inmediata en nueve idiomas.
- Recepción y triaje en kioscos o terminales: despliegue en hardware con GPU Ampere o superior para gestionar saludos, preguntas frecuentes y derivación a humano.
- Investigación en interacción hablada: al ser Apache 2.0 y cargarse con el plugin de vLLM-Omni, facilita experimentos de diálogo full-duplex reproducibles y comparaciones de cuantización frente al bf16.
- Evaluación de latencia en producción: con 37 ms por frame deja margen amplio frente a los 133 ms del presupuesto, lo que permite añadir lógica de negocio o enrutamiento sin romper el tiempo real.

## Benchmarks y rendimiento

| Métrica | Base bf16 | Este checkpoint (W4A16) |
|---|---|---|
| Tamaño de fichero | 10,54 GB | 5,47 GB (5,09 GiB) |
| Pesos en memoria de GPU (vLLM) | 10,12 GiB | 5,42 GiB |
| Tiempo por frame de 133 ms, mediana (DGX Spark) | 66-67 ms | 37 ms |
| KL de texto frente a bf16 en sesiones reservadas | 0,0028 (ruido fp32 vs bf16) | 0,0079 |
| Acuerdo en gestión de turnos (PAD/EOP) | 99,94% (ruido) | 99,78% |
| KL al cuantizar todas las capas | — | 0,0103 |
| Perplejidad con cuantización completa round-to-nearest | 11,0 | 105 (sin protección de capas 0 y 31); 9,8 con ellas en bf16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,42 GiB solo para pesos en vLLM; el config de despliegue incluido reserva 8 GiB de caché KV para dos sesiones (las mediciones usaron una sesión y 2 GiB de caché).
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121) es la plataforma validada; el kernel Marlin funciona en cualquier GPU NVIDIA desde Ampere en adelante.
- Cabe en GPU de consumo: sí, en tarjetas Ampere o superior con al menos 8-12 GB de VRAM efectiva según número de sesiones y caché KV.
- Despliegue: exclusivamente mediante vLLM 0.32.0 y vLLM-Omni 0.32.0 con el plugin `haru_vllm`; endpoint WebSocket `/v1/realtime?duplex=1`.
- No es cargable por el paquete PyTorch de Haru (`HaruModel.from_pretrained`, demo web, `haru-inference`) ni por la app MLX, que usan `load_state_dict` estricto.
- Latencia: 37 ms por frame de 133 ms en DGX Spark, aproximadamente 1,8 veces más rápido que el bf16 en la misma plataforma.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| afanasjev/Haru-4B-W4A16-Marlin | 5,27 B | W4A16 GPTQ Marlin | No disponible | Apache 2.0 | 37 ms/frame en DGX Spark, 5,47 GB |
| higurashi-ai/Haru-4B (base) | 5,27 B | bf16 | No disponible | Apache 2.0 | 66-67 ms/frame, 10,54 GB, compatible con PyTorch y MLX |
| afanasjev/Haru-4B-W8A16-Marlin | 5,27 B | W8A16 | No disponible | Apache 2.0 | Menor pérdida de calidad a 8 bits, mayor tamaño |

No se dispone de datos sobre otros modelos de diálogo hablado full-duplex comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cargable con vLLM-Omni y el plugin `haru_vllm`; no funciona con el paquete PyTorch original, la demo web ni la app MLX, lo que restringe las rutas de integración.
- La cuantización introduce una pérdida medible: KL de texto de 0,0079 frente al ruido de 0,0028 del bf16 y acuerdo de turnos del 99,78% frente al 99,94%.
- Riesgo de degradación del flujo de texto si se recalibra o se modifica la configuración de cuantización; el autor documenta que una cuantización naive rompe la salida en fragmentos.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de contexto.
- El rendimiento medido corresponde a una única plataforma (DGX Spark) y a una sesión; el comportamiento con múltiples sesiones concurrentes no está cuantificado.
- El despliegue en aarch64 requiere instalar `haru` con `--no-deps` porque la dependencia `sphn` de la demo web no tiene wheel para esa arquitectura.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribución del modelo base y de los pesos del códec incluidos en `NOTICE`.
- El modelo está orientado a audio; no se documentan capacidades de tool calling ni de agente que puedan asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/afanasjev/Haru-4B-W4A16-Marlin
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Variante W8A16: https://huggingface.co/afanasjev/Haru-4B-W8A16-Marlin
- Repositorio de Haru y plugin vLLM: https://github.com/higurashi-ai/Haru
- Plugin `haru_vllm`: https://github.com/higurashi-ai/Haru/tree/main/haru_vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración/evaluación: https://huggingface.co/datasets/google/fleurs
