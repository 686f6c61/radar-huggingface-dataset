# MichaaAI/yamusic-cover-depth-litert

## Resumen

YaMusicRS cover segmentation models for LiteRT es un paquete de dos modelos de segmentación de imagen convertidos a formato LiteRT/TFLite para su ejecución en Android. Lo desarrolla el usuario MichaaAI y combina dos modelos entrenados de forma independiente: Lucida v7, que predice el canal alfa de primer plano suave (image matting), y Manga Text Mask Glyph, que segmenta los píxeles correspondientes a letras y puntuación. Ambos generan máscaras de 256 × 256 píxeles.

El modelo resuelve un problema concreto dentro de una aplicación musical: separar el sujeto principal de una portada de álbum y aislar el texto superpuesto, presumiblemente para generar efectos de profundidad o animaciones de portada. La relevancia de esta ficha es limitada para el público general de IA: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de despliegue móvil derivado de dos modelos de visión preexistentes.

La información disponible es escasa: no se publican parámetros, contexto, idiomas ni benchmarks más allá de una medición de latencia en un Pixel 9 Pro. Se distribuye en dos builds (CPU/GPU y TPU Google Tensor G4) con un tamaño de repositorio de 2.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Lucida v7 y Manga Text Mask Glyph, construidos con DINOv3) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible (builds LiteRT/TFLite; entrada float32 RGB) |
| Idiomas soportados | No disponible |
| Licencia | MIT and DINOv3 (licencia compuesta; ver LICENSES.md) |
| Formato de pesos | LiteRT/TFLite (ZIP con grafos compilados y manifiestos de etapa para Tensor G4) |

## Arquitectura y entrenamiento

El paquete agrupa dos redes independientes. Lucida predice alfa de primer plano suave; Manga Text Mask Glyph predice píxeles de letras y puntuación. Ambas producen máscaras de 256 × 256. Los modelos portables aceptan entradas RGB float32 en orden NHWC: Lucida requiere normalización con media y desviación estándar de ImageNet tras escalar a [0, 1], mientras que el modelo de texto normaliza internamente a partir de RGB en [0, 1].

La build para Tensor G4 incluye manifiestos de etapa y grafos LiteRT compilados. El decodificador de Lucida muestrea en orden espacial-mayor y divide una convolución de 3 × 3 en dos grupos de canales antes de sumar y aplicar la activación. Los pesos proceden de Lucida v7 (commit 6cbedc9) y Manga Text Mask Glyph (commit d7991f8), y la construcción emplea DINOv3. No se detallan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, por lo que no están disponibles.

## Capacidades

- Segmentación de primer plano con alfa suave (image matting) mediante Lucida.
- Segmentación de texto y puntuación en imágenes mediante Manga Text Mask Glyph.
- Salida de máscaras a resolución fija de 256 × 256.
- Ejecución en Android sobre CPU, GPU y TPU Google Tensor G4.
- Entrada RGB float32 en NHWC para los modelos portables.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni razonamiento multi-paso.

## Casos de uso

- Generación de portadas animadas en una app musical: usar la máscara alfa de Lucida para separar el sujeto del fondo y aplicar efectos de paralaje o profundidad en Android.
- Eliminación o recolocación de texto en portadas: la máscara de Manga Text Mask Glyph permite aislar letras y puntuación para su sustitución o limpieza sin afectar al resto de la imagen.
- Edición local en dispositivo: al ejecutarse vía LiteRT en CPU/GPU o TPU, permite procesar portadas sin enviar imágenes a un servidor, reduciendo latencia y preservando privacidad.
- Personalización de carátulas en tiempo de reproducción: aplicar recortes o efectos sobre el sujeto principal mientras suena la música, con inferencia en el propio teléfono.
- Preprocesado para pipelines de visión: generar máscaras de primer plano y de texto como entrada para etapas posteriores de composición o análisis.
- Despliegue en dispositivos con Tensor G4: aprovechar la build TPU con manifiestos de etapa para obtener latencias de alrededor de 2,25–2,31 segundos por portada en un Pixel 9 Pro.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de ejecución de las 27 etapas de Lucida en Tensor G4 | 2,25–2,31 s | Pixel 9 Pro, una portada y su volteo horizontal; excluye carga de modelo y lanzamiento de procesos |
| IoU de máscara binaria frente a referencia PyTorch | 99,86–99,89 % | Umbral 0,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete está orientado a ejecución en dispositivo móvil, no a GPU de escritorio.
- GPU recomendadas: no aplica para el despliegue previsto; la build CPU/GPU usa aceleración gráfica móvil y la build específica requiere TPU Google Tensor G4.
- Cabe en consumer GPU: no disponible; el objetivo son SoC Android.
- Opciones de despliegue: LiteRT/TFLite en Android (build CPU/GPU y build Tensor G4 con grafos compilados).
- Latencia y throughput: 2,25–2,31 s para las 27 etapas de Lucida en Pixel 9 Pro con Tensor G4; sin datos de throughput ni de latencia en CPU/GPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de segmentación de portadas empaquetados para LiteRT con doble salida (alfa suave y texto).

## Limitaciones y advertencias

- Resolución de salida fija de 256 × 256, lo que limita el detalle en portadas de alta resolución.
- Solo se documenta la ejecución en Android; no hay soporte declarado para otros entornos.
- La build TPU está ligada a Google Tensor G4; en otros dispositivos debe usarse la build CPU/GPU.
- Licencia compuesta MIT and DINOv3: es necesario revisar LICENSES.md antes de uso comercial, ya que DINOv3 puede imponer condiciones adicionales.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al ser modelos de visión, el riesgo principal es la segmentación incorrecta en imágenes atípicas.
- Sin datos de entrenamiento ni de evaluación más allá de la prueba de latencia e IoU descrita.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/yamusic-cover-depth-litert
- Licencias: https://huggingface.co/MichaaAI/yamusic-cover-depth-litert/blob/main/LICENSES.md
- Modelo base Lucida: https://huggingface.co/egeorcun/lucida
- Pesos Lucida v7 (commit): https://huggingface.co/egeorcun/lucida/tree/6cbedc9722652dc9a3df91dd871f0c4f3334e922
- Modelo base Manga Text Mask Glyph: https://huggingface.co/muscgab/manga-text-mask-birefnet
- Pesos Manga Text Mask Glyph (commit): https://huggingface.co/muscgab/manga-text-mask-birefnet/tree/d7991f8fb9e19cd1984545ebaa4c0bb3e8ef8246
