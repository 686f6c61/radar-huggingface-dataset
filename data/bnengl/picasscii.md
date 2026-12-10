# BNENGL/picasscii

## Resumen

picasscii es un decodificador neuronal desarrollado por BNENGL que transforma los latentes de un modelo de vídeo Wan 2.1 directamente en las capas necesarias para dibujar una película en ASCII. Sustituye el decodificador VAE convencional del modelo de vídeo: en lugar de predecir píxeles, predice por fotograma un conjunto de capas (tono, líneas de contorno, profundidad, color por celda de carácter, máscara de figura y brillo de fuentes de luz) que después un shader WebGL2 del proyecto Méliès convierte en imagen final con glifos.

El modelo forma parte de Méliès, un sistema de narración visual: el usuario cuenta una historia, un modelo de vídeo la filma y picasscii decodifica cada bloque latente en tiempo real sobre una única GPU de consumo. Tiene 35,7 millones de parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace extremadamente ligero frente a los decodificadores de vídeo habituales.

Es relevante porque demuestra una alternativa práctica al decodificador VAE para vídeo generativo: al separar la apariencia (shader) de la predicción de estructura (red), el aspecto visual puede modificarse sin reentrenar el modelo. La licencia es MIT y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional 3D causal con bloques ConvNeXt y atención espacial |
| Parametros totales | 35.708.273 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa latentes de vídeo; ventana temporal por bloques) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite autocast bfloat16) |
| Idiomas soportados | no disponible (el modelo no procesa texto; el idioma depende del modelo de vídeo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un decodificador convolucional 3D causal de 35,7 millones de parámetros. Consta de doce bloques ConvNeXt a la resolución del latente, con atención espacial después de cada cuarto bloque, seguidos de dos etapas de sobremuestreo de dos bloques 3D cada una. Es causal en el tiempo, de modo que nunca consulta latentes que aún no se han generado, lo que permite decodificación en streaming bloque a bloque con resultado idéntico al procesamiento completo.

El entrenamiento usó los latentes de 2.865 escenas cortas generadas con LongLive (Wan 2.1, 1,3B) a resolución de 52x30 latentes. Las etiquetas objetivo provienen de un pipeline docente: profundidad de Depth Anything V2 Small, clases de escena de UperNet ConvNeXt-Tiny, máscara de figura de BiRefNet, y tono, líneas y brillo mediante procesamiento de imagen. El calendario fue de 10.000 pasos más 3.000 pasos de ajuste fino sobre la máscara de figura de BiRefNet. No se realizaron ablaciones ni ejecuciones múltiples.

Las capas que predice por fotograma a 52x30 latentes son: `dots` (416x240x3, tono, contornos y profundidad), `color` (208x120x3, color por celda de carácter) y `aux` (208x120x2, máscara de figura y brillo de fuentes de luz).

## Capacidades

- Decodificación de latentes de vídeo Wan 2.1 a capas estructuradas para renderizado ASCII.
- Predicción de profundidad por fotograma (mapa de cercanía) integrada en la capa de tono.
- Predicción de líneas de contorno y tono para definir la estructura del dibujo.
- Predicción de color por celda de carácter.
- Segmentación de figura (matte) y detección de brillo de fuentes de luz.
- Decodificación causal en streaming: `stream(z)` sobre bloques consecutivos equivale a una llamada única sobre la película completa.
- Ejecución en tiempo real sobre una GPU de consumo con autocast en bfloat16.
- No soporta tool calling, agentes ni razonamiento multi-paso; no procesa texto ni audio.
- El aspecto visual final (glifos, color, puesta en escena, profundidad) lo aplica un shader WebGL2 externo, modificable sin reentrenar.

## Casos de uso

- Generación de películas ASCII a partir de historias narradas: el usuario describe una escena, un modelo de vídeo Wan 2.1 genera los latentes y picasscii los decodifica en capas que el escenario Méliès renderiza como animación en caracteres. Adecuado por su decodificación causal en streaming.
- Visualización artística en tiempo real: al ejecutarse en una sola GPU de consumo con 35,7M de parámetros, permite instalaciones interactivas o demos en vivo donde el aspecto se ajusta mediante shader sin reentrenar.
- Prototipado de pipelines de vídeo generativo: sirve como decodificador alternativo al VAE para experimentar con representaciones intermedias (profundidad, matte, brillo) en lugar de píxeles.
- Investigación en decodificación latente: su diseño causal y su separación entre red y shader lo hacen útil para estudiar cómo distintas representaciones estructuradas afectan la percepción del vídeo generado.
- Segmentación y matte de figura en vídeo generado: la capa `aux` proporciona máscaras de figura y mapas de brillo que pueden reutilizarse en composición o posproducción.
- Educación y divulgación sobre modelos generativos: el proyecto Méliès y su showcase permiten mostrar de forma tangible cómo un modelo de vídeo representa el mundo en latentes y cómo se traducen a una estética concreta.
- Integración en herramientas creativas: mediante la API `PicassciiDecoder.from_pretrained` y `to_frames()`, puede incorporarse en aplicaciones Python que necesiten capas de vídeo en formato uint8 para su posterior renderizado.

## Benchmarks y rendimiento

Resultados sobre 60 escenas reservadas, comparados contra el pipeline docente:

| Metrica | Valor |
|---|---|
| Tone L1 | 0,028 |
| Depth L1 | 0,104 |
| Line IoU | 0,34 |
| Figure matte IoU | 0,84 |
| Glow IoU | 0,64 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,7M de parámetros en bfloat16 el peso ronda los 70 MB, por lo que la VRAM vendrá dominada por los latentes de entrada y las activaciones intermedias.
- GPU recomendadas: una GPU de consumo con soporte de bfloat16 y suficiente memoria para los latentes de vídeo; el autor afirma ejecución en tiempo real en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, según la model card.
- Opciones de despliegue: paquete Python del repositorio Méliès (`pip install git+https://github.com/Benedikts-stuff/Melies`), con `PicassciiDecoder.from_pretrained` y ejecución en CUDA con autocast bfloat16.
- Latencia y throughput: no se publican cifras concretas; el autor indica decodificación en tiempo real y streaming bloque a bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picasscii (BNENGL) | 35,7M | no aplica (vídeo por bloques) | Decodificación de latentes Wan 2.1 a capas ASCII | MIT | Hugging Face |
| Decodificador VAE de Wan 2.1 | no disponible | no aplica | Decodificación de latentes a píxeles | depende del checkpoint Wan 2.1 | Hugging Face |
| Depth Anything V2 Small | no disponible | no aplica | Estimación de profundidad | no disponible | Hugging Face |
| BiRefNet | no disponible | no aplica | Segmentación de figura | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre picasscii y estos modelos en la información proporcionada. Los tres últimos se citan como componentes del pipeline docente, no como alternativas directas de decodificación ASCII.

## Limitaciones y advertencias

- Entrenado únicamente a 52x30 latentes y sobre las imágenes de LongLive, mayoritariamente de estilo anime; otros checkpoints de Wan 2.1 comparten espacio latente pero no fueron probados.
- En material real (no generado), la máscara de figura es menos estable que en las escenas reservadas y puede marcar un elemento de escenografía junto a una figura pequeña; el escenario la suaviza temporalmente.
- Una sola ejecución de entrenamiento y sin ablaciones, lo que limita la confianza en la robustez de los hiperparámetros.
- Riesgo de alucinación estructural: al predecir capas a partir de latentes, puede generar contornos, profundidad o mattes inconsistentes con el contenido real de la escena.
- Sesgos heredados del dataset de LongLive y de los modelos docentes (Depth Anything V2, UperNet, BiRefNet); no se documentan sesgos específicos.
- Licencia MIT para el modelo, pero los modelos usados para generar y etiquetar los datos de entrenamiento tienen sus propias licencias, que deben revisarse para uso comercial.
- No procesa texto ni audio; el idioma y el contenido narrativo dependen del modelo de vídeo y del sistema Méliès.
- El aspecto visual final depende de un shader externo del repositorio Méliès; cambios en ese shader alteran el resultado sin tocar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BNENGL/picasscii
- Repositorio Méliès: https://github.com/Benedikts-stuff/Melies
- Página de showcase: https://melies-orcin.vercel.app
- LongLive (generación de latentes de entrenamiento): https://github.com/NVlabs/LongLive
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- UperNet ConvNeXt-Tiny: https://huggingface.co/openmmlab/upernet-convnext-tiny
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
