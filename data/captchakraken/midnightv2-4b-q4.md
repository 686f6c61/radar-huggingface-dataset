# CaptchaKraken/MidnightV2-4B-q4

## Resumen

MidnightV2-4B-q4 es la versión cuantizada a 4 bits (GPTQ W4A16) del modelo MidnightV2-4B, un modelo de 4.539 millones de parámetros desarrollado por CaptchaKraken y especializado en la resolución de captchas mediante un mecanismo de *pointer* (selección de coordenadas sobre imágenes y vídeo). No es un modelo de propósito general: está afinado sobre el modelo base Qwen/Qwen3.5-4B para interpretar consignas de captcha y devolver acciones concretas (clic, arrastre, deslizamiento, escritura o pulsación mantenida) que el cliente CaptchaKraken ejecuta en un navegador real.

La relevancia de esta variante concreta es de eficiencia: reduce el peso de 9,1 GB a 3,6 GB manteniendo, según el autor, la precisión dentro de medio punto porcentual. Está pensada para servirse con vLLM sobre GPU, con pesos int4 y activaciones bf16, e incluye la torre de visión, los embeddings, el `lm_head` y las cabezas de pointer en bf16 sin cuantizar.

La arquitectura hereda el diseño híbrido de Qwen3.5 (atención con proyecciones Gated DeltaNet, que también se cuantizan), con una torre de visión multimodal. La licencia es LGPL-3.0, lo que impone obligaciones de copyleft sobre el código que enlace con la biblioteca. El modelo se publica junto a una familia completa (Sunlight 0,8B, Twilight 2B, Midnight 4B y el modelo alojado Abyss) y una batería de evaluación end-to-end sobre 149 tipos de captcha de 18 proveedores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (base Qwen3.5, con proyecciones Gated DeltaNet) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ W4A16 (int4 pesos, grupo 128, simétrico, activaciones bf16); también existe bf16 y GGUF (Q4_K_M, BF16) en repos separados |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors), con `pointer_heads.safetensors` separado |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repo | 3,8 GB |
| Descargas | 233 |
| Fecha de creación | 2026-11-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y añade cabezas de pointer específicas para la tarea de captcha, entrenadas por CaptchaKraken. La cuantización se realizó con `llm-compressor` aplicando GPTQ W4A16 sobre todas las capas `Linear` del modelo de lenguaje, incluidas las proyecciones Gated DeltaNet. El conjunto de calibración son 256 tableros propios de entrenamiento, codificados exactamente como en entrenamiento y servicio (chat, marcas numeradas y fotogramas de vídeo), de modo que las matrices de Hessian que resuelve GPTQ corresponden a las activaciones reales del pointer. Ninguno de esos tableros forma parte del conjunto de evaluación.

Se mantienen en bf16 la torre de visión, los embeddings, el `lm_head` y las cabezas de pointer (copiadas sin cambios desde el modelo original). El repositorio incluye el `recipe.yaml` de la cuantización y un parche de cliente (`client-fixes.patch`) necesario para cargar el modelo con el cliente CaptchaKraken en el commit `c5c1620`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Resolución de captchas visuales: interpreta consignas y selecciona o dibuja la respuesta sobre imágenes estáticas y animadas.
- Acciones de pointer: clic en coordenadas, arrastre, deslizamiento de slider, escritura de texto y pulsación mantenida.
- Procesamiento de vídeo: maneja tableros animados mediante fotogramas codificados.
- Integración con navegador real: el cliente abre la página, localiza el captcha, consulta al modelo y ejecuta la acción simulando comportamiento humano.
- Soporte de dos clientes: Python y JavaScript.
- Capacidad multimodal heredada de Qwen3.5-4B (visión y lenguaje), aunque el ajuste está orientado a la tarea de captcha.
- No se documentan en la información disponible capacidades de tool calling genérico, agentes multi-paso ni modo de razonamiento extendido más allá del bucle propio del cliente.

## Casos de uso

- Automatización de pruebas de accesibilidad: un equipo puede usar el modelo para superar captchas en entornos de staging y verificar que los formularios funcionan con lectores de pantalla y flujos automatizados, sin intervención manual.
- Monitorización de disponibilidad de portales públicos: bots de comprobación que necesitan atravesar captchas de proveedores como hCaptcha o reCAPTCHA para confirmar que el servicio responde correctamente en distintas regiones.
- Investigación en seguridad de captchas: evaluación de la robustez de distintos proveedores (hCaptcha, GeeTest, FunCaptcha, Yandex SmartCaptcha) usando el modelo como adversario controlado dentro de un banco de pruebas local.
- Extracción de datos de portales con protección anti-bot en proyectos de investigación académica, siempre que se respeten los términos de servicio y la legalidad aplicable.
- Integración en pipelines de QA de aplicaciones web: el cliente puede ejecutarse en CI para validar que los flujos con captcha no se rompen tras un despliegue, aprovechando el soporte de Python y JavaScript.
- Despliegue en GPU de gama media para pruebas internas: con 3,6 GB de pesos cuantizados, el modelo cabe en una RTX 3060 y permite iterar sobre el cliente sin depender de la API alojada Abyss.
- Generación de datos sintéticos de interacción: las coordenadas y acciones producidas pueden registrarse para entrenar o evaluar otros componentes del pipeline.

## Benchmarks y rendimiento

El autor publica una evaluación end-to-end (Tier 3) sobre 149 tipos de captcha de 18 proveedores, con 298 pares tipo × cliente. Un par se considera resuelto si 2 de 3 intentos tienen éxito sobre tableros nuevos. La medición se hizo con vLLM 0.25.1 sobre una RTX 3060; Midnight se sirvió como GPTQ 4 bits.

| Pares resueltos | Sunlight (0,8B) | Twilight (2B) | Midnight (4B) | Abyss (API alojada) |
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
| Escribir texto | 83% (10/12) | 83% (10/12) | 83% (10/12) | 83% (10/12) |
| Pulsar y mantener | 100% (6/6) | 67% (4/6) | 100% (6/6) | 100% (6/6) |

No se publican resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 3,6 GB; con activaciones bf16, caché KV y la torre de visión en bf16, se recomienda al menos 8 GB de VRAM para inferencia cómoda.
- GPU validadas por el autor: RTX 3060 (usada en la evaluación de benchmarks).
- GPU recomendadas para producción: A100, H100 o L40S para mayor throughput; RTX 4090 para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores.
- Opciones de despliegue: vLLM 0.25.1 (soporte oficial, lee la cuantización de `config.json`); existe una variante GGUF para llama.cpp/CPU en repo separado.
- Ajuste necesario en vLLM: definir `VLLM_ENABLE_V1_MULTIPROCESSING=0` en la versión 0.25.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de resolución (todos los tipos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MidnightV2-4B-q4 | 4.539 M | no disponible | 84% (251/298) | LGPL-3.0 | Pesos abiertos en HF |
| TwilightV2-2B | 2B (aprox.) | no disponible | 79% (236/298) | no disponible | Pesos abiertos en HF |
| SunlightV2-0.8B | 0,8B (aprox.) | no disponible | 73% (219/298) | no disponible | Pesos abiertos en HF |
| Abyss (CaptchaKraken v1.2) | no disponible | no disponible | 88% (263/298) | no disponible | Solo API alojada, pesos no públicos |

La comparación se limita a la propia familia CaptchaKraken porque no se dispone de datos de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Uso dual: el modelo está diseñado para resolver captchas, lo que en muchos contextos vulnera los términos de servicio de los proveedores y puede contravenir legislación sobre acceso no autorizado a sistemas. El uso comercial o masivo requiere asesoramiento legal.
- Licencia LGPL-3.0: impone obligaciones de copyleft sobre el software que enlace con la biblioteca; no es una licencia permisiva tipo MIT o Apache.
- Dependencia del cliente: requiere el commit `c5c1620` del cliente CaptchaKraken más `client-fixes.patch`; no funciona como un modelo de chat convencional.
- Rendimiento desigual por proveedor: 0% en Yandex SmartCaptcha y 14% en FunCaptcha (Arkose), frente a 92% en hCaptcha. No es una solución universal.
- Sesgos y alucinaciones: no documentados en la información disponible; al ser un modelo de pointer, los errores se manifiestan como coordenadas o acciones incorrectas más que como texto inventado.
- Idiomas: no se especifican los idiomas soportados; el ajuste se centra en la tarea visual y no en la conversación multilingüe.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar despliegues con entradas largas.
- Evaluación limitada: los benchmarks provienen del propio autor, con 2-3 intentos por tipo y sobre tableros locales reconstruidos, no sobre los sitios reales de los proveedores.
- Modelo base Qwen3.5-4B: hereda las limitaciones y sesgos del modelo original, aunque el ajuste específico los enmascara en la tarea de captcha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4
- Modelo completo en bf16: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Adaptador LoRA sin fusionar: https://huggingface.co/CaptchaKraken/MidnightV2-4B-LoRA
- Versión GGUF para llama.cpp: https://huggingface.co/CaptchaKraken/MidnightV2-4B-GGUF
- Familia Sunlight V2 (0,8B): https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Familia Twilight V2 (2B): https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
