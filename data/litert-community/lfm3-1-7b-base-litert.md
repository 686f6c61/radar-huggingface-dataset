# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen

LFM3-1.7B-Base-LiteRT es la conversión al formato LiteRT-LM (`.litertlm`, basado en TFLite) del checkpoint preentrenado LiquidAI/LFM3-1.7B-Base, publicada por la comunidad `litert-community`. El modelo original lo desarrolla Liquid AI y emplea una arquitectura híbrida de 1,73B parámetros en 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

El objetivo de esta conversión es ejecutar el modelo base directamente en dispositivos (on-device / edge) mediante LiteRT-LM, con pesos cuantizados en int8 o int4 mixto y cachés KV de 2.048 o 4.096 tokens. En una Galaxy S26 con GPU se han medido 32,40–32,63 tokens/s en decodificación tras un prefill de 1.024 tokens (LiteRT-LM 0.19.1, 18 de noviembre de 2026).

Es relevante porque demuestra que un modelo híbrido de 1,7B con contexto largo puede desplegarse en móviles y GPUs de consumo con cuantización agresiva, manteniendo una fidelidad razonable frente al modelo original en bfloat16. No obstante, se trata de un checkpoint **base** (no instruct), pensado para fine-tuning intensivo y para tareas de continuación de texto y few-shot, no para chat, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 o 4.096 tokens según archivo (`ekv2048` / `ekv4096`) |
| Tipos de cuantizacion | int8 per-channel; int4 mixto (gate y up del MLP en int4 blockwise de 32 pesos, resto en int8 per-channel) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); tamaño de repo 25,8 GB |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B-Base emplea una arquitectura híbrida que alterna capas de convolución corta con compuerta (13 capas), atención de ventana deslizante (5 capas) y atención global (6 capas) en un total de 24 capas. Esta combinación busca reducir el coste de atención en secuencias largas manteniendo capacidad de modelado global, algo especialmente relevante para inferencia en dispositivo. El vocabulario es de 128.000 tokens y cubre 16 idiomas.

La conversión a LiteRT-LM no reentrena el modelo: parte del checkpoint de LiquidAI/LFM3-1.7B-Base y aplica cuantización post-entrenamiento (int8 per-channel o int4 mixto) junto con grafos de decodificación optimizados. Los archivos `gpu_composite_v0210` usan operadores composite de GPU de LiteRT y requieren LiteRT-LM 0.21.0 o superior. Los `.litertlm` incluyen firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` original byte a byte, la plantilla de chat de LFM3-1.7B con ediciones menores y un canal de pensamiento (etiquetas think). Los archivos no declaran sampler ni tipo de activación: LiteRT-LM selecciona el token más probable en cada paso y, en GPU, usa activaciones fp16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de post-entrenamiento (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y continuación de texto (tarea principal de un modelo base).
- Razonamiento y matemáticas básicas: se reportan 72,3/100 en GSM8K para int8 y 69,0 para int4 mixto (el original en bfloat16 obtiene 69).
- Few-shot prompting: el formato está pensado para prompts few-shot y continuación.
- Multilingüe: 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Canal de pensamiento (etiquetas think) incluido en la plantilla.
- No incluye, por ser modelo base, capacidades afinadas de chat, tool calling ni agentes; para esos casos Liquid AI remite a LFM3-1.7B y a su conversión LiteRT-LM.
- Sin capacidades de visión ni audio en la información disponible.

## Casos de uso

- Fine-tuning de asistentes de dominio o idioma específico: el modelo base está pensado para tareas que requieren ajuste intensivo, como asistentes especializados o entrenamiento con datos propietarios; su tamaño de 1,73B permite ajustarlo en GPUs de consumo con técnicas como LoRA.
- Continuación de texto en dispositivo: integración en aplicaciones móviles o de borde para autocompletar o generar texto sin conexión, aprovechando los archivos int4 mixto de 1,44 GB y la inferencia GPU/CPU vía LiteRT-LM.
- Clasificación y extracción con few-shot: usar prompts few-shot para tareas de etiquetado o extracción de información en 16 idiomas en entornos sin conectividad.
- Investigación de métodos de post-entrenamiento: servir como punto de partida para experimentar con nuevas técnicas de ajuste o alineamiento sobre un modelo híbrido convolución-atención.
- Evaluación de cuantización en edge: comparar int8 frente a int4 mixto en términos de fidelidad (98 % de acuerdo en top-token y 72,3 vs 69,0 en GSM8K) y velocidad en hardware móvil.
- Prototipado de asistentes multilingües en dispositivos de gama alta: con 32,4–32,6 tokens/s en GPU de Galaxy S26, es viable para demos interactivas de continuación de texto y generación de borradores.
- Despliegue en NPU: existen paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850 (listados en el repositorio), útiles para integración en dispositivos concretos.

## Benchmarks y rendimiento

| Metrica | int8 | int4 mixto | Original bfloat16 |
|---|---|---|---|
| Acuerdo top-token con el original | 98 % | 93 % | — |
| GSM8K (media sobre 100 preguntas) | 72,3 | 69,0 | 69 |
| Decodificación en Galaxy S26 GPU (tokens/s) | 28,61 | 32,48 | — |
| Prefill en Galaxy S26 CPU (tokens/s) | 752,2 | 329,6 | — |
| Decodificación en Galaxy S26 CPU (tokens/s) | 31,13 | 35,11 | — |
| Tiempo hasta primer token con prefill de 1.024 (CPU) | 1,39 s | 3,16 s | — |

Mediciones adicionales: en Galaxy S26 GPU con LiteRT-LM 0.19.1, el archivo `mixed_int4_ekv2048` decodifica 32,40–32,63 tokens/s tras un prefill de 1.024 tokens (cuatro ejecuciones, 18 de noviembre de 2026). El archivo `ekv4096` decodifica más lento que `ekv2048` en Galaxy S26. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los archivos `.litertlm` ocupan 1,44 GB (int4 mixto) y 1,80 GB (int8); el requisito de memoria en ejecución es del orden de 2–3 GB incluyendo caché KV y buffers.
- GPU recomendadas: GPU de móvil de gama alta (Galaxy S26, Pixel 11 Pro), GPU de Apple (Mac M4 Max con WebGPU) y NPUs Google Tensor G6 y Qualcomm SM8850 mediante paquetes AOT precompilados.
- Cabe en GPU de consumo: sí, en GPUs integradas y móviles; no hay datos sobre GPUs de escritorio dedicadas en la información proporcionada.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`), con backends CPU y GPU; requiere LiteRT-LM 0.21.0 o superior para el archivo `gpu_composite_v0210` (LiteRT-LM 0.19.1 y 0.20.1 fallan al cargarlo en Mac GPU con el error `ShortConvStep supports conv_L_cache in [2, 4], but got 7`).
- Latencia y throughput: 32,40–32,63 tokens/s en Galaxy S26 GPU (int4 mixto, LiteRT-LM 0.19.1, prefill 1.024); 752,2 tokens/s de prefill en CPU con int8 frente a 329,6 con int4 mixto; primer token en 1,39 s (int8) o 3,16 s (int4 mixto) con prefill de 1.024 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT (este) | 1,73B | 2.048 / 4.096 | GSM8K 69–72,3; 32,5 tok/s en Galaxy S26 GPU | lfm1.0 | LiteRT-LM, on-device |
| LiquidAI/LFM3-1.7B-Base | 1,73B | No disponible en la información | GSM8K 69 (bfloat16) | lfm1.0 | Hugging Face, safetensors |
| LiquidAI/LFM3-1.7B | 1,73B | No disponible en la información | No disponible en la información | lfm1.0 | Hugging Face; conversión LiteRT-LM en litert-community/LFM3-1.7B-LiteRT |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no está afinado para chat, tool calling ni agentes; Liquid AI recomienda usar LFM3-1.7B para esas tareas.
- Riesgo de alucinación y de continuaciones incoherentes en prompts sin formato, propio de un checkpoint preentrenado.
- Contexto limitado a 2.048 o 4.096 tokens según archivo; `ekv4096` es más lento en Galaxy S26.
- La cuantización int4 mixto reduce la fidelidad (93 % de acuerdo top-token, 69,0 en GSM8K) frente a int8 (98 %, 72,3).
- Los archivos no declaran sampler ni tipo de activación: LiteRT-LM elige el token más probable (decodificación greedy) y usa fp16 en GPU.
- El archivo `gpu_composite_v0210` requiere LiteRT-LM 0.21.0 o superior; versiones anteriores fallan al cargarlo en Mac GPU.
- Licencia lfm1.0: revisar las restricciones de uso comercial en el archivo LICENSE antes de desplegar en producción.
- El repositorio ocupa 25,8 GB por incluir múltiples variantes y paquetes NPU; descargar solo el archivo necesario.
- No hay datos publicados sobre sesgos, composición del dataset de entrenamiento ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo instruct: https://huggingface.co/LiquidAI/LFM3-1.7B
- Conversión LiteRT-LM del instruct: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
