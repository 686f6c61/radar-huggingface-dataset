# fastforks/lingbot-map-fp16

## Resumen

lingbot-map-fp16 es una conversión a float16 del modelo robbyant/lingbot-map, publicada por el proyecto fastforks. No se trata de un modelo entrenado desde cero ni de una variante con cambios arquitectónicos: es el mismo checkpoint original (float32, formato torch pickle) convertido a safetensors en precisión de 16 bits, sin reentrenamiento. Su relevancia es práctica: reduce el peso del repositorio de 4632,3 MB a 2753,5 MB, lo que facilita su despliegue en GPUs con memoria limitada.

El modelo base, lingbot-map, es un modelo multivista (etiqueta `multiview` en los metadatos) orientado a tareas de visión por computador, presumiblemente estimación de profundidad y geometría a partir de múltiples vistas, aunque la información disponible no detalla su arquitectura interna ni su pipeline. La model card de esta conversión se centra exclusivamente en el proceso de cuantización y en la verificación numérica del resultado, no en las capacidades del modelo.

La conversión preserva nombres de claves, formas de los tensores y tensores enteros, y mantiene en float32 los elementos sensibles a la precisión: estadísticas de normalización, embeddings de posición y tokens, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable y todos los tensores bajo el prefijo `camera_head.`. De los 1342 tensores de punto flotante, 326 quedan en float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multivista; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | no disponible (peso del checkpoint fp16: 2753,5 MB; original fp32: 4632,3 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (con subconjunto de tensores retenidos en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`lingbot-map-fp16.safetensors`); el original es torch pickle (`.pt`) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la documentación proporcionada. La model card de esta conversión no describe el tipo de red (transformer, convolucional, híbrida u otra), los datos de entrenamiento, el número de tokens ni si hubo fases de ajuste como RLHF o DPO. La etiqueta `multiview` y la presencia de un submódulo `camera_head.` sugieren un modelo de visión multi-cámara con una cabeza específica para parámetros de cámara, pero esto es una inferencia a partir de los nombres de las claves, no un dato confirmado.

El proceso de conversión sí está documentado con precisión. El checkpoint original se lee con `torch.load(weights_only=True)` y se aplana a safetensors float32 con `flatten_checkpoint.py`, eliminando el prefijo `module.`. Después, `convert_fp16.py` (commit `5151c55e1` del repositorio fastforks) genera la versión float16 con la opción `--keep camera_head.`, de forma determinista. La verificación se realizó con `tools/fp16_autokeep.py` el 2026-12-08 sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130: todos los tensores que el runner mantiene en memoria (parámetros, buffers y copias plegadas y reempaquetadas para kernels) son idénticos byte a byte en modo portable y en modo kernels. El test golden del modelo pasa con este archivo, con salida idéntica a la del original.

## Capacidades

- La información disponible no documenta las capacidades funcionales del modelo base (generación de texto, razonamiento, código, matemáticas, etc.).
- Procesamiento multivista: la etiqueta `multiview` indica que el modelo trabaja con múltiples vistas de una escena.
- Estimación de cámara: la existencia de la cabeza `camera_head.` apunta a predicción de parámetros de cámara, aunque no se detalla su salida exacta.
- Estimación de profundidad: el test golden del runner compara salidas de profundidad (`depth`) contra una referencia almacenada, lo que confirma que el modelo produce mapas de profundidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje según la información disponible).
- Modo thinking, visión o audio: solo se confirma el carácter multivista; el resto no disponible.

## Casos de uso

- Reconstrucción 3D a partir de múltiples imágenes: el modelo puede recibir varias vistas de una escena y producir profundidad y parámetros de cámara, lo que permite generar nubes de puntos o mallas en pipelines de fotogrametría. Es adecuado porque su cabeza de cámara y su salida de profundidad están diseñados conjuntamente.
- Despliegue en GPUs de gama media: la versión fp16 ocupa 2753,5 MB frente a 4632,3 MB del original, lo que permite cargar el modelo en tarjetas con 8 GB de VRAM junto con el resto del pipeline, algo inviable con el checkpoint float32 en muchos casos.
- Prototipado e investigación en visión multivista: al ser un safetensors plano con los nombres de claves originales, se puede cargar con `load_state_dict` en el código de los autores y experimentar con la conversión sin depender del runner de fastforks.
- Integración en pipelines de percepción robótica: la estimación de profundidad y de pose de cámara a partir de varias vistas es un componente habitual en navegación y manipulación; el menor peso del checkpoint reduce el tiempo de carga en sistemas embebidos con GPU.
- Evaluación comparativa de precisión: el repositorio documenta errores medios y máximos frente a una referencia (0,000115 / 0,00035 en modo portable), lo que permite usar esta versión como baseline reproducible en experimentos de cuantización.
- Reproducibilidad de resultados: los hashes SHA-256 del archivo fp16 y del original están publicados, de modo que un equipo puede verificar que el checkpoint desplegado es exactamente el esperado antes de ejecutar inferencias en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La única métrica numérica es la verificación de fidelidad de la conversión frente al original:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | depth: 0,000115 / 0,00035 (límite 0,02 / 0,25) | depth: 0,000115 / 0,00035 (límite 0,02 / 0,25) | idéntica | PASS |
| kernels | depth: 0,000459 / 0,001183 (límite 0,02 / 0,25) | depth: 0,000459 / 0,001183 (límite 0,02 / 0,25) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 2753,5 MB solo para los pesos en fp16; hay que sumar activaciones y buffers del pipeline, por lo que un mínimo práctico razonable es de 6 a 8 GB de VRAM.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. La verificación se hizo en una NVIDIA GeForce RTX 5060 Ti, lo que confirma que el modelo funciona en GPU de consumo.
- Cabe en GPU de consumo: sí, según la verificación en RTX 5060 Ti; también debería caber en tarjetas con 8 GB o más, aunque este dato no está confirmado explícitamente.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels) es la vía documentada; alternativamente, cualquier cargador de safetensors con `load_state_dict` puede usar el archivo con los nombres de claves de los autores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (visión multivista con estimación de profundidad y cámara), ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- La conversión no ha sido realizada por los autores del modelo base; fastforks declara no estar afiliado a ellos. Los derechos de autor permanecen en los autores originales.
- El archivo fp16 no es una réplica exacta bit a bit del float32: 326 de 1342 tensores de punto flotante se redondearon a 16 bits. Los tensores sensibles (normalización, embeddings, `camera_head.`, entre otros) se mantienen en float32 para evitar desviaciones.
- La cabeza `camera_head.` debe computarse en float32 con el runner de fastforks; si se usa otro cargador que castea todo a float16, los pesos cargados podrían diferir de los del original.
- No hay información sobre sesgos, tasas de alucinación ni limitaciones de idioma, al no ser un modelo de lenguaje según los datos disponibles.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y el archivo NOTICE que describe los cambios; conviene revisar el texto upstream en el repositorio de GitHub de los autores.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; es un artefacto reciente y poco validado por la comunidad, por lo que para producción conviene reproducir la verificación de fidelidad con los scripts publicados.
- La información sobre arquitectura, contexto y capacidades del modelo base es insuficiente para evaluar su idoneidad en tareas distintas de la visión multivista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lingbot-map-fp16
- Modelo base: https://huggingface.co/robbyant/lingbot-map
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/robbyant/lingbot-map/tree/e8984048a940fbdfa19909f8cc0c0ad834c1ee5a
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio de los autores: https://github.com/Robbyant/lingbot-map
- Licencia upstream: https://github.com/Robbyant/lingbot-map/blob/HEAD/LICENSE.txt
