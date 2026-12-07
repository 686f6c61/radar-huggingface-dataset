# fastforks/wd-vit-tagger-v3-fp16

## Resumen

wd-vit-tagger-v3-fp16 es una conversion a float16 del modelo de etiquetado de imagenes SmilingWolf/wd-vit-tagger-v3, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos del tagger original de Danbooru/WaifuDiffusion, pero con la mayoria de sus tensores de coma flotante almacenados en precision media para reducir el peso del repositorio a la mitad (de 378,4 MB a 190,7 MB). El modelo base es un Vision Transformer (ViT) de clasificacion multietiqueta orientado a la anotacion automatica de ilustraciones de estilo anime.

La relevancia de esta publicacion es practica: permite cargar el tagger en memoria con la mitad de huella y ejecutarlo en float16 sobre CUDA sin diferencias observables en la salida respecto al original en float32, segun la verificacion incluida en la model card. La conversion es determinista y esta documentada con script y hashes, lo que facilita su auditoria. El autor de la conversion no tiene afiliacion con SmilingWolf.

El modelo resuelve el problema de generar etiquetas (tags) descriptivas a partir de una imagen, tarea habitual en pipelines de curacion de datasets para entrenamiento de modelos de difusion, moderacion de contenido y organizacion de galerias. Al ser una conversion de pesos, hereda todas las capacidades y limitaciones del tagger original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para clasificacion multietiqueta (heredada del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float16 (con 50 de 151 tensores flotantes en float16 y el resto conservados en float32) |
| Idiomas soportados | no disponible (las etiquetas de salida son en ingles por convencion del dataset de origen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base SmilingWolf/wd-vit-tagger-v3, un Vision Transformer entrenado para clasificacion multietiqueta sobre el vocabulario de tags de Danbooru. Esta publicacion no incluye entrenamiento ni ajuste fino: la model card indica explicitamente "no retraining". El proceso de conversion recorre los tensores flotantes del `model.safetensors` original en float32 y redondea a float16 cada valor, manteniendo en float32 los 101 tensores restantes: estadisticas de normalizacion, embeddings de posicion y de tokens, tensores de dimension 0 y 1, y cualquier matriz que float16 alteraria de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3). Los nombres de claves, las formas y los tensores enteros quedan inalterados.

La verificacion documentada compara la salida del fichero convertido con la del original cargados ambos en float16 sobre CUDA (RTX 5060 Ti, torch 2.14.1+cu130). Los tensores que el runner mantiene en memoria resultan byte a byte identicos en modo portable y en modo kernels, y el test golden del modelo pasa con los mismos margenes de error que el original: error medio y maximo de logits de 0,0083 y 0,02819 en modo portable, y de 0,007167 y 0,02504 en modo kernels, frente a cotas de 0,015 y 0,052.

## Capacidades

- Etiquetado automatico de imagenes: genera un conjunto de tags descriptivos (personajes, atributos, ropa, composicion) a partir de una imagen de entrada.
- Clasificacion multietiqueta: una misma imagen puede recibir varias etiquetas simultaneas con puntuacion asociada.
- Especializacion en ilustracion de estilo anime y manga, por el vocabulario de Danbooru con el que se entreno el modelo base.
- Inferencia en precision media sobre CUDA con resultados equivalentes al original en float32 convertido, segun la verificacion del autor de la conversion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de vision.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.

## Casos de uso

- Curacion de datasets para difusion: etiquetar automaticamente miles de ilustraciones antes de entrenar un LoRA o un modelo de texto a imagen, usando las etiquetas como prompts de captioning y filtrando por tags concretos.
- Busqueda y organizacion de galerias: indexar una biblioteca de imagenes con los tags generados para permitir busquedas por atributos (color de pelo, tipo de ropa, encuadre) sin metadatos manuales.
- Filtrado y moderacion de contenido: usar las etiquetas de contenido sensible del vocabulario de Danbooru para clasificar o excluir imagenes en un pipeline de publicacion.
- Preprocesado en pipelines de entrenamiento: integrar el tagger como etapa previa que enriquece cada imagen con metadatos estructurados antes de pasarla al entrenador, aprovechando la reduccion de huella del fichero float16.
- Despliegue en hardware con VRAM limitada: al ocupar la mitad de disco y memoria en precision media, cabe en GPU de consumo junto a otros componentes del pipeline, lo que facilita prototipos en estaciones de trabajo con una sola tarjeta.
- Servicio de anotacion asistida: exponer el modelo tras una API que devuelva tags con confianza para que anotadores humanos revisen y corrijan, reduciendo el trabajo manual en proyectos de etiquetado a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la verificacion de equivalencia numerica frente al original, recogida en la tabla siguiente.

| Modo | Error medio / maximo de logits (este fichero) | Error medio / maximo de logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,0083 / 0,02819 (cota 0,015 / 0,052) | 0,0083 / 0,02819 (cota 0,015 / 0,052) | identica | PASS |
| kernels | 0,007167 / 0,02504 (cota 0,015 / 0,052) | 0,007167 / 0,02504 (cota 0,015 / 0,052) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 190,7 MB en float16; con activaciones y buffers de un ViT de este tamano, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el autor verifico la conversion en una NVIDIA GeForce RTX 5060 Ti. Tambien valida en A100, H100, RTX 4090 y similares, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna con soporte CUDA, incluida la gama baja.
- Opciones de despliegue: carga directa con PyTorch mediante `load_state_dict` (que convierte los tensores float16 al dtype del modelo) o a traves del runner de fastforks, que usa el fichero directamente en float16 sobre CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/wd-vit-tagger-v3-fp16 | no disponible (pesos de 190,7 MB en float16) | no aplica | Etiquetado multietiqueta de ilustracion | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-vit-tagger-v3 (original) | no disponible (pesos de 378,4 MB en float32) | no aplica | Etiquetado multietiqueta de ilustracion | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-vit-large-tagger-v3 | no disponible | no aplica | Etiquetado multietiqueta de ilustracion | Apache-2.0 | Hugging Face |

La diferencia principal frente al original es el tamano del fichero (la mitad) y la precision de almacenamiento, con salida identica en la verificacion del autor. Frente a la variante large del mismo autor, esta version prioriza ligereza y velocidad de carga sobre capacidad de clasificacion, aunque no se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: hereda los sesgos y errores del tagger original, incluidos los del vocabulario de Danbooru, que puede contener etiquetas sesgadas o de contenido adulto.
- Riesgo de etiquetas incorrectas o incompletas en imagenes fuera del dominio de ilustracion anime; no se han publicado evaluaciones de calidad en otros dominios.
- La model card no documenta el rendimiento del modelo base ni sus limitaciones especificas; para uso en produccion conviene consultar la documentacion original de SmilingWolf.
- La licencia Apache-2.0 se hereda del modelo base; la conversion la realiza fastforks sin afiliacion con los autores, y la copyrightia permanece en los autores originales. Es apta para uso comercial segun los terminos de Apache-2.0, pero conviene revisar el NOTICE del repositorio.
- El fichero mezcla float16 y float32: no es un modelo completamente en media precision, y cargarlo con herramientas que no gestionen dtypes mixtos puede requerir conversion manual.
- No soporta texto, razonamiento ni agentes; usarlo fuera de tareas de clasificacion de imagen no tiene sentido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/wd-vit-tagger-v3-fp16
- Modelo base: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Revision concreta del modelo base usada en la conversion: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3/tree/7f6b584d0bd3f55c4531f14ba3d4761b2bccdc0f
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio de fastforks (commit `ab4505eba`)
