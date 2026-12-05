# CaptchaKraken/TwilightV2-2B

## Resumen

TwilightV2-2B es un modelo especializado en la resolución automática de captchas desarrollado por CaptchaKraken. Se trata de un ajuste fino (LoRA de rango 16, fusionado) sobre Qwen/Qwen3.5-2B, al que se le añaden unas cabezas ligeras (`pointer_heads.safetensors`) que leen la respuesta completa directamente de un único prefill del prompt. No genera texto: es un modelo de tipo pointer/pooling que devuelve acciones (clics, arrastres, pulsaciones mantenidas, texto o momentos de vídeo) a partir de una imagen o secuencia de fotogramas.

La relevancia de este modelo radica en su enfoque de producto completo: no es solo un clasificador de imágenes, sino el componente central de una arquitectura cliente-servidor (CaptchaKraken) que abre un navegador real, localiza el captcha en la página, consulta al modelo y ejecuta la interacción simulando comportamiento humano. Con 2.213.241.664 parámetros totales y pesos en bf16, está pensado para servirse con vLLM como modelo de pooling mediante el plugin `CaptchaPointerForConditionalGeneration`.

El modelo forma parte de la familia Twilight V2, junto con Sunlight V2 (0,8B) y Midnight V2 (4B), y se distribuye también como adaptador LoRA sin fusionar y en formato GGUF para CPU. La versión publicada en este repositorio son los pesos fusionados en bf16 para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-2B con cabezas pointer adicionales (modelo de pooling, sin generación de texto) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (este repo); GPTQ W4A16 (repo `TwilightV2-2B-q4`, no publicado aún); GGUF Q4_K_M y BF16 (repo `TwilightV2-2B-GGUF`) |
| Idiomas soportados | No disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (bf16 fusionado); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena mediante LoRA de rango 16 que posteriormente se fusiona en los pesos base. Sobre el modelo fusionado se añaden unas cabezas pointer (`pointer_heads.safetensors`) que transforman la representación del prompt en la respuesta estructurada: acción, puntos, arrastres, texto o momento de vídeo. No hay decodificación autoregresiva de texto; vLLM lo ejecuta como modelo de pooling a través del plugin `CaptchaPointerForConditionalGeneration`, leyendo toda la respuesta de un único prefill.

El entrenamiento corresponde a la ejecución `20261102-qwen-2b-44k`, con 43.963 tableros (aproximadamente 1,9 pasadas sobre 23.343 filas), learning rate de 1e-4 para el modelo y 1e-3 para las cabezas, acumulación de gradiente de 8 y gradient checkpointing. La mitad de los tableros se dibujaron con marcas numeradas en los elementos. Se entrenó en una única RTX 5080 con un coste de 0,65 s por tablero y un pico de 10,8 GiB de VRAM. El prompt es fijo y único para todos los captchas.

## Capacidades

- Lectura de respuestas de captcha en un solo prefill: devuelve acción, puntos de clic, arrastres, texto a escribir o momento de vídeo.
- Soporte de tableros estáticos y animados.
- Soporte de interacciones de arrastre, slider, pulsación mantenida (press-and-hold) y escritura de texto.
- Procesamiento de vídeo mediante secuencias de fotogramas (`frames=[...]`).
- Funcionamiento sin detector de elementos: el cliente puede invocar `solve(image=..., marked=False)`.
- Integración con vLLM 0.25.1 como modelo de pooling.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües declaradas.

## Casos de uso

- Automatización de pruebas de extremo a extremo sobre páginas con captcha: el modelo permite al cliente CaptchaKraken resolver el captcha dentro de un flujo de navegador real, lo que resulta útil para validar la robustez de implementaciones propias de captcha en entornos controlados.
- Investigación en seguridad de captchas: permite medir la resistencia de distintos proveedores (hCaptcha, reCAPTCHA, GeeTest, etc.) frente a ataques automatizados, con tasas de resolución documentadas por proveedor.
- Evaluación comparativa de proveedores de captcha: al cubrir 149 tipos de 18 proveedores, sirve para comparar la dificultad relativa de cada solución en un banco de pruebas homogéneo.
- Pruebas de accesibilidad y automatización de flujos internos: en entornos donde el captcha es un obstáculo para bots legítimos de monitorización, el modelo puede integrarse en pipelines que necesiten superar verificaciones propias.
- Despliegue en CPU para entornos sin GPU: la variante GGUF Q4_K_M permite ejecutar el modelo con llama.cpp en máquinas sin acelerador, útil para pruebas o volúmenes bajos.
- Investigación sobre modelos pointer y pooling: al no generar texto y leer la respuesta de un solo prefill, es un caso de estudio para arquitecturas de extracción estructurada de información a partir de imágenes.
- Reentrenamiento y ajuste: el adaptador LoRA sin fusionar permite a investigadores continuar el entrenamiento sobre nuevos tipos de captcha o dominios específicos.

## Benchmarks y rendimiento

Los datos publicados corresponden a la tasa de resolución de extremo a extremo (Tier 3) del producto CaptchaKraken, no a benchmarks académicos estándar. Se midieron 298 pares tipo × cliente (149 tipos de captcha × 2 clientes, Python y JavaScript), con criterio de 2 intentos exitosos de un máximo de 3 sobre tableros recién generados.

| Métrica | Sunlight (0,8B) | Twilight (2B) | Midnight (4B) | Abyss (API alojada) |
|---|---|---|---|---|
| Todos los tipos | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Móvil (Pixel 7) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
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
| Arrastre | 83% (68/82) | 80% (66/82) | 90% (74/82) | 93% (76/82) |
| Slider | 75% (12/16) | 75% (12/16) | 75% (12/16) | 81% (13/16) |
| Escritura de texto | 83% (10/12) | 83% (10/12) | 83% (10/12) | 83% (10/12) |
| Pulsación mantenida | 100% (6/6) | 67% (4/6) | 100% (6/6) | 100% (6/6) |

Medido con el cliente que se convirtió en la release 4.2.0: Twilight, Midnight y Abyss el 2026-11-12, Sunlight el 2026-11-13, en bf16 mediante vLLM 0.25.1 sobre una RTX 3060.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5 GB de pesos, más overhead de vLLM; el entrenamiento requirió 10,8 GiB de pico en una RTX 5080, por lo que la inferencia en bf16 debería caber con holgura en GPUs de 8 GB o más.
- GPU recomendadas: RTX 3060 (usada en las mediciones), RTX 5080 (usada en entrenamiento), así como A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en bf16; la variante GGUF Q4_K_M permite ejecución en CPU.
- Opciones de despliegue: vLLM 0.25.1 con el plugin `CaptchaPointerForConditionalGeneration` (requiere `VLLM_ENABLE_V1_MULTIPROCESSING=0`); llama.cpp mediante el repo GGUF; el adaptador LoRA para entrenamiento adicional.
- Latencia y throughput: no se han publicado cifras de latencia de inferencia; el entrenamiento se midió en 0,65 s por tablero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de resolución (todos los tipos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TwilightV2-2B | 2,21B | No disponible | 79% (236/298) | LGPL-3.0 | Pesos bf16, GGUF y LoRA en Hugging Face |
| SunlightV2-0.8B | 0,8B (aproximado) | No disponible | 73% (219/298) | No disponible | Pesos en Hugging Face |
| MidnightV2-4B | 4B (aproximado) | No disponible | 84% (251/298) | No disponible | Pesos en Hugging Face |
| Abyss (API alojada) | No disponible | No disponible | 88% (263/298) | No disponible (servicio) | Solo API |

## Limitaciones y advertencias

- El modelo no genera texto: solo produce respuestas estructuradas de tipo pointer; no sirve para tareas de lenguaje general.
- Las cabezas publicadas requieren el cliente `ef2ec28` de CaptchaKraken más el parche `client-fixes.patch` incluido en el repositorio; el cliente sin parchear rechaza estas cabezas.
- En vLLM 0.25.1 el plugin se registra solo en el proceso llamador; es obligatorio establecer `VLLM_ENABLE_V1_MULTIPROCESSING=0` o el motor informará de arquitectura no soportada.
- Rendimiento bajo en FunCaptcha (14%), Yandex SmartCaptcha (0%) y en pulsación mantenida (0% en Twilight frente a 100% en modelos mayores); estos casos deben tratarse como no cubiertos.
- La licencia LGPL-3.0 impone obligaciones de copyleft sobre la biblioteca; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- El modelo está diseñado para resolver captchas, lo que puede contravenir los términos de servicio de los proveedores y la legislación aplicable en materia de acceso automatizado; su uso en producción debe evaluarse legalmente.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgo de alucinación; al no generar texto, el riesgo de alucinación se manifiesta como respuestas pointer incorrectas.
- La cuantización GPTQ W4A16 está anunciada pero no publicada aún.

## Enlaces

- Repositorio principal: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Adaptador LoRA: https://huggingface.co/CaptchaKraken/TwilightV2-2B-LoRA
- Versión GGUF para CPU: https://huggingface.co/CaptchaKraken/TwilightV2-2B-GGUF
- Sunlight V2 (0,8B): https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Midnight V2 (4B): https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
