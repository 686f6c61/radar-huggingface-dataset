# AegonInfer/gemma-4-E4B-it-aegon

## Resumen

Gemma 4 E4B (Aegon) es un paquete de pesos cuantizados del modelo multimodal `google/gemma-4-E4B-it` de Google, empaquetados en el formato propietario `.aegon` v1 por AegonInfer para su uso en el motor de inferencia Aegon, un runtime sin SDK para Android orientado a ejecución local en dispositivos con Snapdragon 8 Gen 3. El modelo original es un decoder híbrido de 42 capas con atención deslizante y completa, Per-Layer Embeddings (PLE), compartición de KV, codificador de visión embebido y un draft model auxiliar para decodificación especulativa.

La contribución de este repositorio no es el entrenamiento de un modelo nuevo, sino el empaquetado de los safetensors QAT de 4 bits oficiales de Google en archivos con alineación de 128 bytes, tokenizer y configuración embebidos, permitiendo arranque por `mmap` sin copia y cuantización simétrica de grupo 32 (Q4_G32, 4,5 bits por peso) en todas las proyecciones lineales del tronco. El repositorio ocupa 13,6 GB y contiene un archivo de modelo de 4,55 GB (`Gemma-4-E4B-L.aegon`) más los pesos del drafter (151,77 MiB).

Es relevante porque demuestra una vía práctica de despliegue de un modelo de visión-lenguaje de Google en hardware móvil sin dependencias propietarias de proveedor, con métricas publicadas sobre un Galaxy S24 Ultra: 216,3 tok/s de prefill en Vulkan, 16,0 tok/s de decodificación simple y hasta 32,0 tok/s con decodificación grounding en el mismo backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer híbrido de 42 capas (atención deslizante + atención completa), Per-Layer Embeddings (PLE), KV-sharing, codificador de visión embebido y drafter especulativo auxiliar |
| Parametros totales | no disponible (la nomenclatura E4B del modelo base indica ~4B efectivos, dato no confirmado en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Perfil `q4`: cuantización simétrica de grupo 32 en 4 bits (Q4_G32, 4,5 bits/peso, nibbles empaquetados con escalas FP16 alineadas a 128 bytes por cada 32 elementos); pesos RMSNorm en FP32; empaquetado desde safetensors QAT 4-bit oficiales de Google |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo contenedor zero-copy, tensores alineados a 128 bytes, config y tokenizer embebidos); drafter en `safetensors` + `config.json`; codificador de visión embebido desde `mmproj` GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un decoder de 42 capas que combina capas de atención deslizante con capas de atención completa, incorpora Per-Layer Embeddings (PLE) y compartición de claves y valores (KV-sharing) entre capas. Incluye un codificador de visión multimodal y un modelo auxiliar (`gemma_assistant`) que actúa como drafter para decodificación especulativa. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

AegonInfer no ha entrenado el modelo: los pesos se empaquetan desde los safetensors BF16 sin cuantizar de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, lo que evita la doble cuantización respecto a empaquetar desde GGUF Q4_K_M. El proceso de empaquetado (`aegon-pack`) alinea cada tensor a 128 bytes e incrusta configuración, tokenizer y codificador de visión en un único archivo, de modo que el motor puede mapearlo en memoria y ejecutar directamente sobre él. El perfil `q4` aplica cuantización simétrica de grupo 32 (4,5 bits por peso) a todas las proyecciones lineales del tronco, con escalas FP16 alineadas para cargas directas en HVX, NEON y Vulkan.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (`image-text-to-text`) con codificador de visión incluido en el archivo `.aegon`, sin descarga separada de `mmproj`.
- Razonamiento y respuesta a instrucciones en el modelo base instruct (`-it`), con soporte de decodificación especulativa mediante el drafter `gemma_assistant`.
- Descripción de imágenes y tareas de visión-lenguaje a través de la CLI (`--image photo.ppm`).
- Ejecución en tres backends de Snapdragon 8 Gen 3: Vulkan (GPU Adreno 750), Hexagon v75 (NPU) y modo híbrido con prefill en Vulkan y decode en Hexagon.
- Arranque zero-copy por `mmap` con el tokenizer y la configuración embebidos en el archivo.
- No hay información disponible sobre tool calling, function calling, capacidades de agente, multilingüismo o modo de razonamiento extendido.

## Casos de uso

- Asistentes locales en Android sin conexión: el paquete `.aegon` se carga con `mmap` y se ejecuta en GPU o NPU del dispositivo, de modo que un asistente de voz o texto puede funcionar íntegramente en el móvil sin enviar datos a la nube.
- Descripción de imágenes en dispositivo: el codificador de visión está embebido en el archivo, por lo que la CLI puede describir una imagen (`--image photo.ppm`) sin descargar un `mmproj` adicional; encaja en apps de accesibilidad que leen texto o describen escenas.
- Prototipado de aplicaciones móviles generativas: la app Aegon Bench descarga el modelo del catálogo con verificación SHA-256, lo que permite a desarrolladores evaluar la calidad del modelo base de Google en un S24 Ultra antes de integrarlo en su propia app.
- Sistemas de baja latencia con restricción de memoria: en Hexagon v75 el pico de RSS es de 2330 MiB, la mitad que en Vulkan (4512 MiB), lo que lo hace adecuado para terminales donde la presión de memoria RAM es el cuello de botella.
- Generación de prosa con decodificación especulativa: el drafter eleva la decodificación de prosa de 16,0 a 22,1 tok/s en Vulkan y de 15,9 a 23,5 tok/s en Hexagon, útil para apps de composición de texto que necesitan fluidez percibida.
- Despliegue en pipelines de CI para Android: `aegon-cli` con `--backend` y `--draft-model` permite lanzar pruebas de humo deterministas (`--temp 0`) sobre el archivo empaquetado antes de publicar una build.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, Adreno 750 (Vulkan 1.3) y Hexagon v75, con `--temp 0` y sin SDKs propietarios de proveedor. Los números se midieron sobre paquetes `.aegon` del mismo perfil construidos desde GGUF `Q4_K_M` upstream, no desde los safetensors QAT de este repositorio:

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode con grounding (tok/s) | Handoff | Pico RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 216,3 | 16,0 | 22,1 | 32,0 | — | 4512 MiB |
| Hexagon v75 | 67,8 | 15,9 | 23,5 | 25,6 | — | 2330 MiB |
| Híbrido | 205,9 | 15,1 | 23,0 | 27,2 | 15,4 ms | 4532 MiB |

No constan resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria: el archivo de modelo mide 4,55 GB; el pico de RSS medido es de 2330 MiB en Hexagon v75 y entre 4512 y 4532 MiB en Vulkan e híbrido.
- GPU y aceleradores: backends soportados en Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 y Hexagon v75 NPU), con modo híbrido de prefill en GPU y decode en NPU.
- Dispositivos compatibles: la documentación cita explícitamente Samsung Galaxy S24 Ultra (SM-S928U1) como plataforma verificada; no se enumeran otros dispositivos.
- Encaje en GPU de consumo para escritorio: no disponible, el motor Aegon está orientado a Android y no documenta ejecución en RTX o A100/H100.
- Opciones de despliegue: motor Aegon (app Aegon Bench y `aegon-cli`), con selección de backend `--backend vulkan`, `--backend hexagon` o híbrido, y `--draft-model ./drafter` para decodificación especulativa. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 205,9 a 216,3 tok/s en Vulkan e híbrido; 67,8 tok/s en Hexagon. Decode entre 15,1 y 16,0 tok/s en modo simple y hasta 32,0 tok/s en decode con grounding en Vulkan. Coste de handoff en modo híbrido: 15,4 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (Aegon) | no disponible | no disponible | 216,3 tok/s prefill y 16,0 tok/s decode en S24 Ultra (Vulkan) | Apache 2.0 | `.aegon` v1 + drafter safetensors; HF y Aegon Bench |
| `google/gemma-4-E4B-it` | no disponible | no disponible | no disponible en la información | Apache 2.0 | safetensors / GGUF QAT oficiales de Google |
| `google/gemma-4-E4B-it-qat-q4_0-gguf` | no disponible | no disponible | no disponible en la información | Apache 2.0 | GGUF + `mmproj` GGUF, requiere conversión o runtime GGUF en el dispositivo |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | no disponible | no disponible | no disponible en la información | Apache 2.0 | safetensors sin cuantizar, origen del empaquetado de este repositorio |

Las tres alternativas son variantes del mismo modelo base, no modelos independientes: la diferencia está en el formato y el empaquetado, no en los parámetros ni en la calidad. No se han identificado modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Se trata de un reempaquetado, no de un modelo original: la licencia Apache 2.0 proviene del modelo base declarado por Google, y el autor indica que el upstream no incluye un archivo `LICENSE` independiente, solo la declaración en la model card.
- Los benchmarks publicados se midieron sobre paquetes construidos desde GGUF `Q4_K_M`, no sobre los archivos de este repositorio empaquetados desde safetensors QAT; los rendimientos reales de estos archivos pueden variar.
- Plataforma muy restringida: el formato `.aegon` solo es legible por el motor Aegon y las métricas provienen de un único dispositivo (Snapdragon 8 Gen 3, S24 Ultra); no se documenta compatibilidad con otros SoC ni con GPUs de escritorio.
- Riesgo de alucinación y sesgos del modelo base: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación en la información disponible.
- Idiomas soportados no documentados: no hay lista de idiomas verificada, por lo que no debe asumirse cobertura multilingüe sin evaluación previa.
- Longitud de contexto no disponible: no se indica la ventana máxima, dato crítico para dimensionar aplicaciones de conversación multi-turno o documentos largos.
- Sin historial de adopción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia externa de uso en producción.
- Dependencia del drafter para obtener el rendimiento máximo: sin los archivos de `drafter/` el throughput de prosa cae aproximadamente un 28 % en Vulkan (de 22,1 a 16,0 tok/s) y un 32 % en Hexagon (de 23,5 a 15,9 tok/s).

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E4B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos origen del empaquetado: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Drafter: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- GGUF y `mmproj` de origen: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Motor Aegon: https://aegoninfer.dev
- Repositorio alternativo citado en la model card: https://huggingface.co/AegonInfer/Gemma-4-E4B-L-aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
