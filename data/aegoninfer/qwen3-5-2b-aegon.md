# AegonInfer/Qwen3.5-2B-aegon

## Resumen
Qwen3.5-2B-aegon es un empaquetado en el formato `.aegon` v1, propietario del motor Aegon (inferencia en dispositivo sin SDK para Android), del modelo Qwen/Qwen3.5-2B. Lo publica el proyecto AegonInfer y su objetivo es desplegar un LLM multimodal de 2 000 millones de parámetros en smartphone (Snapdragon 8 Gen 3) con arranque por `mmap` sin copia y sin conversión previa en el dispositivo.

La arquitectura subyacente es un decodificador híbrido de 24 capas con proporción 3:1 entre Gated DeltaNet y GQA (dimensión oculta 2048, intermedia 6144), e incluye un codificador de visión integrado y un drafter MTP (Multi-Token Prediction) para decodificación especulativa. El tronco se cuantiza a 4 bits con grupos de 32 (Q4_G32, 4,5 bits/peso) y se empaqueta desde un GGUF BF16 sin pérdida.

Es relevante porque muestra una alternativa completa de inferencia local en Android: backend Vulkan (GPU Adreno), Hexagon v75 (NPU) o híbrido, con mediciones públicas de rendimiento en Galaxy S24 Ultra y vision integrada sin archivo `mmproj` externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 24 capas, 3:1 Gated DeltaNet + GQA, con codificador de visión integrado y drafter MTP; hidden size 2048, intermediate 6144 |
| Parametros totales | 2B (según nombre del modelo base; no se publica desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_G32 simétrico (4-bit, grupo 32, SoA, 4,5 bits/peso); RMSNorm en FP32; empaquetado desde BF16 sin pérdida; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy para Android), `safetensors` (drafter), GGUF (solo como fuente upstream y mmproj) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.5-2B: un decodificador híbrido de 24 capas que alterna en proporción 3:1 Gated DeltaNet (atención lineal con estado recursivo) y GQA (atención con query grouping). La dimensión oculta es 2048 y la intermedia 6144. Incorpora un codificador de visión embebido (mmproj en F16) que permite tareas image-text-to-text sin descargar un archivo adicional.

El empaquetado de AegonInfer no reentrena el modelo: cuantiza el tronco a Q4_G32 (4 bits con escalas FP16 alineadas a 128 bytes por grupo de 32 elementos) y embebe config, tokenizer y mmproj dentro del archivo `.aegon` con todos los tensores alineados a 128 bytes para `mmap` sin copia. Además extrae las capas del drafter MTP de Qwen3.5-2B (`drafter/config.json` + `drafter/mtp.safetensors`) para decodificación especulativa. No se detallan datos de entrenamiento, dataset ni fases de RLHF/DPO del modelo base en la información disponible.

## Capacidades
- Generación de texto y razonamiento en un modelo compacto de 2B parámetros.
- Procesamiento multimodal: entrada de imagen y texto (`image-text-to-text`) mediante el codificador de visión embebido.
- Decodificación especulativa con drafter MTP (`qwen_mtp`) para acelerar la generación en modo prose.
- Despliegue en Android con tres backends: Vulkan (Adreno GPU), Hexagon v75 (NPU) e híbrido (Vulkan prefill + Hexagon decode).
- Arranque zero-copy por `mmap` con config y tokenizer embebidos.
- Verificación de integridad por SHA-256 en la descarga y manifest `manifest.json`.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Asistente multimodal en smartphone: el modelo procesa una foto y el texto del usuario directamente en el dispositivo con el codificador de visión embebido, sin subir datos a servidores, sobre un archivo de 1,73 GB.
- Descripción y accesibilidad de imágenes: en una app Android se captura una escena y el modelo la describe o lee texto visible por el usuario.
- Inferencia en el dispositivo en modo híbrido: prefill en Vulkan y decode en Hexagon v75, útil para aplicaciones que necesitan un compromiso entre velocidad inicial y consumo de memoria (RSS ~2 034 MiB con handoff de 12,7 ms).
- Chat local con baja huella de memoria: el backend Hexagon v75 tiene una RSS máxima de 1 000 MiB, adecuado para apps con presupuesto de memoria reducido en Android.
- Generación con decodificación especulativa: con el drafter MTP se alcanza 49,3 tok/s en prose decode en Snapdragon 8 Gen 3, útil para streaming de respuestas en UI.
- Integración en herramientas CLI de diagnóstico (`aegon-cli`): evaluación de backends (Vulkan, Hexagon, hybrid) y pruebas de prompts con `--temp 0` para reproducibilidad.
- Prototipado de pipelines image-text-to-text locales, sin dependencia de API externa, para desarrolladores que prueban flujos de Qwen3.5-2B en Android.

## Benchmarks y rendimiento
Datos medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75 NPU), `--temp 0`, del `BENCHMARKS.md` del autor. Nota del autor: los números proceden de packs con perfil de cuantización equivalente construidos desde un GGUF `Q4_K_M` upstream, mientras que los archivos `.aegon` de este repo se empaquetan desde el GGUF BF16 sin pérdida de unsloth.

| Backend | Prefill (tok/s) | Decode plano (tok/s) | Prose + drafter (tok/s) | Grounded decode (tok/s) | Handoff | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 239,5 (Q4) | 38,9 | 49,3 | 69,0 | — | 2 068 MiB |
| Hexagon v75 | 116,1 | 34,3 | 39,2 | 56,6 | — | 1 000 MiB |
| Híbrido | 215,5 | 34,5 | 42,8 | 59,9 | 12,7 ms | 2 034 MiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Archivo principal `Qwen3.5-2B-q4.aegon`: 1 734 380 800 bytes (1,73 GB / 1,62 GiB); drafter MTP: 121 658 032 bytes (116,02 MiB).
- VRAM/consumo medido en Snapdragon 8 Gen 3: hasta 2 068 MiB de RSS en Vulkan (Adreno 750), 1 000 MiB en Hexagon v75 y 2 034 MiB en modo híbrido.
- Backends soportados: Vulkan (Adreno GPU) y Hexagon v75 (NPU) en Snapdragon 8 Gen 3; el proyecto cita explícitamente S24 Ultra como dispositivo de referencia.
- Ejecución en GPU de escritorio (RTX 4090, A100, H100): no disponible; el formato `.aegon` y el runtime Aegon son específicos de Android, no hay soporte documentado de llama.cpp, vLLM, Ollama ni TGI.
- Latencia/throughput: prefill 239,5 tok/s y decode 38,9 tok/s en Vulkan; prefill 116,1 tok/s y decode 34,3 tok/s en Hexagon; con drafter, 49,3 tok/s en prose en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-aegon | 2B | no disponible | Apache-2.0 | Android (formato `.aegon`, runtime Aegon) | Empaquetado Q4_G32, vision embebida, drafter MTP |
| Qwen/Qwen3.5-2B | 2B | no disponible | Apache-2.0 | Hugging Face, amplio ecosistema | Modelo base sin cuantizar; requiere runtime estándar |
| unsloth/Qwen3.5-2B-GGUF | 2B | no disponible | Apache-2.0 | Hugging Face, llama.cpp y compatibles | GGUF BF16 y cuantizaciones Q_K; fuente del empaquetado |

No hay alternativas comparables documentadas en la información proporcionada para los modelos específicos empaquetados en `.aegon`.

## Limitaciones y advertencias
- No se detallan los idiomas soportados ni la calidad multilingüe en la model card.
- No se publica la longitud de contexto del modelo en la ficha.
- Los benchmarks del autor corresponden a packs de perfil equivalente creados desde GGUF `Q4_K_M`, no directamente a los archivos `.aegon` del repositorio (empaquetados desde BF16); los números pueden variar.
- El formato `.aegon` es propietario y el runtime Aegon es específico de Android (Vulkan / Hexagon v75); no hay soporte documentado en vLLM, llama.cpp, TGI u Ollama.
- La cuantización a 4 bits introduce pérdida de precisión frente al BF16 original.
- El modelo es de 2B parámetros: el riesgo de alucinación y el alcance de razonamiento son propios de su tamaño, y el autor no publica evaluaciones de calidad.
- No se han documentado sesgos ni medidas de mitigación en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el empaquetado y el runtime Aegon imponen dependencia del proyecto y de dispositivos concretos.
- El repositorio tiene 0 descargas y 0 likes, y está creado el 2026-12-21, por lo que no hay evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-2B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF fuente del empaquetado: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
