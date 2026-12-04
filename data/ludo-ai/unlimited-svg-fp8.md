# ludo-ai/Unlimited-SVG-FP8

## Resumen

Unlimited-SVG-FP8 es una cuantización en fp8 de los expertos enrutados del modelo `baidu/Unlimited-SVG`, desarrollada por ludo-ai. El modelo base, obra del equipo ERNIE de Baidu bajo licencia MIT, resuelve una tarea muy concreta: recibe una imagen y genera un SVG vectorial que la reproduce. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 3.340 millones de parámetros totales, de los cuales la mayor parte del cómputo recae en 64 expertos por capa distribuidos en 11 capas.

La aportación de esta versión es puramente de eficiencia: los 2.112 lineales de expertos enrutados (capas 1 a 11) se almacenan en `float8_e4m3fn` con una escala fp32 por fila de salida, mientras que el resto de componentes (encoder de visión SAM + CLIP, atención, expertos compartidos, router, embeddings y `lm_head`) permanece en bf16 byte a byte. El resultado es un checkpoint de 4,26 GB frente a los 6,67 GB del original, con una pérdida de calidad medida muy contenida.

Es relevante para quienes necesiten ejecutar vectorización imagen-a-SVG en hardware con VRAM limitada: el modelo fp8 cabe con comodidad en una RTX 4090 y mantiene velocidades de decodificación de 234-284 tok/s, con un acuerdo top-1 del 97% respecto al bf16. La contrapartida es que el checkpoint no carga con `trust_remote_code` y requiere una reimplementación específica de los nombres de tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con encoder de visión SAM + CLIP |
| Parametros totales | 3.337.666.816 |
| Parametros activos | no disponible (64 expertos enrutados por capa, 11 capas) |
| Longitud de contexto | no disponible (la receta de inferencia usa hasta 30.000 tokens de decodificación) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) en expertos enrutados; bf16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con un encoder de visión compuesto por SAM y CLIP, un proyector y una pila de 11 capas con 64 expertos enrutados más expertos compartidos y una primera capa densa. La reimplementación de ludo-ai agrupa los expertos por capa en dos tensores apilados: `layers.N.mlp.experts.gu` (gate y up concatenados, forma `[64, 1792, 1280]`) y `.dn` (down, forma `[64, 1280, 896]`), ambos en `float8_e4m3fn` con escalas fp32 por fila en `.gu_s` y `.dn_s`. La cuantización es weight-only: las activaciones se mantienen en bf16. Se excluye la convolución de parches de CLIP, que el modelo nunca ejecuta.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Baidu y no se detallan en la información proporcionada. La innovación técnica destacable de esta versión es la cuantización selectiva de expertos con escalas por fila y el hecho de que el checkpoint se construyó a partir del archivo upstream con sha256 `50b172bc0f6537cb5c941f3fd0e449e0a96758f2dafde79d42799c648f818cdc`. La receta de inferencia es la oficial: transparencia aplanada sobre blanco, padding bicúbico a una vista de 2048 x 2048 sobre gris (127, 127, 127), prompt `<image> SVG:` y decodificación greedy.

## Capacidades

- Generación de SVG vectorial a partir de una imagen de entrada (image-text-to-text).
- Vectorización de ilustraciones, iconos, logotipos, elementos de interfaz y arte de personajes.
- Reproducción de detalles finos como etiquetas de botones y marcas denominativas (wordmark), aunque con pérdidas ocasionales.
- Manejo de transparencias mediante aplanado sobre fondo blanco.
- Decodificación greedy con cierre autónomo de la etiqueta `` en 7 de 7 casos de prueba.
- Capacidad de generar respuestas de hasta 30.000 tokens.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de arte de videojuegos: el modelo convierte iconos de pociones, botones, anillos de interfaz y personajes en SVG editable, lo que permite a los equipos de arte reutilizar y escalar assets sin pérdida de resolución. Su ventana de decodificación de hasta 30.000 tokens es adecuada para ilustraciones con muchos trazados.
- Generación de logotipos vectoriales: a partir de un boceto rasterizado, el modelo produce un SVG con marcas denominativas, útil para flujos de diseño que necesitan entregables escalables. Conviene revisar manualmente el wordmark, ya que en las pruebas ambos modelos perdieron parte de él.
- Automatización de pipelines de diseño gráfico: integrado en una herramienta que recibe imágenes de entrada y devuelve SVG listos para Figma o Illustrator, reduciendo el trabajo manual de trazado.
- Digitalización de material escaneado: conversión de ilustraciones planas o dibujos de personajes a vectores para impresión a gran formato, aprovechando que el fp8 mantiene la calidad de render con un error RGB medio de 32,3 sobre 255.
- Prototipado rápido en estudio: con 6,0 GB de memoria GPU pico en una RTX 4090, un equipo pequeño puede desplegar el modelo en local para iterar sobre conceptos visuales sin depender de servicios en la nube.
- Extracción de elementos de interfaz: a partir de capturas de pantalla, generar SVG de botones, anillos y controles para reconstruir interfaces en código, con la ventaja de que el modelo conserva etiquetas de botón que el bf16 perdió en las pruebas.
- Docencia e investigación en vectorización: servir como referencia reproducible de cuantización fp8 selectiva en modelos MoE, con métricas publicadas de acuerdo top-1 y KL frente al bf16.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 4090 sobre un conjunto de 7 imágenes de arte de videojuego, con decodificación greedy y un máximo de 30.000 tokens:

| Metrica | bf16 | Unlimited-SVG-FP8 |
|---|---:|---:|
| Pesos en GPU | 6,2 GB | 4,0 GB |
| Memoria GPU pico (incluye KV cache de 30k tokens) | 8,3 GB | 6,0 GB |
| Velocidad de decodificación (batch 1, CUDA graph) | 280-320 tok/s | 234-284 tok/s |
| Respuestas que cierran su propio `` | 6/7 | 7/7 |
| Error RGB medio del render frente a la entrada (0-255) | 38,3 | 32,3 |

Acuerdo con bf16 mediante teacher forcing sobre las propias respuestas del bf16 (30.600 posiciones, hasta 8.192 por imagen):

| Metrica | Valor |
|---|---|
| KL media por imagen | 0,0026-0,0108 (≈0,0074 global) |
| Acuerdo top-1 por imagen | 94,3-99,4% (≈97% global) |

Como referencia, la reimplementación bf16 frente al código remoto de Baidu coincide en el 98% de los tokens top-1 (primeros 200 tokens de una imagen, teacher forcing), y todas las discrepancias fueron empates exactos separados por un paso bf16. En respuestas libres, ambos modelos divergen en los primeros 30-120 tokens, como ocurre entre dos implementaciones bf16; visualmente los renders son de calidad equivalente, sin que ninguno sea consistentemente mejor.

## Requisitos de hardware

- VRAM estimada: 4,0 GB solo para pesos; 6,0 GB de pico incluyendo KV cache de 30.000 tokens.
- GPU recomendadas: RTX 4090 (medido por el autor); cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para la receta completa.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en modelos con 8 GB o más.
- Opciones de despliegue: no es compatible con `trust_remote_code` ni con el código remoto upstream; requiere la reimplementación `models/image/unlimited_svg.py` del ai-server de Ludo. No se ha verificado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 234-284 tok/s en decodificación batch 1 con CUDA graph en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-FP8 (este) | 3.337.666.816 | no disponible | MIT | Hugging Face | 4,26 GB, requiere reimplementación propia |
| baidu/Unlimited-SVG (bf16) | no disponible | no disponible | MIT | Hugging Face | 6,67 GB, carga con código remoto |
| Otros modelos de vectorización imagen-a-SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no carga con `trust_remote_code`: los nombres de tensor siguen una reimplementación propia y exigen un cargador específico (`models/image/unlimited_svg.py` del ai-server de Ludo). Esto limita su uso en ecosistemas estándar.
- En respuestas libres, el fp8 y el bf16 divergen en los primeros 30-120 tokens; las salidas no son idénticas token a token, aunque la calidad visual sea equivalente.
- Se observaron fallos de fidelidad en detalles textuales: ambos modelos perdieron parte del wordmark de un logotipo en las pruebas; el bf16 perdió además la etiqueta de un botón que el fp8 conservó.
- El bf16 original entró en bucle en una imagen de dragón pixel-art; el fp8 no lo hizo en ese conjunto, pero el riesgo de bucles en decodificación greedy persiste en general.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- La licencia es MIT, igual que el modelo base, por lo que el uso comercial está permitido; el archivo `LICENSE` es el del modelo base.
- El modelo está especializado exclusivamente en vectorización imagen-a-SVG; no debe esperarse de él generación de texto general, razonamiento ni tool calling.
- La receta de inferencia exige un preprocesado concreto (aplanado sobre blanco, padding bicúbico a 2048 x 2048 sobre gris y prompt `<image> SVG:`); desviarse de ella puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ludo-ai/Unlimited-SVG-FP8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Commit del modelo base referenciado: `b639846504cd82058351bd2db65da17c4a848b6c`
