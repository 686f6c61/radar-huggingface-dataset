# afanasjev/Haru-4B-W8A16-Marlin

## Resumen

Haru-4B W8A16 (Marlin) es una compilación cuantizada a 8 bits (weight-only, W8A16) del modelo de diálogo hablado full-duplex higurashi-ai/Haru-4B, publicada por el usuario afanasjev. El modelo base resuelve un problema poco habitual: la conversación de voz en tiempo real, generando cada 133 ms (7,5 Hz) un frame de audio de salida y su texto asociado a partir de un frame de audio del usuario, sin turnos rígidos. Esta versión reduce el peso en disco de 10,54 GB a 7,03 GB y el uso de VRAM en vLLM de 10,12 GiB a 6,97 GiB, manteniendo intactas todas las partes de audio.

La arquitectura combina un backbone de texto Qwen3.5-4B de 32 capas (con atención lineal Gated DeltaNet intercalada), una cabeza de audio MeanFlow de 363 M de parámetros y el códec acústico VibeVoice de 687 M a 24 kHz. Solo se cuantizan las capas Linear del modelo de lenguaje (2.810 M de parámetros en INT8 simétrico con grupo 128), mientras que embeddings, normas y todo el subsistema de audio permanecen en bf16. La motivación declarada es el rendimiento en serving: al haber una petición por conversación y 7,5 frames por segundo, el cuello de botella es la lectura de pesos, de modo que menos bytes por peso implican menos latencia por frame.

El checkpoint está pensado exclusivamente para servirse con vLLM-Omni mediante el plugin haru_vllm del proyecto Haru, usando el kernel Marlin (CompressedTensorsWNA16) en GPUs NVIDIA desde Ampere. No es cargable por el paquete PyTorch del modelo base ni por la app MLX. Su relevancia actual es práctica: permite desplegar un modelo de voz full-duplex de 5,27 B parámetros con licencia Apache 2.0 en hardware más modesto y con menor latencia por frame.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM Qwen3.5-4B (32 capas, 3 capas de atención lineal Gated DeltaNet por cada capa de atención completa, hidden size 2560) + cabeza de audio MeanFlow + códec acústico VibeVoice |
| Parametros totales | 5.270.000.897 (5,27 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16: pesos INT8 simétrico, group size 128, compressed-tensors pack-quantized; activaciones bf16; sin datos de calibración (round-to-nearest) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors con tensores empaquetados weight_packed / weight_scale / weight_shape en las capas cuantizadas) |

## Arquitectura y entrenamiento

El modelo base Haru-4B es un sistema full-duplex de diálogo hablado: cada 133 ms consume un frame de audio del usuario y emite un frame de audio propio más texto. Sus 5,27 B de parámetros se reparten en cuatro bloques. El modelo de lenguaje `lm.*` es un backbone de texto Qwen3.5-4B con 32 capas, hidden size 2560 y embedding ligado de 248.320 tokens, con 4.206 M de parámetros (2.810 M en capas Linear y 636 M en el embedding). La cabeza de audio MeanFlow `head.*` aporta 363 M, el códec acústico VibeVoice `codec.*` suma 687 M (24 kHz, 3.200 muestras por latente) y las proyecciones de audio de entrada `model_audio_proj.*` y `user_audio_proj.*` añaden 13 M.

Esta compilación concreta no reentrena nada: aplica cuantización round-to-nearest con llm-compressor 0.15.0 (`QuantizationModifier`, esquema W8A16) sobre las 200 capas Linear de `lm.layers.*` (MLP, atención completa y proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet), es decir, 2.810 M de parámetros en INT8. Se mantienen en bf16 las proyecciones `in_proj_b` / `in_proj_a` (32 salidas cada una, fusionadas a 64 en vLLM), la tabla de embedding/output ligada, normas, `conv1d`, `A_log`, `dt_bias` y la totalidad del subsistema de audio. El autor documenta que probó primero un build FP8 W8A8: resultaba casi sin pérdida en texto plano (KL 0,011) pero degradaba las entradas reales de Haru, donde se suman embeddings de voz y texto (KL 0,85), por lo que optó por cuantización weight-only manteniendo activaciones en bf16. No se han publicado detalles sobre el dataset de entrenamiento del modelo base en la información disponible.

## Capacidades

- Diálogo hablado full-duplex: entrada y salida de audio simultáneas a 7,5 frames por segundo, con gestión de turnos mediante señales PAD/EOP.
- Speech-to-speech con salida de texto alineada: cada frame de audio genera también su representación textual.
- Síntesis de voz condicionada por referencia de voz del usuario (voice reference), según la metodología de evaluación descrita.
- Conversación multilingüe en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- Generación de texto y razonamiento a través del backbone Qwen3.5-4B subyacente.
- Codec acústico a 24 kHz integrado para reconstrucción de audio.
- Serving en tiempo real mediante WebSocket dúplex (`/v1/realtime?duplex=1`) en vLLM-Omni.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo procesa audio del usuario y responde con voz cada 133 ms, lo que permite interrupciones y solapamiento natural sin esperar al final del turno; el WebSocket dúplex de vLLM-Omni encaja con este patrón.
- Atención al cliente telefónica automatizada: con nueve idiomas soportados y gestión de turnos PAD/EOP, puede atender llamadas multilingües manteniendo latencia de frame de 42 ms en DGX Spark, adecuada para conversación fluida.
- Transcripción y respuesta hablada en un solo paso: al emitir texto alineado con cada frame de audio, sirve para generar actas o resúmenes de la conversación sin un pipeline ASR separado.
- Pruebas de concepto de voz en hardware de gama media: con 6,97 GiB de pesos en GPU y kernel Marlin disponible desde Ampere, cabe en GPUs consumer de 16 GB o más para prototipos de un solo usuario.
- Investigación en interacción full-duplex: la señal de turn-taking (PAD/EOP) con 99,86 % de acuerdo respecto a bf16 permite estudiar dinámicas de conversación sin el coste del modelo completo en precisión nativa.
- Despliegue de demos interactivas multilingües: el checkpoint se sirve con `vllm serve --omni` y el plugin haru_vllm sin modificaciones, lo que simplifica montar un endpoint de voz en un servidor con GPU NVIDIA.
- Evaluación comparativa de cuantización: al publicarse junto al build W4A16 y al FP8 descartado, sirve como referencia para medir el impacto de distintos esquemas de cuantización en modelos con entradas multimodales sumadas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo base en bf16, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Metrica | Base bf16 | W8A16 Marlin |
|---|---|---|
| Tamano de fichero | 10,54 GB | 7,03 GB (6,55 GiB) |
| Pesos en VRAM (vLLM) | 10,12 GiB | 6,97 GiB |
| Tiempo por frame de 133 ms, mediana (DGX Spark) | 66-67 ms | 42 ms |
| KL de texto frente a bf16 en sesiones reservadas | 0,0028 (ruido fp32 vs bf16) | 0,0055 |
| Acuerdo de turn-taking (PAD/EOP) | 99,94 % (ruido) | 99,86 % |

La evaluación se realizó sobre 9 sesiones full-duplex reservadas (una por idioma), de 768 frames cada una, grabadas del modelo bf16 en PyTorch usando audio de google/fleurs (split dev, CC BY 4.0) como voz del usuario y referencia de voz, realimentando las propias salidas del modelo. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,97 GiB de pesos en vLLM; la configuración de despliegue incluida reserva 8 GiB de caché KV para dos sesiones, aunque las mediciones citadas usaron una sesión y 2 GiB de caché.
- GPU recomendadas: cualquier NVIDIA desde Ampere en adelante para el kernel Marlin; probado en NVIDIA DGX Spark (GB10, sm_121). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 16 GB o más de VRAM (los pesos ocupan ~7 GiB más caché KV y overhead), aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: exclusivamente vLLM 0.32.0 con vLLM-Omni 0.32.0 y el plugin haru_vllm (instalación editable desde el repositorio Haru). No es cargable por llama.cpp, Ollama, TGI, el paquete PyTorch de Haru ni la app MLX.
- Latencia y throughput: 42 ms de mediana por frame de 133 ms en DGX Spark con una sesión, frente a 66-67 ms del modelo bf16; el margen bajo 133 ms deja holgura para tiempo real.
- Nota de instalación en aarch64 (DGX Spark): requiere `pip install --no-deps -e ./haru` y la dependencia sphn de la demo web no compila por falta de wheel para aarch64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| afanasjev/Haru-4B-W8A16-Marlin | 5,27 B | No disponible | safetensors INT8/bf16 | Apache 2.0 | Este checkpoint; 42 ms/frame en DGX Spark |
| higurashi-ai/Haru-4B (base) | 5,27 B | No disponible | safetensors bf16 | Apache 2.0 | 66-67 ms/frame; cargable en PyTorch y MLX |
| afanasjev/Haru-4B-W4A16-Marlin | 5,27 B | No disponible | safetensors INT4/bf16 | Apache 2.0 | Build de 4 bits, el más pequeño y rápido según el autor; sirvió de base para las sesiones de evaluación |

No se dispone de información sobre otros modelos comparables de diálogo hablado full-duplex en la documentación proporcionada.

## Limitaciones y advertencias

- Solo es cargable mediante vLLM-Omni con el plugin haru_vllm; el paquete PyTorch de Haru (`HaruModel.from_pretrained`), la demo web, `haru-inference` y la app MLX fallan por usar `load_state_dict` estricto. Para esos entornos debe usarse el modelo base.
- La cuantización introduce una desviación medible: KL de texto de 0,0055 frente a 0,0028 del ruido fp32/bf16, y acuerdo de turn-taking del 99,86 % frente al 99,94 % del ruido. Es pequeña pero no nula.
- El autor descartó FP8 W8A8 por degradación severa en entradas reales (KL 0,85), lo que sugiere sensibilidad del modelo a la cuantización de activaciones; no se han publicado evaluaciones subjetivas de calidad de voz en esta compilación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base y no se han caracterizado para esta versión.
- Longitud de contexto no disponible; el diseño full-duplex de frames de 133 ms sugiere ventanas de conversación acotadas, pero no se especifica el límite.
- Idiomas limitados a los nueve declarados; no hay datos de rendimiento por idioma más allá del acuerdo de turn-taking global.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE incluye atribuciones del modelo base y de los pesos del códec que deben conservarse.
- El rendimiento medido (42 ms/frame) corresponde a DGX Spark con una sesión y 2 GiB de caché KV; con dos sesiones y 8 GiB de caché la latencia puede variar y no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afanasjev/Haru-4B-W8A16-Marlin
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Build W4A16: https://huggingface.co/afanasjev/Haru-4B-W4A16-Marlin
- Repositorio Haru (incluye plugin haru_vllm): https://github.com/higurashi-ai/Haru
- Plugin vLLM-Omni: https://github.com/higurashi-ai/Haru/tree/main/haru_vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
