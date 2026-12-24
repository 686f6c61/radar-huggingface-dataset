# mlboydaisuke/SAM2.1-Hiera-Tiny-Image-Encoder-LiteRT

## Resumen
SAM2.1-Hiera-Tiny-Image-Encoder-LiteRT es una conversión del encoder de imágenes de SAM 2.1 Hiera-Tiny (Meta AI) a formato LiteRT/TFLite, optimizada para ejecutarse íntegramente en la GPU de dispositivos móviles mediante la API `CompiledModel` y el delegado `LITERT_CL`. La publica `mlboydaisuke` con licencia Apache-2.0 y un tamaño de repositorio de 0,1 GB.

Se trata de la parte más costosa de la ruta de imagen de Segment Anything 2: transforma una imagen RGB de 1024x1024 en una pirámide de características multiescala (tres mapas FPN de 256, 128 y 64 canales) que después consultan un prompt encoder pequeño y un mask decoder por cada clic o caja. El modelo resultante ocupa 80 MB en FP16 y reside por completo en la GPU del dispositivo, sin operaciones de reserva en CPU.

Su relevancia radica en que demuestra que el backbone Hiera-Tiny de SAM 2.1 puede reescribirse para eliminar los operadores prohibidos por el delegado GPU y mantener una fidelidad numérica casi exacta en las capas de alta resolución, lo que abre la segmentación interactiva y promptable sin conexión en móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera-Tiny (ViT jerarquico con atencion por ventana y global) + cuello FPN, convertido a LiteRT/TFLite |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada `[1, 3, 1024, 1024]` NCHW float32 normalizada con ImageNet) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`); el checkpoint base es `facebook/sam2.1-hiera-tiny` |

## Arquitectura y entrenamiento
El encoder sigue la arquitectura Hiera de SAM 2, un ViT jerárquico que alterna atención por ventanas locales con atención global en las etapas más profundas, rematado por un cuello FPN que produce tres niveles de características de 256 canales y resoluciones 256x256, 128x128 y 64x64. La conversión a LiteRT reescribe el grafo para que sea GPU-clean: sustituye las operaciones de 4 dimensiones o más por secuencias de `reshape`/`transpose` de como máximo 4 dimensiones, descompone la proyección QKV fusionada de `Sam2MultiScaleAttention` en consultas, claves y valores separados, ejecuta la atención como SDPA batcheada 3D para eliminar los `BROADCAST_TO` en bloques de ventana, fija como buffer el embedding posicional interpolado y elimina las codificaciones senoidales constantes del cuello FPN. El resultado son 862 de 862 nodos reemplazados por el delegado `LITERT_CL` en una única partición.

No se ha realizado ningún entrenamiento nuevo: es un cambio de formato fiel a los pesos del checkpoint público `facebook/sam2.1-hiera-tiny`. Según la model card, SAM 2 se entrenó originalmente con SA-1B (imágenes con licencia) y SA-V (vídeos con licencia) mediante anotación de máscaras con el modelo en el bucle. Los datos originales no están cuantificados. En cuanto a fidelidad, las capas superficiales coinciden con la referencia CPU (coseno 0,99998 en FPN-0 y 0,99994 en FPN-1), mientras que la capa más profunda (FPN-2, 64x64) presenta una deriva mayor (coseno 0,99253) atribuida a que la GPU móvil calcula la atención global de esa etapa en FP16 estricto, mientras que la CPU promociona a FP32.

## Capacidades
- Extracción de características visuales multiescala para segmentación promptable en la ruta de imagen de SAM 2.
- Generación de tres mapas FPN (256x256, 128x128 y 64x64) a partir de una imagen de 1024x1024 normalizada con la media y desviación estándar de ImageNet, en orden de canales RGB y formato NCHW.
- Ejecución íntegra en la GPU móvil mediante LiteRT `CompiledModel` con `Accelerator.GPU`; no requiere conexión de red.
- Diseñada para encadenarse con un prompt encoder y un mask decoder (pequeños) que consultan las características por clic o caja; no incluye el decodificador.
- Compatible con flujos de segmentación interactiva y por puntos, dado que respeta el esquema de características que espera el resto del pipeline SAM 2.
- Ejecución con latencia reducida al estar todo el grafo en GPU y sin operaciones prohibidas del delegado.
- Sin capacidades de texto, tool calling, multilingüe ni thinking; no se aplican.

## Casos de uso
- Segmentación interactiva en móvil: el encoder produce las características multiescala con las que un prompt encoder y un mask decoder devuelven una máscara por cada clic o caja del usuario; el modelo es adecuado porque conserva la calidad de las capas de alta resolución (coseno 0,99998 en FPN-0) que determinan los bordes de la máscara.
- Edición fotográfica sin conexión: selección de objetos o retoque mediante clics en una app de galería; encaja por su huella de 80 MB y su residencia total en GPU, que permiten ejecutar la segmentación con la red desactivada.
- Catalogación de productos: segmentación de artículos en fotos de tienda para recortar, medir o generar miniaturas automáticamente; el modelo es apropiado porque entrega mapas de características reutilizables en varios niveles de resolución.
- Asistencia en accesibilidad: resaltado de elementos seleccionados por voz o gesto en una pantalla de móvil; los 1024x1024 de entrada y la pirámide completa permiten distinguir objetos pequeños frente a fondos complejos.
- Procesamiento por lotes en el dispositivo: extracción de características de varias imágenes en paralelo para aplicaciones de clasificación o recuperación visual ligera; la ausencia de dependencias de servidor reduce la latencia y los costes de nube.
- Automatización de flujos de revisión de imágenes en campo (inspección, documentación de activos): la ejecución local sin conexión evita enviar fotos a un servidor y permite cumplir con políticas de privacidad de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la conversión frente a la referencia en CPU:

| Salida | Coseno |
|---|---|
| FPN-0 `256x256` (alta resolución, detalle de máscara) | 0,99998 |
| FPN-1 `128x128` | 0,99994 |
| FPN-2 `64x64` (embedding de imagen grueso) | 0,99253 |

## Requisitos de hardware
- El encoder FP16 ocupa 80 MB, por lo que cabe holgadamente en la memoria de dispositivos móviles como el Pixel 8a citado en la model card.
- Hardware de referencia: Pixel 8a con el delegado GPU de LiteRT (`Accelerator.GPU`, `LITERT_CL`); los 862 nodos del grafo se ejecutan en una única partición sin operaciones de reserva en CPU.
- No está pensado para GPU de escritorio ni para servidores; se distribuye en el formato LiteRT/TFLite para ejecución en móvil.
- Opciones de despliegue: API `CompiledModel` de LiteRT en Android, cargando `sam2_tiny_image_encoder_fp16.tflite` desde los assets con `CompiledModel.Options(Accelerator.GPU)`; no se ofrecen variantes GGUF ni despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder visual en TFLite.
- Latencia y throughput: no disponibles; la model card no publica tiempos de inferencia.
- Debe respetarse el preprocesado exacto: redimensionar a 1024x1024 con interpolación bilineal, dividir por 255 y normalizar con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]` en RGB y NCHW.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Entrada y salida | Licencia | Notas |
|---|---|---|---|---|
| `mlboydaisuke/SAM2.1-Hiera-Tiny-Image-Encoder-LiteRT` | LiteRT/TFLite, FP16, 80 MB | 1024x1024 RGB; 3 mapas FPN de 256 canales | Apache-2.0 | Solo encoder, convertido para GPU móvil con delegado `LITERT_CL` |
| `facebook/sam2.1-hiera-tiny` | Checkpoint de PyTorch (formato no detallado en la información) | Iguales entradas y salidas | Apache-2.0 | Modelo base original de Meta; no optimizado para GPU móvil |
| SAM 2.1 (tamaños superiores) | PyTorch | Iguales entradas y salidas | Apache-2.0 | Mayores que Hiera-Tiny; no hay datos de parámetros ni de rendimiento en la información disponible |

## Limitaciones y advertencias
- Solo se distribuye el encoder de imágenes; para obtener máscaras hace falta el prompt encoder y el mask decoder de SAM 2, que no están incluidos en este repositorio.
- No forma parte de la ruta de vídeo de SAM 2: la model card especifica "SAM 2 image path".
- La capa más profunda FPN-2 (64x64) presenta una deriva numérica mayor en GPU móvil (coseno 0,99253), atribuida al cálculo de la atención global de esa etapa en FP16 estricto; las máscaras dependen sobre todo de FPN-0 y FPN-1, que son casi exactas.
- Requiere correspondencia estricta en el preprocesado (resolución, normalización de ImageNet, orden RGB y NCHW); cualquier desviación degrada las características.
- El modelo fuente se entrenó con datos reales y puede contener incidentalmente personas, caras, vehículos o rótulos; no se ha realizado filtrado de PII ni en el modelo base ni en esta conversión.
- Licencia Apache-2.0 heredada de SAM 2.1; permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se han publicado benchmarks de segmentación ni medidas de latencia sobre este artefacto; cualquier afirmación de rendimiento en producción debe medirse en el dispositivo objetivo.
- El repositorio declara 16 descargas y 0 likes, por lo que el soporte comunitario y la validación externa son limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/SAM2.1-Hiera-Tiny-Image-Encoder-LiteRT
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Repositorio de SAM 2: https://github.com/facebookresearch/sam2
- Artículo de SAM 2: https://arxiv.org/abs/2408.00714
- Peticiones de modelos en el dispositivo: https://github.com/john-rocky/on-device-requests
