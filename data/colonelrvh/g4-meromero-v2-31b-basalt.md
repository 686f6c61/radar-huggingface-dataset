# ColonelRVH/G4-MeroMero-v2-31B-basalt

## Resumen
G4-MeroMero-v2-31B-basalt es un empaquetado `.basalt` del modelo zerofata/G4-MeroMero-v2-31B, un ajuste fino orientado a roleplay creativo y escritura narrativa construido sobre google/gemma-4-31B-it. El pack lo publica ColonelRVH y aplica un esquema de cuantización NVFP4-MLP + FP8 sobre el checkpoint BF16 original, incluyendo además el drafter asistente de Google y la torre de visión del modelo.

Se trata de un transformer denso de 31B parámetros con 60 bloques, anchura 5.376, MLP de 21.504 y ventana de contexto nativa de 262.144 posiciones. El autor del fine-tune reporta mejoras en diversidad de respuestas y reducción de "slop" respecto a la versión v1 y al Gemma 4 base, manteniendo capacidades de razonamiento (IFEval 90,2, GSM8K 97,0, MMLU-Pro 85,5).

Su relevancia radica en ofrecer una vía de despliegue compacta (26,1 GB en disco) para un modelo de 31B con contexto muy largo, soporte de visión y modo thinking, pensada para tarjetas NVIDIA Blackwell con 24 GB de VRAM o más. La licencia declarada es Apache 2.0, aunque el enlace apunta a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 60 bloques, anchura 5.376, MLP 21.504, 32 cabezas query / 16 key-value (k_eq_v), ventana deslizante de 1.024 en patrón 5:1 |
| Parametros totales | 31B (aproximado según nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | NVFP4-MLP (MLP en E2M1 con escala E4M3 cada 16 valores y FP32 por matriz), FP8 E4M3 para atención y cabeza de salida, F32 para routers/normas/escalares, BF16 para embeddings y torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.basalt` (pack propietario de Basalt 0.7.3); GGUF disponible en zerofata/G4-MeroMero-v2-31B-GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Gemma 4 con 60 capas, 32 cabezas de consulta y 16 de clave-valor, patrón de atención con ventana deslizante de 1.024 tokens en proporción 5:1 y contexto nativo de 262.144 posiciones. El pack `.basalt` mantiene el token embedding y la torre de visión en BF16 (residen en RAM paginada, no en VRAM), cuantiza las proyecciones MLP a NVFP4 (180 planos NVFP4, 231 tensores F8_E4M3, 832 tensores F32), y almacena un drafter asistente de Google de 469,5M parámetros en FP8 E4M3 para decodificación especulativa.

El proceso de ajuste descrito por el autor del modelo base incluye SFT, merge, dos etapas de GRPO y SFT on-policy sobre Gemma 4 31B-it, orientado a roleplay narrativo y escritura creativa. El objetivo declarado es romper los tics narrativos del modelo original manteniendo su inteligencia. Soporta modo thinking y no-thinking; en Basalt el thinking está activado por defecto y el esfuerzo de razonamiento `none` activa el modo NoThink. La decodificación especulativa está activada por defecto (ventana de 6 tokens de borrador más ancla) y no altera la salida porque el ancla verifica cada borrador.

## Capacidades
- Generación de texto conversacional y narrativo orientado a roleplay.
- Escritura creativa con diversidad de respuestas mejorada (swipe diversity 0,72 según el autor).
- Razonamiento matemático y de sentido común (GSM8K 97,0, MMLU-Pro 85,5, IFEval 90,2 reportados por el autor).
- Modo thinking y modo no-thinking seleccionables mediante esfuerzo de razonamiento.
- Soporte de visión (image-text-to-text) con torre de visión incluida y carga dinámica (`--vision dynamic`).
- Tool calling / function calling con formato `<|tool_call>call:NAME{key:value,...}<tool_call|>`.
- Contexto muy largo de hasta 262.144 tokens, útil para conversaciones multi-turno extensas.
- Decodificación especulativa con drafter asistente de Google para acelerar la generación.
- Integración con SillyTavern mediante presets incluidos (Gemma4-Think.json y Gemma4-NoThink.json, temp 0,8–1,0, minP 0,05).

## Casos de uso
- Roleplay conversacional en SillyTavern: el modelo está específicamente ajustado para narrativa y roleplay, con presets incluidos y modo thinking/no-thinking, lo que permite personajes coherentes en conversaciones largas gracias al contexto de 262.144 tokens.
- Atención al cliente multi-turno: el contexto nativo de 262.144 posiciones permite mantener historiales extensos de conversación sin truncar, y el soporte de tool calling facilita la integración con sistemas de ticketing o CRM.
- Generación de contenido narrativo y guiones: la mejora en diversidad de respuestas (0,72 frente a 0,43 del Gemma 4 base) reduce la repetición en la producción de textos creativos largos.
- Asistente con visión para análisis de documentos o imágenes: la torre de visión incluida con carga dinámica permite procesar imágenes bajo demanda sin consumir VRAM en reposo.
- Pipelines de agentes con razonamiento multi-paso: el modo thinking combinado con tool calling y contexto largo permite construir agentes que planifican y ejecutan tareas complejas.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell de 24 GB: el pack NVFP4-MLP + FP8 reduce el peso a 26,1 GB en disco, permitiendo servir el modelo en RTX 5090 o similares con contexto escalable según VRAM.
- Evaluación de cuantización y comparación de calidad: el pack sirve como referencia reproducible del esquema NVFP4-MLP + FP8 de Basalt con métricas KLD y PPL publicadas frente a la referencia BF16 en vLLM.

## Benchmarks y rendimiento

| Metrica | G4-MeroMero-v2-31B | MeroMero v1 | Gemma 4 base |
|---|---|---|---|
| Swipe diversity | 0,72 | 0,57 | 0,43 |
| Slop por 1k palabras (RP) | 15,5 | 18,0 | 18,5 |
| IFEval | 90,2 | No disponible | No disponible |
| GSM8K | 97,0 | No disponible | No disponible |
| MMLU-Pro | 85,5 | No disponible | No disponible |

Métricas del esquema de cuantización (pack Gemma-4-31B stock en NVFP4-MLP + FP8 frente a referencia BF16 en vLLM, 410 conversaciones, 203.794 filas, RTX 5090, drafting off): KLD medio 0,0319 ± 0,0014, top-1 96,34% ± 0,11%, ratio de PPL 1,0338.

Rendimiento medido (Basalt guide, RTX 5090 a 400 W, `--kv fp8`, drafting on, un slot, prompt de 16K, contexto 229.376): 165 / 263 / 125 tok/s en explicación / JSON / ensayo, y 5.526 tok/s de lectura de prompt.

## Requisitos de hardware
- VRAM mínima: 24 GB en una NVIDIA Blackwell (`sm_120`); una tarjeta de 16 GB es rechazada por el runtime (medido en RTX 5080 16 GB con Basalt 0.7.3: `--max-context 262144` requiere 10.388 MiB adicionales a los pesos).
- RAM del sistema: aproximadamente 8 GiB más margen del SO (el token embedding BF16 de ~2,8 GiB y la torre de visión de ~1,1 GiB residen en RAM paginada, no en VRAM).
- GPU recomendadas: RTX 5090 (24 GB) como mínimo práctico; 32 GB permite ~123.600 posiciones en fp16 o ~238.200 en fp8; 48 GB o más permite el contexto completo de 262.144.
- Contexto escalable según VRAM: 24 GB ≈ 60–70k posiciones con `--kv fp8` (estimación); 32 GB ≈ 123.600 fp16 / 238.200 fp8; 48 GB+: 262.144 completo.
- Opciones de despliegue: Basalt 0.6.0+ (pack construido con 0.7.3), con `basalt serve` o entrada `models[]` en config-v2; para tarjetas de 16 GB el autor recomienda los hermanos Gemma 4 26B A4B o la escalera GGUF bajo llama.cpp.
- Latencia y throughput: 165 / 263 / 125 tok/s (explicación / JSON / ensayo) y 5.526 tok/s de lectura de prompt en RTX 5090 a 400 W con `--kv fp8` y drafting activado.
- Una sola tarjeta: Gemma 4 no admite peer ni split entre GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-basalt | 31B (denso) | 262.144 | Swipe 0,72; IFEval 90,2; GSM8K 97,0; MMLU-Pro 85,5 | Apache 2.0 (link a Gemma 4) | Pack `.basalt` y GGUF |
| zerofata/G4-MeroMero-v2-31B | 31B (denso) | 262.144 | Mismos datos del autor | No disponible en la información | Safetensors BF16 y GGUF |
| google/gemma-4-31B-it | 31B (denso) | 262.144 | Swipe 0,43; slop 18,5 | Licencia Gemma 4 | Hugging Face |
| G4-MeroMero-26B-A4B (hermano) | 26B MoE (A4B) | No disponible | No disponible | No disponible | Pack `.basalt` |

## Limitaciones y advertencias
- El modelo está ajustado específicamente para roleplay y escritura creativa; su comportamiento fuera de ese dominio puede no estar optimizado.
- Riesgo de alucinación inherente a modelos de 31B en tareas factuales; los benchmarks publicados son del autor del fine-tune y no han sido verificados de forma independiente.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia declarada es Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial antes de producción.
- Requiere hardware NVIDIA Blackwell (`sm_120`) con al menos 24 GB de VRAM; no funciona en tarjetas de 16 GB con contexto completo.
- Dependencia del runtime Basalt 0.6.0+ (pack construido con 0.7.3); no es compatible directamente con vLLM, llama.cpp u otros motores salvo la variante GGUF.
- El contexto efectivo depende de la VRAM disponible: en 24 GB el contexto práctico ronda 60–70k tokens con `--kv fp8`, muy por debajo de los 262.144 nativos.
- La decodificación especulativa está activada por defecto y consume recursos adicionales; puede desactivarse con `--spec 0`.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces
- Hugging Face (pack): https://huggingface.co/ColonelRVH/G4-MeroMero-v2-31B-basalt
- Modelo base del fine-tune: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Variante GGUF: https://huggingface.co/zerofata/G4-MeroMero-v2-31B-GGUF
- Hermano 26B A4B en Basalt: https://huggingface.co/geoffsym/zerofata_G4-MeroMero-26B-A4B-basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
