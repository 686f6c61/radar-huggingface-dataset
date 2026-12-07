# fastforks/davit-tiny-msft-in1k-fp16

## Resumen

davit-tiny-msft-in1k-fp16 es una conversion a float16 del modelo de clasificacion de imagenes DaViT-Tiny, originalmente publicado por Microsoft y rehospedado por timm con el identificador `timm/davit_tiny.msft_in1k`. El modelo emplea la arquitectura DaViT (Dual Attention Vision Transformer), un transformer de vision que combina atencion espacial y atencion por canales en bloques alternos, y esta entrenado sobre ImageNet-1k para clasificacion de imagenes en 1000 categorias. Esta version concreta la publica el proyecto fastforks, que se dedica a redistribuir pesos convertidos a float16 sin reentrenamiento.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un lanzamiento de investigacion, sino de un artefacto de infraestructura que reduce a la mitad el tamano del fichero de pesos (de 113,5 MB a 56,9 MB) manteniendo las mismas claves, formas y tensores enteros del original. El autor documenta una verificacion de equivalencia numerica frente al modelo en float32, con diferencias identicas en los logits de referencia.

Conviene subrayar que el modelo base es un clasificador de imagenes con backbone de vision, no un modelo generativo de lenguaje. Por tanto, muchas de las filas habituales de una ficha de LLM (contexto, cuantizacion GGUF, tool calling, agentes) no aplican y se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DaViT (Dual Attention Vision Transformer), transformer de vision para clasificacion de imagenes |
| Parametros totales | no disponible (el fichero de pesos pesa 56,9 MB en float16; el original en float32, 113,5 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | float16 (77 de 212 tensores en coma flotante convertidos; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes; sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`davit-tiny-msft-in1k-fp16.safetensors`, 56.885.544 bytes) |

## Arquitectura y entrenamiento

El modelo base es DaViT-Tiny, un transformer de vision que alterna bloques de atencion espacial (self-attention sobre parches) con bloques de atencion por canales (channel attention), lo que le permite modelar dependencias globales con un coste computacional menor que un ViT estandar de tamano comparable. El checkpoint `msft_in1k` fue entrenado por Microsoft sobre ImageNet-1k para la tarea de clasificacion en 1000 clases. Los detalles exactos de regimen de entrenamiento (numero de epocas, aumentos de datos, recetas de optimizacion) no estan disponibles en la informacion proporcionada; corresponden a la model card original de timm, no a esta conversion.

La aportacion de esta version es puramente de infraestructura. La conversion a float16 es determinista y se realiza con el script `convert_fp16.py` del repositorio fastforks (commit `858bf2383`). No hay reentrenamiento ni ajuste fino. La politica de conversion mantiene en float32 los tensores que float16 degradaria de forma perceptible: estadisticas de normalizacion, embeddings de posicion y de tokens, tensores de dimension 0 y 1, y cualquier matriz cuyo valor absoluto supere 65504 o cuya error relativo al redondear exceda 1e-3. Las claves, formas y tensores enteros permanecen inalterados respecto al original.

## Capacidades

- Clasificacion de imagenes en 1000 categorias de ImageNet-1k: el modelo produce logits por clase a partir de una imagen de entrada.
- Extraccion de caracteristicas visuales: el backbone DaViT puede usarse como extractor de embeddings para tareas aguas abajo (deteccion, segmentacion, recuperacion visual), aunque no se documenta en esta model card.
- Inferencia en float16 sobre CUDA: el modelo se carga directamente en precision media cuando se ejecuta en GPU compatible.
- Compatibilidad con el ecosistema timm: al conservar las claves y formas del original, es cargable con `load_state_dict` y con las utilidades de timm.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no son capacidades de este modelo.
- Sin capacidades multilingues ni de audio: la entrada es una imagen y la salida, una distribucion sobre clases visuales.

## Casos de uso

- Clasificacion de imagenes en produccion con latencia baja: al ser un modelo tiny y cargarse en float16, es adecuado para servir peticiones de clasificacion en GPU modestas, reduciendo el uso de memoria a la mitad frente al checkpoint original.
- Etiquetado automatico de catalogos de imagenes: util para preclasificar lotes de fotos (productos, documentos escaneados, imagenes de sensores) antes de una revision humana o de un modelo mayor.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en pipelines de ingesta para descartar o marcar categorias no deseadas.
- Extraccion de embeddings para busqueda visual: usar el backbone como extractor de caracteristicas y alimentar un indice vectorial para recuperacion por similitud.
- Baseline en experimentos de vision: punto de partida barato para comparar recetas de entrenamiento o tecnicas de aumentado antes de escalar a modelos mayores.
- Despliegue en dispositivos con memoria limitada: el fichero de 56,9 MB y la precision float16 permiten ejecutarlo en GPUs de gama de consumo y en entornos con presupuesto de VRAM ajustado, siempre que se use CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una verificacion de equivalencia numerica frente al modelo original en float32, no metricas de precision sobre ImageNet ni comparaciones con otros modelos.

| Modo | Error medio / maximo en logits (este fichero) | Error medio / maximo en logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,00169 / 0,006719 (cota 0,0026 / 0,011) | 0,00169 / 0,006719 (cota 0,0026 / 0,011) | identica | PASS |
| kernels | 0,001955 / 0,007528 (cota 0,0026 / 0,011) | 0,001955 / 0,007528 (cota 0,0026 / 0,011) | identica | PASS |

La verificacion se realizo el 2026-12-07 sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que todos los tensores que maneja el runner (parametros, buffers y copias de kernels plegadas y reempaquetadas) son identicos byte a byte en modo portable y en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 56,9 MB en float16, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluyendo memoria para activaciones y el runtime.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor valido el modelo en una RTX 5060 Ti. Tambien deberia funcionar en A100, H100, RTX 4090 y GPUs de gama media, aunque no se documentan pruebas en esas tarjetas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna con CUDA.
- Opciones de despliegue: fastforks (libreria nativa del artefacto), timm con `load_state_dict` sobre safetensors, y frameworks de inferencia que acepten safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davit-tiny-msft-in1k-fp16 (este) | no disponible (56,9 MB en fp16) | imagen, 1000 clases | Apache-2.0 | Hugging Face (fastforks) | Conversion fp16 del checkpoint timm; equivalencia numerica verificada |
| timm/davit_tiny.msft_in1k | no disponible (113,5 MB en fp32) | imagen, 1000 clases | Apache-2.0 | Hugging Face (timm) | Original en float32; misma arquitectura y pesos de referencia |
| Otros ViT tiny de timm (p. ej. `vit_tiny_patch16_224`) | no disponible en la informacion | imagen, 1000 clases | Apache-2.0 | Hugging Face (timm) | Alternativa de arquitectura transformer de vision; comparacion de rendimiento no disponible |

No se dispone de datos de rendimiento comparado (precision top-1, throughput) en la informacion proporcionada, por lo que la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoria.
- Sesgos conocidos: no documentados en esta model card; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (representacion desigual de clases y contextos culturales), aunque no se cuantifican aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar clases con alta confianza a imagenes fuera de distribucion; no se documentan calibraciones ni umbrales.
- Limitaciones de contexto o idioma: no aplica; la limitacion real es la resolucion y el preprocesado de imagen esperado por el modelo base, que no se detalla en esta model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; el fichero `NOTICE` describe el cambio introducido por fastforks.
- Caveat de produccion: el modelo solo se beneficia de float16 cuando se ejecuta en CUDA con fastforks; fuera de ese entorno es un safetensors estandar cuyos tensores float16 se castean al dtype del modelo, con el posible coste de conversion.
- Reputacion del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- Fecha de creacion inusual (2026-12-07) en los metadatos: conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/davit-tiny-msft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/davit_tiny.msft_in1k/tree/982f32c73d98f9966df4a7178b32b820bed3c1b1
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio fastforks (commit `858bf2383`)
- Script de verificacion: `tools/fp16_autokeep.py` del repositorio fastforks
- Licencia Apache-2.0: texto incluido en el repositorio del modelo
