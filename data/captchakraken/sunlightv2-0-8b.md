# CaptchaKraken/SunlightV2-0.8B

## Resumen

SunlightV2-0.8B es un modelo especializado en la resolución automática de captchas desarrollado por CaptchaKraken. Se trata de un fine-tuning mediante LoRA (rango 16, fusionado) del modelo base Qwen/Qwen3.5-0.8B, al que se le añaden cabezas de predicción adicionales (`pointer_heads.safetensors`) que leen la respuesta completa —acción, puntos de clic, arrastres, texto y momento de vídeo— a partir de un único prefill del prompt. No genera texto: funciona como modelo de pooling.

El modelo pertenece a la familia "Sunlight V2" de modelos pointer de tercera generación, siendo esta la variante más pequeña. La familia se completa con TwilightV2-2B y MidnightV2-4B. Su propósito es interpretar tableros de captcha directamente, sin necesidad de detectores de elementos ni modelos de imagen auxiliares, y devolver la acción necesaria para resolverlos.

Es relevante porque demuestra que un modelo de menos de mil millones de parámetros, entrenado específicamente con 39.596 tableros en una sola GPU de consumo (AMD RX 7900 XTX), puede alcanzar una tasa de resolución end-to-end del 73% sobre 298 pares tipo×cliente que cubren 149 tipos de captcha de 18 proveedores distintos, integrándose en un cliente real que opera un navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con cabezas pointer adicionales para salida empaquetada de 513 dimensiones |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (este repo), GPTQ W4A16 4-bit (repo -q4), GGUF Q4_K_M y BF16 (repo -GGUF) |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (bf16 fusionado), GPTQ, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder de aproximadamente 853 millones de parámetros. Sobre él se aplica un LoRA de rango 16 que se fusiona en los pesos finales, y se añaden cabezas pointer independientes que transforman la representación del prefill en una salida empaquetada de 513 dimensiones que codifica la acción a ejecutar (clic, arrastre, slider, escritura de texto, press-and-hold o momento de vídeo). No hay generación autoregresiva de texto: vLLM lo ejecuta como modelo de pooling mediante el plugin `CaptchaPointerForConditionalGeneration`.

El entrenamiento corresponde a la ejecución `20261113-qwen-0.8b-sun40k` (13 de noviembre de 2026): 39.596 tableros, una época, learning rate 1e-4 (1e-3 para las cabezas), acumulación de gradiente 8, gradient checkpointing y solo tableros planos. Se realizó en una única AMD RX 7900 XTX con 0,81 s/tablero y un pico de 3,9 GiB de memoria. El dataset de 40.000 filas combina 13.830 pantallas del paginador de FunCaptcha (mitad botón Submit, mitad flecha) para que el modelo aprenda a navegar los juegos de FunCaptcha, y 26.170 filas del resto de puzzles del build de datos del 8 de noviembre de 2026. Se reservaron 650 tableros para validación. El prompt es fijo y único para todos los captchas.

## Capacidades

- Lectura directa de tableros de captcha sin detector de elementos ni modelo de imagen externo.
- Predicción de acciones de clic sobre tableros estáticos y animados.
- Predicción de arrastres (drag) y de sliders.
- Reconocimiento y escritura de texto en captchas de tipo "type the text".
- Acciones de press-and-hold sobre barras.
- Selección de momento temporal en captchas de vídeo (clipvideo-cut).
- Paginación de juegos de FunCaptcha (pantallas Submit y flecha).
- Salida empaquetada de 513 dimensiones compatible con el cliente captchakraken 4.2.0.
- Inferencia en un solo prefill, sin generación de texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; la lógica de navegación reside en el cliente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de pruebas end-to-end sobre flujos con captcha: el modelo se integra en el cliente CaptchaKraken, que abre un navegador real, localiza el captcha en la página y ejecuta la acción predicha (clic, arrastre, escritura o press-and-hold) para validar que el flujo de registro o login funciona en CI.
- Resolución de hCaptcha en pipelines de QA: con un 81% de pares resueltos en el banco de pruebas (158/194), es adecuado para suites que necesitan atravesar challenges de hCaptcha de forma repetible en entornos de staging.
- Procesamiento de captchas de arrastre y slider: alcanza un 83% en drag (68/82) y un 75% en slider (12/16), por lo que encaja en escenarios donde la interacción requiere trayectorias de puntero realistas.
- Captchas de texto: con un 83% (10/12) en "type the text", sirve para flujos que piden transcribir caracteres, integrándose en el cliente que teclea de forma humana.
- Captchas de vídeo: la capacidad de seleccionar el momento temporal en clips permite resolver challenges que piden identificar un instante concreto de un vídeo.
- Despliegue en CPU o GPU de consumo: al estar disponible en GGUF Q4_K_M y en GPTQ 4-bit, puede ejecutarse en estaciones sin GPU dedicada o en una RTX 3060, lo que facilita entornos de laboratorio y pruebas locales.
- Navegación de juegos de FunCaptcha: el entrenamiento específico con 13.830 pantallas del paginador le permite avanzar por las pantallas del juego, aunque su tasa final en este proveedor es del 14% (2/14).

## Benchmarks y rendimiento

Los datos disponibles son tasas de resolución end-to-end (Tier 3) del producto completo, no benchmarks académicos. Un par se considera resuelto si 2 de 3 intentos tienen éxito sobre tableros recién servidos.

| Métrica | Sunlight | Twilight | Midnight | Abyss (API) |
|---|---|---|---|---|
| Todos los tipos (298 pares) | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Móvil (Pixel 7, 28 pares) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

Por proveedor (pares):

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

Por tipo de tarea:

| Tipo | Sunlight | Twilight | Midnight | Abyss |
|---|---|---|---|---|
| Clic en tablero estático | 66% (101/154) | 81% (125/154) | 81% (125/154) | 88% (136/154) |
| Clic en tablero animado | 79% (22/28) | 68% (19/28) | 86% (24/28) | 79% (22/28) |
| Drag | 83% (68/82) | 80% (66/82) | 90% (74/82) | 93% (76/82) |
| Slider | 75% (12/16) | 75% (12/16) | 75% (12/16) | 81% (13/16) |
| Escribir texto | 83% (10/12) | 83% (10/12) | 83% (10/12) | 83% (10/12) |
| Press and hold | 100% (6/6) | 67% (4/6) | 100% (6/6) | 100% (6/6) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el entrenamiento requirió un pico de 3,9 GiB por tablero; en inferencia bf16 un modelo de 0,85B ocupa aproximadamente 1,7 GB de pesos, y la variante GPTQ W4A16 reduce esta cifra en torno a 0,5 GB.
- GPU recomendadas: RTX 3060 (configuración usada en las mediciones), AMD RX 7900 XTX (usada para el entrenamiento), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para bf16 y menos para GPTQ; también en CPU mediante GGUF Q4_K_M.
- Opciones de despliegue: vLLM 0.25.1 con el plugin `CaptchaPointerForConditionalGeneration` (requiere `VLLM_ENABLE_V1_MULTIPROCESSING=0`), llama.cpp para GGUF, y el cliente `captchakraken` 4.2.0 mediante `PointerService`.
- Latencia y throughput: 0,81 s/tablero durante el entrenamiento en RX 7900 XTX; no se han publicado cifras de latencia en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa global Tier 3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SunlightV2-0.8B | 853 M | no disponible | 73% (219/298) | LGPL-3.0 | Hugging Face (bf16, GPTQ, GGUF, LoRA) |
| TwilightV2-2B | no disponible | no disponible | 79% (236/298) | no disponible | Hugging Face |
| MidnightV2-4B | no disponible | no disponible | 84% (251/298) | no disponible | Hugging Face |
| Abyss (API alojada) | no disponible | no disponible | 88% (263/298) | propietaria | API gestionada |

## Limitaciones y advertencias

- Rendimiento muy desigual por proveedor: 14% en FunCaptcha, 29% en NetEase Yidun, 50% en reCAPTCHA y 0% en Yandex SmartCaptcha en el banco de pruebas.
- Caída notable en móvil: 54% (15/28) frente al 86% de Twilight y Abyss, lo que desaconseja su uso en emulación de dispositivos táctiles.
- El modelo no genera texto: cualquier tarea fuera de la predicción de acciones de captcha queda fuera de su alcance.
- Requiere el cliente captchakraken 4.2.0 y cabezas compatibles con la salida empaquetada de 513 dimensiones; versiones distintas pueden no ser compatibles.
- En vLLM es necesario registrar el plugin en el proceso llamante (`VLLM_ENABLE_V1_MULTIPROCESSING=0`), o el motor reportará la arquitectura como no soportada.
- Riesgo de alucinación: al predecir coordenadas y acciones sobre tableros desconocidos, puede producir clics o arrastres erróneos sin señal de confianza explícita.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: LGPL-3.0; el uso comercial requiere revisar las obligaciones de la licencia, especialmente en lo relativo a la distribución de obras derivadas.
- Uso ético y legal: la resolución automática de captchas puede vulnerar los términos de servicio de los sitios y la legislación aplicable; debe limitarse a entornos propios, pruebas de QA o investigaciones autorizadas.
- El prompt es fijo y único para todos los captchas, lo que limita la adaptación a nuevos formatos sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Variante GPTQ 4-bit: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-q4
- Adaptador LoRA sin fusionar: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-LoRA
- Variante GGUF: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-GGUF
- Modelo hermano TwilightV2-2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Modelo hermano MidnightV2-4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
