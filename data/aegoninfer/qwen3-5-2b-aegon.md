# AegonInfer/Qwen3.5-2B-aegon

## Resumen

Qwen3.5-2B-aegon es un empaquetado cuantizado del modelo Qwen/Qwen3.5-2B en el formato propietario `.aegon` v1, desarrollado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android sobre hardware Snapdragon (Adreno Vulkan y Hexagon NPU). El modelo base es un decodificador híbrido de 24 capas que combina Gated DeltaNet y GQA (3:1), con tamaño oculto 2048 e intermedio 6144, e incluye un codificador de visión embebido y un drafter MTP (Multi-Token Prediction) para decodificación especulativa.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una redistribución cuantizada y optimizada para despliegue local en smartphones de gama alta (validado en Samsung Galaxy S24 Ultra con Snapdragon 8 Gen 3). Ofrece dos perfiles de cuantización (`q4` y `q3_m`) en archivos de 1,73 GB y 1,64 GB, con soporte de visión y decodificación especulativa integrados, bajo licencia Apache 2.0.

El modelo resuelve el problema de ejecutar un LLM multimodal de 2B parámetros con contexto y capacidades de razonamiento en dispositivos móviles sin SDK propietario, mediante alineación de tensores a 128 bytes y arranque zero-copy por `mmap`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido 24 capas, 3:1 Gated DeltaNet + GQA (hidden size 2048, intermediate 6144) |
| Parametros totales | 2B (según nombre y modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4` (Q4_G32, 4.5 bits/peso) y `q3_m` (mixta Q3_G32/Q4_G32, 3.5–4.5 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo propietario zero-copy, alineado a 128 bytes); drafter en `safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B emplea una arquitectura de decodificador híbrida de 24 capas que alterna bloques de Gated DeltaNet (atención lineal) con bloques de GQA en proporción 3:1, con tamaño oculto de 2048 y capa intermedia de 6144. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la calidad de un transformer estándar. Incluye Per-Layer Embeddings (PLE) y un codificador de visión embebido (`mmproj` en F16) que habilita entrada image-text-to-text.

El empaquetado `.aegon` no reentrena el modelo: parte de la copia BF16 sin cuantizar de unsloth (`Qwen3.5-2B-BF16.gguf`) para evitar doble cuantización, y aplica cuantización simétrica por grupos de 32 elementos con escalas FP16 alineadas a 128 bytes (SoA) para cargas directas en HVX/NEON/Vulkan. El perfil `q3_m` aplica 3 bits a las proyecciones MLP de capas intermedias y mantiene 4 bits en la capa 0, las dos últimas capas, atenciones, DeltaNet, PLE, embeddings y `lm_head`. Se incluye un drafter MTP (`qwen_mtp`) extraído del modelo base para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en un modelo de 2B parámetros.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de visión embebido.
- Decodificación especulativa mediante drafter MTP (`qwen_mtp`), con ganancias medidas de hasta ~69 tok/s en modo grounded decode sobre Adreno 750.
- Ejecución on-device en Android con tres backends: Vulkan (GPU Adreno), Hexagon v75 (NPU) e híbrido (prefill Vulkan + decode Hexagon).
- Arranque zero-copy por `mmap` con config y tokenizer embebidos en el archivo `.aegon`.
- Soporte de cuantización mixta para equilibrar calidad y tamaño en memoria.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en móvil: el modelo recibe una imagen y una pregunta en el dispositivo (pipeline image-text-to-text) y responde sin conexión, aprovechando el codificador de visión embebido y un pico de memoria de ~1 GB en Hexagon v75.
- Traducción o resumen de capturas y documentos fotografiados: el usuario toma una foto con el móvil y el modelo extrae texto y lo resume localmente, con privacidad total al no salir los datos del dispositivo.
- Chat offline con contexto conversacional: gracias al decodificador híbrido DeltaNet/GQA y al drafter MTP, se mantienen conversaciones multi-turno con latencia baja (~39–49 tok/s en Vulkan) en un S24 Ultra.
- Automatización de tareas en el dispositivo: integración vía `aegon-cli` en scripts Android o Termux para clasificar imágenes, generar descripciones o responder consultas sobre contenido visual.
- Prototipado de aplicaciones on-device: desarrolladores que quieran validar flujos de inferencia local con visión y texto antes de portar a producción, usando Aegon Bench para descargar el `.aegon` con verificación SHA-256.
- Evaluación de cuantización en hardware móvil: comparar los perfiles `q4` y `q3_m` en términos de calidad y throughput en Adreno 750 vs Hexagon v75 para decidir el perfil de despliegue.
- Generación de descripciones accesibles: la app de cámara envía la imagen al modelo y este produce una descripción en lenguaje natural para usuarios con discapacidad visual, todo en local.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 + Hexagon v75, `--temp 0`). Nota del autor: los números se midieron sobre packs `.aegon` del mismo perfil construidos desde el GGUF `Q4_K_M` upstream, no desde el BF16 sin cuantizar que se usa en este repositorio.

| Backend | Prefill (tok/s) | Decode plano (tok/s) | Prosa + drafter (tok/s) | Grounded decode (tok/s) | Handoff | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 239,5 (Q4) | 38,9 | 49,3 | 69,0 | — | 2068 MiB |
| Hexagon v75 | 116,1 | 34,3 | 39,2 | 56,6 | — | 1000 MiB |
| Híbrido | 215,5 | 34,5 | 42,8 | 59,9 | 12,7 ms | 2034 MiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el pico de RSS medido es de 1000 MiB en Hexagon v75, 2034 MiB en híbrido y 2068 MiB en Vulkan (Adreno 750). Los archivos pesan 1,73 GB (`q4`) y 1,64 GB (`q3_m`).
- GPU recomendadas: Adreno 750 (Snapdragon 8 Gen 3, Galaxy S24 Ultra) es la plataforma validada. No hay datos para otras GPU.
- NPU: Hexagon v75 (Snapdragon 8 Gen 3) soportado como backend nativo.
- Cabe en consumer GPU de escritorio: no disponible (el formato `.aegon` está orientado a Android; no se documenta soporte en RTX 4090, A100, H100, etc.).
- Opciones de despliegue: motor Aegon (Aegon Bench en Android y `aegon-cli` en línea de comandos) con backends `--backend vulkan`, `--backend hexagon` o híbrido, y `--draft-model ./drafter` para decodificación especulativa. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (hasta 239,5 tok/s de prefill y 69,0 tok/s en grounded decode con drafter en Vulkan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-aegon (este) | 2B | No disponible | `.aegon` v1, motor Aegon Android | Apache 2.0 | Cuantizado `q4`/`q3_m`, visión y MTP embebidos |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Safetensors / GGUF | Apache 2.0 | Modelo original sin cuantizar ni empaquetar para móvil |
| unsloth/Qwen3.5-2B-GGUF | 2B | No disponible | GGUF (BF16, Q4_K_M, etc.) | Apache 2.0 | Fuente de pesos usada para el empaquetado; orientado a llama.cpp |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El formato `.aegon` v1 es propietario del motor Aegon; no es portable a llama.cpp, vLLM, Ollama ni TGI, lo que limita su uso fuera de Android/Snapdragon.
- Los benchmarks publicados se midieron sobre packs construidos desde `Q4_K_M` upstream, no desde el BF16 sin cuantizar del repositorio; pueden existir diferencias de rendimiento y calidad respecto a los archivos aquí distribuidos.
- El backend Hexagon v75 está validado únicamente en Snapdragon 8 Gen 3; no se documenta compatibilidad con otras generaciones de NPU.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) ni datos de idiomas soportados.
- Riesgo de alucinación: inherente a un modelo de 2B parámetros; no se documenta mitigación específica.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; el texto de licencia se incluye en el repositorio.
- El tamaño del repositorio (3,5 GB) incluye los dos perfiles de cuantización y el drafter; en producción conviene descargar solo el perfil necesario.
- La cuantización `q3_m` reduce la precisión en capas MLP intermedias; puede degradar la calidad frente a `q4` en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-2B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de origen (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
