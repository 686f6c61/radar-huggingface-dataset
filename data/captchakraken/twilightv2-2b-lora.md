# CaptchaKraken/TwilightV2-2B-LoRA

## Resumen

TwilightV2-2B-LoRA es el adaptador LoRA sin fusionar (junto con las cabezas pointer) del modelo TwilightV2-2B de CaptchaKraken, un modelo especializado en la resolución automatizada de captchas. Se construye sobre Qwen/Qwen3.5-2B y no genera texto: a partir de un único prefill del prompt emite directamente una acción (clic, arrastre, escritura, pulsación mantenida, momento de vídeo o puntos de selección) mediante cabezas ligeras que leen el estado completo del modelo. El repositorio está pensado para continuar el entrenamiento o fusionar el adaptador sobre otra compilación base; la mayoría de usuarios debería usar la versión fusionada (`TwilightV2-2B`) o la GGUF.

El modelo pertenece a la familia Twilight V2 (2B) de CaptchaKraken, que incluye también Sunlight V2 (0,8B) y Midnight V2 (4B). El adaptador tiene rango 16 y alpha 32, se aplica sobre las proyecciones de atención, atención lineal y MLP del modelo de lenguaje, así como sobre las proyecciones `qkv`, `proj` y `linear_fc*` de la torre de visión. El entrenamiento se realizó sobre 43.963 tableros de captcha (aproximadamente 1,9 pasadas sobre 23.343 filas) en una única RTX 5080.

La relevancia de este repositorio es acotada: es un artefacto de entrenamiento intermedio, no un modelo listo para producción. Su interés reside en que permite reanudar el ajuste fino o trasladar el adaptador a otra revisión del modelo base, y en que documenta la configuración exacta del entrenamiento. La licencia LGPL-3.0 y el carácter especializado del modelo limitan su uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre Qwen/Qwen3.5-2B (transformer con atención lineal y torre de visión) + cabezas pointer |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen/Qwen3.5-2B tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repo; la familia ofrece bf16 (fusionado), GPTQ W4A16 (q4, no publicado) y GGUF Q4_K_M/BF16 (repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `pointer_heads.safetensors` en float32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2B parámetros que combina atención estándar, atención lineal y una torre de visión. El LoRA de rango 16 y alpha 32 se inserta en las proyecciones de atención, atención lineal y MLP del modelo de lenguaje, y en las proyecciones `qkv`, `proj` y `linear_fc*` de la torre de visión. Sobre el estado resultante, unas cabezas pointer ligeras (en float32) producen directamente la respuesta completa (acción, puntos, arrastres, texto, momento de vídeo) a partir de un único prefill, sin generación de texto autoregresiva.

El entrenamiento corresponde a la ejecución `20261102-qwen-2b-44k`: 43.963 tableros (unas 1,9 pasadas sobre 23.343 filas), con learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, acumulación de gradiente 8, checkpointing de gradiente y la mitad de los tableros dibujados con marcas numeradas en los elementos. Se ejecutó en una sola RTX 5080 con 0,65 s por tablero y un pico de 10,8 GiB. El prompt es fijo y único para todos los captchas. No se documenta composición del dataset, número de tokens ni fases de RLHF o DPO.

## Capacidades

- Resolución de captchas mediante predicción de acciones: clic en puntos, arrastre, escritura de texto, pulsación mantenida y selección de momento en vídeo.
- Lectura de tableros con elementos numerados y sin numerar.
- Procesamiento de imágenes mediante la torre de visión del modelo base.
- Salida estructurada de acciones en un solo paso (sin generación de texto).
- Compatibilidad con el cliente CaptchaKraken (commit `ef2ec28` más `client-fixes.patch`) para ejecución end-to-end en navegador real.
- Soporte de despliegue mediante vLLM 0.25.1 (versión fusionada) y llama.cpp (versión GGUF).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento conversacional; no es un modelo de propósito general.

## Casos de uso

- Continuación del entrenamiento: el adaptador sin fusionar permite reanudar el ajuste fino sobre nuevos tableros o con hiperparámetros distintos sin partir del modelo fusionado, útil para iterar sobre la familia Twilight V2.
- Fusión sobre otra revisión del modelo base: al estar el adaptador separado, se puede aplicar sobre una compilación distinta de Qwen/Qwen3.5-2B (previa fusión con `merge_and_unload()`) para experimentar con mejoras del base.
- Evaluación comparativa de la familia: sirve para reproducir la ejecución `20261102-qwen-2b-44k` y comparar el comportamiento del adaptador frente a las versiones fusionada, cuantizada y GGUF.
- Investigación en modelos pointer: el diseño de cabezas que leen el estado completo tras un único prefill es un caso de estudio para tareas de percepción-acción sin decodificación autoregresiva.
- Integración en pipelines de resolución de captchas: combinado con el cliente CaptchaKraken y el parche de compatibilidad, permite desplegar la resolución end-to-end en navegador (con la versión fusionada o GGUF, no con este repo directamente).
- Desarrollo de herramientas de accesibilidad o pruebas automatizadas de formularios protegidos por captcha, siempre que la licencia y la legislación aplicable lo permitan.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la familia Twilight V2 (modelo fusionado), no específicamente a este adaptador. Se reproducen a continuación.

Tasa de resolución end-to-end (Tier 3, 149 tipos de captcha de 18 proveedores, 298 pares tipo × cliente):

| Pares resueltos | Sunlight | Twilight | Midnight | Abyss (API alojada) |
|---|---|---|---|---|
| Todos los tipos | 73% (219/298) | 79% (236/298) | 84% (251/298) | 88% (263/298) |
| Móvil (Pixel 7) | 54% (15/28) | 86% (24/28) | 79% (22/28) | 86% (24/28) |
| Gauntlet | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |

Por proveedor (pares; cada tipo cuenta dos veces, una por cliente):

| Proveedor | Sunlight | Twilight | Midnight | Abyss (API alojada) |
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
| Yandex SmartCaptcha | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento documentado: una RTX 5080, 0,65 s por tablero, pico de 10,8 GiB con acumulación 8 y checkpointing de gradiente.
- Inferencia del adaptador sin fusionar: requiere cargar el modelo base Qwen/Qwen3.5-2B (bf16) más el adaptador; VRAM estimada no disponible, pero el base de 2B en bf16 ocupa del orden de 4-5 GB, más las cabezas y el estado de activación.
- Inferencia de la versión fusionada: pensada para vLLM 0.25.1 en GPU; la cuantización GPTQ W4A16 (q4) está anunciada pero no publicada.
- Inferencia en CPU: la versión GGUF (`TwilightV2-2B-GGUF`, Q4_K_M y BF16 con `mmproj`) está pensada para llama.cpp.
- GPU consumer: una RTX 5080 es suficiente para el entrenamiento documentado; se espera que una RTX 4090 o superior maneje con holgura la inferencia del modelo de 2B en bf16, aunque no se aportan cifras de latencia o throughput de inferencia.
- Opciones de despliegue: vLLM (versión fusionada), llama.cpp (versión GGUF), PEFT para cargar el adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tasa de resolución (todos los tipos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TwilightV2-2B (fusionado) | 2B | bf16, GGUF | 79% (236/298) | LGPL-3.0 | Hugging Face |
| SunlightV2-0.8B | 0,8B | no disponible | 73% (219/298) | no disponible | Hugging Face |
| MidnightV2-4B | 4B | no disponible | 84% (251/298) | no disponible | Hugging Face |
| Abyss (API alojada) | no disponible | API | 88% (263/298) | no disponible | API alojada |

Dentro de la familia, Twilight V2 (2B) queda entre Sunlight V2 (0,8B) y Midnight V2 (4B) en tasa global, con un rendimiento destacado en móvil (86%, superior a Midnight). FunCaptcha (Arkose) es el proveedor problemático para toda la familia (14% en los tres modelos locales).

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para producción: es un adaptador sin fusionar más cabezas pointer; requiere fusión o reentrenamiento.
- El cliente sin parchear (commit `ef2ec28`) rechaza estas cabezas por el valor `PACKED = 225`; es imprescindible aplicar `client-fixes.patch`.
- No genera texto ni mantiene conversación: solo emite acciones pointer a partir de un prompt fijo. No sirve para tareas de lenguaje general.
- El prompt es único y fijo; no admite instrucciones variables ni personalización por lenguaje natural.
- Rendimiento bajo en FunCaptcha (Arkose): 14% en todos los modelos locales de la familia.
- El tipo "Press-and-hold bars" obtiene 0% en Twilight (frente al 100% de Sunlight y Midnight), lo que sugiere una regresión específica en ese tipo.
- No se documentan sesgos, idiomas soportados ni comportamiento ante alucinación; al no generar texto, el riesgo de alucinación textual no aplica, pero sí el de predicciones de acción erróneas.
- Licencia LGPL-3.0: permite uso comercial con obligaciones de copyleft sobre la biblioteca; conviene revisar la compatibilidad con el producto que la integre.
- Uso ético y legal: la resolución automatizada de captchas puede vulnerar términos de servicio y legislación sobre acceso no autorizado a sistemas; su uso en producción debe evaluarse jurídicamente.
- Datos de benchmarks correspondientes al modelo fusionado de la familia, no verificados específicamente sobre este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptchaKraken/TwilightV2-2B-LoRA
- Modelo fusionado: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Versión GGUF: https://huggingface.co/CaptchaKraken/TwilightV2-2B-GGUF
- Sunlight V2 (0,8B): https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Midnight V2 (4B): https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión cuantizada q4 (GPTQ W4A16): anunciada, no publicada en la información disponible.
