# mlboydaisuke/SAM2-hiera-tiny-LiteRT

## Resumen

SAM2-hiera-tiny-LiteRT es la conversión a LiteRT (el formato de Google para ejecución en dispositivos, anteriormente conocido como TensorFlow Lite) del modelo SAM 2.1 Hiera-Tiny de Meta, un modelo de segmentación de imágenes y vídeo con prompts en forma de puntos, cajas o máscaras. El autor es mlboydaisuke y el modelo se publica bajo licencia Apache 2.0. Sobre el modelo base (facebook/sam2.1-hiera-tiny) se aplica una cuantización a fp16 y una reescritura numéricamente equivalente de los grafos para que tanto el codificador de imagen como el decodificador de máscaras se ejecuten íntegramente en GPU mediante la API CompiledModel de LiteRT (ML Drift).

El objetivo es llevar la segmentación tipo SAM 2 al entorno móvil sin depender de PyTorch: el codificador se ejecuta una vez por imagen y el decodificador se ejecuta una vez por cada prompt del usuario. El paquete incluye además una ruta de vídeo completa (encode, memory conditioning, decode y memorize por fotograma) con bancos de memoria de 2 y 7 ranuras. La relevancia actual está en que permite segmentación interactiva en tiempo real en un Pixel 8a o en Apple silicon, con salida idéntica bit a bit a la referencia de PyTorch y sin caídas a CPU.

El repositorio ocupa aproximadamente 0,3 GB; el codificador pesa 80 MB y el decodificador 17 MB en fp16. No se declara soporte de idiomas ni ventana de contexto de texto, ya que el modelo es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (vision transformer jerárquico con atención en ventanas) para el codificador; decodificador de máscaras estilo SAM 2 con atención a memoria para vídeo |
| Parametros totales | no disponible (modelo base "hiera-tiny"; pesos en fp16: 80 MB encoder, 17 MB decoder, 26 MB memcond, 18 MB decode, 3 MB memorize) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 1024×1024 (NCHW); máscara de salida 256×256 |
| Tipos de cuantizacion | fp16 (y fp32 en la verificación; cuantización int8 no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (.tflite) más binarios de constantes (.bin) para prompt encoder y proyecciones |

## Arquitectura y entrenamiento

El codificador procede de SAM 2.1 Hiera-Tiny de Meta y se convirtió a LiteRT con tres reescrituras numéricamente idénticas: se hornea el positional embedding en ventana como constante para 1024², se reemplaza la partición en ventana de 6 dimensiones por una operación de 4 dimensiones (split-H, transpose, split-W), y se sustituye el reshape fusionado de qkv en 5 dimensiones por un corte por canales de q, k y v. La razón es que el delegado ML Drift rechaza tensores de más de 4 dimensiones. La salida del codificador se aplana en un único vector de 4 194 304 elementos que concatena image_embed, fpn0 y fpn1.

La ruta de vídeo reescribe la atención RoPE de memory attention en formato batch-first (rango 4), porque con el eje de batch colapsado (rango 3) el delegado de GPU calcula mal el resultado de forma silenciosa. Con esta reescritura los cuatro grafos de vídeo (encode, memcond, decode, memorize) son completamente residentes en GPU. No se dispone de datos sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, más allá de que el modelo deriva del checkpoint publicado de SAM 2.1.

## Capacidades

- Segmentación interactiva por punto (y, según la model card, también por caja o máscara mediante el prompt encoder): devuelve tres máscaras de 256×256 con logits, donde mayor que cero indica primer plano.
- Segmentación de imagen con codificador ejecutado una sola vez y decodificador por cada prompt, adecuado para interfaces de "toca y segmenta".
- Seguimiento de objetos en vídeo con banco de memoria rodante (2 o 7 ranuras), object pointers y máscara condicionada por la memoria del objeto.
- Ejecución completamente en GPU en LiteRT (ML Drift en Android/Mali y Metal en Apple silicon), sin fallback a CPU.
- Inferencia bit a bit exacta frente a PyTorch SAM 2.1 en imagen (correlación 1.0) y con min mask-IoU de 0,9999 sobre un clip de 10 fotogramas en vídeo (bancos de 7 y 2 ranuras).
- No soporta texto, herramientas, function calling, agentes, audio ni modalidades distintas de imagen.

## Casos de uso

- Segmentación interactiva en aplicaciones móviles Android: el usuario toca un punto y el decodificador (<20 MB) produce la máscara en la GPU del dispositivo; el codificador se ejecuta una sola vez por imagen.
- Edición de fotos por recorte interactivo en el dispositivo: la máscara generada permite eliminar fondos o aplicar retoques locales sin subir la imagen a un servidor.
- Seguimiento de objetos en vídeo en directo desde la cámara del móvil: con la ruta de vídeo y un banco de memoria de 2 ranuras se mantiene la máscara del objeto entre fotogramas (~471 ms por fotograma en iPhone 17 Pro).
- Anotación asistida de datasets visuales en campo: el modelo pre-segmenta objetos en dispositivos sin conexión y la salida se exporta como máscara binaria etiquetada.
- Realidad aumentada: la máscara por punto permite superponer información o efectos sobre un objeto concreto capturado por la cámara.
- Automatización de medición o inspección visual en dispositivos de borde: segmentar regiones concretas (por ejemplo, piezas o defectos) seleccionadas por punto en escenarios sin GPU de servidor.
- Verificación en escritorio con Python e Interpreter o CompiledModel para validar los grafos antes de empaquetarlos en la aplicación móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta métricas de fidelidad y rendimiento:

| Metrica | Valor |
|---|---|
| Fidelidad de imagen frente a PyTorch SAM 2.1 | correlación 1.0 (bit-exact) |
| Min mask-IoU en vídeo (clip de 10 fotogramas) | 0,9999 |
| Nodos en GPU (Pixel 8a, Mali) | encode 828/828, memcond 480/480, decode 462/462, memorize 145/145 |
| Cobertura GPU en iPhone 17 Pro (Metal) | todos los grafos en modo fullyGPU |
| Tiempo por fotograma en iPhone 17 Pro | ~471 ms (banco de 2 ranuras), ~751 ms (banco de 7 ranuras) |

## Requisitos de hardware

- Inferencia en dispositivo: los grafos suman aproximadamente 143 MB en fp16 (80 MB encoder + 17 MB decoder + 26 MB memcond + 18 MB decode + 3 MB memorize), reduciéndose a 97 MB en la ruta de imagen si solo se usa el encoder y el decoder.
- GPU compatibles verificadas: Mali (Pixel 8a) y Apple silicon (Metal, iPhone 17 Pro). No se indica compatibilidad con NVIDIA, AMD ni Intel.
- No es un modelo para GPU de centro de datos: la vía de ejecución es LiteRT CompiledModel en móvil; si se necesita correr en escritorio, existen los intérpretes de Python de LiteRT (ai_edge_litert), cuya VRAM no se especifica.
- Latencia de vídeo en iPhone 17 Pro: ~471 ms por fotograma con banco de 2 ranuras y ~751 ms con banco de 7 ranuras (encode + memcond + decode + memorize). En Pixel 8a no se publican tiempos por fotograma, solo la ocupación de nodos en GPU.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Licencia | Plataforma de ejecución | Disponibilidad |
|---|---|---|---|---|---|
| SAM2-hiera-tiny-LiteRT | TFLite/LiteRT (fp16) | "hiera-tiny" (no disponible en número) | Apache 2.0 | GPU móvil vía LiteRT | Hugging Face, 318 descargas |
| facebook/sam2.1-hiera-tiny | PyTorch | "hiera-tiny" (no disponible en número) | Apache 2.0 | CUDA/CPU | Hugging Face y repositorio oficial de Meta |
| SAM 2.1 completo (variantes mayores) | PyTorch | mayor que Hiera-Tiny (no disponible en este fichero) | Apache 2.0 | CUDA/CPU | Repositorio oficial de Meta |

La diferencia clave respecto al modelo base es el formato y el backend: la conversión permite ejecutar en GPU móvil mediante LiteRT, mientras que la referencia de Meta se ejecuta en PyTorch. No se proporcionan comparativas numéricas frente a otras conversiones comparables.

## Limitaciones y advertencias

- Los datos de idiomas y de sesgo no se declaran; al ser un modelo visual, los sesgos dependen de los datos de entrenamiento de SAM 2.1 de Meta, no documentados en esta ficha.
- Riesgo de alucinación en sentido visual: el modelo puede devolver máscaras incorrectas o vacías en objetos pequeños, oclusivos o de bajo contraste; la model card no documenta valores de fallo aparte del IoU en vídeo.
- La ejecución depende de reescrituras de grafos específicas para la GPU (rango máximo 4, RoPE en batch-first). Si se usa un delegado de GPU distinto de ML Drift o Metal, no hay garantía de corrección.
- El rendimiento en dispositivos Mali de gama media no está medido; los únicos datos de latencia son de iPhone 17 Pro.
- Los ficheros de vídeo tienen formas fijas y un banco de memoria limitado (2 o 7 ranuras), de modo que el seguimiento de objetos con largas oclusiones puede degradarse; no se documenta soporte para más ranuras.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de facebook/sam2.1-hiera-tiny, cuya licencia también es Apache 2.0; conviene verificar términos del modelo base antes de redistribuir.
- No se indica si existe soporte para cuantización int8 ni para arquitecturas NPU; las pruebas documentadas son GPU unicamente.

## Enlaces

- https://huggingface.co/mlboydaisuke/SAM2-hiera-tiny-LiteRT
- https://huggingface.co/facebook/sam2.1-hiera-tiny
- https://ai.meta.com/sam2/
