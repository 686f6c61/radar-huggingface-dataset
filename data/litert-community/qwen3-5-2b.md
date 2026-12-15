# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B en formato LiteRT-LM es la conversión del modelo Qwen3.5-2B de Alibaba al runtime on-device de Google (LiteRT, anteriormente TensorFlow Lite), publicada por la comunidad litert-community. El objetivo es ejecutar inferencia local en dispositivos de borde (móviles Android, Raspberry Pi, portátiles) sin depender de la nube, manteniendo la arquitectura híbrida original del modelo.

El modelo emplea una arquitectura híbrida GatedDeltaNet: 18 capas de atención lineal con estado recurrente de tamaño constante y 6 capas de atención completa con caché KV (presupuesto de 4096 tokens). Esto reduce el crecimiento de memoria con la longitud de contexto frente a un transformer denso equivalente. El checkpoint original es multimodal y el repositorio incluye tanto una build solo de texto como una build con visión que incorpora un ViT de 24 capas.

El repositorio ofrece tres ficheros `.litertlm` cuantizados en int8 (2,04-3,15 GB), con recetas distintas para CPU y GPU. Es relevante ahora porque demuestra la viabilidad de modelos híbridos de 2B parámetros en hardware de consumo con decodificación de 17-19 tok/s en un Galaxy S26 y 4,2 tok/s en una Raspberry Pi 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet (atención lineal con delta rule) + atención completa; 18 capas lineales + 6 capas de atención; ViT de 24 capas en la build VL |
| Parametros totales | 2B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 6 capas de atención; las capas lineales usan estado recurrente de tamaño constante |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding; convs, delta rule y 36 proyecciones decay/gate (`in_proj_a`/`in_proj_b`) en float; activaciones fp32 declaradas; ViT en fp16 con adaptador int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres ficheros: 2,12 GB (texto), 3,15 GB (texto+imagen), 2,04 GB (GPU composite) |

## Arquitectura y entrenamiento

Qwen3.5 es la arquitectura híbrida de Alibaba: bloques GatedDeltaNet (atención lineal con regla delta con compuertas) intercalados con unas pocas capas de atención completa con compuertas. En esta variante de 2B hay 18 capas de atención lineal y 6 de atención completa. Las capas lineales mantienen un estado recurrente por capa (convolución + estado recurrente) de tamaño constante en lugar de una caché KV creciente, de modo que la memoria permanece casi plana con la longitud de contexto; solo las 6 capas de atención conservan KV, con un presupuesto de 4096 tokens.

El checkpoint original es multimodal (texto + imagen) y el repositorio incluye dos builds: la build solo texto, que descarta el vision tower y las cabezas MTP tal como hace el contrato de carga text-only `Qwen3_5ForCausalLM` de upstream, y la build de visión, que añade el ViT de 24 capas del checkpoint con entrada estática 512×512 y seis firmas de prefill. La conversión usa `litert-torch` (anteriormente `ai-edge-torch`) y un kernel gated-delta con rango ≤4 delegable a GPU. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable; por defecto desactivado.
- Generación de código y aritmética multi-paso (con la salvedad de la cuantización descrita en limitaciones).
- Visión en la build VL: entrada image-text-to-text con ViT de 24 capas, 512×512 estático.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking y la aritmética multi-paso están documentados.
- Ejecución on-device con LiteRT-LM ≥ 0.15 (builds de texto y VL); el fichero GPU composite requiere LiteRT-LM 0.20 (probado en 0.20.1 y 0.20.2).
- Plantilla de chat actualizada para aceptar el formato content-parts de 0.18 (forma string sin cambios).

## Casos de uso

- Asistente local en móvil Android: la build int8 de 2,12 GB cabe en un Galaxy S26 y decodifica a 17,5 tok/s en GPU y 19,0 tok/s en CPU, lo que permite un chatbot offline con TTFT de 0,5-1,2 s sin conexión a la nube.
- Descripción y análisis de imágenes en dispositivo: la build VL (3,15 GB) procesa imágenes 512×512 con el ViT integrado, útil para accesibilidad (lectura de documentos o etiquetas) en un teléfono.
- Automatización en Raspberry Pi 5: con 4,2 tok/s de decodificación y 56 tok/s de prefill en CPU de 4 hilos, es viable para tareas de resumen por lotes, clasificación de correo o extracción de campos en un dispositivo de bajo coste.
- Razonamiento aritmético con modo thinking: activar el modo de pensamiento permite resolver problemas multi-paso que en modo directo pueden entrar en bucles de repetición en la build CPU antigua (corregido en la recuantización de 2026-10-11).
- Generación de código asistida en portátil: el modelo de 2B con contexto de 4096 tokens y estado recurrente constante es adecuado para autocompletado y explicación de fragmentos en un IDE local, con memoria estable al crecer el contexto.
- Prototipado de pipelines híbridos texto+visión: la build VL permite experimentar con modelos multimodales on-device sin GPU dedicada, usando las seis firmas de prefill para distintas resoluciones de entrada.
- Evaluación de runtimes de borde: el repositorio documenta comparativas entre backends CPU/GPU y dispositivos (Galaxy S26, Raspberry Pi 5), útil para ingenieros que comparan LiteRT-LM frente a otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos en dispositivo son:

| Dispositivo | Backend | Decode | Prefill | TTFT | Fecha |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | 17,5 tok/s | 450 tok/s | 520 ms | 2026-09-05 |
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | 19,0 tok/s | 181 tok/s | 1,20 s | 2026-09-05 |
| Raspberry Pi 5 | LiteRT-LM 0.16.1, CPU 4 hilos | 4,2 tok/s | 56 tok/s | 5,04 s | 2026-09-01 |

En el Galaxy S26 con GPU, las 25.703 operaciones quedaron delegadas. La conversión con `litert_torch.convert` de un modelo PyTorch sin modificar coincidió con el original a 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05).

## Requisitos de hardware

- VRAM/RAM para inferencia: 2,04-2,12 GB para las builds solo texto; 3,15 GB para la build VL (tamaños de fichero; el consumo en ejecución no se detalla).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el runtime está orientado a GPU integradas de móvil (delegación completa en Galaxy S26).
- Cabe en GPU de consumo: no disponible como dato explícito; el tamaño de 2-3 GB sugiere viabilidad en GPUs de consumo, pero no hay mediciones publicadas.
- Opciones de despliegue: LiteRT-LM ≥ 0,15 (builds de texto y VL); LiteRT-LM 0,20 para el fichero `Qwen3.5-2B_int8_gpu_composite_v0200.litertlm` (probado en 0.20.1 y 0.20.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (17,5-19,0 tok/s en Galaxy S26; 4,2 tok/s en Raspberry Pi 5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litert-community/Qwen3.5-2B | 2B | 4096 tokens KV + estado recurrente constante | Apache 2.0 | LiteRT-LM on-device | Builds texto y VL; 3 ficheros int8 |
| litert-community/Qwen3.5-0.8B | 0,8B | No disponible | Apache 2.0 | LiteRT-LM on-device | Misma ruta de conversión; recuantizado 2026-10-12 |
| litert-community/Qwen3.5-4B | 4B | No disponible | Apache 2.0 | LiteRT-LM on-device | Misma ruta de conversión; kernel gated-delta delegable a GPU |
| Qwen/Qwen3.5-2B (upstream) | 2B | No disponible | Apache 2.0 | HF (safetensors) | Checkpoint original multimodal, base de esta conversión |

## Limitaciones y advertencias

- Defecto conocido corregido: los ficheros anteriores al 2026-10-11 (`Qwen3.5-2B_int8.litertlm` de 2026-08-14 y `Qwen3.5-2B-VL_int8.litertlm` de 2026-08-25) podían entrar en bucles de repetición en aritmética multi-paso en backend CPU con thinking desactivado. El autor lo atribuye a su receta de cuantización y recomienda usar los ficheros recuantizados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el tamaño de 2B y la cuantización int8 dinámica son factores de riesgo habituales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto: presupuesto KV de 4096 tokens en las 6 capas de atención; el estado recurrente de las capas lineales es de tamaño constante pero no equivale a atención completa sobre contextos largos.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de cambios; no se indican restricciones adicionales.
- Caveats de producción: requiere LiteRT-LM ≥ 0,15 y el fichero GPU composite exige 0,20; los datos de rendimiento son de dispositivos concretos y fechas concretas (2026-09); no hay benchmarks de precisión publicados; la build VL usa entrada estática 512×512.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Conversión de referencia Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Conversión de referencia Qwen3.5-4B: https://huggingface.co/litert-community/Qwen3.5-4B
