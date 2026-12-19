# Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-ArdyRep-v1.2-MLX es un port independiente a MLX del checkpoint NVIDIA Kimodo-SOMA-RP-ArdyRep-v1.2, un modelo de generacion de movimiento humano (motion generation) a partir de prompts en ingles. Lo publica el usuario Ch1ppyone y esta orientado a ejecucion en Apple Silicon mediante Metal, con la libreria `kimodo-mlx` disponible en PyPI. No es un modelo de lenguaje: su salida es movimiento esqueletico de 77 articulaciones a 30 Hz, exportable a BVH, NPZ o JSON.

El modelo base (NVIDIA) emplea la representacion ArdyRep, que predice directamente la traslacion de la pelvis con 366 caracteristicas por fotograma, y genera movimiento de forma independiente del controlador ARDY autonomo. El port MLX reproduce el comportamiento numerico del checkpoint original: segun la model card, 13 de 50 clips cumplen el objetivo de 1 mm con texto en BF16 y 50 de 50 con texto en FP32 en ambos entornos de ejecucion.

Su relevancia radica en que permite generar animaciones de personajes desde texto en equipos Apple Silicon sin GPU NVIDIA, con integracion en Blender mediante una extension que exporta BVH y aplica un pase opcional de Foot Lock para reducir el deslizamiento de los pies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generacion de movimiento (no disponible el detalle arquitectonico interno); representacion ArdyRep con 366 caracteristicas por fotograma |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona BF16 y FP32 para el codificador de texto y el movimiento) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | no disponible en la model card; el repo es de libreria MLX y el tamano del repo figura como 0.0 GB |
| Salida | 77 articulaciones a 30 Hz; exportacion a BVH, NPZ y JSON |
| Entrada | prompt de texto en ingles |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon con Metal |
| Python | 3.12 o 3.13 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card solo indica que el checkpoint ArdyRep predice la traslacion de la pelvis directamente con 366 caracteristicas por fotograma y que genera movimiento independientemente del controlador ARDY autonomo.

El elemento tecnico destacable de esta publicacion es el port a MLX: una implementacion independiente que ejecuta el checkpoint original de NVIDIA en Apple Silicon. La model card reporta una verificacion numerica frente al runtime de referencia: 13 de 50 clips alcanzan el objetivo de 1 mm con texto en BF16 y 50 de 50 con texto en FP32 en ambos runtimes. Tambien se documenta un pase opcional de Foot Lock que reduce la velocidad horizontal media durante el contacto predicho del pie (por ejemplo, de 4,35 a 2,12 cm/s en el clip de caminar).

## Capacidades

- Generacion de movimiento humano a partir de prompts de texto en ingles (caminar, correr, saltar, saludar, bailar, detenerse).
- Salida esqueletica de 77 articulaciones a 30 Hz.
- Exportacion de resultados a BVH, NPZ y JSON.
- Integracion con Blender mediante extension propia, con importacion a escala 0,01 y coincidencia de 30 fps.
- Superposicion de contacto (Contact overlay) en Blender que muestra los marcadores de pie activos (izquierdo en verde azulado, derecho en ambar) y la velocidad de deslizamiento maxima.
- Pase opcional de Foot Lock que genera un BVH separado con correccion de deslizamiento.
- Generacion determinista mediante semilla (seed), con ejemplos reproducibles documentados.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Animacion de personajes en Blender: el flujo `kimodo-mlx blender` convierte un NPZ exportado del visor en BVH importable en Blender, con el pase opcional de Foot Lock para reducir el deslizamiento de los pies en planos de contacto.
- Prototipado rapido de animaciones en Apple Silicon: con `kimodo-mlx demo --model soma-rp-ardyrep-v1.2 --download` se genera un visor HTML con el movimiento y se exportan las 77 articulaciones, sin necesidad de GPU NVIDIA.
- Generacion de clips de locomocion para videojuegos: prompts como caminar, correr y detenerse producen clips de 3 a 5 segundos con 40 a 50 pasos, exportables a BVH para su retargeting en motores.
- Previsualizacion de escenas y storyboards: clips cortos con semilla fija permiten reproducir y comparar variantes de movimiento antes de una animacion definitiva.
- Investigacion en generacion de movimiento: el script `pure_demo.py` con la opcion `--check` permite reproducir los cinco ejemplos y verificar la concordancia numerica frente al runtime de referencia.
- Control de calidad de animacion: el panel de contacto de Blender muestra el fotograma de velocidad de deslizamiento maxima y la muestra de origen, util para detectar pies deslizantes sin modificar el movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de concordancia numerica con el runtime de referencia y de deslizamiento de pies:

| Metrica | Valor |
|---|---|
| Clips que cumplen objetivo de 1 mm (texto BF16) | 13/50 |
| Clips que cumplen objetivo de 1 mm (texto FP32) | 50/50 |

| Movimiento | Deslizamiento original (cm/s) | Correccion nativa (cm/s) | Foot Lock (cm/s) |
|---|---:|---:|---:|
| Walk | 4,35 | 3,05 | 2,12 |
| Run | 8,21 | 4,12 | 4,02 |
| Stop | 4,43 | 3,12 | 1,27 |
| Jump | 4,39 | 2,21 | 1,80 |
| Dance | 3,77 | 4,51 | 1,64 |

## Requisitos de hardware

- Requiere un Mac con Apple Silicon y Metal; no se documenta soporte para GPU NVIDIA, AMD o CPU.
- Python 3.12 o 3.13 en un entorno virtual.
- La demo descarga el checkpoint y el codificador de texto desde sus fuentes originales, aproximadamente 17 GB.
- El tamano del repositorio figura como 0.0 GB, por lo que los pesos no estan alojados en este repo.
- No se dispone de datos de VRAM, latencia ni throughput. Los ejemplos de la model card indican 40 a 50 pasos para clips de 3 a 5 segundos.
- Opciones de despliegue: paquete `kimodo-mlx` de PyPI, visor HTML de demo, script `scripts/pure_demo.py` y extension de Blender 0.1.2 distribuida como ZIP.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia interna, la model card enlaza la variante SOMA RP v1.2 del mismo port (`Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX`), que se diferencia de esta version ArdyRep en que ArdyRep predice la traslacion de la pelvis directamente y genera movimiento independientemente del controlador ARDY autonomo.

## Limitaciones y advertencias

- Solo admite prompts en ingles.
- La licencia es `nvidia-open-model-license` (etiqueta `license: other`), por lo que hay que revisar los terminos de NVIDIA y Meta antes del primer uso; la model card enlaza un archivo `ATTRIBUTION.md`.
- El modelo base pertenece a NVIDIA; este repositorio es un port independiente de terceros, no una publicacion oficial.
- El repositorio no contiene pesos (tamano 0.0 GB): la demo los descarga desde las fuentes originales (unos 17 GB).
- Solo funciona en Apple Silicon con Metal.
- Con texto en BF16 solo 13 de 50 clips alcanzan el objetivo de 1 mm frente al runtime de referencia; con FP32 se alcanzan 50 de 50.
- El deslizamiento de pies es apreciable sin correccion (hasta 8,21 cm/s en carrera); la model card advierte de que una media mas baja puede ocultar deslizamientos cortos.
- Los ejemplos usan BF16 para texto y FP32 para movimiento, sin ediciones de pose, keyframes ni correccion de contacto; el obstaculo del ejemplo de salto solo existe en el prompt.
- No hay datos de sesgos, riesgo de alucinacion en el sentido de modelos de lenguaje, ni de rendimiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
- Licencia del modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2/blob/032d1ee4725587b04615d765243a9ce40ad17915/LICENSE
- Codigo fuente: https://github.com/ch1ppyone/kimodo-mlx
- Notas de version v0.1.2: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.1.2
- Paquete PyPI: https://pypi.org/project/kimodo-mlx/
- Variante SOMA RP v1.2 MLX: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Guia de Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.2/docs/BLENDER.md
- Extension de Blender (ZIP): https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.1.2/kimodo_bvh-0.1.2.zip
- Ejemplo de caminar para Blender (ZIP): https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.1.2/Kimodo-MLX-0.1.2-Walk.zip
- Video comparativo ArdyRep: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.1.2/Kimodo-MLX-0.1.2-ArdyRep-Foot-Lock.mp4
- Hashes de movimiento: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/main/pure_demo.json
- Reproduccion de ejemplos: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/main/PURE_DEMO.md
