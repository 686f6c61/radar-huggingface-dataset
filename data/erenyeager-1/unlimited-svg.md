# erenyeager-1/Unlimited-SVG

## Resumen

Unlimited SVG (también conocido como Unlimited SVG Works) es un modelo multimodal de tipo vision-language desarrollado por Baidu, publicado bajo el identificador de Hugging Face `erenyeager-1/Unlimited-SVG` (repositorio original de Baidu en `baidu/Unlimited-SVG`). Su tarea principal es convertir cualquier imagen en un SVG estructurado y editable, un problema que en imágenes complejas puede superar los 10.000 tokens de salida y que penaliza especialmente a los modelos grandes.

El modelo se construye sobre DeepSeek-OCR y combina dos optimizaciones: por el lado de la entrada, DeepEncoder comprime una imagen de 2048 × 2048 píxeles en 1024 tokens de visión preservando detalles finos como texto pequeño, trazos finos y coordenadas espaciales exactas; por el lado de la decodificación, emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parámetros por token. La combinación de prefijo visual reducido y cómputo activo disperso permite mantener generación en tiempo real más allá de los 10.000 tokens en un modelo compacto y desplegable localmente.

El modelo se libera con licencia MIT, con pesos en formato safetensors y soporte en la librería `transformers` mediante código personalizado (`custom_code`). El repositorio ocupa 6,7 GB y los metadatos del Hub indican 3.336.106.240 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR con DeepEncoder y mezcla de expertos (MoE) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token (según la model card) |
| Longitud de contexto | no disponible (la model card menciona generación más allá de 10.000 tokens, sin cifra oficial de ventana) |
| Tipos de cuantizacion | no disponible (se menciona BF16-capable GPU para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo vision-language de tipo `image-text-to-text` construido sobre DeepSeek-OCR, con un codificador visual denominado DeepEncoder que reduce imágenes de alta resolución (hasta 2048 × 2048) a 1024 tokens de visión, preservando texto pequeño, trazos finos y coordenadas espaciales. El decodificador es un transformer con mezcla de expertos que activa aproximadamente 0,5B parámetros por token, lo que reduce el coste computacional por paso de decodificación.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal. La innovación destacada es la combinación de compresión visual agresiva en la entrada con cómputo activo disperso en la salida, orientada a sostener generaciones largas de SVG sin degradar el detalle.

## Capacidades

- Generación de SVG estructurado y editable a partir de una imagen de entrada (pipeline `image-text-to-text`).
- Conversión de imágenes complejas con salidas que pueden superar los 10.000 tokens.
- Comprensión visual de alta resolución: preserva texto pequeño, trazos finos y coordenadas espaciales exactas.
- Generación sostenida en tiempo real más allá de 10.000 tokens gracias a la combinación de prefijo visual reducido y MoE.
- Despliegue local en GPU con soporte BF16.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido (etiquetas think), audio ni otros idiomas distintos de los no especificados.
- No se documentan capacidades multilingües; el campo de idiomas figura como no disponible.

## Casos de uso

- Conversión de logotipos e iconos a SVG vectorial: el modelo recibe una imagen raster de un logotipo y devuelve un SVG editable con trazos y formas, aprovechando la preservación de trazos finos del DeepEncoder para mantener fidelidad en marcas pequeñas.
- Digitalización de diagramas técnicos y esquemas: planos, diagramas de flujo o esquemas de circuitos se convierten en SVG editable, lo que permite reutilizar y modificar los elementos en herramientas de diseño vectorial.
- Reconstrucción de gráficos y visualizaciones: gráficas de barras, líneas o mapas con etiquetas de texto se transforman en SVG con texto editable, gracias a la capacidad del codificador para retener texto pequeño.
- Generación de ilustraciones vectoriales para web: el modelo produce SVG ligeros y escalables adecuados para sitios web, reduciendo el peso frente a imágenes raster y permitiendo animación posterior.
- Procesamiento de documentos con figuras: extracción de figuras, diagramas y esquemas de documentos escaneados a formato vectorial editable para su incorporación en publicaciones o informes.
- Prototipado de interfaces y wireframes: a partir de capturas o bocetos, el modelo genera SVG editable que los diseñadores pueden refinar en herramientas como Inkscape o Figma.
- Evaluación comparativa de modelos image-to-SVG: el modelo sirve como referencia local para reproducir resultados del benchmark Unlimited SVG Bench en entornos con GPU propia, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card reporta resultados en Unlimited SVG Bench, un benchmark de image-to-SVG con 500 imágenes en 15 categorías, 22.796 comprobaciones visuales finas y evaluación mediante mesa redonda multimodal. La puntuación global se calcula como 0,50 × Visual P + LPIPS + PSNR, con LPIPS y PSNR aportando hasta 25 puntos cada uno.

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

Según la model card, Unlimited SVG ocupa la tercera posición entre ocho modelos, por detrás de GPT-6.2 Astra (77,7) y Gemini 4 Carbon (76,4). Su mejor dimensión visual es layout (87,0 %) y la peor, atributos (60,8 %). Los intervalos de confianza al 95 % se calculan con 5.000 remuestreos bootstrap sobre las 500 imágenes de test. La evaluación se realiza mediante mesa redonda: los cinco miembros de la mesa redonda evalúan a Unlimited SVG y ningún miembro juzga su propia salida.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita; con ~3,34B parámetros totales y ~0,5B activos, el peso en BF16 ronda los 6,7 GB, por lo que se requiere una GPU con al menos ~8 GB de VRAM para cargar los pesos completos en BF16, más el coste del codificador visual y del contexto.
- GPU recomendadas: la model card indica ejecutar en Linux x86-64 con `uv`, un driver NVIDIA compatible y una GPU con soporte BF16 libre. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo concretas; el requisito explícito es soporte BF16 y VRAM suficiente para ~6,7 GB de pesos más overhead.
- Opciones de despliegue: la model card describe inferencia con `transformers` desde la raíz del repositorio usando `uv`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas; la model card afirma generación en tiempo real más allá de 10.000 tokens gracias a los ~0,5B parámetros activos por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall en Unlimited SVG Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | ~3,34B totales, ~0,5B activos | no disponible | 68,6 | MIT | Hugging Face, ModelScope, demo en HF Spaces |
| GPT-6.2 Astra | no disponible | no disponible | 77,7 | propietaria | API |
| Gemini 4 Carbon | no disponible | no disponible | 76,4 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 46,6 | propietaria | API |
| Qwen4 Max | no disponible | no disponible | 45,8 | no disponible | no disponible |
| DeepSeek V4.1 Flash | no disponible | no disponible | 26,6 | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card: los modelos de referencia son mayoritariamente propietarios y accesibles por API, mientras que Unlimited SVG es un modelo abierto con licencia MIT y pesos descargables. No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se reporta una evaluación específica de alucinación; la generación de SVG puede producir elementos inexistentes o imprecisos en imágenes complejas, especialmente en la dimensión de atributos, donde el modelo obtiene su peor resultado (60,8 %).
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto ni los idiomas soportados; la model card solo indica que sostiene generaciones más allá de 10.000 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene revisar las condiciones del repositorio original de Baidu y de los componentes derivados de DeepSeek-OCR.
- Caveats para producción: el modelo requiere `custom_code` en `transformers`, lo que implica confiar en código remoto al cargarlo; el repositorio de Hugging Face indicado (`erenyeager-1/Unlimited-SVG`) tiene 0 descargas y 0 likes, por lo que conviene verificar la procedencia frente al repositorio oficial `baidu/Unlimited-SVG`. La inferencia se ha validado en Linux x86-64 con GPU NVIDIA BF16; no se documentan despliegues en CPU ni en cuantizaciones de menor precisión.
- El benchmark se evalúa mediante mesa redonda multimodal, un método con posibles sesgos de evaluador; los intervalos de confianza al 95 % se solapan parcialmente entre modelos cercanos en la tabla.

## Enlaces

- Hugging Face (repositorio indicado): https://huggingface.co/erenyeager-1/Unlimited-SVG
- Hugging Face (repositorio oficial de Baidu): https://huggingface.co/baidu/Unlimited-SVG
- GitHub del proyecto: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Paper en arXiv: https://arxiv.org/abs/2612.24780
- Repositorio del benchmark: https://github.com/ernie-research/Unlimited-SVG-Bench
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
