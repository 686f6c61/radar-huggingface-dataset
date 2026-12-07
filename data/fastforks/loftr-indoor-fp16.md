# fastforks/loftr-indoor-fp16

## Resumen

LoFTR (Local Feature TRansformer) es una red neuronal para la correspondencia de características locales entre pares de imágenes, es decir, para el *matching* denso de puntos clave sin necesidad de detectores previos. El modelo original fue desarrollado por el grupo ZJU3DV y distribuido en Hugging Face bajo el espacio `kornia/loftr`. Esta variante concreta, `fastforks/loftr-indoor-fp16`, es una conversión a float16 del checkpoint `loftr_indoor_ds_new.ckpt` (variante entrenada para escenas de interior), publicada por el mantenedor de fastforks sin reentrenamiento alguno.

El interés de esta ficha es acotado: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un módulo de visión por computador de 46,4 MB en float32 que aquí queda reducido a 23,2 MB en float16. Su relevancia radica en la eficiencia de despliegue: permite cargar el matcher en memoria de GPU con la mitad de huella y ejecutarlo en float16 sobre CUDA manteniendo, según la verificación del autor, salidas idénticas a las del original.

La conversión es selectiva: 84 de los 194 tensores en coma flotante pasan a float16, mientras que estadísticas de normalización, embeddings de posición y token, tensores 0-d/1-d y matrices sensibles a la precisión permanecen en float32. Los nombres de claves, las formas y los tensores enteros no se modifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoFTR (Local Feature TRansformer), red de matching denso de caracteristicas |
| Parametros totales | no disponible (checkpoint de 23,2 MB en fp16; 46,4 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (84 de 194 tensores flotantes); resto en float32 |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero plano `loftr-indoor-fp16.safetensors`) |

## Arquitectura y entrenamiento

LoFTR es un transformer de matching de características que sustituye el pipeline clasico de deteccion-descripcion-matching por un mecanismo de atencion densa entre los mapas de características de dos imagenes. La variante `loftr_indoor_ds_new` esta entrenada especificamente para escenas de interior, donde la textura es mas homogenea y las condiciones de iluminacion mas controladas que en exterior.

Esta publicacion no aporta informacion sobre el entrenamiento original: no se detallan el numero de tokens (no aplica), la composicion del dataset ni si hubo tecnicas de refinamiento como RLHF (no aplica en vision). Lo unico documentado es el proceso de conversion: lectura del checkpoint torch pickle con `torch.load(weights_only=True)`, aplanado a safetensors float32 con `flatten_checkpoint.py` y conversion determinista a float16 con `convert_fp16.py` (commit `066db78e8` de fastforks). No hay reentrenamiento ni ajuste fino.

## Capacidades

- Correspondencia densa de puntos clave entre pares de imagenes (matching de caracteristicas locales).
- Estimacion de homografias y matrices fundamentales a partir de correspondencias.
- Reconstruccion 3D y estructura-from-motion como modulo de matching.
- SLAM visual y odometria visual.
- Registracion de imagenes y alineamiento.
- Especializado en escenas de interior (variante `indoor_ds_new`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modulo de vision puro.

## Casos de uso

- Reconstruccion 3D y structure-from-motion: el matcher proporciona correspondencias densas entre vistas para alimentar un pipeline de triangulacion; su variante indoor lo hace adecuado para escaneos de interiores.
- SLAM visual: integrado como modulo de matching entre frames consecutivos o en cierre de bucle, con huella de 23,2 MB que reduce la presion de memoria en el dispositivo.
- Registracion de imagenes medicas o de inspeccion: alineamiento de pares de imagenes con texturas homogeneas, donde los detectores clasicos fallan.
- Realidad aumentada: seguimiento de puntos entre frames de camara en interiores para anclaje de contenido virtual.
- Fotogrametria de interiores: generacion de nubes de puntos a partir de secuencias de fotos de una habitacion.
- Despliegue en GPU de consumo: la version fp16 permite ejecutar el matcher en tarjetas con poca VRAM (por ejemplo, RTX 5060 Ti, usada en la verificacion) manteniendo la precision del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MNN, ScanNet, HPatches) en la informacion disponible. La unica verificacion documentada es la comparacion de salidas contra la referencia almacenada del modelo original:

| Modo | Este fichero: error medio / maximo | Original: error medio / maximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | keypoints: 0,001271 / 0,006775 (limite 0,0025 / 0,02) | keypoints: 0,001271 / 0,006775 (limite 0,0025 / 0,02) | identica | PASS |
| kernels | keypoints: 0,001659 / 0,009562 (limite 0,0025 / 0,02) | keypoints: 0,001659 / 0,009562 (limite 0,0025 / 0,02) | identica | PASS |

La verificacion se realizo el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que todos los tensores que el runner mantiene son byte-identicos en modo portable y kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint (23,2 MB de pesos); el consumo real depende de la resolucion de las imagenes de entrada y de los mapas de atencion intermedios.
- GPU recomendadas: cualquier GPU CUDA con soporte float16; la verificacion se hizo en RTX 5060 Ti. Para lotes grandes o resoluciones altas, A100 o H100 aportan margen.
- Cabe en cualquier GPU de consumo moderna con soporte fp16 (RTX 20xx en adelante, GTX 16xx con limitaciones de fp16).
- Opciones de despliegue: fastforks (carga automatica del fichero fp16 en CUDA), o safetensors estandar con `load_state_dict` que castea a float16 los tensores flotantes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/loftr-indoor-fp16 | 23,2 MB (fp16) | no aplica | Apache-2.0 | Hugging Face |
| kornia/loftr (original) | 46,4 MB (fp32) | no aplica | Apache-2.0 | Hugging Face |
| SuperPoint + SuperGlue | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modulo de vision, no un modelo de lenguaje: no genera texto ni soporta conversacion.
- La variante `indoor_ds_new` esta entrenada para interiores; su rendimiento en exteriores puede degradarse.
- La conversion a float16 es selectiva pero no exenta de riesgo: el autor conserva en float32 los tensores sensibles, aunque no se documentan pruebas fuera de la golden test del propio repositorio.
- No hay datos de sesgo, alucinacion ni limitaciones de idioma aplicables (no es un modelo linguistico).
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original permanecen con los autores de LoFTR; la conversion es de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El autor declara no estar afiliado a los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/loftr-indoor-fp16
- Modelo base: https://huggingface.co/kornia/loftr
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio original LoFTR: https://github.com/zju3dv/LoFTR
- Licencia upstream: https://github.com/zju3dv/LoFTR/blob/HEAD/LICENSE
