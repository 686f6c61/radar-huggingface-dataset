# naegae/KSRRangPhoto-Real-ESRGAN-LiteRT

## Resumen

KSRRangPhoto-Real-ESRGAN-LiteRT es una conversión a LiteRT (formato `.tflite`) de los pesos oficiales de Real-ESRGAN x4plus, publicada por el usuario naegae. El modelo realiza superresolución de imagen con un factor 4x: recibe tiles RGB en formato NHWC de forma `[1, 96, 96, 3]` normalizados en el rango `[0, 1]` y devuelve `[1, 384, 384, 3]`. El objetivo es facilitar la integración de Real-ESRGAN en aplicaciones Android mediante LiteRT.

El artefacto es un único fichero `realesrgan-x4plus-litert.tflite` de 33.627.212 bytes (aproximadamente 32,1 MiB), con los pesos almacenados en FP16 y entradas/salidas expuestas en FP32. La model card indica que KSRRangPhoto emplea tiles solapados y puede reducir cada tile 4x para construir una imagen 2x. La licencia declarada es BSD-3-Clause, heredada de los proyectos upstream Real-ESRGAN y Real-ESRGAN ncnn Vulkan.

Su relevancia es de nicho: no se trata de un modelo nuevo, sino de un empaquetado de inferencia móvil de un superresolutor ampliamente conocido. No se han publicado datos de benchmarks, idiomas soportados ni métricas de rendimiento en la información disponible, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de superresolucion de imagen de tipo GAN (Real-ESRGAN x4plus, basada en RRDBNet); grafo LiteRT/TFLite |
| Parametros totales | no disponible (tamaño del fichero de pesos: 33.627.212 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica) |
| Tipos de cuantizacion | Pesos en FP16, entradas y salidas en FP32; no se documentan notas de cuantizacion INT8 ni INT4 |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | LiteRT / TensorFlow Lite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es una conversión a LiteRT del superresolutor oficial Real-ESRGAN x4plus, tal y como aparece en el paquete de pesos `realesrgan-ncnn-vulkan-20220424-ubuntu.zip`. El grafo trabaja por tiles: la entrada es un tensor `float` RGB en NHWC de forma `[1, 96, 96, 3]` normalizado a `[0, 1]`, y la salida es un tensor de forma `[1, 384, 384, 3]`, lo que corresponde a un factor exacto de ampliación 4x por tile. Los pesos se almacenan en FP16 mientras que las entradas y salidas se exponen en FP32.

El autor no documenta el procedimiento de conversión, el método de fusión de operaciones ni el detalle de los datos de entrenamiento, ya que los pesos proceden de los repositorios upstream Real-ESRGAN y Real-ESRGAN ncnn Vulkan. No se indica el número de tokens ni de imágenes de entrenamiento, la composición del dataset ni si hubo etapas de decodificación especulativa o atención lineal (no aplicables a este tipo de modelo). Sí se describe el uso previsto en producción: procesar la imagen por tiles solapados y, opcionalmente, reducir cada tile 4x para generar una imagen 2x.

## Capacidades

- Superresolución de imagen con factor 4x por tile (`[1, 96, 96, 3]` -> `[1, 384, 384, 3]`).
- Procesado por tiles solapados, lo que permite reconstruir imágenes de mayor resolución que el tamaño fijo de entrada del grafo.
- Reconstrucción de una imagen 2x mediante reducción de cada tile 4x, según la model card.
- Pensado para pilas de inferencia LiteRT, especialmente en Android.
- La model card no documenta soporte de tool calling, agentes, texto, razonamiento, matemáticas, visión general (clasificación, detección) ni audio.
- No se declaran capacidades multilingües ni modo de razonamiento; el modelo no procesa lenguaje.

## Casos de uso

- Mejora de fotos antiguas en aplicaciones móviles: insertar el fichero `.tflite` en una app Android y ejecutar el grafo tile a tile para ampliar fotografías de baja resolución, con un factor 4x por tile y fusión por solapamiento.
- Aumento de precisión de miniaturas y capturas en apps de galería o redes sociales: usar el modelo en un pipeline de LiteRT para regenerar detalle perdido tras reescalado o compresión.
- Restauración de escaneos de documentos o fotografías en dispositivos de borde: la conversión a LiteRT permite ejecutar la inferencia en hardware móvil sin enviar la imagen fuera del dispositivo.
- Preparación de imágenes para impresión pequeña o vista previa en apps de edición: aplicar el modelo antes de un reescalado posterior para conservar bordes y texturas.
- Anonimización reversible de calidad de imagen en prototipos de captura: el pipeline de tiles permite trabajar con resoluciones superiores a la ventana fija del grafo.
- Integración en apps de videollamada o retransmisión estática de fotogramas de baja resolución: procesar fotogramas 96x96 a 384x384 antes de la composición en pantalla, siempre que la latencia medida sea aceptable.
- Evaluación de pipelines de LiteRT en Android: el artifact sirve para pruebas de integración de superresolución con el run-time de Google antes de adoptar el modelo completo de Real-ESRGAN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del artifact: 33.627.212 bytes (aproximadamente 32,1 MiB) en un único `.tflite`; cabe en memoria de prácticamente cualquier dispositivo móvil moderno.
- VRAM/RAM estimada para inferencia: no disponible en la documentación; como referencia, la huella depende del runtime LiteRT y del número de tiles simultáneos, no de un conjunto conocido de capas cuantificadas.
- GPU recomendadas: no se especifican en la documentación. El formato LiteRT permite despliegue en Android con delegados de GPU, NNAPI o CPU; no hay datos concluyentes para A100, H100, RTX 4090 u otras tarjetas.
- Cabe en GPU de consumo: no hay datos de VRAM publicados; por el tamaño del fichero (unos 32 MiB de pesos en FP16) no debería suponer una restricción de memoria en tarjetas de consumo, aunque este dato no está confirmado por el autor.
- Opciones de despliegue: fichero LiteRT (`realesrgan-x4plus-litert.tflite`) consumido por LiteRT en Android; no se documentan conversiones a vLLM, llama.cpp, Ollama, TGI ni a formatos GGUF.
- Latencia y throughput: no disponibles. El autor no publica tiempos por tile ni número de FPS en ningún hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Factor de escala | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| KSRRangPhoto-Real-ESRGAN-LiteRT | no disponible; fichero de 33.627.212 bytes | 4x por tile (también 2x vía reducción) | LiteRT `.tflite` | BSD-3-Clause | Hugging Face (naegae) | Conversión móvil de Real-ESRGAN x4plus; sin benchmarks publicados |
| Real-ESRGAN x4plus (original) | no disponible en la información | 4x | Pesos PyTorch y ncnn | BSD-3-Clause (según la card upstream) | GitHub xinntao/Real-ESRGAN | Modelo de referencia del que parte esta conversión; requiere runtime de escritorio |
| Real-ESRGAN ncnn Vulkan | no disponible en la información | 4x | ncnn (paquete precompilado) | BSD-3-Clause (según la card upstream) | GitHub xinntao/Real-ESRGAN-ncnn-vulkan | Implementación Vulkan para escritorio; origen de los pesos convertidos |
| Alternativas de superresolución móvil | no disponible | — | TFLite/LiteRT | no disponible | varios autores | No se han aportado datos comparativos en la búsqueda disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, pero los modelos de superresolución entrenados con datos web pueden amplificar artefactos y patrones presentes en el dataset original de Real-ESRGAN.
- Riesgo de alucinación en el sentido de generación de detalle no presente en la imagen: el modelo reconstruye texturas, caras y texto con alta probabilidad de inventar elementos, lo que puede ser crítico en pruebas forenses, médicas o documentales.
- El grafo tiene una entrada fija de `[1, 96, 96, 3]`; no admite otras resoluciones sin procesar en tiles. Los bordes entre tiles pueden producir costuras si el solapamiento no se gestiona correctamente.
- Normalización obligatoria a `[0, 1]` en FP32 con entradas RGB en NHWC: cualquier preprocesado distinto degrada el resultado.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin reclamación de endoso; no se han facilitado los avisos de licencia upstream en el repo, por lo que conviene verificarlos antes de su redistribución.
- No hay resultados de benchmarks ni latencias publicadas, por lo que la idoneidad en tiempo real debe validarse empíricamente en el hardware objetivo.
- Sin datos de idiomas soportados ni de contexto, porque el modelo no procesa texto.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente o poco difundido, sin evidencia agregada de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naegae/KSRRangPhoto-Real-ESRGAN-LiteRT
- Repositorio Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Repositorio Real-ESRGAN ncnn Vulkan: https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan
- Paquete de pesos de origen (v0.2.5.0): https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip
