# dennny123/Unlimited-SVG-mlx-8bit

## Resumen

Unlimited-SVG es un modelo vision-language desarrollado por el equipo ERNIE Multimodal de Baidu que convierte cualquier imagen en un SVG estructurado y editable. La versión aquí descrita es una conversión a MLX realizada por el usuario dennny123, pensada para ejecutarse en Apple Silicon, con cuantización de 8 bits afín y un peso en disco de aproximadamente 3,7 GB. El modelo emplea la arquitectura DeepSeek-OCR con un esquema de mezcla de expertos (MoE) de aproximadamente 0,5 mil millones de parámetros activos, y el checkpoint safetensors declara 3.336.106.240 parámetros totales.

Su relevancia práctica radica en que permite vectorizar imágenes en local sobre hardware de consumo: el autor reporta unos 125 tokens por segundo y un pico de memoria de aproximadamente 5,0 GB en un Mac mini M4 con 16 GB de RAM. Esto lo convierte en una alternativa viable para pipelines de diseño, documentación técnica o accesibilidad que necesiten convertir diagramas, gráficos o fotografías en gráficos vectoriales sin depender de servicios en la nube.

La ficha se centra en la conversión MLX de 8 bits, no en el modelo original de Baidu, del que se toman como referencia la arquitectura y el pipeline de inferencia descritos en la model card del autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-OCR (vision-language con mezcla de expertos, MoE) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | ~0,5B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (versión MLX); el modelo base admite bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño DeepSeek-OCR, un modelo vision-language con mezcla de expertos en el que solo una fracción reducida de parámetros (alrededor de 0,5 mil millones) se activa por token, lo que explica que un checkpoint de 3,3 mil millones de parámetros totales pueda ejecutarse con un consumo de memoria moderado. El pipeline de inferencia incluye un codificador SAM (Segment Anything Model) para el procesamiento visual, seguido de la generación autoregresiva del SVG. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión MLX introduce una innovación técnica relevante para el despliegue en Apple Silicon: el script `sam_chunked_attention.py` calcula la atención global del codificador SAM en fragmentos de consulta (query chunks). En imágenes de 2048 píxeles, el código estándar de mlx-vlm construye una matriz de sesgo de aproximadamente 16k×16k por cabeza, lo que agota la memoria en equipos de 16 GB; la versión fragmentada produce resultados idénticos con un consumo controlado. La conversión se realizó con mlx-vlm 0.8.1.

## Capacidades

- Generación de SVG a partir de imágenes: convierte diagramas, gráficos de barras, ilustraciones y fotografías en gráficos vectoriales editables.
- Comprensión de imagen y texto: pipeline `image-text-to-text`, con prompt `<image> SVG:`.
- Salida estructurada: el bloque `…` se extrae y se escribe directamente como archivo.
- Decodificación configurable: decodificación voraz (`--temperature 0`) para diagramas y temperaturas de 0,5 a 0,8 para fotografías.
- Procesamiento de imágenes a 2048×2048 píxeles sobre un lienzo gris, sin mosaico (no tiling).
- Ejecución local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües específicas.

## Casos de uso

- Vectorización de diagramas técnicos: a partir de capturas de diagramas de flujo o esquemas de arquitectura, el modelo genera un SVG editable que puede incorporarse a documentación o wikis internas, con decodificación voraz para maximizar la fidelidad estructural.
- Conversión de gráficos estadísticos: gráficos de barras y de líneas se transforman en SVG escalable, útil para informes y presentaciones que requieren resolución independiente del tamaño.
- Accesibilidad y documentación: la conversión de imágenes rasterizadas en SVG facilita la ampliación sin pérdida y la edición posterior de etiquetas y textos para lectores de pantalla.
- Diseño y prototipado: ilustraciones y dibujos (por ejemplo, personajes o iconos) se redibujan como vectores que el diseñador puede retocar en Inkscape o Illustrator, usando temperaturas de 0,5 a 0,8.
- Digitalización de material impreso escaneado: logotipos, sellos o esquemas en papel se convierten en vectores reutilizables sin necesidad de software de trazado manual.
- Procesamiento local y privado: al ejecutarse en un Mac con MLX y un pico de unos 5 GB de memoria, permite tratar imágenes sensibles sin enviarlas a servicios externos.
- Automatización por lotes en macOS: integración en scripts que procesen carpetas de imágenes y generen SVG de forma desatendida, aprovechando el rendimiento de aproximadamente 125 tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de rendimiento en inferencia: aproximadamente 125 tokens por segundo y un pico de memoria de aproximadamente 5,0 GB en un Mac mini M4 con 16 GB de RAM, con una salida descrita como casi idéntica a bf16 a la mitad de tamaño.

## Requisitos de hardware

- Memoria: aproximadamente 5,0 GB de pico en inferencia con la cuantización de 8 bits; el repositorio ocupa 3,9 GB.
- Hardware validado: Mac mini M4 con 16 GB de memoria unificada.
- Cabe en equipos de consumo Apple Silicon con 16 GB o más; no se documenta su ejecución en GPU NVIDIA ni en CPU x86.
- Despliegue: MLX mediante `mlx-vlm` (versión 0.8.1 para la conversión), con el script `infer_mlx.py` y el módulo `sam_chunked_attention.py`.
- También es posible invocar `mlx_vlm.generate` directamente con `image_size=2048, base_size=2048, cropping=False, inference_mode=False`.
- Throughput medido: aproximadamente 125 tokens por segundo en el hardware citado; no se dispone de datos de latencia por imagen.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dennny123/Unlimited-SVG-mlx-8bit | 3,34B totales, ~0,5B activos | no disponible | MIT | Hugging Face, MLX | Conversión 8-bit para Apple Silicon |
| baidu/Unlimited-SVG | no disponible | no disponible | MIT | Hugging Face | Modelo base original en bf16 |
| Alternativas de vectorización de imágenes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de información sobre modelos comparables de la misma categoría (conversión imagen a SVG) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado por Baidu, puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación: la generación de SVG es autoregresiva y puede producir geometrías, textos o colores inexistentes en la imagen original, especialmente con temperaturas superiores a 0.
- La fidelidad depende del prompt y de la temperatura; se recomienda decodificación voraz para diagramas y valores de 0,5 a 0,8 solo para fotografías.
- El procesamiento a 2048×2048 sin mosaico puede degradar detalles finos en imágenes de muy alta resolución.
- No se documentan los idiomas soportados; el comportamiento con texto no latino en las imágenes es desconocido.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base baidu/Unlimited-SVG.
- El script estándar de mlx-vlm agota la memoria a 2048 píxeles en equipos de 16 GB; es necesario usar `sam_chunked_attention.py`.
- Solo se ha validado en Apple Silicon con MLX; no hay garantías de funcionamiento en otras plataformas.
- No se dispone de información sobre la longitud de contexto ni sobre el comportamiento en conversaciones multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Ejemplos de entrada (Wikimedia Commons):
  - https://commons.wikimedia.org/wiki/File:Consensus-flowchart.png
  - https://commons.wikimedia.org/wiki/File:Barchart_real_life_example.png
  - https://commons.wikimedia.org/wiki/File:Wheelchair_user_cartoon.png
  - https://commons.wikimedia.org/wiki/File:Cat03.jpg
