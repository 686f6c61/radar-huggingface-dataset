# CaptchaKraken/SunlightV2-0.8B-q4

## Resumen

SunlightV2-0.8B-q4 es la variante cuantizada a 4 bits (GPTQ W4A16) del modelo Sunlight V2, un modelo de tipo *pointer* especializado en la resolución de captchas desarrollado por CaptchaKraken. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B mediante un ajuste LoRA de rango 16 (fusionado) y una serie de cabezas adicionales (`pointer_heads.safetensors`) que leen la respuesta completa —acción, puntos, arrastres, texto y momento de vídeo— a partir de un único prefill del prompt, sin generar texto.

El modelo no es un LLM conversacional: es un clasificador/regresor multimodal que, dada una imagen de un tablero de captcha (o una secuencia de fotogramas), emite directamente la acción necesaria para resolverlo. Se sirve con vLLM mediante el plugin `CaptchaPointerForConditionalGeneration` y el cliente `captchakraken` (versión 4.2.0), y está pensado para integrarse en pipelines de automatización de navegador que resuelven captchas de forma end-to-end.

La relevancia de esta ficha radica en su carácter especializado y en su tamaño reducido (852.985.920 parámetros, 2,0 GB de repo), lo que permite desplegarlo en GPUs de consumo. La cuantización GPTQ W4A16 reduce la huella de memoria manteniendo en bf16 la torre de visión, los embeddings, `lm_head` y las cabezas pointer, que son las partes críticas para la precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-0.8B) con cabezas pointer; cuantización GPTQ W4A16 sobre las capas Linear del LM, incluidas las proyecciones Gated DeltaNet |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GPTQ W4A16 (int4, grupo 128, simétrico, activaciones bf16); también existe GGUF (Q4_K_M, BF16) en otro repo |
| Idiomas soportados | No disponible (modelo no generativo de texto) |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal con torre de visión. Sobre él se aplica un LoRA de rango 16 que se fusiona en los pesos, y se añaden cabezas pointer independientes (`pointer_heads.safetensors`) que transforman la representación del prefill en una salida empaquetada de 513 dimensiones (acción, puntos, arrastres, texto, momento de vídeo). No hay generación autoregresiva de texto: vLLM lo ejecuta como modelo de pooling a través del plugin `CaptchaPointerForConditionalGeneration`. La cuantización GPTQ W4A16 se aplicó con `llm-compressor` sobre todas las capas Linear del LM, calibrada con los propios tableros de entrenamiento codificados igual que en entrenamiento y servicio; la torre de visión, embeddings, `lm_head` y cabezas pointer se mantienen en bf16.

El entrenamiento (run `20261113-qwen-0.8b-sun40k`, 2026-11-13) usó 39.596 tableros durante 1 época, con lr 1e-4 (cabezas 1e-3), acumulación de gradiente 8 y gradient checkpointing, sobre una única AMD RX 7900 XTX (0,81 s/tablero, 3,9 GiB de pico). El dataset de 40.000 filas combina 13.830 pantallas del paginador de FunCaptcha (mitad Submit, mitad flecha) para aprender a navegar por los juegos de FunCaptcha, y 26.170 filas del resto de puzzles del build de datos de 2026-11-08. Se reservaron 650 tableros para validación. El prompt es fijo y único para todos los captchas.

## Capacidades

- Lectura de tableros de captcha desde una sola imagen o desde una secuencia de fotogramas de vídeo.
- Emisión directa de acciones: clic, arrastre, escritura de texto y pulsación mantenida (press-and-hold).
- Localización de puntos y regiones sobre el tablero sin detector de elementos externo ni otro modelo de imagen.
- Paginación de juegos de FunCaptcha (aprendida explícitamente en el entrenamiento).
- Procesamiento de vídeo: acepta `frames=[...]` para clips recortados.
- Salida empaquetada de 513 dimensiones compatible con el cliente `captchakraken` 4.2.0.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; su "razonamiento" es una única pasada de prefill.
- Capacidades multilingües: no aplica (no genera texto libre).

## Casos de uso

- Automatización de pruebas de aceptación en QA: el modelo resuelve captchas en páginas de staging para que los pipelines de CI/CD puedan validar flujos de registro y login sin intervención manual, usando el cliente `captchakraken` con navegador real.
- Monitorización de disponibilidad de servicios: bots de comprobación que necesitan atravesar captchas de formularios públicos (hCaptcha, reCAPTCHA, BotDetect) para verificar que el flujo de usuario final funciona; el modelo cubre 149 tipos de 18 proveedores.
- Investigación en seguridad de captchas: evaluación de la robustez de distintos vendors (hCaptcha, GeeTest, Dingxiang, NetEase Yidun, FunCaptcha) con un modelo pequeño y reproducible, útil para estudios académicos sobre resistencia de captchas.
- Automatización de tareas repetitivas en portales internos protegidos por captcha: el modelo se integra en un servicio `PointerService` que recibe la imagen del tablero y devuelve la acción, reduciendo la latencia frente a soluciones basadas en LLM generativos.
- Despliegue en entornos con GPU de consumo: al ocupar 2,0 GB en cuantización q4 y requerir 3,9 GiB de pico en entrenamiento, puede ejecutarse en una RTX 4090 o similar para prototipado y pruebas locales.
- Generación de datos sintéticos de interacción: las acciones predichas (puntos, arrastres, texto) pueden registrarse para construir datasets de comportamiento humano simulado en estudios de usabilidad.
- Procesamiento de captchas basados en vídeo: con `frames=[...]` el modelo resuelve retos que requieren observar una secuencia, como los de tipo "selecciona el momento" en vídeos cortos.

## Benchmarks y rendimiento

Los datos publicados corresponden a la tasa de resolución end-to-end Tier 3 (cliente real + navegador + verificación del propio sitio), no a benchmarks académicos tipo MMLU o HumanEval.

| Pairs resueltos | Sunlight | Twilight | Midnight | Abyss (API hosted) |
|---|---|---|---|---|
| Todas las categorías | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Móvil (Pixel 7) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

| Vendor | Sunlight | Twilight | Midnight | Abyss |
|---|---|---|---|---|
| hCaptcha | 81% (158/194) | 86% (166/194) | 92% (178/194) | 93% (180/194) |
| Dingxiang | 60% (12/20) | 70% (14/20) | 70% (14/20) | 85% (17/20) |
| GeeTest | 62% (10/16) | 75% (12/16) | 75% (12/16) | 88% (14/16) |
| FunCaptcha (Arkose) | 14% (2/14) | 14% (2/14) | 14% (2/14) | 36% (5/14) |
| NetEase Yidun | 29% (4/14) | 57% (8/14) | 64% (9/14) | 79% (11/14) |
| reCAPTCHA | 50% (4/8) | 75% (6/8) | 75% (6/8) | 75% (6/8) |
| BotDetect | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| Tencent | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| AWS WAF | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| CaptchaFox | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| HUMAN Security | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| KCAPTCHA | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Lemin | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| MTCaptcha | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Press-and-hold bars | 100% (2/2) | 0% (0/2) | 100% (2/2) | 100% (2/2) |
| Prosopo | 50% (1/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Proton | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Yandex SmartCaptcha | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |

| Tipo de reto | Sunlight | Twilight | Midnight | Abyss |
|---|---|---|---|---|
| Clic en tablero estático | 66% (101/154) | 81% (125/154) | 81% (125/154) | No disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 2,0 GB en cuantización q4; con activaciones bf16 y cabezas pointer, la inferencia cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; probado con vLLM 0.25.1. Para producción, A100 o H100 no son necesarias dado el tamaño; una RTX 4090 o RTX 3090 es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, entre otras.
- Despliegue: vLLM con el plugin `CaptchaPointerForConditionalGeneration` (requiere `VLLM_ENABLE_V1_MULTIPROCESSING=0`); el repo GGUF permite llama.cpp en CPU; el cliente `captchakraken` 4.2.0 (`pip install captchakraken`) gestiona la integración.
- Latencia y throughput: el entrenamiento reporta 0,81 s/tablero en una AMD RX 7900 XTX con 3,9 GiB de pico; no se han publicado cifras de latencia de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa Tier 3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SunlightV2-0.8B-q4 | 852.985.920 | No disponible | 73% (219/298) | LGPL-3.0 | Hugging Face (este repo) |
| TwilightV2-2B | No disponible | No disponible | 79% (236/298) | No disponible | Hugging Face |
| MidnightV2-4B | No disponible | No disponible | 84% (251/298) | No disponible | Hugging Face |
| Abyss (API hosted) | No disponible | No disponible | 88% (263/298) | No disponible (servicio) | API de CaptchaKraken |

Los tres modelos de la familia comparten la misma arquitectura pointer y el mismo cliente; la diferencia principal es el tamaño del modelo base y la tasa de resolución. Sunlight es el más pequeño y el que peor rinde en móvil (54%) y en vendors como NetEase Yidun (29%) y FunCaptcha (14%), mientras que Midnight y Abyss son superiores en casi todas las categorías.

## Limitaciones y advertencias

- Tasa de resolución limitada: 73% global y solo 54% en emulación móvil (Pixel 7), con caídas severas en FunCaptcha (14%), NetEase Yidun (29%) y Yandex SmartCaptcha (0%).
- No es un modelo generativo: no produce texto libre ni razona; solo emite acciones empaquetadas de 513 dimensiones. Cualquier uso fuera de captchas requiere reentrenamiento de las cabezas.
- Dependencia del cliente `captchakraken` 4.2.0 y del plugin de vLLM; versiones distintas pueden romper la compatibilidad.
- Licencia LGPL-3.0: permite uso comercial pero impone obligaciones de copyleft sobre la biblioteca; revisar implicaciones antes de distribuir productos derivados.
- Riesgo de alucinación en el sentido de acciones incorrectas: el modelo puede predecir clics o arrastres erróneos, especialmente en tableros no vistos o en vendors con baja cobertura.
- Entrenado con un prompt fijo; no admite instrucciones en lenguaje natural ni variaciones de prompt.
- Sesgos y cobertura: el dataset está dominado por hCaptcha (194 de 298 pares) y FunCaptcha; vendors con pocas muestras (Yandex, Prosopo, Press-and-hold) muestran resultados inconsistentes.
- Uso ético y legal: la resolución automática de captchas puede violar los términos de servicio de sitios web y legislación sobre acceso no autorizado; el modelo está orientado a pruebas e investigación, no a eludir protecciones en producción ajena.
- No se han publicado datos sobre sesgos demográficos, robustez adversarial ni comportamiento fuera de distribución.

## Enlaces

- Repo Hugging Face: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pesos bf16: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- LoRA sin fusionar: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-LoRA
- GGUF: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-GGUF
- Twilight V2 2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Midnight V2 4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B
