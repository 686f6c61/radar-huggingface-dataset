# gatilin/hy4.1-flash-vision-encoder

## Resumen

`gatilin/hy4.1-flash-vision-encoder` es un extracto no oficial del componente de vision del modelo multimodal Tencent Hy4.1-flash. No es un modelo de chat ni un modelo de lenguaje: contiene unicamente el codificador visual (vision transformer) y el proyector que transforma los parches de imagen en tokens compatibles con el modelo de lenguaje original. Lo publica el usuario gatilin en Hugging Face y esta pensado para feature extraction y para reutilizar el tower visual en pipelines propios.

El componente suma 466.629.360 parametros en formato safetensors BF16 (0,9 GB): 431.228.016 corresponden al encoder y 35.401.344 al proyector. Procesa imagenes por parches de 16x16 RGB con 27 bloques Transformer de anchura 1152, 16 cabezas y MLP de 4304. La relevancia practica es que permite experimentar con el tower visual de Hy4.1-flash de forma aislada, sin cargar el modelo de lenguaje completo, aunque con una carga manual especifica (`component.py`) que no es un checkpoint de AutoModel.

La extraccion se hizo seleccionando los 441 tensores `vit.*` a partir de 14 shards upstream y reempaquetandolos en un nuevo `model.safetensors`, sin entrenamiento, cuantizacion ni conversion de pesos. Esto lo convierte en una pieza de ingenieria de verificacion (manifest de extraccion, hashes, informe de validacion) mas que en un modelo listo para produccion por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (27 bloques Transformer, anchura 1152, 16 cabezas, MLP 4304) + proyector convolutional (RMSNorm, conv stride 2, GELU, conv de salida y token newline de imagen) |
| Parametros totales | 466.629.360 (431.228.016 encoder + 35.401.344 proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; depende del numero de parches de la imagen de entrada) |
| Tipos de cuantizacion | no disponible (pesos originales BF16 sin cuantizar) |
| Idiomas soportados | no disponible (componente visual; no genera texto) |
| Licencia | tencent-hy-license (Tencent Hy License Version 1.0, con terminos comerciales adicionales en la Seccion 10 para negocios MaaS) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El componente sigue el esquema de un tower visual tipo ViT para modelado multimodal. Embedding de parches de 16x16 RGB, tabla de posiciones aprendida y 27 bloques Transformer con anchura 1152, 16 cabezas de atencion y MLP de anchura 4304. La salida del encoder son caracteristicas por parche con forma `[1, H*W, 1152]` para una rejilla `[1, H, W]`. Sobre esas caracteristicas actua el proyector: RMSNorm, una convolucion con stride 2, activacion GELU, una convolucion de salida y un token newline de imagen aprendido, produciendo tokens proyectados con forma `[1, (H//2)*(W//2+1), 3072]`.

No ha habido entrenamiento ni ajuste en esta publicacion: la model card indica que se seleccionaron 441 tensores `vit.*` de 14 shards upstream y se reempaquetaron en un contenedor `model.safetensors` nuevo, conservando nombres de tensor, payloads BF16 y formas originales. El codigo de carga usa el `HYV4VL` vision tower de Transformers 5.27.1 y toma como referencia el PR 50903 de Transformers, que Tencent cita para la arquitectura flash. La model card advierte de que el procesador de imagen del PR hace redimensionado bicubico aunque la configuracion fuente almacene `resample=1`. El informe de validacion reporta dos pases forward sobre cuatro imagenes derivadas de COCO de 224x224 en CPU FP32 con SDPA, y una comparacion frente a la extraccion anterior Hy4-flash en la que solo 1 de 441 tensores coincide byte a byte.

## Capacidades

- Feature extraction de imagenes: produce caracteristicas por parche (`[1, H*W, 1152]`) aptas para tareas visuales aguas abajo.
- Proyeccion de tokens para un LLM: genera tokens proyectados de dimension 3072 con token newline de imagen, en la forma esperada por el modelo de lenguaje de Hy4.1-flash.
- Procesamiento de imagenes RGB por parches de 16x16 con tabla posicional aprendida.
- Extraccion mediante rejilla de parches flexible (la rejilla `[1, H, W]` determina las formas de salida).
- No incluye el modelo de lenguaje, embeddings de token ni cabecera de generacion.
- No soporta tool calling, agentes, razonamiento multilingue ni generacion de texto: no es un modelo de chat.
- Inferencia documentada en CPU y float32 con `component.py`; el informe de validacion usa SDPA.

## Casos de uso

- Reutilizacion del tower visual en pipelines propios: permite obtener representaciones por parche de imagenes sin cargar el modelo de lenguaje completo, util para investigacion sobre representaciones visuales de la familia Hy4.1-flash.
- Precomputo de features para recuperacion o busqueda de imagenes: las caracteristicas `[1, H*W, 1152]` se pueden usar para construir indices vectoriales sobre un corpus de imagenes.
- Clasificacion y etiquetado con cabeza propia: extraer caracteristicas del encoder y entrenar un cabezal ligero de clasificacion o segmentacion sobre ellas, evitando el coste de entrenar un backbone visual desde cero.
- Analisis de imagenes en entornos con recursos limitados: con 0,9 GB de pesos BF16 y inferencia en CPU documentada, es viable en estaciones sin GPU para tareas de extraccion offline.
- Auditoria y verificacion de componentes de modelos open weights: el manifest de extraccion, los hashes SHA-256 y el informe de validacion permiten reproducir y comprobar la integridad de los tensores antes de usarlos en un pipeline de produccion.
- Estudio comparativo de variantes: la model card documenta la comparacion tensor a tensor frente a la extraccion de Hy4-flash, lo que facilita analizar que cambia entre versiones del tower visual.
- Integracion en prototipos multimodales: combinando los tokens proyectados de 3072 dimensiones con un LLM propio, se puede construir un pipeline imagen-texto experimental sin depender del checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente smoke tests de validacion: dos pases forward sobre cuatro imagenes derivadas de COCO de 224x224 (IDs 9, 25, 30 y 34) en CPU FP32 con SDPA, verificacion de formas de salida y posiciones del token newline, y una diferencia media absoluta minima por pares de 0,1921482 entre las cuatro imagenes. La propia model card aclara que estos tests no constituyen un benchmark, no validan video y no demuestran equivalencia numerica con el modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1-2 GB de pesos (933.307.344 bytes de fichero) mas activaciones; no se han publicado mediciones de consumo.
- Inferencia en CPU documentada: el ejemplo de la model card ejecuta `load_visual()` en CPU con float32, sin GPU.
- GPU recomendadas: no disponible; el componente no publica requisitos ni resultados por GPU.
- Cabida en GPU de consumo: por tamano de pesos, cabe en cualquier GPU con 4 GB o mas de VRAM en BF16, pero no se han publicado pruebas.
- Opciones de despliegue: solo el loader explicito `component.py` descrito en la model card, con `transformers==5.27.1`, `torch==2.15.0`, `torchvision==0.29.2`, `safetensors` y `Pillow`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, y no es un checkpoint de AutoModel.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/hy4.1-flash-vision-encoder | Tower visual + proyector extraido | 466.629.360 | no disponible (segun rejilla de parches) | Tencent Hy License v1.0 | Hugging Face, 0 descargas, 0 likes |
| gatilin/hy4-flash-vision-encoder | Tower visual + proyector extraido (version previa) | mismos nombres, formas y dtypes; 440 de 441 tensores difieren en payload | no disponible | Tencent Hy License v1.0 (derivada) | Hugging Face |
| tencent/Hy4.1-flash | Modelo multimodal completo | no disponible | no disponible | Tencent Hy License v1.0 | Repositorio oficial de Tencent |

La comparativa se limita a estos tres elementos, los unicos documentados en la informacion disponible. Frente a la version previa de la extraccion, la model card indica que todos los nombres, formas y tipos coinciden, pero solo `vit.perceive.norm.weight` es byte identico; la comparacion excluye metadatos del contenedor, preprocesado y modelo de lenguaje. No se dispone de datos de rendimiento para ninguna de las tres entradas.

## Limitaciones y advertencias

- No es un modelo de chat ni generativo: no contiene el modelo de lenguaje, los embeddings de token ni la cabecera de generacion, por lo que no puede producir texto por si solo.
- Publicacion no oficial: la model card indica explicitamente que la extraccion no es un lanzamiento de Tencent y que el codigo de carga, los informes y la model card son nuevos.
- Carga manual: requiere inspeccionar `component.py` y ejecutar desde su directorio en un entorno limpio con versiones fijadas (`transformers==5.27.1`, `torch==2.15.0`, `torchvision==0.29.2`); no funciona con AutoModel.
- Posible discrepancia de preprocesado: el procesador de imagen del PR usa redimensionado bicubico aunque la configuracion fuente almacene `resample=1`.
- Validacion limitada: solo cuatro imagenes de 224x224 derivadas de COCO, sin validacion de video ni prueba del runtime completo del PR; la equivalencia numerica con el modelo completo no esta demostrada.
- Licencia restrictiva: Tencent Hy License Version 1.0, no Apache 2.0, con terminos comerciales adicionales en la Seccion 10 para negocios MaaS que califiquen. Hay que revisar la licencia antes de cualquier uso comercial.
- Adopcion nula observada: 0 descargas y 0 likes en el momento de la consulta.
- Alucinacion y sesgos: no aplica de forma directa al no generar texto, pero los sesgos del dataset visual upstream pueden persistir en las representaciones extraidas; no se documentan datos de entrenamiento ni composicion del dataset.
- Soporte de idiomas no disponible.
- Integridad parcial: la model card advierte de que los shards completos upstream no se descargaron ni se hashearon de forma independiente; se verificaron rangos de bytes y lecturas locales.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/hy4.1-flash-vision-encoder
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Licencia Tencent Hy License 1.0: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- PR de Transformers 50903: https://github.com/huggingface/transformers/pull/50903
- Extraccion previa de Hy4-flash: https://huggingface.co/gatilin/hy4-flash-vision-encoder/tree/48e1b034802de4710f1af6e9fc7669b073a13f45
- Ficheros referenciados en la model card: `component.py`, `extraction.json`, `validation.json`, `source_config.json`, `vision_config.json`, `processor_config.json` (dentro del repositorio del modelo)
