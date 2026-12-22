# AegonInfer/gemma-4-E2B-it-aegon

## Resumen

AegonInfer/gemma-4-E2B-it-aegon es un paquete de pesos cuantizados del modelo google/gemma-4-E2B-it, empaquetado en el formato propietario `.aegon` v1 para su uso con Aegon, un motor de inferencia on-device para Android sin SDK de terceros. El objetivo es ejecutar un modelo multimodal (texto e imagen) directamente en un movil con Snapdragon 8 Gen 3, aprovechando el GPU Adreno via Vulkan y el NPU Hexagon v75.

El modelo base es un decoder de 35 capas con atencion deslizante y completa, MLP Double-Wide, Per-Layer Embeddings (PLE) y un encoder de vision embebido, acompanado de un drafter especulativo (gemma_assistant) para acelerar la decodificacion. El paquete incluye dos perfiles de cuantizacion (`q4` y `q3_m`) y el encoder de vision dentro del propio archivo `.aegon`, de modo que no hace falta descargar un `mmproj` aparte.

Su relevancia radica en ser un ejemplo de despliegue multimodal cuantizado y verificado con benchmarks reales en hardware movil, con licencia Apache 2.0 y un formato de archivo disenado para arranque zero-copy mediante `mmap`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 35 capas con atencion deslizante + completa, Double-Wide MLP, Per-Layer Embeddings (PLE) y encoder de vision embebido |
| Parametros totales | No disponible (el modelo base se denomina E2B; no se explicita el recuento exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4` (Q4_G32, 4,5 bits/peso, group-32 simetrico) y `q3_m` (mixto: Q3_G32 3,5 bits/peso en proyecciones MLP intermedias, Q4_G32 4,5 bits/peso en el resto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con alineacion a 128 bytes); drafter en `safetensors`; encoder de vision embebido desde `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it emplea una arquitectura de decoder de 35 capas que combina atencion deslizante y atencion completa, junto con un MLP de doble anchura (Double-Wide MLP) y Per-Layer Embeddings (PLE). Incluye un encoder de vision embebido, lo que habilita la tarea `image-text-to-text`. Para acelerar la generacion se utiliza un drafter especulativo oficial (`google/gemma-4-E2B-it-assistant`), empaquetado aparte en `drafter/model.safetensors` (150,27 MiB).

Los pesos de este repositorio se empaquetan a partir de los safetensors BF16 oficiales de google/gemma-4-E2B-it, evitando la doble cuantizacion. El perfil `q4` aplica cuantizacion simetrica group-32 de 4 bits (Q4_G32) a todas las proyecciones lineales del tronco, con escalas FP16 alineadas a 128 bytes para cargas directas en HVX, NEON y Vulkan; los pesos RMSNorm permanecen en FP32. El perfil `q3_m` es de precision mixta: las proyecciones MLP de las capas intermedias (1 a num_layers-2) con `cols >= 512` y multiplo de 512 usan Q3_G32 (3,5 bits/peso), mientras que la capa 0, las dos ultimas capas, las proyecciones de atencion/DeltaNet, PLE, embeddings y `lm_head` se mantienen en Q4_G32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo instruct (`-it`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con encoder de vision embebido en el archivo `.aegon`.
- Decodificacion especulativa mediante el drafter oficial `gemma_assistant`.
- Inferencia on-device en Android sobre Vulkan (GPU Adreno), Hexagon v75 (NPU) y modo hibrido (prefill en Vulkan + decode en Hexagon).
- Arranque zero-copy por `mmap` gracias a la alineacion a 128 bytes de todos los tensores.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Asistente multimodal en movil: el modelo puede describir o responder preguntas sobre una imagen capturada por la camara, ya que el encoder de vision va embebido en el `.aegon` y no requiere descargas adicionales.
- Inferencia offline sin conexion: al ejecutarse integramente en el dispositivo con Aegon, es adecuado para escenarios sin red o con requisitos de privacidad, manteniendo los datos en el terminal.
- Aplicaciones Android con requisitos de memoria ajustados: el perfil `q3_m` (2,77 GB) y el backend Hexagon (1258 MiB de RSS pico) permiten desplegar el modelo en dispositivos con RAM limitada.
- Generacion de texto interactiva en tiempo real: con 23,7-26,6 tok/s en decodificacion simple y hasta 50,9 tok/s con drafter y modo grounded en Vulkan, es viable para chat de baja latencia en el propio telefono.
- Prototipado de pipelines de vision-lenguaje en Android: la CLI `aegon-cli` permite probar prompts con `--image` y distintos backends (`vulkan`, `hexagon`) sin integrar un SDK.
- Evaluacion comparativa de backends: los benchmarks publicados permiten decidir entre Vulkan (mayor prefill, 658,3 tok/s) y Hexagon (menor RSS, 1258 MiB) segun el caso de uso.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`, sin SDK propietarios. Nota del autor: los numeros se midieron sobre packs `.aegon` del mismo perfil construidos desde el GGUF `Q4_K_M` upstream, mientras que los archivos de este repositorio se empaquetan desde los safetensors BF16 oficiales.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode grounded (tok/s) | Handoff | RSS pico |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 658,3 | 23,7 | 37,8 | 50,9 | — | 2366 MiB |
| Hexagon v75 | 194,5 | 25,8 | 36,6 | 40,2 | — | 1258 MiB |
| Hibrido | 601,6 | 26,6 | 34,2 | 44,4 | 6,5 ms | 2388 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo `q4` ocupa 2,95 GB (2,75 GiB) y el `q3_m` 2,77 GB (2,58 GiB); el drafter anade 150,27 MiB.
- RSS pico medido en S24 Ultra: 2366 MiB en Vulkan, 1258 MiB en Hexagon y 2388 MiB en modo hibrido.
- GPU/NPU recomendados: Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75 NPU). No se documenta soporte en otras GPU ni en consumer GPU de escritorio.
- Despliegue: Aegon Bench (Android) y `aegon-cli` con backends `--backend vulkan` o `--backend hexagon`, y opcion `--draft-model ./drafter`.
- Throughput: prefill de 658,3 tok/s en Vulkan; decode de 23,7 a 50,9 tok/s segun backend y uso de drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegonInfer/gemma-4-E2B-it-aegon | No disponible (base E2B) | No disponible | `.aegon` v1 + safetensors (drafter) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | No disponible (base E2B) | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-E2B-it-GGUF | No disponible (base E2B) | No disponible | GGUF (incluye `mmproj-F16.gguf`) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.aegon` v1 es propietario de Aegon; no es directamente portable a vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks publicados corresponden a un pack construido desde GGUF `Q4_K_M`, no a los archivos BF16 de este repositorio; el rendimiento real puede diferir.
- Solo se documenta soporte en Snapdragon 8 Gen 3 (S24 Ultra); no hay datos de compatibilidad con otros SoC.
- Longitud de contexto, idiomas soportados y recuento exacto de parametros no estan disponibles.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican las limitaciones generales del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el motor Aegon y el formato `.aegon` tienen sus propias condiciones fuera del alcance de esta ficha.
- El drafter debe descargarse por separado (`drafter/config.json` y `drafter/model.safetensors`) para aprovechar la decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Drafter: https://huggingface.co/google/gemma-4-E2B-it-assistant
- GGUF upstream (origen del `mmproj`): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
