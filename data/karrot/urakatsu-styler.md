# Karrot/urakatsu-styler

## Resumen

Koharu StyleNet v2 es un modelo de visión por computador especializado en el análisis tipográfico y de efectos de capa de lettering en manga, manhwa y manhua. Lo desarrolla Karrot y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red convolucional (ConvNeXt-FPN) de tipo image-feature-extraction que, dado un recorte de una burbuja de texto o de un efecto de sonido, predice simultáneamente segmentación de capas, identificación de fuente, estilo tipográfico, peso, tipo y parámetros de relleno, bordes, sombras y resplandores.

El modelo está diseñado para integrarse en dos herramientas concretas: Urakatsu (Python/Skia) y Koharu (Rust con candle y vello). Resuelve un problema muy específico del pipeline de traducción y rotulación de cómics: leer automáticamente cómo está compuesto tipográficamente un texto original para poder reproducirlo fielmente en el idioma destino. Con 32,2 millones de parámetros y un peso de 61,6 MB en safetensors, es un modelo compacto pensado para inferencia local.

La entrada es un tensor de 4 canales [R, G, B, Glyph_Mask] de 384×384 píxeles con un margen de contexto del 20 %, y la salida es un conjunto de cabeceras que cubren segmentación en 6 clases, clasificación de 296 fuentes, 19 kernels de estilo, peso CSS, tipo de relleno, parámetros de degradado, recuento de bordes, sombra, resplandor y detección de texto multicolor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-FPN con cuello de 256 dimensiones y cabeceras múltiples (segmentación, clasificación, regresión) |
| Parametros totales | 32.225.978 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 384×384 con margen de contexto del 20 % y stitching de 3 vistas para aspect ratio > 2,4) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para matrices 2D/4D y float32 para sesgos y BatchNorm) |
| Idiomas soportados | ja, ko, zh, en (fuentes de manga, manhwa y manhua) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (61,6 MB) |

## Arquitectura y entrenamiento

La arquitectura es una ConvNeXt con cuello FPN de 256 dimensiones y dimensiones de bloque [96, 192, 384, 768] con profundidades [3, 3, 9, 3]. La entrada es de 4 canales, añadiendo una máscara de glifo al RGB habitual, lo que permite al modelo distinguir el trazo del texto del fondo de la burbuja. Sobre el tronco convolucional se montan varias cabeceras: segmentación de partes de capa a resolución S/4 (96×96) en 6 clases (bg, fill, stroke1, stroke2, shadow, glow), clasificación de 296 fuentes, clasificación de 19 kernels de estilo, regresión del peso CSS, clasificación del tipo de relleno (sólido, degradado lineal, degradado radial, hueco), regresión de parámetros de relleno en OKLab, detección de texto multicolor, recuento de bordes (0, 1 o 2), parámetros de borde interno y externo, sombra y resplandor.

Una innovación destacable es el uso de pooling espacial diferenciable por momentos (cuadrantes y radial) sobre los mapas aprendidos de fill y stroke1 combinados con el RGB crudo, lo que estabiliza la predicción de color y evita la regresión a la media. Además, el modelo refina directamente los colores opacos de relleno y borde a partir de los píxeles RGB dentro de las máscaras predichas, lo que lo hace robusto frente a máscaras de detector imperfectas (como las de koharu-layout-rfdetr-seg-2xl). Para banners y efectos de sonido muy alargados aplica inferencia multi-tile solapada de 3 vistas cuando el aspect ratio supera 2,4.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al ser un modelo de visión supervisado, estas técnicas no aplican del mismo modo.

## Capacidades

- Segmentación de partes de capa a resolución S/4 (96×96) en 6 clases: fondo, relleno, borde interno, borde externo, sombra y resplandor.
- Identificación de fuente entre 296 caras tipográficas de manga, manhwa y manhua en japonés, coreano, chino y latín.
- Clasificación en 19 kernels de estilo amplios (gothic, mincho, maru, antique, pop, gyosho, kaisho, reisho, kointai, horror, pixel, tegaki, brush, comic, serif, sans, display, blackletter, script).
- Predicción del peso tipográfico normalizado en [0, 1] mapeado a peso CSS (weight = 100 + 800·y).
- Clasificación del tipo de relleno: sólido, degradado lineal, degradado radial o hueco.
- Regresión de parámetros de relleno en OKLab (dos paradas de color, orientación, alfa).
- Detección de texto multicolor (palabras enfatizadas con color).
- Recuento de bordes: 0, 1 (borde interno) o 2 (borde interno y externo doble).
- Regresión de parámetros de borde interno y externo (grosor en em, colores, orientación, alfa).
- Detección y parametrización de sombra proyectada (desplazamiento, desenfoque, color, alfa).
- Detección y parametrización de resplandor exterior (radio, color, alfa).
- Mapa de desmezcla espacial (unmix_oklab) para agrupar spans multicolor por carácter.
- Inferencia multi-tile automática para banners y efectos de sonido alargados.

## Casos de uso

- Rotulación automática en traducción de manga: el modelo lee el estilo tipográfico original (fuente, peso, relleno, bordes, sombra) y permite reproducir el lettering en el idioma destino con la misma apariencia visual, integrándose en Urakatsu o Koharu.
- Reconstrucción de efectos de sonido (SFX): para textos alargados y estilizados, el stitching de 3 vistas y la segmentación de capas permiten reconstruir degradados, bordes dobles y resplandores que un OCR convencional no captura.
- Catalogación y búsqueda de fuentes en archivos de cómic: la clasificación de 296 fuentes y 19 kernels permite indexar páginas por estilo tipográfico y facilitar búsquedas o estudios de tipografía.
- Preprocesado para pipelines de OCR: la máscara de glifo y la segmentación de relleno y bordes mejoran la separación texto/fondo antes de pasar un OCR, útil en digitalización de manhua y manhwa.
- Herramientas de autor para editores de cómic: sugerencia automática de estilo (fuente, peso, color) al crear nuevos rótulos a partir de una referencia existente.
- Análisis de estilo por editorial o autor: agregando predicciones de kernel y fuente sobre un corpus se pueden caracterizar las convenciones tipográficas de una publicación.
- Detección de texto multicolor y énfasis: identificación de palabras resaltadas por color para preservar la intención editorial en la traducción.

## Benchmarks y rendimiento

Resultados de validación en el paso 15.000 (NVIDIA L4), según la model card:

| Metrica | Valor |
|---|---|
| Layer Part IoU (fill / stroke1 / stroke2) | 85,0 % |
| Fill Kind Accuracy (validación) | 94,8 % |
| Stroke Count Accuracy (validación) | 99,5 % |
| 4-Way Fill Kind Accuracy (200 recortes no vistos) | 94,0 % |
| Stroke Count Accuracy (0/1/2 bordes) | 97,5 % |
| 19-Class Style Kernel Accuracy | 83,5 % |
| Drop Shadow Detection Accuracy | 97,5 % |
| Outer Glow Detection Accuracy | 99,0 % |
| Multi-Color Rich-Text Span Detection Accuracy | 92,5 % |
| Fill Opacity (alpha) MAE | 0,049 |
| Stroke RGB MAE (bordes sólidos opacos) | 8,7 / 255 |

La evaluación en vivo se realizó con StyleNetLetteringProvider sobre 200 recortes sintéticos no vistos de manga, manhwa y manhua, incluyendo máscaras con huecos tipo RF-DETR, máscaras de bbox holgadas, máscaras vacías, compresión WebP/JPEG y tiras multi-tile.

## Requisitos de hardware

- VRAM estimada: muy baja; con 32,2 M de parámetros y 61,6 MB de pesos, la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; la model card cita validación en NVIDIA L4, pero el tamaño permite ejecución en RTX 3060, RTX 4060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas actuales y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: integración nativa en Urakatsu (Python/Skia) y Koharu (Rust con candle y vello); al ser safetensors, puede cargarse con candle, PyTorch o cualquier runtime compatible con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. Se trata de un modelo muy específico (análisis tipográfico de lettering de cómic) sin alternativas públicas identificadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Koharu StyleNet v2 | 32,2 M | no aplica (visión) | Apache 2.0 | Hugging Face (Karrot/urakatsu-styler) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto ni razona; no debe confundirse con un modelo de lenguaje.
- El rendimiento se ha medido sobre recortes sintéticos; el comportamiento en escaneos reales de baja calidad, rotaciones severas o tipografías fuera de las 296 clases puede degradarse.
- La clasificación de estilo alcanza un 83,5 % en 19 clases, por lo que aproximadamente una de cada seis predicciones de kernel puede ser incorrecta.
- La identificación de fuente está limitada a las 296 caras del catálogo; fuentes nuevas o poco comunes caerán fuera de distribución.
- Los idiomas cubiertos son ja, ko, zh y en; no hay evidencia de soporte para otras escrituras.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en colores, sombras o bordes cuando la máscara de glifo de entrada es deficiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de las fuentes referenciadas en fonts.json si se redistribuyen.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Karrot/urakatsu-styler
- Urakatsu (GitHub): https://github.com/karrot0/Urakatsu
- Koharu (GitHub): https://github.com/koharu-rs/koharu
