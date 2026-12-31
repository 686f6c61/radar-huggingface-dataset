# AegonInfer/gemma-4-E2B-it-aegon

## Resumen

AegonInfer/gemma-4-E2B-it-aegon es un empaquetado optimizado del modelo multimodal `google/gemma-4-E2B-it` de Google, distribuido en formato propietario `.aegon` v1 para el motor de inferencia Aegon, un runtime sin SDK pensado para ejecución en dispositivo (on-device) en Android sobre chips Snapdragon 8 Gen 3 (GPU Adreno con Vulkan y NPU Hexagon v75).

El modelo resuelve el problema de desplegar un LLM multimodal de ~2B de parámetros en un smartphone de gama alta sin depender de SDKs propietarios del fabricante ni de conectividad a la nube. Combina cuantización 4-bit simétrica por grupos de 32 (`Q4_G32`) con un drafter especulativo oficial de Google, lo que eleva el throughput de decodificación hasta 50,9 tok/s en tareas con contexto anclado (grounded decoding).

Es relevante ahora porque demuestra que la inferencia local multimodal (texto + imagen) con decodificación especulativa y reparto híbrido GPU/NPU es viable en un SoC móvil comercial, con un pico de RSS de 1.258 MiB en el perfil NPU. La arquitectura subyacente es un decoder de 35 capas con atención deslizante y completa, MLP de doble ancho, embeddings por capa (PLE) y codificador de visión embebido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder híbrido de 35 capas con atención deslizante y completa, MLP de doble ancho y embeddings por capa (PLE); codificador de visión embebido |
| Parámetros totales | No disponible de forma explícita en la información proporcionada (denominación E2B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `q4`: proyecciones lineales del tronco en 4-bit simétrico por grupos de 32 (`Q4_G32`, 4,5 bits/peso), escalas FP16 alineadas a 128 bytes; pesos de RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con mmap) + `drafter/model.safetensors` |

## Arquitectura y entrenamiento

El modelo se empaqueta a partir de los safetensors BF16 oficiales de `google/gemma-4-E2B-it-qat-q4_0-unquantized` (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`), que ya incorporan cuantización consciente del entrenamiento (QAT) en 4 bits. El empaquetado aplica un esquema `Q4_G32` con escalas FP16 alineadas a 128 bytes para permitir cargas directas por HVX, NEON y Vulkan sin realineado en tiempo de ejecución; los pesos de RMSNorm permanecen en FP32.

El archivo `.aegon` v1 incluye config, tokenizer y codificador de visión (`gemma-4-E2B-it-mmproj.gguf`, SHA-256 `021059cce659fe7f9170d5599761d7bbaf644b798dab9503aca30dc43e6beb14`) de forma embebida, así como los pesos del drafter especulativo oficial (`google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant`, 150,27 MiB). No hay información disponible sobre tokens de entrenamiento, composición del dataset ni proceso de RLHF/DPO.

## Capacidades

- Generación de texto en conversaciones de un solo turno y multiturno.
- Razonamiento y matemáticas básicas (no se han publicado benchmarks específicos).
- Comprensión de imágenes: pipeline `image-text-to-text` con codificador de visión embebido.
- Decodificación especulativa con drafter companion oficial de Google (`gemma_assistant`), con incrementos medidos de ~37,8 tok/s frente a ~23,7 tok/s en decodificación simple (Vulkan).
- Decodificación «grounded» acelerada, con hasta 50,9 tok/s en Vulkan y 40,2 tok/s en Hexagon.
- Ejecución on-device en Android sobre Vulkan (Adreno 750), Hexagon v75 NPU o modo híbrido (prefill en Vulkan + decode en Hexagon con 6,5 ms de handoff).
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistente personal en smartphone sin red: el modelo se ejecuta completamente on-device en Snapdragon 8 Gen 3 con un pico de 1.258 MiB de RSS en NPU, lo que permite su uso en dispositivos de gama alta sin enviar datos a la nube.
- Aplicaciones de accesibilidad con voz e imagen: el codificador de visión embebido permite describir una foto o un documento capturado por la cámara en una sola interfaz `aegon-cli ... --image`.
- Clasificación y anotación de imágenes en producción móvil: el pipeline `image-text-to-text` con backends Vulkan y Hexagon permite procesar imágenes en dispositivo a baja latencia y con memoria acotada (2,4 GiB en Vulkan).
- Generación de texto asistida por hardware específico: el modo híbrido (prefill Vulkan + decode Hexagon) alcanza 26,6 tok/s, adecuado para aplicaciones de escritura asistida con reparto de cómputo entre GPU y NPU.
- Prototipos de agentes conversacionales on-device: la combinación de drafter especulativo y cuantización Q4 reduce el coste de decodificación (37,8–50,9 tok/s en Vulkan) y hace viable el chat interactivo en movilidad.
- Evaluación comparativa de motores de inferencia: Aegon Bench descarga los archivos `.aegon` con verificación SHA-256, lo que facilita reproducir las cifras publicadas (prefill 658,3 tok/s en Vulkan) para evaluar el coste de distintos backends en un mismo SoC.
- Inferencia privada en dispositivos regulados (sanidad, defensa, campo): no requiere backend en la nube ni SDK propietario del fabricante, y todo el runtime se gestiona desde `aegon-cli`.

## Benchmarks y rendimiento

Medidos por el autor en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`, sin SDKs propietarios:

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Grounded (tok/s) | Handoff | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 658,3 | 23,7 | 37,8 | 50,9 | — | 2.366 MiB |
| Hexagon v75 | 194,5 | 25,8 | 36,6 | 40,2 | — | 1.258 MiB |
| Híbrido | 601,6 | 26,6 | 34,2 | 44,4 | 6,5 ms | 2.388 MiB |

Advertencia del autor: las cifras de S24 Ultra se midieron con packs `q4` construidos a partir del GGUF upstream `Q4_K_M`, mientras que los archivos `.aegon` de este repositorio se empaquetan desde los safetensors QAT oficiales de Google (evitando la doble cuantización). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: pico de RSS de 1.258 MiB en Hexagon v75 y 2.366–2.388 MiB en Vulkan e híbrido; el archivo principal pesa 2,95 GB (2,75 GiB).
- GPU/NPU soportados: Adreno 750 (Vulkan 1.3) y Hexagon v75, ambos en Snapdragon 8 Gen 3.
- Consumo de almacenamiento: archivo `Gemma-4-E2B-M.aegon` de 2.952.169.344 bytes más 150,27 MiB de drafter.
- Opciones de despliegue: Aegon Bench (Android) y CLI `aegon-cli` con selección de backend (`--backend vulkan|hexagon`) y `--draft-model ./drafter`; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks (prefill hasta 658,3 tok/s; decode entre 23,7 y 50,9 tok/s; handoff híbrido de 6,5 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegonInfer/gemma-4-E2B-it-aegon | No disponible explícito (E2B) | No disponible | Hasta 50,9 tok/s grounded en S24 Ultra | Apache 2.0 | HF, formato `.aegon` v1 para Android |
| google/gemma-4-E2B-it (base) | No disponible explícito | No disponible | No disponible en la información | Apache 2.0 | HF, safetensors BF16 |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | No disponible explícito | No disponible | No disponible | Apache 2.0 | HF, safetensors QAT |
| google/gemma-4-E2B-it-qat-q4_0-gguf | No disponible explícito | No disponible | No disponible | Apache 2.0 | HF, GGUF |

No se dispone de datos para comparar con modelos de terceros de tamaño similar.

## Limitaciones y advertencias

- El formato `.aegon` v1 solo funciona con el motor Aegon; no es directamente interoperable con vLLM, llama.cpp u otros runtimes.
- Los benchmarks publicados corresponden a un único dispositivo (Galaxy S24 Ultra, Snapdragon 8 Gen 3) y a packs construidos desde GGUF `Q4_K_M`, no exactamente a los archivos `.aegon` de este repositorio, por lo que las cifras pueden no ser reproducibles literalmente.
- La cuantización 4-bit `Q4_G32` implica pérdida de precisión respecto al BF16 original; no se publican evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto.
- No se documentan idiomas soportados; el uso multilingüe no está garantizado.
- No hay información sobre sesgos conocidos ni tasas de alucinación.
- No hay contexto máximo declarado, lo que impide planificar escenarios con prompts largos.
- El repositorio declara licencia Apache 2.0, pero el autor indica que la model card upstream no incluye un archivo `LICENSE` independiente; conviene revisar la licencia y las condiciones de uso de Google antes de uso comercial.
- El modelo upstream es una variante intensiva en ingeniería de posicionamiento «on-device» de una familia comercial; verificar las restricciones de la licencia Apache 2.0 en productos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Safetensors QAT upstream: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Drafter upstream: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- GGUF upstream (mmproj): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon/blob/main/README.md
- Manifest: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon/blob/main/manifest.json
- Licencia en repo: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon/blob/main/LICENSE
