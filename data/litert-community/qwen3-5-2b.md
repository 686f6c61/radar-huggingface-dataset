# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B en formato LiteRT-LM es la conversión del modelo Qwen3.5-2B de Alibaba (Qwen) al formato `.litertlm` de Google, pensado para inferencia on-device en móviles, Raspberry Pi, Mac y PC. Lo publica la comunidad `litert-community`, que mantiene conversiones de la familia Qwen3.5 (0.8B, 2B, 4B) para el runtime LiteRT-LM, el sucesor de TensorFlow Lite. Con 2B parámetros y una arquitectura híbrida, el modelo cabe en dispositivos con 8 GB de RAM y ofrece decodificación en torno a 17-19 tokens por segundo en un Galaxy S26.

La relevancia actual está en que Qwen3.5 introduce una arquitectura híbrida: bloques de atención lineal GatedDeltaNet intercalados con bloques de atención completa con compuerta. En este 2B hay 18 capas de atención lineal y 6 de atención completa; las primeras mantienen un estado recurrente de tamaño constante en lugar de una caché KV creciente, de modo que el consumo de memoria permanece casi plano con la longitud de contexto. Solo las 6 capas de atención completa conservan KV, con un presupuesto de 4096 tokens en esta conversión.

El repositorio incluye cuatro ficheros: dos builds solo texto (uno para CPU/iPhone y otro optimizado para GPU con LiteRT-LM 0.20+) y un build con visión que añade el ViT de 24 capas del checkpoint original. El modelo base es multimodal, pero las builds de texto descartan el tower de visión y las cabezas MTP siguiendo el contrato de carga text-only de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas GatedDeltaNet (atención lineal con regla delta con compuerta) + 6 capas de atención completa con compuerta |
| Parametros totales | 2B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 6 capas de atención completa; las lineales usan estado recurrente constante |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding; proyecciones de decaimiento/compuerta `in_proj_a`/`in_proj_b` en float; encoder ViT en fp16 con adaptador int8 (build VL); activaciones fp32 o fp16 declaradas según fichero |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

Qwen3.5 emplea una arquitectura híbrida propietaria de Alibaba en la que los bloques GatedDeltaNet (atención lineal con regla delta con compuerta) se intercalan con un número reducido de bloques de atención completa con compuerta. En el 2B concreto hay 18 capas lineales y 6 de atención completa. Las capas lineales portan un estado recurrente y de convolución de tamaño constante por capa en lugar de una caché KV que crece con el contexto, lo que mantiene la memoria casi plana independientemente de la longitud de entrada. Solo las 6 capas de atención completa conservan KV, con un presupuesto de 4096 tokens en esta conversión.

El checkpoint upstream es multimodal e incluye un ViT de 24 capas y cabezas MTP. La build de texto descarta ambos componentes siguiendo el contrato `Qwen3_5ForCausalLM`, mientras que la build VL añade el ViT original con encoder en fp16 y adaptador int8, entrada estática de 512×512 y seis firmas de prefill. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La conversión a LiteRT-LM se realizó con `litert-torch` (antes `ai-edge-torch`); el kernel gated-delta de rango ≤4 es delegable a GPU en los ficheros `gpu_composite_v0200`.

## Capacidades

- Generación de texto y razonamiento; el archivo de 2026-10-11 corrige un bucle de repetición en CPU en aritmética multi-paso con el modo de razonamiento desactivado por defecto.
- Capacidad de visión en la build `Qwen3.5-2B-VL_int8.litertlm`: preguntas sobre imágenes con entrada estática de 512×512.
- Modo de razonamiento (thinking) mediante etiquetas think en la plantilla de chat.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte multi-turno en conversación mediante plantilla de chat, con la forma de partes de contenido de litert-lm 0.18 y la forma de cadena clásica.
- Capacidades multilingües: no disponibles.
- Ejecución on-device en GPU (Mac, PC con GPU, Android) o CPU (Android, iPhone, Raspberry Pi) según el fichero elegido.

## Casos de uso

- Asistente conversacional en móvil Android: el fichero `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` se ejecuta en GPU con LiteRT-LM 0.20+ y decodifica a unos 17,5 tok/s en un Galaxy S26, suficiente para chat multi-turno local sin conexión.
- Preguntas sobre imágenes en el dispositivo: la build VL procesa imágenes de 512×512 con el ViT de 24 capas y responde en local, útil para accesibilidad, lectura de etiquetas o descripción de escenas sin enviar datos a la nube.
- Inferencia en Raspberry Pi 5: el fichero `Qwen3.5-2B_int8.litertlm` corre en CPU con 4 hilos a unos 4,2 tok/s de decodificación y 56 tok/s de prefill, adecuado para automatizaciones de bajo volumen en dispositivos embebidos.
- Procesamiento de documentos largos en dispositivo: gracias a que las 18 capas lineales usan estado recurrente constante, la memoria no crece con el contexto, lo que permite prompts de hasta 1024 tokens con huella estable (unos 3 GB pico en Mac M4 Max con el fichero de 2026-12-23).
- Aplicaciones de privacidad en iPhone: el fichero `Qwen3.5-2B_int8.litertlm` está pensado para CPU en iPhone, permitiendo asistentes locales sin salida de datos a servidores.
- Prototipado de pipelines de agentes en PC: el fichero GPU para LiteRT-LM 0.20 permite desarrollar y medir latencias en Windows con RTX 5080 Laptop o en Mac M4 Max antes de portar a móvil.
- Evaluación comparativa de runtimes on-device: el repositorio `edge-compat` publica métricas de decode, prefill y TTFT en Galaxy S26 y Raspberry Pi 5, útil para decidir entre LiteRT, ONNX u otros runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay métricas de rendimiento on-device del fichero VL antes de su recuantización de 2026-10-11 (sha256 `f8821e40…`):

| Dispositivo | Runtime | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 17,5 | 450 | 520 ms |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 19,0 | 181 | 1,20 s |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 4,2 | 56 | 5,04 s |

En el Galaxy S26 con GPU se delegaron las 25 703 operaciones del grafo. En el fichero de 2026-12-23, sobre Pixel 11 Pro, la lectura de un prompt de 1024 tokens es unas 1,4 veces más rápida que con el fichero de 2026-12-15, con decodificación similar y un pico de memoria de unos 3 GB en Mac M4 Max frente a unos 6 GB del anterior.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros pesan entre 2,04 GB y 3,15 GB; en Mac M4 Max el proceso completo con el fichero de 2026-12-23 alcanzó unos 3 GB de pico. En un Pixel 8a (8 GB) quedaban al menos 1,2 GB libres con prompts de 1024 tokens o más.
- GPU recomendadas: GeForce RTX 5080 Laptop, Apple M4 Max y GPU de Pixel 11 Pro / Galaxy S26 con los ficheros `gpu_composite_v0200` y LiteRT-LM 0.20.0 o posterior. No se probó ningún móvil Snapdragon con el fichero GPU.
- GPU de consumo: cabe en Mac Apple Silicon, PC con GPU de gama media-alta y móviles Android de gama alta con 8 GB o más; en iPhone y Raspberry Pi 5 se usa la build de CPU.
- Opciones de despliegue: LiteRT-LM ≥ 0.15 para los ficheros de texto; LiteRT-LM ≥ 0.20.0 para los ficheros `gpu_composite_v0200`. Alternativas no disponibles en la información.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26 GPU, TTFT de 520 ms y 17,5 tok/s de decode; en Raspberry Pi 5, TTFT de 5,04 s y 4,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (LiteRT-LM, este repo) | 2B | 4096 tokens KV (lineales constantes) | Apache 2.0 | Hugging Face, formato `.litertlm` | Híbrido GatedDeltaNet + atención; builds texto y VL |
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | No disponible | Apache 2.0 | Hugging Face, formato `.litertlm` | Misma ruta de conversión; menor huella |
| Qwen3.5-4B (LiteRT-LM) | 4B | No disponible | Apache 2.0 | Hugging Face, formato `.litertlm` | Misma ruta de conversión; mayor capacidad |
| Qwen/Qwen3.5-2B (upstream) | 2B | No disponible | Apache 2.0 | Hugging Face, safetensors | Checkpoint original multimodal con ViT y cabezas MTP |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el archivo de 2026-10-11 menciona un bucle de repetición en CPU en aritmética multi-paso con el modo de razonamiento desactivado, corregido en esa revisión.
- Limitaciones de contexto: presupuesto KV de 4096 tokens en las 6 capas de atención completa; el resto de capas usan estado recurrente constante.
- Compatibilidad de runtime: el fichero `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` requiere LiteRT-LM 0.20.0 o posterior; en 0.19.2 devuelve texto corrupto sin error. Los ficheros GPU no se probaron en móviles Snapdragon.
- Selección de fichero: usar `Qwen3.5-2B_int8.litertlm` en CPU, iPhone o LiteRT-LM 0.15-0.19; usar el fichero de 2026-12-23 en GPU en lugar del de 2026-12-15 (mismos pesos, menos memoria y prefill más rápido).
- Visión: solo la build `Qwen3.5-2B-VL_int8.litertlm` acepta imágenes; las otras tres son solo texto. La entrada de imagen es estática a 512×512.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos; no se indican restricciones adicionales en la información disponible.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingüe desde esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Qwen3.5-0.8B LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Qwen3.5-4B LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de benchmark edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
