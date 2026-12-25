# AegonInfer/gemma-4-E4B-it-aegon

## Resumen
Gemma 4 E4B (Aegon) es un artefacto de empaquetado del modelo `google/gemma-4-E4B-it` de Google, distribuido por AegonInfer como archivos `.aegon` v1 listos para ejecutarse offline en Android mediante el motor de inferencia Aegon, sin SDK propietario. El modelo original es un decoder multimodal `image-text-to-text` de tipo "efficient 4B" con arquitectura hibrida de atencion deslizante y completa, embeddings por capa (PLE), comparticion de KV y un codificador de vision embebido.

El objetivo practico del repositorio es ejecutar un modelo multimodal de ~4B en smartphones con Snapdragon 8 Gen 3, aprovechando Vulkan sobre Adreno 750, la NPU Hexagon v75 o un modo hibrido que combina prefill en Vulkan y decode en Hexagon. Incluye un drafter especulativo oficial de Google integrado via configuracion, y el archivo principal pesa 4.55 GB. Es relevante porque demuestra inferencias multimodales locales en dispositivo con velocidades de prefill superiores a 200 tok/s y decodificacion de entre 15 y 32 tok/s, sin depender de un servidor.

La licencia declarada es Apache 2.0 tanto para los pesos base como para el empaquetado y el drafter. El modelo esta orientado a despliegues embebidos y a experimentacion con aceleracion heterogenea en Android; no esta pensado como sustituto de un modelo servidor de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 42 capas con atencion deslizante + atencion completa, Per-Layer Embeddings (PLE), comparticion de KV, codificador de vision embebido y drafter asistente complementario |
| Parametros totales | No disponible (nomenclatura E4B; no se indica cifra exacta) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_G32: 4 bits simetrico por grupo de 32, formato SoA, 4.5 bits/peso; escalas FP16 alineadas a 128 bytes; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo empaquetado con `mmap` zero-copy, tensores alineados a 128 bytes) y `safetensors` para el drafter; `mmproj` GGUF embebido para vision |

## Arquitectura y entrenamiento
El modelo base es `google/gemma-4-E4B-it` (revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`), un decoder de 42 capas que alterna atencion deslizante y atencion completa, incorpora Per-Layer Embeddings (PLE) y comparticion de KV, e integra un codificador de vision para entradas `image-text-to-text`. El paquete incluye tambien un drafter `gemma_assistant` para decodificacion especulativa, procedente de los pesos QAT oficiales de Google.

Los pesos se empaquetan a partir de los safetensors BF16 de cuantizacion consciente del entrenamiento (QAT) `google/gemma-4-E4B-it-qat-q4_0-unquantized`, evitando la doble cuantizacion que ocurriria al reconvertir desde un GGUF Q4_K_M. El perfil `q4` aplica cuantizacion simetrica de 4 bits con grupo de 32 en las proyecciones lineales del tronco (4.5 bits/peso) y mantiene las capas RMSNorm en FP32. El codificador de vision se incrusta como `mmproj` GGUF (`gemma-4-E4B-it-mmproj.gguf`, SHA-256 `7498a37cb619e55f2fcf87eb931f56e99389ed6d432e4c5c66110694c0d65578`) dentro de cada archivo `.aegon`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades
- Generacion de texto multimodal `image-text-to-text` con codificador de vision embebido.
- Razonamiento conversacional en modo instruct (`-it`); no se detalla un modo thinking.
- Decodificacion especulativa mediante drafter oficial (`gemma_assistant`), con `--draft-model ./drafter`.
- Ejecucion en Android sobre Vulkan (Adreno GPU), Hexagon v75 NPU o modo hibrido con handoff de ~15.4 ms.
- Prefill acelerado en Vulkan (216.3 tok/s) y decode equilibrado entre backends.
- Descarga con verificacion SHA-256 directa desde la app Aegon Bench sin conversion GGUF en dispositivo.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente movil offline con comprension de imagenes: el modelo puede describir fotos capturadas por la camara del telefono (`--image photo.ppm`) gracias al codificador de vision embebido, sin subir datos a un servidor.
- Consulta documental fotografiada en campo: tecnicos pueden fotografiar etiquetas o manuales y pedir explicaciones locales; el prefill a 216 tok/s en Vulkan reduce la espera por imagen/proceso.
- Chat de voz o texto con presupuesto de memoria ajustado: el backend Hexagon v75 con RSS pico de 2330 MiB permite ejecutar el modelo junto a otras apps en un telefono de 8 GB.
- Modo hibrido para generacion larga: usando Vulkan para prefill y Hexagon para decode se equilibran rendimiento (205.9 tok/s prefill, 15.1 tok/s decode) y consumo, adecuado para resumenes prolongados en dispositivo.
- Generacion especulativa para respuestas de prosa: con el drafter integrado, la velocidad sube de 16.0 a 22.1 tok/s en Vulkan y de 15.9 a 23.5 tok/s en Hexagon, util en experiencias conversacionales interactivas.
- Respuestas con instrucciones estrictas sobre contenido dado (grounded decode): en Vulkan alcanza 32.0 tok/s con este patron, adecuado para QA sobre texto recuperado previamente por la app.
- Prototipado de aplicaciones de IA en Android sin SDK propietario: el empaquetado zero-copy y el CLI `aegon-cli` permiten validar pipelines multimodales en S24 Ultra usando solo API publica (Vulkan/Hexagon).

## Benchmarks y rendimiento
Los datos disponibles corresponden a mediciones en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`. Nota importante: las cifras publicadas se midieron con paquetes del mismo perfil `q4` construidos desde GGUF `Q4_K_M`, mientras que este repositorio empaqueta desde los safetensors QAT 4-bit oficiales de Google.

| Backend | Prefill (tok/s) | Decode plano (tok/s) | Prosa + drafter (tok/s) | Grounded decode (tok/s) | Handoff | Peak RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 216.3 | 16.0 | 22.1 | 32.0 | — | 4512 MiB |
| Hexagon v75 | 67.8 | 15.9 | 23.5 | 25.6 | — | 2330 MiB |
| Hibrido | 205.9 | 15.1 | 23.0 | 27.2 | 15.4 ms | 4532 MiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- Objetivo principal: Android con Snapdragon 8 Gen 3 (Galaxy S24 Ultra, Adreno 750 y Hexagon v75), unico dispositivo con mediciones publicadas.
- Memoria: ~4.55 GB en disco para `gemma-4-E4B-it-q4.aegon`; 151.77 MiB para el drafter (`drafter/model.safetensors`); RSS pico medido de 2330 MiB en Hexagon, 4512 MiB en Vulkan y 4532 MiB en modo hibrido.
- GPU/NPU recomendadas: Adreno 750 (Vulkan 1.3) y Hexagon v75; no se documenta compatibilidad con otros SoC o GPUs de sobremesa.
- No se indica soporte para GPU consumer tipo RTX, A100 o H100.
- Backends de despliegue: motor Aegon (`aegon-cli` y app Aegon Bench en Android); no consta soporte de vLLM, llama.cpp, Ollama o TGI para estos archivos `.aegon`.
- Latencia y rendimiento: handoff hibrido de 15.4 ms; velocidades de prefill y decode en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B (Aegon) | No disponible (perfil E4B, archivo Q4 4.55 GB) | No disponible | Apache 2.0 | Android (Aegon) + HF | Paquete `.aegon` con vision y drafter embebidos; backend Vulkan/Hexagon |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible en la informacion | Hugging Face | Modelo base instruct multimodal `image-text-to-text`; pesos BF16 |
| google/gemma-4-E4B-it-qat-q4_0-gguf | No disponible | No disponible | No disponible en la informacion | Hugging Face | Version GGUF QAT Q4_0 con `mmproj` separado |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible | No disponible | No disponible en la informacion | Hugging Face | Safetensors QAT sin cuantizar empleados como fuente del empaquetado |

No se dispone en la informacion de modelos comparables de otras familias con datos de rendimiento equivalentes.

## Limitaciones y advertencias
- Las mediciones de la tabla de benchmarks se obtuvieron con paquetes construidos desde GGUF `Q4_K_M`, no con los archivos QAT incluidos en este repositorio; el rendimiento exacto de los `.aegon` QAT puede diferir.
- Verificado unicamente en Galaxy S24 Ultra (Snapdragon 8 Gen 3); la compatibilidad con otros dispositivos Android o SoC no esta documentada y el uso de NPU Hexagon v75 parece especifico de ese chip.
- La cuantizacion Q4_G32 introduce degradaciones de precision esperables; los RMSNorm permanecen en FP32 como mitigacion parcial.
- No se documentan idiomas soportados ni evaluaciones academicas, por lo que no es posible cuantificar calidad frente al modelo base BF16.
- Riesgo de alucinacion tipico de modelos de ~4B cuantizados; no consta informacion sobre mitigaciones adicionales.
- La longitud de contexto no esta indicada en la ficha; no debe asumirse capacidad elevada de ventana.
- Licencia Apache 2.0 declarada, aunque el autor anota que el modelo base upstream declara `apache-2.0` sin archivo `LICENSE` independiente en su model card; conviene revisar las condiciones del modelo base antes de uso comercial.
- El repositorio requiere el motor Aegon y, para el modo Android, la app Aegon Bench o `aegon-cli`; no es un `safetensors` estandar consumible por transformers.
- El drafter (`drafter/`) debe descargarse junto al modelo; omitirlo desactiva la decodificacion especulativa y reduce la velocidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E4B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos QAT sin cuantizar: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Drafter oficial: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- GGUF QAT con `mmproj` de vision: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Motor y app Aegon: https://aegoninfer.dev
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
