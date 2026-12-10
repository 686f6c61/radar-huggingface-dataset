# CaptchaKraken/SunlightV2-0.8B-LoRA

## Resumen

SunlightV2-0.8B-LoRA es un adaptador LoRA de PEFT (rank 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B por el autor CaptchaKraken. No es un modelo de generacion de texto: es un modelo de tipo *pointer* que, a partir de un unico prefill del prompt, emite directamente la respuesta de un captcha (accion, puntos de click, arrastres, texto o momento de video) mediante unas cabezas auxiliares (`pointer_heads.safetensors`) que leen el estado interno del modelo. No hay decodificacion autoregresiva de tokens.

El modelo resuelve el problema de interpretar y resolver captchas visuales directamente sobre la imagen del tablero, sin necesidad de un detector de elementos ni de otros modelos de vision. Se integra en vLLM como modelo de pooling a traves del plugin `CaptchaPointerForConditionalGeneration` y forma parte de la familia Sunlight V2, la mas pequena de las tres familias de pointer models del autor (junto con Twilight V2 de 2B y Midnight V2 de 4B).

Es relevante por su tamano reducido (0,8B parametros base) y su enfoque no generativo, que reduce coste de inferencia y latencia frente a pipelines multimodales convencionales. El entrenamiento se realizo sobre 39.596 tableros durante una epoca en una unica GPU AMD RX 7900 XTX (0,81 s por tablero, 3,9 GiB de pico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-0.8B (transformer con atencion lineal y torre de vision), con cabezas pointer auxiliares; inferencia como modelo de pooling |
| Parametros totales | 0,8B (modelo base) + adaptador LoRA rank 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador esta en safetensors (bf16/fp32); existen variantes del modelo completo en 4-bit GPTQ (W4A16) y GGUF (Q4_K_M, BF16) en repos hermanos |
| Idiomas soportados | No disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | `adapter_model.safetensors`, `adapter_config.json`, `pointer_heads.safetensors` (float32), `training_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje de Qwen3.5-0.8B, asi como sobre las proyecciones `qkv`, `proj` y `linear_fc*` de la torre de vision. Las cabezas pointer, almacenadas en `pointer_heads.safetensors` con claves `pointer_heads.<name>` en float32, leen el estado completo del modelo tras un unico prefill y emiten la respuesta del captcha. No existe generacion de texto: el modelo se ejecuta como pooling en vLLM.

El entrenamiento (run `20261113-qwen-0.8b-sun40k`, 2026-11-13) uso 39.596 tableros durante una epoca, con learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, acumulacion de gradiente de 8, gradient checkpointing y solo tableros planos. El dataset de 40.000 filas combina 13.830 pantallas del paginador de FunCaptcha (mitad boton Submit, mitad flecha) para aprender a navegar por los juegos de FunCaptcha, y 26.170 filas del resto de puzzles del build de datos del 2026-11-08. Se reservaron 650 tableros para validacion. El prompt es fijo y unico para todos los captchas.

## Capacidades

- Resolucion de captchas visuales mediante prediccion directa de acciones sobre la imagen del tablero.
- Prediccion de puntos de click en tableros estaticos y animados.
- Prediccion de arrastres (drag) y barras de pulsacion mantenida.
- Prediccion de texto a introducir y de momento de video en captchas que lo requieren.
- Navegacion del paginador de FunCaptcha (boton Submit y flecha).
- Lectura del tablero sin detector de elementos ni modelo de vision externo.
- Inferencia de un solo paso (prefill unico), sin generacion autoregresiva.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking, vision o audio no disponibles (la vision se usa solo para leer el tablero).

## Casos de uso

- Automatizacion de pruebas de accesibilidad y QA sobre formularios protegidos por captcha: el modelo permite recorrer flujos de registro o login en entornos de staging que incluyen captchas, integrandose en el cliente CaptchaKraken para simular interaccion humana.
- Investigacion en seguridad de captchas: permite medir la robustez de distintos proveedores (hCaptcha, reCAPTCHA, GeeTest, FunCaptcha, etc.) de forma reproducible sobre tableros capturados, como muestra la evaluacion Tier 3 del autor.
- Entrenamiento continuado y ajuste fino: al ser un adaptador LoRA sin fusionar con cabezas separadas, es la variante indicada para seguir entrenando sobre nuevos tipos de captcha o nuevos dominios visuales.
- Despliegue en CPU o entornos sin GPU: mediante la variante GGUF del repositorio hermano, el modelo puede ejecutarse en llama.cpp para pipelines de bajo volumen.
- Despliegue de alto rendimiento en GPU: mediante la variante fusionada en bf16 o 4-bit GPTQ en vLLM, como modelo de pooling, para procesar tableros con baja latencia.
- Generacion de datasets etiquetados: el modelo puede predecir acciones sobre tableros no vistos para preetiquetar datos de entrenamiento de otros modelos de la familia.
- Integracion en pipelines de monitorizacion: deteccion temprana de cambios en los captchas de un proveedor comparando la tasa de acierto del modelo sobre capturas nuevas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluacion Tier 3 end-to-end del cliente CaptchaKraken (149 tipos de captcha de 18 proveedores, 298 pares tipo x cliente, exito si 2 de 3 intentos aciertan).

| Metrica | Sunlight | Twilight | Midnight | Abyss (API) |
|---|---|---|---|---|
| Todos los tipos | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Movil (Pixel 7) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

| Proveedor | Sunlight | Twilight | Midnight | Abyss |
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

| Tipo de peticion | Sunlight | Twilight | Midnight | Abyss |
|---|---|---|---|---|
| Click en tablero estatico | 66% (101/154) | 81% (125/154) | 81% (125/154) | 88% (136/154) |
| Click en tablero animado | 79% (22/28) | 68% (19/28) | 86% (24/28) | 79% (22/28) |
| Arrastre | 83% (68/82) | 80% (66/82) | 90% (74/82) | 93% (76/82) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,8B, por lo que en bf16 requiere del orden de 2 GB y en 4-bit GPTQ alrededor de 1 GB, aunque el autor no publica cifras de VRAM.
- GPU de entrenamiento: una AMD RX 7900 XTX con 3,9 GiB de pico y 0,81 s por tablero.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente con suficiente VRAM para el modelo base deberia ser viable.
- Cabe en GPU consumer: si, dado el tamano del modelo base (0,8B), aunque no se detallan modelos concretos.
- Opciones de despliegue: vLLM con el plugin `CaptchaPointerForConditionalGeneration` (variantes fusionada bf16 y 4-bit GPTQ) y llama.cpp con la variante GGUF (Q4_K_M, BF16, mmproj) para CPU.
- Latencia y throughput: 0,81 s por tablero durante el entrenamiento en RX 7900 XTX; no se publican cifras de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa Tier 3 | Movil | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SunlightV2-0.8B-LoRA | 0,8B | No disponible | 73% (219/298) | 54% (15/28) | LGPL-3.0 | Hugging Face (adaptador, fusionado, GPTQ, GGUF) |
| TwilightV2-2B | 2B | No disponible | 79% (236/298) | 86% (24/28) | No disponible | Hugging Face |
| MidnightV2-4B | 4B | No disponible | 84% (251/298) | 79% (22/28) | No disponible | Hugging Face |
| Abyss (API alojada) | No disponible | No disponible | 88% (263/298) | 86% (24/28) | No disponible (servicio) | API |

## Limitaciones y advertencias

- El modelo no genera texto ni mantiene conversacion; solo emite acciones sobre tableros de captcha.
- Tasa de exito limitada en proveedores concretos: FunCaptcha (14%), NetEase Yidun (29%), Yandex SmartCaptcha (0%) y reCAPTCHA (50%).
- Rendimiento movil notablemente inferior al de las variantes mayores (54% frente a 86% en Pixel 7).
- Entrenado unicamente con tableros planos; no se detalla cobertura de otros formatos.
- Riesgo de fallo ante cambios en los captchas de los proveedores no representados en el dataset de entrenamiento.
- Licencia LGPL-3.0: impone obligaciones de copyleft sobre la biblioteca; conviene revisar su compatibilidad con el uso comercial previsto.
- Uso etico y legal: la resolucion automatizada de captchas puede vulnerar los terminos de servicio de los sitios y la legislacion aplicable; el uso debe limitarse a entornos controlados, investigacion o pruebas autorizadas.
- Las cabezas pointer requieren el cliente CaptchaKraken version 4.2.0.
- No se publican datos de sesgos, idiomas ni contexto; no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-LoRA
- Modelo fusionado bf16: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Variante 4-bit GPTQ: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-q4
- Variante GGUF: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-GGUF
- Familia Twilight V2: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Familia Midnight V2: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
