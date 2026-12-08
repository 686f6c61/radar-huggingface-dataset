# CaptchaKraken/MidnightV2-4B-LoRA

## Resumen
MidnightV2-4B-LoRA es el adaptador LoRA sin fusionar del modelo puntero Midnight V2 de 4B, desarrollado por CaptchaKraken sobre la base Qwen/Qwen3.5-4B. Se trata de un modelo especializado en la resolución automática de captchas mediante un paradigma de "pointer" (apuntado): en lugar de generar texto, lee directamente la respuesta completa (accion, puntos, arrastres, texto o momento de video) a partir de un unico prefill del prompt. Este repositorio concreto contiene el adaptador PEFT de rango 16 y las cabezas puntero, y esta pensado para continuar el entrenamiento o fusionar sobre una build distinta del modelo base.

La relevancia de este artefacto es acotada: la mayoria de usuarios querra el modelo fusionado (`MidnightV2-4B`) para vLLM o la version GGUF para llama.cpp. Este repo es material de entrenamiento, no un modelo listo para produccion directa. El modelo forma parte de una familia de tres tamanos (Sunlight V2 0.8B, Twilight V2 2B y Midnight V2 4B) que comparten el mismo enfoque de puntero de generacion 3.

La arquitectura subyacente combina un transformer multimodal (Qwen3.5-4B, con torre de vision) con cabezas ligeras que interpretan la salida. El entrenamiento se realizo sobre 43.963 tableros de captcha en una unica RTX 5080, con un consumo pico de 14,6 GiB, lo que da una idea de la escala modesta del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Qwen/Qwen3.5-4B + cabezas puntero |
| Parametros totales | no disponible (adaptador LoRA; base de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador es safetensors; las builds derivadas incluyen GPTQ W4A16 (q4) y GGUF Q4_K_M/BF16 |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, pointer_heads.safetensors) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje, asi como sobre las proyecciones `qkv`, `proj` y `linear_fc*` de la torre de vision de Qwen3.5-4B. Sobre esa base se anaden cabezas puntero que emiten la respuesta completa en un unico prefill, sin generacion autoregresiva de texto. El entrenamiento (run `20261103-qwen-4b-44k-offload`) uso 43.963 tableros durante 2 epocas sobre 23.343 filas, con learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, acumulacion de gradiente de 8 y gradient checkpointing. La mitad de los tableros se dibujaron con marcas numeradas en los elementos.

Una innovacion operativa destacable es la gestion de memoria: los 828 tableros con videos de 28 a 32 fotogramas descargaron sus activaciones a RAM del host en lugar de descartarse, evitando la perdida de datos que sufrio el run anterior (que omitio 830 tableros). Solo 3 tableros se descartaron por memoria. El entrenamiento completo cupo en una RTX 5080 con 1,27 s por tablero y 14,6 GiB de pico. El prompt es fijo: todos los captchas reciben el mismo prompt.

## Capacidades
- Resolucion de captchas por apuntado: emite acciones, puntos de clic, arrastres, texto y momentos de video en un unico prefill.
- Interpretacion de tableros con elementos numerados (marcas cross-check mediante la cabeza `elem`, slots de 6 anchos, `PACKED = 225`).
- Procesamiento de video: soporta tableros que requieren seleccionar un momento concreto de un video de hasta 28-32 fotogramas.
- Entrada multimodal: la torre de vision de Qwen3.5-4B procesa las imagenes del captcha.
- Sin generacion de texto: el modelo no produce respuestas en lenguaje natural, solo estructuras de puntero.
- Integracion con cliente CaptchaKraken: requiere el commit `c5c1620` mas `client-fixes.patch` para cargar las cabezas correctamente.
- No soporta tool calling ni razonamiento multi-paso en el sentido convencional; su "razonamiento" es una unica pasada de inferencia.

## Casos de uso
- Continuar el entrenamiento del modelo: este repo es el punto de partida para afinar sobre nuevos tipos de captcha o ampliar el dataset, ya que contiene el adaptador y las cabezas en su estado sin fusionar.
- Fusionar sobre una build alternativa de Qwen3.5-4B: util si se quiere partir de una revision distinta del modelo base (el entrenamiento uso la revision `851bf6e`) y reconstruir el modelo fusionado con `merge_and_unload()`.
- Investigacion sobre modelos puntero: sirve como referencia para estudiar el paradigma de leer la respuesta completa en un prefill en lugar de generar texto, aplicable a tareas de localizacion visual.
- Auditoria de seguridad de captchas: permite reproducir y evaluar la robustez de distintos vendors (hCaptcha, reCAPTCHA, GeeTest, etc.) frente a un atacante con recursos modestos, util para equipos defensivos.
- Desarrollo de clientes compatibles: al incluir el parche `client-fixes.patch`, facilita la implementacion de clientes que consuman las cabezas puntero con la cabeza `elem` y el cross-check de marcas.
- Base para destilacion o experimentos de eficiencia: el adaptador de rango 16 sobre 4B permite explorar variantes mas ligeras (la familia ya incluye Sunlight 0.8B y Twilight 2B) sin reentrenar desde cero.

## Benchmarks y rendimiento
Los datos de la model card corresponden al modelo completo Midnight V2 (no exclusivamente a este adaptador), medidos en el benchmark Tier 3 sobre 149 tipos de captcha de 18 vendors, con 298 pares tipo x cliente.

| Metrica | Sunlight (0.8B) | Twilight (2B) | Midnight (4B) | Abyss (API) |
|---|---|---|---|---|
| Todos los tipos | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Movil (Pixel 7) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

Por vendor (pares, Midnight): hCaptcha 92% (178/194), Dingxiang 70% (14/20), GeeTest 75% (12/16), FunCaptcha 14% (2/14), NetEase Yidun 64% (9/14), reCAPTCHA 75% (6/8), BotDetect 100% (6/6), Tencent 100% (6/6), AWS WAF 100% (2/2), CaptchaFox 100% (2/2), HUMAN Security 100% (2/2), KCAPTCHA 100% (2/2), Lemin 100% (2/2), MTCaptcha 100% (2/2).

## Requisitos de hardware
- Entrenamiento del adaptador: una RTX 5080 con 14,6 GiB de pico y 1,27 s por tablero (segun la model card).
- Inferencia del modelo fusionado: no disponible en la informacion proporcionada; las builds q4 (GPTQ W4A16) y GGUF Q4_K_M estan pensadas para reducir requisitos de VRAM y permitir ejecucion en CPU.
- GPU recomendadas: no disponible de forma explicita; por el tamano de la base (4B) y las builds publicadas, cabe esperar que la version q4 quepa en GPUs de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: vLLM (build fusionada y q4), llama.cpp (GGUF, CPU) y PEFT para reentrenamiento. La model card menciona dos correcciones de serving para vLLM: marcadores de video completos y prefix caching desactivado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tier 3 (todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midnight V2 (4B) | 4B | no disponible | 84% | LGPL-3.0 | HF (fusionado, q4, GGUF, LoRA) |
| Twilight V2 (2B) | 2B | no disponible | 79% | no disponible | HF |
| Sunlight V2 (0.8B) | 0.8B | no disponible | 73% | no disponible | HF |
| Abyss (API hosted) | no disponible | no disponible | 88% | no disponible | API |

## Limitaciones y advertencias
- Este repositorio no es un modelo listo para produccion: es el adaptador sin fusionar y las cabezas; requiere fusion o carga con el cliente parcheado.
- El cliente sin parchear (commit `c5c1620` sin `client-fixes.patch`) rechaza estas cabezas, por lo que la integracion falla si no se aplica el parche.
- Rendimiento bajo en FunCaptcha (14%) y limitado en NetEase Yidun (64%) y Dingxiang (70%), segun los datos del modelo completo.
- Sin generacion de texto: no sirve para tareas de lenguaje general, solo para puntero sobre captchas.
- Licencia LGPL-3.0: impone obligaciones de copyleft sobre la biblioteca; conviene revisar el cumplimiento antes de uso comercial.
- Riesgo de alucinacion estructural: al no generar texto, el fallo se manifiesta como acciones o puntos incorrectos, no como texto plausible.
- Idiomas y contexto no documentados en la informacion disponible.
- El uso del modelo para resolver captchas puede vulnerar los terminos de servicio de los sitios afectados y tener implicaciones legales en algunas jurisdicciones.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/CaptchaKraken/MidnightV2-4B-LoRA
- Modelo fusionado bf16: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Version 4-bit GPTQ: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4
- Version GGUF: https://huggingface.co/CaptchaKraken/MidnightV2-4B-GGUF
- Sunlight V2 0.8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Twilight V2 2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
