# fastforks/starnet-s3-in1k-fp16

## Resumen

`fastforks/starnet-s3-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/starnet_s3.in1k`, una red neuronal convolucional de la familia StarNet (variante S3, entrenada sobre ImageNet-1k) publicada originalmente por los autores del artículo "Rewrite the Stars" y distribuida a través de la librería `timm`. No es un modelo de lenguaje: es un backbone de visión por computador orientado a clasificación de imágenes.

El modelo no aporta arquitectura ni entrenamiento nuevos: FastForks ha tomado el checkpoint original y lo ha reempaquetado en FP16 sin reentrenamiento, manteniendo en FP32 los vectores y determinados tensores sensibles a la precisión. El resultado reduce el tamaño del fichero de 23,08 MB a 11,56 MB, lo que facilita la descarga y el almacenamiento en despliegues de inferencia CUDA en FP16.

Su relevancia es práctica y acotada: sirve como alternativa ligera al checkpoint original para pipelines de inferencia en FP16, con verificación de equivalencia numérica frente al original en dos modos de ejecución (portable y kernels). No está pensado para uso general fuera del ecosistema FastForks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN StarNet (variante S3), backbone de visión para clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a precisión en FP32 (precisión mixta) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11,56 MB; el original ocupa 23,08 MB) |

## Arquitectura y entrenamiento

StarNet es una arquitectura convolucional que introduce el bloque "star operation", descrito en el artículo "Rewrite the Stars" (ma-xu/Rewrite-the-Stars). La variante S3 corresponde al checkpoint `starnet_s3.in1k` de `timm`, entrenado por los autores originales sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número de parámetros, el presupuesto de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino adicionales.

La conversión realizada por FastForks no implica reentrenamiento: parte del `model.safetensors` original (SHA-256 `7fbdee07ac6b324626b0998361fc194b565529beec8fe61bc0b1039954af0cec`), pliega 37 capas BatchNorm en capas adyacentes mediante la misma aritmética que usa el cargador de inferencia y conserva en FP32 los tensores sensibles a la precisión. El proceso se reproduce con el script `fp16_autokeep.py` del repositorio FastForks (commit `270dd2f67a985fb11bb6f6a06f825529b64bab80`) y produce un fichero con SHA-256 esperado `97014f28f3709d0d02a662db9f10b116c9eb2e80133504842e80038680072acb`.

## Capacidades

- Clasificación de imágenes (backbone entrenado sobre ImageNet-1k).
- Extracción de características visuales para tareas downstream (detección, segmentación, recuperación) mediante transferencia.
- Inferencia en CUDA FP16 con equivalencia numérica verificada frente al checkpoint original en los modos `portable` y `kernels`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: es un modelo exclusivamente visual.
- No incluye modo "thinking", visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificación de imágenes en producción con presupuesto de memoria reducido: al ocupar 11,56 MB en FP16, el checkpoint cabe en cualquier GPU consumer y en dispositivos con almacenamiento limitado, manteniendo equivalencia numérica con el original en CUDA FP16.
- Backbone para transferencia en tareas de visión: se puede congelar o ajustar como extractor de características en pipelines de detección o segmentación, aprovechando que el original está entrenado sobre ImageNet-1k.
- Despliegue en el ecosistema FastForks: el modelo está pensado para que un listado de FastForks lo seleccione automáticamente en nuevas descargas para inferencia CUDA FP16, reduciendo el tiempo de descarga a la mitad.
- Prototipado en equipos con GPU modesta (por ejemplo, RTX 5060 Ti, GPU usada en la validación del autor): el tamaño reducido permite iterar rápidamente sin cuellos de botella de almacenamiento o transferencia.
- Validación de pipelines de cuantización: sirve como caso de referencia para comprobar que el plegado de BatchNorm y la conversión FP16 no alteran las salidas doradas (179 tensores en modo portable, 214 en modo kernels).
- Reproducción de experimentos: el script y los hashes publicados permiten reconstruir el checkpoint de forma determinista, útil para auditorías de reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 179 | 1 |
| kernels | 214 | 2 |

En ambos modos, el original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden idénticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint de 11,56 MB en FP16, el consumo de pesos es mínimo y el grueso de la VRAM dependerá del tamaño del lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA FP16; el autor validó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: cargador FastForks con soporte de metadatos de BatchNorm; para uso general se recomienda el checkpoint original de `timm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/starnet-s3-in1k-fp16 | no disponible | no aplica | equivalencia verificada con el original en CUDA FP16 | Apache-2.0 | Hugging Face (fastforks) |
| timm/starnet_s3.in1k | no disponible | no aplica | checkpoint original de referencia | Apache-2.0 | Hugging Face (timm) |
| Otras variantes StarNet (S0, S1, S2, S4) de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con otros backbones.

## Limitaciones y advertencias

- Es un modelo de visión, no un modelo de lenguaje: no debe evaluarse ni usarse para tareas textuales, de razonamiento o de agentes.
- El fichero `convert_fp16.py` incluido utiliza metadatos de BatchNorm específicos de FastForks y requiere un cargador compatible; para uso general-purpose debe emplearse el checkpoint original de `timm`.
- La conversión no ha sido reentrenada: cualquier degradación numérica respecto al original se limita a la precisión FP16, y el autor solo ha verificado equivalencia en dos modos concretos sobre una GPU concreta (RTX 5060 Ti, PyTorch 2.14.1+cu130).
- No se han publicado evaluaciones de sesgo, robustez ni rendimiento en ImageNet para esta copia; no hay garantía de comportamiento fuera del entorno de validación.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio para condiciones adicionales de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB según la metadata de Hugging Face, lo que sugiere que los pesos pueden no estar disponibles o que la metadata no está actualizada; conviene verificar la integridad del fichero antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/starnet-s3-in1k-fp16
- Modelo base: https://huggingface.co/timm/starnet_s3.in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/starnet_s3.in1k/resolve/07426414963bc86c5df39e253c3bbcb7935168cf/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor FP16 (commit fijado): https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Artículo "Rewrite the Stars": https://github.com/ma-xu/Rewrite-the-Stars
