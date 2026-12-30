# heftysearch/hefty-search-models

## Resumen

Hefty Search models es un paquete de modelos en formato Core ML publicado por heftysearch (la app Hefty Search para macOS) que agrupa nueve componentes de terceros convertidos a Apple Core ML. No es un modelo entrenado por el autor: son pesos de modelos ya publicados (SigLino, SigLIP 2, Snowflake Arctic Embed, WeMM, Whisper small, AuraFace y tres modelos PaddleOCR/PP-DocLayout) transformados de formato, precision numerica y formas de entrada para ejecutarse en el Neural Engine, la GPU y la CPU de Apple Silicon.

El conjunto cubre las piezas de un buscador local multimodal: codificacion de imagen (SigLino 70M y SigLIP 2 So400M), codificacion de texto para busqueda (Arctic Embed M v1.5), codificacion de video (WeMM-Embedding-Omni-0.9B), transcripcion de audio (Whisper small), reconocimiento facial (AuraFace v1), deteccion y reconocimiento de texto en imagen (PP-OCRv6) y analisis de maquetacion de documentos (PP-DocLayoutV3).

Su relevancia es de despliegue, no de investigacion: demuestra como empaquetar un pipeline de recuperacion multimodal completo en Core ML con pesos de 8 y 16 bits, verificacion SHA-256 de cada fichero en la app y un repositorio de 2,9 GB. La ficha se limita a lo que la model card declara; no hay datos de benchmarks, tokenizador ni metricas publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos heterogeneos convertidos a Core ML: vision-transformer (SigLino 70M, SigLIP 2 So400M), encoder de texto (Arctic Embed M v1.5), modelo multimodal de video (WeMM-Embedding-Omni-0.9B), encoder-decoder de audio (Whisper small), modelo facial (AuraFace v1) y red de OCR/maquetacion (PP-OCRv6, PP-DocLayoutV3) |
| Parametros totales | No disponible en la model card; el repo ocupa 2,9 GB. Los modelos de origen incluyen 70M (SigLino) y 0,9B (WeMM), entre otros |
| Parametros activos | No disponible |
| Longitud de contexto | Ventanas fijas de 64 a 512 tokens en `text_embedder` (Arctic Embed M v1.5). El resto: no disponible |
| Tipos de cuantizacion | 16 bits en coma flotante (siglino_image_encoder, text_embedder, whisper, ocr_det, ocr_rec) y 8 bits (`photo_text_encoder`, `video_body`); precision no especificada para `auraface` y `doc_layout` |
| Idiomas soportados | No disponibles de forma explicita. Whisper small y los modelos OCR de PaddlePaddle admiten varios idiomas segun sus model cards de origen |
| Licencia | Apache 2.0 (con fichero adicional `LICENSE-WeMM-Embedding-Omni.txt`) |
| Formato de pesos | Core ML (`.mlpackage`/`.mlmodel`), biblioteca `coreml`; ficheros de tokenizador y tabla de vocabulario en texto plano para WeMM |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El autor declara explicitamente que ninguno de los pesos fue entrenado ni ajustado por heftysearch; la conversion unicamente cambio el formato de fichero, la precision numerica y las formas de entrada/salida. Cada componente conserva la arquitectura de su modelo de origen y solo expone las entradas y salidas que la app necesita.

Componentes y transformaciones segun la model card: `siglino_image_encoder` y `siglino_image_encoder_gpu` derivan de tiiuae/siglino-70M (TII) en coma flotante de 16 bits, con disposicion especifica para Neural Engine, GPU y CPU; SigLino no tiene codificador de texto propio, por lo que se usa el de SigLIP 2 So400M (`photo_text_encoder`, 8 bits) con el que comparte espacio. `text_embedder` deriva de snowflake-arctic-embed-m-v1.5 con ventanas fijas de 64 a 512 tokens. `video_eye`, `video_body` y `VideoModel` derivan de WeMM-Embedding-Omni-0.9B (Tencent), dividido en dos partes y con pesos de 8 bits; la model card advierte de que `video_body` esta empaquetado de una forma que solo la app descomprime. `whisper_encoder` y `whisper_decoder` proceden de openai/whisper-small en 16 bits. `auraface` procedural de fal/AuraFace-v1 (`glintr100.onnx`). `ocr_det` y `ocr_rec` de PP-OCRv6 medium (deteccion y reconocimiento) y `doc_layout` de PP-DocLayoutV3, ambos de PaddlePaddle. No hay datos de numero de tokens de entrenamiento, composicion de dataset, RLHF ni DPO.

## Capacidades

- Generacion y serializacion de embeddings de texto con ventanas de 64 a 512 tokens (Arctic Embed M v1.5).
- Codificacion de imagenes a representaciones compartidas con el codificador de texto de SigLIP 2 So400M (recuperacion texto-imagen).
- Codificacion de video mediante un modelo multimodal omni de 0,9B (WeMM-Embedding-Omni-0.9B).
- Transcripcion de voz a texto con Whisper small (encoder y decoder separados).
- Deteccion, reconocimiento de texto y analisis de maquetacion en imagenes y paginas de documento (PP-OCRv6 y PP-DocLayoutV3).
- Extraccion de representaciones faciales (AuraFace v1).
- Ejecucion local en macOS sobre Apple Silicon con aceleracion por Neural Engine, GPU o CPU segun la variante.
- Soporte de tool calling / function calling: no disponible (el paquete no incluye componentes de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles de forma explicita; heredadas de los modelos de origen (Whisper y PP-OCR).

## Casos de uso

- Busqueda local de fotos por descripcion textual en un Mac: emparejar el embedding de la consulta (Arctic Embed) con el de cada imagen (SigLino + codificador de texto de SigLIP 2) sin enviar datos a la nube.
- Transcripcion de reuniones o notas de voz offline: usar `whisper_encoder` y `whisper_decoder` para pasar audio a texto en el dispositivo, con el coste de un modelo small (~244M parametros en el original).
- Indexacion de PDF escaneados: aplicar `doc_layout` para segmentar la pagina (titulos, parrafos, tablas) y `ocr_det` + `ocr_rec` para extraer el texto con coordenadas antes de generar embebidos.
- Busqueda semantica sobre corpus de texto propio: usar `text_embedder` con ventanas de hasta 512 tokens para construir y consultar un indice vectorial local con Arctic Embed M v1.5.
- Recuperacion de fotogramas relevantes en una biblioteca de video: codificar clips con `video_eye` y `video_body` (WeMM) y buscar clips por consulta textual o por imagen de referencia.
- Agrupacion y verificacion de identidades en albums familiares: usar `auraface` para generar embeddings faciales y agrupar caras dentro del espacio local, sin salida a red.
- Verificacion de integridad y reproducibilidad de despliegues: la app comprueba cada fichero por SHA-256 antes de usarlo, lo que permite auditar exactamente que pesos se cargan en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, WER, precision de OCR ni comparativas numericas con otros modelos.

## Requisitos de hardware

- Plataforma objetivo: macOS sobre Apple Silicon (tags `macos`, `apple-silicon`); ejecucion en Neural Engine, GPU o CPU segun variante (`siglino_image_encoder` frente a `siglino_image_encoder_gpu`).
- Tamano en disco: 2,9 GB para el repositorio completo; el paquete carga los ficheros una sola vez y los verifica por SHA-256.
- VRAM/memoria unificada estimada: no disponible en la informacion proporcionada. Como referencia por tamano de pesos, el componente mayor es el basado en WeMM-Embedding-Omni-0.9B (empaquetado en 8 bits) seguido de SigLIP 2 So400M (empaquetado en 8 bits).
- GPU recomendadas: no disponible; no se documentan fuerzas especificas de chip (M1/M2/M3/M4) en la informacion disponible.
- Opciones de despliegue: Core ML como unico formato soportado en este repositorio; no se publican variantes GGUF, ONNX ni safetensors. Para Safari/UIKit adicional existen los originales en formato nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hefty Search models (este paquete) | No disponible (repo de 2,9 GB, agregado) | 64-512 tokens en el encoder de texto | Apache 2.0 | Core ML | Pack de conversion para macOS; entradas y salidas recortadas a las de la app |
| SigLino 70M (TII) | 70M | No disponible | Apache 2.0 | Safetensors | Imagen unicamente, sin codificador de texto propio |
| SigLIP 2 So400M | No disponible | No disponible | Apache 2.0 | Safetensors | Pares imagen-texto en 8 bits dentro del pack |
| Whisper small | 244M | Fragmentos de audio de 30 s | Apache 2.0 | Safetensors / Core ML | En este pack, encoder y decoder separados en 16 bits |
| Arctic Embed M v1.5 | No disponible | Ventanas de 64 a 512 tokens en el pack | Apache 2.0 | Core ML | Encoder de texto para recuperacion |

## Limitaciones y advertencias

- El paquete no incluye ningun modelo generativo de lenguaje; no puede responder preguntas ni ejecutar agentes. Como mucho produce embeddings, transcripciones y datos de OCR/maquetacion.
- Las entradas y salidas estan recortadas a las que la app consume: no sirve como sustitucion generica de los originales. `video_body` esta empaquetado en un formato propietario que solo la app sabe descomprimir.
- Las longitudes de contexto son cortas (ventanas de 64 a 512 tokens en el codificador de texto) y el encoder de imagen usa formas fijas para la app.
- La cuantizacion de 8 bits en `photo_text_encoder` y `video_body` puede introducir perdidas de precision frente a los originales en safetensors/bf16; no se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion en el componente de transcripcion (Whisper small) y de errores de reconocimiento en OCR con imagenes de baja resolucion o inclinadas.
- Los modelos subyacentes incluyen reconocimiento facial (`auraface`), que es un tratamiento de datos biometricos: la app lo ejecuta localmente, pero su uso en produccion requiere atencion al RGPD y a las leyes autonomicas/nacionales aplicables en Espana.
- La model card declara que los fabricantes de los modelos originales no patrocinan ni respaldan a heftysearch.
- No se publican idiomas ni estimaciones de memoria/latencia; antes de integrarlo en produccion conviene medir throughput real en el chip objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heftysearch/hefty-search-models
- Sitio del proyecto: https://heftysearch.app
- Contacto: contact@heftysearch.app
- Modelo base SigLino-70M: https://huggingface.co/tiiuae/siglino-70M
- Modelo base SigLIP 2 So400M: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Modelo base Arctic Embed M v1.5: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5
- Modelo base WeMM-Embedding-Omni-0.9B: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Modelo base Whisper small: https://huggingface.co/openai/whisper-small
- Modelo base AuraFace v1: https://huggingface.co/fal/AuraFace-v1
- Modelo base PP-OCRv6 medium det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_safetensors
- Modelo base PP-OCRv6 medium rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Modelo base PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
