# AegonInfer/gemma-4-E4B-it-aegon

## Resumen

AegonInfer/gemma-4-E4B-it-aegon es un empaquetado en formato propietario `.aegon` v1 del modelo multimodal google/gemma-4-E4B-it, preparado por AegonInfer para su motor de inferencia on-device Aegon en Android. El objetivo es ejecutar un modelo de vision-lenguaje cuantizado directamente en moviles con Snapdragon 8 Gen 3 (GPU Adreno 750 via Vulkan y NPU Hexagon v75), sin SDKs propietarios del fabricante y con arranque por mmap zero-copy.

El modelo base es un decoder de 42 capas con atencion deslizante y completa, Per-Layer Embeddings (PLE), KV-sharing, encoder de vision embebido y un drafter asistente para decodificacion especulativa. Se distribuye en dos perfiles de cuantizacion (`q4` y `q3_m`) junto con los pesos del drafter (151,77 MiB). El repositorio ocupa 8,9 GB y esta publicado bajo licencia Apache 2.0.

Su relevancia radica en que demuestra inferencia multimodal cuantizada de forma portable en hardware movil de gama alta, con benchmarks medidos en un Galaxy S24 Ultra y sin dependencias de SDKs cerrados, lo que facilita su integracion en aplicaciones Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 42 capas con atencion deslizante + completa, Per-Layer Embeddings (PLE), KV-sharing y encoder de vision embebido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_G32 (4,5 bits/peso, grupo 32 simetrico SoA) y Q3M mixto (Q3_G32 3,5 bits/peso en proyecciones MLP intermedias, Q4_G32 en el resto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo propietario con config y tokenizer embebidos, alineacion de 128 bytes) + safetensors para el drafter |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it emplea un decoder de 42 capas que combina atencion deslizante y atencion completa, con Per-Layer Embeddings (PLE) y comparticion de KV (KV-sharing). Incluye un encoder de vision embebido (mmproj F16 procedente de unsloth/gemma-4-E4B-it-GGUF) y un drafter asistente oficial (google/gemma-4-E4B-it-assistant) para decodificacion especulativa.

El empaquetado `.aegon` se genera a partir de los safetensors BF16 oficiales de google/gemma-4-E4B-it para evitar doble cuantizacion. El perfil `q4` aplica cuantizacion simetrica de 4 bits en grupo de 32 con escalas FP16 alineadas a 128 bytes para cargas directas HVX/NEON/Vulkan; los pesos de RMSNorm permanecen en FP32. El perfil `q3_m` usa precision mixta con MSE-clipping: las proyecciones MLP `gate`/`up`/`down` de las capas intermedias (1..num_layers-2) con `cols >= 512 && cols % 512 == 0` pasan a 3 bits en grupo de 32, mientras que la capa 0, las dos ultimas capas, todas las proyecciones de atencion/DeltaNet, PLE, embeddings y `lm_head` se mantienen en Q4_G32. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante encoder de vision embebido, sin necesidad de descargar un `mmproj` aparte.
- Decodificacion especulativa con drafter asistente (`gemma_assistant`) para acelerar la generacion.
- Ejecucion on-device en Android mediante backends Vulkan (Adreno GPU), Hexagon v75 NPU y modo hibrido (prefill en Vulkan + decode en Hexagon).
- Arranque zero-copy por mmap con config y tokenizer embebidos.
- Soporte de tool calling, agentes, razonamiento multi-paso y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en movil: el modelo puede describir imagenes capturadas por la camara del dispositivo usando el encoder de vision embebido, con inferencia local sin conexion en un Snapdragon 8 Gen 3.
- Traduccion o descripcion de imagenes en tiempo real: con prefill de 216,3 tok/s en Vulkan y decodificacion de 32,0 tok/s en modo grounded, es viable para respuestas cortas sobre imagenes en aplicaciones de camara.
- Aplicaciones Android offline con requisitos de privacidad: al ejecutarse en el dispositivo con pesos cuantizados (4,55 GB en `q4`), los datos no salen del telefono.
- Generacion de texto asistida por especulacion: usando el drafter incluido se alcanzan 22,1-23,5 tok/s en prosa, adecuado para respuestas conversacionales en movilidad.
- Despliegue en modo hibrido para balancear consumo: el modo hibrido reduce el pico de RSS (4532 MiB) frente a Vulkan puro (4512 MiB) con un handoff de 15,4 ms, util en escenarios con restricciones termicas.
- Integracion en pipelines de investigacion sobre inferencia on-device: la CLI `aegon-cli` permite automatizar pruebas de backend (Vulkan, Hexagon, hibrido) y perfiles de cuantizacion (`q4`, `q3_m`) para estudiar latencia y memoria.
- Uso con NPU Hexagon para bajo consumo de memoria: con 2330 MiB de pico de RSS, es adecuado para dispositivos con memoria limitada que priorizan huella sobre velocidad de prefill.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, `--temp 0`, sin SDKs propietarios. Nota: las cifras se midieron sobre packs `.aegon` del mismo perfil construidos desde GGUF Q4_K_M, mientras que los archivos de este repositorio se empaquetan desde safetensors BF16 oficiales.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode grounded (tok/s) | Handoff | Pico RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 216,3 (Q4) | 16,0 | 22,1 | 32,0 | — | 4512 MiB |
| Hexagon v75 | 67,8 | 15,9 | 23,5 | 25,6 | — | 2330 MiB |
| Hibrido | 205,9 | 15,1 | 23,0 | 27,2 | 15,4 ms | 4532 MiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: pico de RSS de 4512 MiB en Vulkan, 2330 MiB en Hexagon v75 y 4532 MiB en modo hibrido, medido en S24 Ultra.
- Tamano de archivo: 4,55 GB (`q4`) y 4,16 GB (`q3_m`), mas 151,77 MiB del drafter.
- GPU/NPU objetivo: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75 NPU; validado en Galaxy S24 Ultra (SM-S928U1).
- No cabe en GPU consumer de escritorio en el sentido habitual: el motor Aegon esta orientado a Android on-device; no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: Aegon Bench (Android) con descarga y verificacion SHA-256, y `aegon-cli` con flags `--backend vulkan|hexagon`, `--draft-model ./drafter` y `--image`.
- Latencia y throughput: prefill 216,3 tok/s (Vulkan Q4), decode simple 16,0 tok/s, prosa con drafter 22,1-23,5 tok/s, grounded 25,6-32,0 tok/s segun backend; handoff hibrido 15,4 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegonInfer/gemma-4-E4B-it-aegon | no disponible | no disponible | `.aegon` v1 / Aegon (Android) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors BF16 | Apache 2.0 (segun model card) | Hugging Face (upstream) |
| unsloth/gemma-4-E4B-it-GGUF | no disponible | no disponible | GGUF (Q4_K_M y otros) | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it-assistant | no disponible | no disponible | safetensors (drafter) | Apache 2.0 | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de calidad para establecer una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- El formato `.aegon` v1 es propietario del motor Aegon; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks publicados se midieron en packs construidos desde GGUF Q4_K_M, no desde los archivos safetensors BF16 de este repositorio; los numeros reales pueden variar.
- El soporte de hardware se limita a Snapdragon 8 Gen 3 (Adreno 750 + Hexagon v75); no se documenta compatibilidad con otros SoC.
- El pico de RSS en Vulkan (4512 MiB) y en modo hibrido (4532 MiB) puede ser restrictivo en dispositivos con 8 GB o menos de RAM.
- No hay datos sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni evaluaciones de calidad del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el motor Aegon y el formato `.aegon` tienen sus propias condiciones no detalladas aqui.
- El modelo base declara `apache-2.0` en su model card sin archivo LICENSE independiente; el empaquetado incluye el texto estandar de Apache 2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E4B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter asistente: https://huggingface.co/google/gemma-4-E4B-it-assistant
- GGUF de referencia (mmproj F16): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
