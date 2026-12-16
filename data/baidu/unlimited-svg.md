# baidu/Unlimited-SVG

## Resumen

Unlimited-SVG es un modelo multimodal visión-lenguaje desarrollado por Baidu, publicado bajo el identificador `baidu/Unlimited-SVG`, que convierte cualquier imagen de entrada en un SVG estructurado y editable. El modelo se construye sobre DeepSeek-OCR y combina un codificador visual (DeepEncoder) que comprime una imagen de 2048 × 2048 píxeles en solo 1024 tokens de visión, con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parámetros por token.

El problema que resuelve es el coste computacional de la generación de SVG complejos: un SVG completo para una imagen compleja puede superar los 10 000 tokens, un régimen de contexto largo donde los modelos grandes se vuelven lentos y caros. Al combinar un prefijo visual mínimo con cómputo activo disperso, Unlimited-SVG mantiene generación en tiempo real más allá de los 10 000 tokens en un modelo compacto desplegable localmente.

Su relevancia actual radica en que obtiene 68,6/100 en el benchmark Unlimited SVG Bench, tercero entre ocho modelos y por delante de modelos frontera como Claude Opus 5.5 (46,6) o Qwen4 Max (45,8), con licencia MIT y 3,34B parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje con mezcla de expertos (MoE), basado en DeepSeek-OCR (tipo `deepseek_vl_v2`) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | No disponible (el modelo genera secuencias de más de 10 000 tokens) |
| Tipos de cuantizacion | No disponible (inferencia indicada en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited-SVG se apoya en DeepSeek-OCR y emplea dos componentes principales. En la entrada, DeepEncoder comprime una imagen completa de 2048 × 2048 píxeles en 1024 tokens de visión, preservando detalles finos como texto pequeño, trazos delgados y coordenadas espaciales exactas, lo que reduce drásticamente el prefijo visual antes de empezar la decodificación. En la decodificación, la arquitectura MoE activa solo unos 0,5B parámetros por token sobre un total de 3,34B, lo que permite sostener generación en tiempo real más allá de los 10 000 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovación de decodificación más allá de la combinación de prefijo visual comprimido y cómputo activo disperso. El pipeline declarado en el Hub es `image-text-to-text` y la librería `transformers`, con código personalizado (`custom_code`).

## Capacidades

- Generación de SVG estructurado y editable a partir de una imagen de entrada (conversión imagen a SVG).
- Comprensión de imágenes de alta resolución (hasta 2048 × 2048 píxeles) con preservación de texto pequeño, trazos finos y coordenadas espaciales.
- Generación de secuencias largas: sostiene más de 10 000 tokens en tiempo real.
- Evaluación de fidelidad visual y precisión semántica en cinco dimensiones: atributos, acciones, layout, escena y relaciones.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de diagramas técnicos: el modelo convierte capturas de diagramas de arquitectura, esquemas eléctricos o planos en SVG editable, aprovechando su capacidad de preservar coordenadas espaciales exactas y trazos finos.
- Reconstrucción vectorial de logotipos e iconos: a partir de un PNG o JPG de baja calidad, genera un SVG limpio y escalable, útil en flujos de diseño donde se necesita vectorizar activos existentes.
- Generación de ilustraciones para interfaces web: el modelo produce SVG directamente insertable en HTML/CSS, con layout y atributos evaluados en el benchmark (87,0% de acierto en layout).
- Extracción de gráficos de documentos: convierte gráficas de barras, líneas o dispersión presentes en informes PDF en SVG editable para su reutilización en presentaciones o publicaciones.
- Automatización de pipelines de diseño en CI/CD: al ser un modelo compacto (0,5B activos) y con licencia MIT, puede integrarse en servidores locales para vectorizar lotes de imágenes sin depender de APIs externas.
- Vectorización de mapas y planos: su capacidad de preservar relaciones espaciales (67,5% en relaciones) lo hace adecuado para convertir mapas de rutas o planos de planta en SVG con elementos editables.
- Prototipado rápido de assets gráficos: desarrolladores e investigadores pueden generar SVG de prueba en local con una GPU BF16, reduciendo la dependencia de modelos frontera como GPT-6.2 Astra o Gemini 4 Carbon.

## Benchmarks y rendimiento

Resultados en Unlimited SVG Bench (500 imágenes, 15 categorías, 22 796 comprobaciones visuales finas):

| Modelo | Rol | Overall (IC 95%) | Visual P (/100) | LPIPS (/25) | PSNR (/25) | Attr. | Action | Layout | Scene | Rel. |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-6.2 Astra | R | 77,7 [76,6; 78,7] | 85,0 | 19,2 | 16,0 | 79,2 | 89,0 | 93,4 | 79,8 | 85,7 |
| Gemini 4 Carbon | R | 76,4 [75,5; 77,3] | 88,0 | 18,2 | 14,2 | 84,4 | 90,1 | 92,8 | 84,2 | 89,7 |
| Unlimited SVG | Ours | 68,6 [67,5; 69,7] | 70,9 | 18,2 | 14,9 | 60,8 | 74,3 | 87,0 | 66,4 | 67,5 |
| Claude Opus 5.5 | R | 46,6 [45,0; 48,2] | 45,0 | 13,2 | 10,9 | 30,8 | 42,4 | 72,7 | 29,5 | 47,6 |
| Qwen4 Max | R | 45,8 [44,2; 47,4] | 44,1 | 13,5 | 10,2 | 32,9 | 42,4 | 72,2 | 26,3 | 43,1 |
| GLM-5.4 | E | 38,9 [37,3; 40,6] | 37,5 | 10,9 | 9,3 | 29,5 | 37,0 | 47,6 | 28,5 | 41,8 |
| Kimi K3.1 Pro | E | 34,5 [33,2; 35,8] | 32,5 | 9,8 | 8,5 | 25,5 | 31,9 | 41,6 | 26,2 | 36,0 |
| DeepSeek V4.1 Flash | R | 26,6 [25,7; 27,6] | 16,9 | 9,6 | 8,6 | 13,2 | 16,4 | 20,3 | 17,2 | 18,9 |

Notas de evaluación: Overall = 0,50 × Visual P + LPIPS + PSNR. R indica miembro de la mesa redonda y E un baseline externo. Los intervalos de confianza al 95% se calcularon con 5000 remuestreos bootstrap sobre las 500 imágenes de test. Las cinco últimas columnas son tasas de aprobación (%) por dimensión visual. Unlimited-SVG obtiene su mejor resultado en layout (87,0%) y el más bajo en atributos (60,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,34B parámetros totales en BF16 el peso del modelo ronda los 6,7 GB, más el prefijo visual y el contexto de generación (secuencias de más de 10 000 tokens).
- GPU recomendadas: el repositorio indica una GPU compatible con BF16; no se nombran modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la información proporcionada; el tamaño del repo (13,4 GB) y los 3,34B parámetros en BF16 sugieren que puede caber en GPU de consumo con suficiente VRAM, pero no se especifica.
- Opciones de despliegue: `transformers` (librería declarada), con `uv` en x86-64 Linux y driver NVIDIA compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card afirma generación en tiempo real más allá de 10 000 tokens gracias a los ~0,5B parámetros activos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall en Unlimited SVG Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | 3,34B totales / ~0,5B activos | No disponible | 68,6 | MIT | Hugging Face, ModelScope, demo en HF Spaces |
| GPT-6.2 Astra | No disponible | No disponible | 77,7 | Propietaria | API |
| Gemini 4 Carbon | No disponible | No disponible | 76,4 | Propietaria | API |
| Claude Opus 5.5 | No disponible | No disponible | 46,6 | Propietaria | API |
| Qwen4 Max | No disponible | No disponible | 45,8 | No disponible | No disponible |

Unlimited-SVG es el único modelo abierto de la comparativa con licencia MIT y pesos descargables; los modelos frontera que lo superan (GPT-6.2 Astra y Gemini 4 Carbon) son propietarios y solo accesibles vía API.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica; en tareas de conversión imagen a SVG puede introducir atributos o elementos no presentes en la imagen original (la tasa de acierto en atributos es la más baja, 60,8%).
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; los idiomas soportados no están disponibles.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución y sin garantía; no se indican restricciones adicionales.
- Caveats para producción: el modelo requiere `custom_code` en `transformers`, lo que implica confiar en código personalizado del repositorio; la inferencia se documenta solo para x86-64 Linux con GPU NVIDIA BF16. El rendimiento en atributos (60,8%) y escena (66,4%) queda por debajo de los modelos frontera, por lo que conviene validar la fidelidad en dominios concretos antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- arXiv (informe técnico): https://arxiv.org/abs/2612.24780
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Repositorio del benchmark: https://github.com/ernie-research/Unlimited-SVG-Bench
- Twitter de Baidu: https://x.com/Baidu_Inc
