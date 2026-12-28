# neavo/LGTextMask-20261228

## Resumen

LGTextMask-20261228 es un modelo ligero de segmentación de texto para imágenes, desarrollado por el usuario neavo y publicado en Hugging Face. Con 7,617 millones de parámetros (7,2 M en el codificador y 0,41 M en el decodificador), está diseñado específicamente para el flujo de traducción de manga, cómics, CG de doujinshi, webtoons y UI de videojuegos. Su función principal es generar, a partir de una imagen y un cuadro delimitador de detección de texto upstream, tres mapas de probabilidad por píxel: máscara completa de borrado, núcleo de texto limpio y trazo principal sólido.

El modelo emplea una arquitectura convolucional pura basada en MobileNetV4-Conv-Medium como codificador de cinco etapas, con agregación de contexto global LightPPM a 1/32, una derivación de detalle Detail-Skip a 1/1, un decodificador equilibrado y una cabeza dual desacoplada DualHeadUp1. Esta separación permite modelar de forma independiente la dilatación del borrado para cerrar huecos y la contracción mutuamente excluyente entre núcleo y trazo. Se distribuye en dos formatos: pesos nativos de PyTorch en safetensors (29,38 MB) y un ONNX FP32 de tamaño dinámico para despliegue en CPU (28,98 MB).

Su relevancia radica en que sustituye la combinación tradicional de máscara binaria más heurísticas de extracción de color por una salida ortogonal de tres canales en una sola pasada, lo que permite a los sistemas downstream tanto limpiar el texto de forma limpia como extraer con precisión el color del texto y del trazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura: MobileNetV4-Conv-Medium (codificador de 5 etapas) + LightPPM 1/32 + Detail-Skip 1/1 + decodificador equilibrado + DualHeadUp1 |
| Parametros totales | 7.617M (codificador 7.203M + decodificador 0.413M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada `[1, 4, H, W]` con H y W múltiplos de 32) |
| Tipos de cuantizacion | no disponible (pesos FP32 en safetensors y ONNX FP32) |
| Idiomas soportados | zh, ja, en, ko |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) y ONNX (opset 17, FP32, tamaño dinámico) |

## Arquitectura y entrenamiento

El modelo es una red convolucional pura sin mecanismos de atención. El codificador es un MobileNetV4-Conv-Medium de cinco etapas que extrae características multiescala. Sobre la etapa más profunda se aplica un LightPPM a 1/32 para agregar contexto global. Una derivación de detalle Detail-Skip a 1/1 preserva información de alta frecuencia, necesaria para trazos de 1 px. El decodificador equilibrado fusiona ambas ramas y termina en una cabeza dual desacoplada DualHeadUp1 que produce los tres canales de salida de forma independiente. La entrada es un tensor `float32 [1, 4, H, W]`: los tres primeros canales son RGB normalizado en `[0.0, 1.0]` y el cuarto es una máscara binaria de indicación de cuadro de detección `{0.0, 1.0}`. La salida es `float32 [1, 3, H, W]` con valores en `[0.0, 1.0]`.

El entrenamiento se realizó en dos fases con promediado EMA de pesos al final y calibración multiescala de BatchNorm. Los datos combinan 2.249 imágenes de fondo limpio sin texto con síntesis online exacta de los tres canales, más 5.500 páginas de manga real que cubren chino simplificado y tradicional, cómic comercial a color y onomatopeyas dibujadas a mano. Los escenarios cubiertos incluyen texto blanco con trazo de color, texto blanco sobre fondo claro con borde negro, texto oscuro con trazo blanco grueso, títulos gigantes huecos con borde negro grueso, doble trazo estilo sándwich japonés, tramas de impresión sobre texto, bocadillos con picos, onomatopeyas de pincel, furigana densa y UI de juego con texto gris de baja interacción, degradados metálicos, biseles 3D y trazos finos de 1 px sobre PNG transparente.

## Capacidades

- Segmentación de texto en tres canales ortogonales en una sola pasada: `erase` (máscara completa de borrado con cierre de huecos de hasta 192 px), `core` (núcleo de texto limpio sin bordes antialias) y `stroke` (trazo principal sólido visible).
- Generación de máscara de borrado lista para modelos de inpainting como LaMa, con umbral recomendado de 0,42 y dilatación ligera de 1–2 px.
- Extracción de color de texto y de trazo con umbrales de confianza diferenciados (≥ 0,72 / 0,55 / 0,35 para texto; ≥ 0,55 para trazo con diferencia de color ΔE ≥ 24).
- Manejo de texto multilingüe en chino, japonés, inglés y coreano, incluyendo furigana y onomatopeyas.
- Soporte de escenarios de cómic a color, manga en blanco y negro, webtoon, CG y UI de videojuegos.
- Procesamiento de imágenes con canal alfa mediante composición previa sobre fondo gris de contraste (20 para texto claro, 240 para texto oscuro).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Traducción automática de manga y cómic: el modelo recibe cada recorte de texto detectado por un OCR upstream y devuelve la máscara de borrado que se envía a LaMa para reconstruir el fondo, mientras los canales `core` y `stroke` permiten reestilizar el texto traducido con el mismo color y trazo que el original.
- Limpieza de UI de videojuegos para localización: con trazos de 1 px y texto de baja interacción, el modelo logra un S_IoU de 0,6362 con cero falsos positivos en el dominio de UI de juego, lo que permite regenerar la interfaz en otro idioma sin artefactos.
- Recoloreado de onomatopeyas y SFX en manga: el canal `stroke` separa el trazo sólido del núcleo, de modo que un pipeline posterior puede sustituir el color del borde sin tocar el relleno, útil en páginas con onomatopeyas de pincel y tramas de impresión.
- Extracción de paleta tipográfica para sistemas de diseño: los colores de texto y trazo extraídos con ΔE mediano de 0,00 sirven para construir plantillas de estilo reproducibles en proyectos de localización.
- Preprocesado para OCR en escenas complejas: la máscara `core` aísla el núcleo de texto del ruido de fondo, mejorando la tasa de acierto de motores OCR en páginas con tramas, degradados o biseles 3D.
- Generación de datasets sintéticos de segmentación: el pipeline de síntesis online con 2.249 fondos limpios permite entrenar modelos derivados con anotaciones exactas de tres canales.
- Integración en pipelines de webtoon y cómic vertical: el modelo admite entradas de hasta 1280 px de lado con presupuesto de 768×768 píxeles, adecuado para tiras largas con texto vertical.

## Benchmarks y rendimiento

Evaluación end-to-end sobre 180 imágenes con verdad precisa y 449 grupos de texto independientes, usando `lama-manga` como modelo de inpainting:

| Dominio | Borrado LPIPS (techo Oracle) | ΔE núcleo (mediana / p90) | Detección trazo Rec / FPR | ΔE trazo (mediana / p90) |
|---|---|---|---|---|
| Cómic / CG a color (48 img) | 0,0465 (0,0410) | 0,00 / 0,81 | 94,0 % / 0,0 % | 0,00 / 0,00 |
| Manga blanco y negro (48 img) | 0,0312 (0,0250) | 0,00 / 0,00 | 85,3 % / 1,5 % | 0,00 / 0,00 |
| UI de juego fiel (36 img) | 0,0439 (0,0367) | 0,00 / 0,00 | 78,4 % / 0,0 % | 0,00 / 0,67 |
| UI de juego con efectos fuertes (48 img) | 0,0430 (0,0370) | 0,00 / 1,38 | 91,1 % / 7,8 % | 0,00 / 1,32 |

Resumen agregado de los cuatro dominios: E_IoU de borrado 0,8397; C_IoU de núcleo 0,8089 (ΔE mediana 0,00, p90 0,46); S_IoU de trazo 0,6947 con F1 0,9312 (Rec 89,0 %, FPR 2,26 %, ΔE mediana 0,00). En 25 páginas reales en blanco y negro, la saturación p99 tras el borrado es de 1,0 (sin puntos de color espurios). En 56 páginas reales en blanco y negro, la tasa de falsos positivos de trazo en bocadillos blancos es de 3,8 % (21/559). En 107 páginas de prueba ciega, la inversión de polaridad en CG a color se reduce a 0 casos.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: configuración recomendada con `intra_op_num_threads=4`, `allow_spinning=0` y `set_denormal_as_zero=1`; el modelo está optimizado para ejecución pura en CPU.
- VRAM estimada: al ser un modelo de 7,6 M de parámetros en FP32, el peso ronda los 29 MB; en GPU el consumo es inferior a 1 GB incluyendo activaciones para entradas de 768×768.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM sirve; se puede ejecutar en RTX 3060, RTX 4090, A100, H100 sin limitaciones de memoria.
- Cabe en GPU de consumo y en CPU de portátil sin acelerador; el modo ONNX CPU es la ruta de despliegue principal.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se publican cifras concretas; el autor indica que el modo ONNX CPU ofrece inferencia rápida con presupuesto de 768×768 píxeles y lado máximo de 1280 px.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo de salida | Contexto de uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGTextMask-20261228 | 7,6 M | Tres canales (borrado, núcleo, trazo) | Manga, cómic, UI de juego, multilingüe zh/ja/en/ko | no disponible | Hugging Face, safetensors y ONNX |
| Modelos de segmentación de texto genéricos (p. ej. detectores de texto tipo DBNet) | variable | Máscara binaria de texto | Detección de texto en escenas | variable | no disponible |
| Modelos de inpainting como LaMa | decenas de millones | Imagen reconstruida | Reparación de fondo tras borrado | variable | no disponible |

La diferencia clave de LGTextMask-20261228 frente a los detectores de texto binarios es que no detecta texto por sí mismo, sino que refina una indicación upstream y produce tres canales ortogonales que separan borrado, núcleo y trazo. Frente a LaMa, no reconstruye el fondo, sino que genera la máscara que LaMa consume. No se dispone de comparativas cuantitativas publicadas con otros modelos de segmentación de texto en manga.

## Limitaciones y advertencias

- Depende de una indicación upstream: el cuarto canal requiere un cuadro delimitador de texto o un polígono manual; no funciona como detector de texto de página completa sin indicación.
- No realiza inpainting: solo genera mapas de probabilidad; la reconstrucción del fondo tras el borrado debe hacerse con un modelo como LaMa o con relleno de color plano.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que debe consultarse al autor antes de integrarlo en productos.
- Imágenes con canal alfa: requiere componer previamente sobre fondo gris de contraste (20 para texto claro, 240 para texto oscuro) para evitar degradación de la segmentación.
- Resolución: la entrada debe tener dimensiones múltiplos de 32; el autor recomienda limitar a 768×768 píxeles de presupuesto y 1280 px de lado máximo, lo que puede perder detalle en páginas de muy alta resolución.
- Riesgo de falsos positivos de trazo en UI de juego con efectos fuertes: la tasa de falsos positivos alcanza el 7,8 % en ese dominio.
- Idiomas: el entrenamiento cubre zh, ja, en y ko; no hay evidencia de soporte para otros alfabetos.
- Sesgos: no se documentan análisis de sesgo demográfico ni de dominio; el modelo está especializado en ilustración y UI, no en fotografía natural.

## Enlaces

- Hugging Face: https://huggingface.co/neavo/LGTextMask-20261228
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
