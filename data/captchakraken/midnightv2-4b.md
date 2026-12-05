# CaptchaKraken/MidnightV2-4B

## Resumen

MidnightV2-4B es un modelo especializado en la resolución de captchas desarrollado por CaptchaKraken. Se trata de un ajuste fino (LoRA, rango 16, fusionado) del modelo base Qwen/Qwen3.5-4B, con 4.539 millones de parámetros totales, al que se le añaden pequeñas cabezas de predicción (`pointer_heads.safetensors`) que leen la respuesta completa (acción, coordenadas, arrastres, texto y momento de vídeo) a partir de un único prefill del prompt. No genera texto: funciona como modelo de pooling dentro de vLLM mediante un plugin específico.

La particularidad del modelo es que resuelve captchas en un solo paso de inferencia, sin decodificación autorregresiva, lo que reduce drásticamente la latencia frente a enfoques generativos. El prompt es fijo y único para todos los captchas, y el modelo devuelve directamente la acción a ejecutar sobre el tablero (clic, arrastre, escritura o pulsación mantenida).

Es relevante ahora porque la familia v2 incluye variantes de 0,8B, 2B y 4B con la misma arquitectura, y la versión de 4B alcanza una tasa de resolución extremo a extremo del 84% sobre 298 pares tipo × cliente en el banco de pruebas Tier 3 del autor, cubriendo 149 tipos de captcha de 18 proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con LoRA fusionado y cabezas pointer para pooling |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo), GPTQ W4A16 (repo -q4), GGUF Q4_K_M y BF16 (repo -GGUF) |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (bf16), GPTQ, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena mediante LoRA de rango 16 con cabezas adicionales que transforman el modelo en un extractor de respuestas de un solo paso. En lugar de generar texto token a token, el modelo procesa un prefill del prompt (fijo e idéntico para todos los captchas) y las cabezas pointer emiten directamente la acción, las coordenadas de puntos, los arrastres, el texto a introducir y el momento del vídeo. vLLM lo ejecuta como modelo de pooling a través del plugin `CaptchaPointerForConditionalGeneration`.

El entrenamiento (run `20261103-qwen-4b-44k-offload`) usó 43.963 tableros en 2 épocas sobre 23.343 filas, con learning rate 1e-4 (1e-3 para las cabezas), acumulación 8, gradient checkpointing y la mitad de los tableros con marcas numéricas de elementos. Se entrenó en una única RTX 5080 a 1,27 s/tablero con pico de 14,6 GiB. Los 828 tableros con vídeos de 28-32 fotogramas descargaron sus activaciones a RAM del host en lugar de omitirse; aun así se descartaron 3 tableros por memoria. El modelo incluye una cabeza de número de elemento (`elem`, ranuras de 6, `PACKED = 225`) que requiere el parche `client-fixes.patch` sobre el cliente `c5c1620` de CaptchaKraken.

## Capacidades

- Resolución de captchas mediante predicción de acciones: clic en puntos, arrastre, escritura de texto y pulsación mantenida.
- Lectura de tableros estáticos, tableros animados y vídeos (hasta 28-32 fotogramas).
- Predicción de momento temporal en captchas de vídeo.
- Cross-check de marcas numéricas de elementos (con la cabeza `elem`).
- Inferencia de un solo prefill sin generación de texto (modelo de pooling).
- Integración con vLLM 0.25.1 mediante plugin registrado en el proceso llamante.
- Cliente Python y JavaScript de CaptchaKraken para ejecución end-to-end en navegador real.
- Soporte de entrada táctil en emulación de Pixel 7 (repetición de 14 tipos en móvil).
- No dispone de tool calling, agentes, capacidades multilingües generales ni modo de razonamiento: es un modelo de tarea única.

## Casos de uso

- Automatización de pruebas de extremo a extremo: el modelo permite a un pipeline de QA atravesar formularios protegidos por captcha en entornos de staging propios, usando el cliente CaptchaKraken para abrir el navegador, localizar el captcha y ejecutar la acción predicha.
- Investigación en seguridad de captchas: evaluación de la robustez de proveedores concretos (hCaptcha 92%, reCAPTCHA 75%, GeeTest 75%, FunCaptcha 14%) sobre tableros reconstruidos localmente a partir de capturas reales.
- Monitorización de disponibilidad de flujos con captcha: verificación periódica de que un formulario propio sigue siendo resoluble por usuarios legítimos, detectando regresiones en la dificultad o en la integración del proveedor.
- Generación de datos etiquetados: uso del modelo como anotador de coordenadas y acciones sobre tableros para construir datasets de entrenamiento de modelos más pequeños (Sunlight 0,8B, Twilight 2B).
- Despliegue en CPU: la variante GGUF Q4_K_M del repo `-GGUF` permite ejecutar el modelo con llama.cpp en máquinas sin GPU para volúmenes bajos de resolución.
- Servicio de alta concurrencia en GPU: la variante GPTQ W4A16 en vLLM reduce el uso de VRAM y permite atender múltiples peticiones por segundo con un solo prefill por captcha.
- Evaluación comparativa de modelos pointer: el banco Tier 3 del autor (298 pares tipo × cliente, 18 proveedores) sirve como referencia reproducible para comparar variantes de 0,8B, 2B y 4B.

## Benchmarks y rendimiento

Datos del banco Tier 3 del autor (resolución end-to-end: 2 intentos correctos de un máximo de 3, sobre tableros recién servidos):

| Metrica | Sunlight (0,8B) | Twilight (2B) | Midnight (4B) | Abyss (API alojada) |
|---|---|---|---|---|
| Todos los tipos (298 pares) | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Movil (Pixel 7, 28 pares) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

Por proveedor (pares, cada tipo cuenta dos veces, una por cliente):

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
| Yandex SmartCaptcha | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |

Por tipo de tarea:

| Tipo | Sunlight | Twilight | Midnight | Abyss |
|---|---|---|---|---|
| Clic en tablero estatico | 66% (101/154) | 81% (125/154) | 81% (125/154) | 88% (136/154) |
| Clic en tablero animado | 79% (22/28) | 68% (19/28) | 86% (24/28) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,1 GB de pesos más overhead de activaciones y del motor vLLM; el entrenamiento reportado consumió 14,6 GiB de pico en una RTX 5080.
- GPU recomendadas: RTX 5080 (entrenamiento validado), RTX 4090, A100, H100 para producción con vLLM; cualquier GPU con 16 GB o más para bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5080 y RTX 3090 con bf16; la variante GPTQ W4A16 reduce el requisito a unos 3-4 GB de pesos.
- Opciones de despliegue: vLLM 0.25.1 con el plugin `CaptchaPointerForConditionalGeneration` (requiere `VLLM_ENABLE_V1_MULTIPROCESSING=0`); llama.cpp con el repo GGUF Q4_K_M o BF16 para CPU; no se documenta soporte para TGI u Ollama.
- Latencia y throughput: 1,27 s/tablero durante el entrenamiento en RTX 5080; no se publican cifras de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa Tier 3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MidnightV2-4B | 4.539 M | no disponible | 84% (251/298) | LGPL-3.0 | Hugging Face (bf16, GPTQ, GGUF, LoRA) |
| TwilightV2-2B | no disponible | no disponible | 79% (236/298) | no disponible | Hugging Face |
| SunlightV2-0,8B | no disponible | no disponible | 73% (219/298) | no disponible | Hugging Face |
| Abyss (API alojada) | no disponible | no disponible | 88% (263/298) | no disponible | API de CaptchaKraken |

## Limitaciones y advertencias

- Rendimiento muy bajo en FunCaptcha (14%) y nulo en Yandex SmartCaptcha (0%), lo que limita su uso frente a esos proveedores.
- El rendimiento en móvil (79%) es inferior al de Twilight 2B (86%), pese al mayor tamaño.
- Requiere el cliente `c5c1620` de CaptchaKraken más `client-fixes.patch`; el cliente sin parche rechaza estas cabezas.
- En vLLM 0.25.1 el plugin solo se registra en el proceso llamante; es obligatorio `VLLM_ENABLE_V1_MULTIPROCESSING=0`.
- Es un modelo de tarea única: no sirve para generación de texto, código, matemáticas ni conversación general.
- No se documentan sesgos, idiomas soportados ni comportamiento ante entradas fuera de distribución.
- Riesgo de alucinación en coordenadas y acciones no evaluado de forma independiente; las cifras provienen del banco del propio autor.
- Licencia LGPL-3.0: el uso comercial exige revisar las obligaciones de copyleft sobre el código enlazado y las modificaciones del cliente.
- El uso del modelo para resolver captchas de terceros puede vulnerar términos de servicio y legislación aplicable; la ficha no constituye asesoramiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Variante GPTQ W4A16: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4
- Adaptador LoRA sin fusionar: https://huggingface.co/CaptchaKraken/MidnightV2-4B-LoRA
- Builds GGUF para llama.cpp: https://huggingface.co/CaptchaKraken/MidnightV2-4B-GGUF
- Variante 2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Variante 0,8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
