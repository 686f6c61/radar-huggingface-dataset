# hletrd/MAGI-2-W3A8

## Resumen

MAGI-2-W3A8 es una cuantizacion no oficial del modelo multimodal sand-ai/MAGI-2, publicado por el usuario hletrd. El modelo original genera video y audio estereo de forma conjunta; esta variante reduce el peso en disco de 965 GB a aproximadamente 225 GB mediante cuantizacion W3A8 calibrada en los expertos y cuantizacion INT8 en las matrices de atencion y MLP. Se distribuye como checkpoint safetensors en 8 bits, con etiquetas para ComfyUI, image-to-video, text-to-video y text-to-audio.

El modelo base MAGI-2 esta pensado para generar clips de video con audio sincronizado a partir de texto, imagenes o imagenes de referencia. Esta variante permite ejecutar el pipeline en hardware mas modesto que el modelo original, a costa de una mayor deriva en los detalles visuales y sonoros. La ficha tecnica no proporciona datos sobre la arquitectura interna, el numero de parametros activos ni la longitud de contexto; los metadatos del Hub indican 222.022.945.808 parametros en los pesos completos.

La licencia MAGI Model Community License restringe el uso a fines no comerciales y prohibe usar el modelo o sus salidas para entrenar o mejorar otros modelos de IA. Es una opcion relevante para investigadores y creadores que necesitan experimentar con generacion conjunta de video y audio en un entorno local con ComfyUI, pero no para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de generacion de video y audio) |
| Parametros totales | 222.022.945.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8 calibrado en expertos, INT8 calibrado en atencion y MLP |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MAGI-2: no se indica si se trata de un transformer denso, un modelo de mezcla de expertos o una arquitectura hibrida. Lo que si se conoce es que el modelo procesa y genera simultaneamente video y audio estereo, y que esta variante cuantizada mantiene todos los pesos excepto `model-00001`, que conserva los originales segun el archivo CHANGES.md.

La cuantizacion aplicada por hletrd utiliza un esquema W3A8 con calibracion en los expertos y matrices de atencion y MLP en INT8. El autor reporta que el error medio de una llamada del modelo sobre 16 muestras retenidas, una por paso, es del 6,1 % en imagen y del 6,8 % en sonido, frente al 14,1 % y 22,0 % de una cuantizacion W3A8 sin calibrar. La variante W4A8 del mismo autor reduce esos errores al 4,6 % y 4,2 %. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF o DPO ni innovaciones tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio estereo sincronizado.
- Generacion de video a partir de una imagen inicial (image-to-video) mediante el template I2V y el flag `--i2v`.
- Generacion de video a partir de imagenes de referencia (reference-to-video) mediante el template R2V y el flag `--r2v`.
- Generacion de audio a partir de texto (text-to-audio) integrada en el mismo pipeline.
- Ejecucion en ComfyUI mediante el wrapper ComfyUI-MAGI2Wrapper y el parche `w3a8.patch`.
- Compatibilidad con plantillas de 480p y configuracion de clips de 5 segundos con 848 x 480 y 16 pasos.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- Prototipado de clips cortos con audio: el modelo genera videos de 5 segundos a 848 x 480 con sonido estereo en 16 pasos, util para validar ideas de guion o storyboard antes de producir con herramientas de mayor calidad.
- Investigacion en generacion conjunta de video y audio: permite estudiar la sincronizacion audio-video y comparar el efecto de la cuantizacion W3A8 frente al modelo original y a la variante W4A8 sobre muestras controladas.
- Creacion de contenido para redes sociales en entornos academicos: con prompts y semillas fijas se pueden generar clips breves con audio para demos, aulas o publicaciones no comerciales.
- Image-to-video para animar ilustraciones: el modo I2V permite partir de una imagen fija y obtener un clip animado con sonido, adecuado para pruebas de concepto de animacion.
- Reference-to-video para consistencia de personajes: el modo R2V admite imagenes de referencia para mantener la apariencia de un personaje entre clips, util en estudios de continuidad narrativa.
- Evaluacion de cuantizacion en modelos generativos: los benchmarks incluidos en BENCHMARKS.md permiten medir la perdida de fidelidad visual y sonora de W3A8 frente a W4A8 y al modelo original en un conjunto de 16 muestras.
- Despliegue en hardware compacto como DGX Spark: con el parche `dgx-spark.patch` y `--disable-cuda-malloc`, el clip de 5 segundos a 848 x 480 con 16 pasos se ejecuto en 22 minutos 33 segundos con 4,8 GB de memoria de GPU.

## Benchmarks y rendimiento

El autor publica errores medios de una llamada del modelo sobre 16 muestras retenidas, una por paso, para esta variante, la W3A8 sin calibrar y la W4A8 del mismo autor. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | MAGI-2-W3A8 | W3A8 sin calibrar | MAGI-2-W4A8 |
|---|---:|---:|---:|
| Error medio de salida, imagen | 6,1 % | 14,1 % | 4,6 % |
| Error medio de salida, sonido | 6,8 % | 22,0 % | 4,2 % |

En la comparacion cualitativa de seis clips generados con el modelo original y esta variante, el autor indica que todos conservan la escena y el movimiento, con caras, manos y rotulos limpios. Sin embargo, la deriva de detalles es mayor que con W4A8: un panadero aparece con barba, un cafe pierde una bicicleta, un muelle pierde sus dos postes y, en el clip de referencia, el zorro salta medio segundo mas tarde.

## Requisitos de hardware

- VRAM estimada para inferencia: en DGX Spark, el clip de 5 segundos a 848 x 480 con 16 pasos consume 4,8 GB de memoria de GPU. No se especifica la VRAM para otras configuraciones.
- GPU recomendadas: NVIDIA Ampere o posterior segun la model card; el autor menciona DGX Spark como caso probado.
- Almacenamiento: aproximadamente 247 GB en un SSD local rapido, ya que cada paso lee todas las capas y la velocidad del SSD determina el tiempo por clip.
- Opciones de despliegue: ComfyUI con ComfyUI-MAGI2Wrapper y el parche `w3a8.patch`; para DGX Spark se aplica `dgx-spark.patch` y se arranca con `python main.py --disable-cuda-malloc`, poniendo `ram_cache_gb` y `vram_cache_gb` a 0 en el nodo Memory settings.
- Componentes auxiliares: `python $WRAPPER/download.py --components-only --text-encoder q4_k_m`, con flags adicionales `--i2v` o `--r2v` segun el caso.
- Latencia y throughput: 22 minutos 33 segundos para un clip de 5 segundos a 848 x 480 con 16 pasos en DGX Spark. No hay datos de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-W3A8 (esta ficha) | 222.022.945.808 | no disponible | Error de salida 6,1 % imagen y 6,8 % sonido frente al original | MAGI Model Community License, uso no comercial | Hugging Face, hletrd/MAGI-2-W3A8 |
| sand-ai/MAGI-2 | no disponible | no disponible | Referencia original | MAGI Model Community License | Hugging Face, sand-ai/MAGI-2 |
| MAGI-2-W4A8 | no disponible | no disponible | Error de salida 4,6 % imagen y 4,2 % sonido frente al original | MAGI Model Community License | Hugging Face, hletrd/MAGI-2-W4A8 |

No se dispone de otros modelos comparables de generacion conjunta de video y audio con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el propio autor indica que no es un lanzamiento oficial de sand-ai.
- Mayor deriva de detalles que el modelo original y que la variante W4A8; se observan cambios en objetos, atributos de personajes y tiempos de movimiento.
- La licencia MAGI Model Community License limita el uso a fines no comerciales y prohibe entrenar o mejorar otros modelos de IA con el modelo o sus salidas. Cualquier uso comercial requiere revisar la licencia y su politica de uso aceptable.
- Requiere aproximadamente 247 GB de almacenamiento en SSD local rapido, lo que condiciona el despliegue.
- El tiempo por clip depende de la velocidad del SSD porque cada paso lee todas las capas.
- No se documentan idiomas soportados ni comportamiento multilingue.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad; el riesgo de artefactos visuales y de desincronizacion audio-video debe validarse en cada caso de uso.
- La ejecucion en GPUs distintas de DGX Spark y con otros parches no esta documentada en la informacion disponible.
- El repositorio es reciente (creado el 29 de diciembre de 2026) y no tiene descargas ni likes registrados, por lo que falta validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/MAGI-2-W3A8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Variante W4A8 del mismo autor: https://huggingface.co/hletrd/MAGI-2-W4A8
- Wrapper de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Benchmarks: https://huggingface.co/hletrd/MAGI-2-W3A8/blob/main/BENCHMARKS.md
- Lista de archivos cambiados: https://huggingface.co/hletrd/MAGI-2-W3A8/blob/main/CHANGES.md
- Licencia: https://huggingface.co/hletrd/MAGI-2-W3A8/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/MAGI-2-W3A8/blob/main/NOTICE
- Muestras de video: https://huggingface.co/hletrd/MAGI-2-W3A8/tree/main/samples
