# fastforks/siglip2-b16-256-fp16

## Resumen

siglip2-b16-256-fp16 es una conversión a float16 del modelo de visión SigLIP 2 en su variante base con parches de 16x16 y resolución de entrada de 256x256, publicado originalmente por Google en el repositorio timm como `vit_base_patch16_siglip_256.v2_webli`. El modelo es un codificador de imágenes (image encoder) de tipo Vision Transformer que produce representaciones densas (features) utilizables en tareas de visión como clasificación zero-shot, recuperación imagen-texto o extracción de embeddings visuales. No genera texto ni es un modelo de lenguaje.

La relevancia de esta ficha concreta es que el autor `fastforks` ha publicado una versión cuantizada a float16 del checkpoint original en float32, reduciendo el tamaño del fichero de 371,7 MB a 186,5 MB (aproximadamente la mitad) sin reentrenamiento, manteniendo los nombres de claves, las formas de los tensores y los tensores enteros intactos. La conversión es determinista y está verificada contra la salida de referencia del modelo original en CUDA.

El modelo base pertenece a la familia SigLIP 2 de Google, que mejora sobre SigLIP original incorporando objetivos de entrenamiento adicionales como decodificación de subtítulos y pérdidas de localización, si bien la model card de esta conversión no detalla la composición exacta del dataset ni el número de tokens de entrenamiento. La licencia es Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, patch size 16, resolución 256x256, familia SigLIP 2 |
| Parametros totales | no disponible (repo de 186,5 MB en float16; el original float32 es de 371,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256) |
| Tipos de cuantizacion | float16 (55 de 162 tensores en coma flotante convertidos; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (modelo de visión; el componente textual del SigLIP original es multilingüe, pero no se detalla aquí) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con parches de 16x16 y resolución de entrada de 256x256, correspondiente al checkpoint `vit_base_patch16_siglip_256.v2_webli` de timm. SigLIP 2 es la segunda generación del enfoque SigLIP (Sigmoid Loss for Language-Image Pre-training), que sustituye la pérdida softmax de contraste por una pérdida sigmoide por pares, lo que permite entrenar con lotes más grandes y mejora la calidad de los embeddings imagen-texto. El sufijo `webli` indica que el entrenamiento se realizó sobre el dataset WebLI de Google.

La model card de esta conversión no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco probable en un codificador de visión). La innovación técnica documentada en esta ficha es exclusivamente la conversión a float16: cada valor float16 es el redondeo del float32 original, y se mantienen en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3). La conversión se realizó con el script determinista `convert_fp16.py` del repositorio fastforks.

## Capacidades

- Extracción de features visuales densas a partir de imágenes de 256x256 píxeles.
- Generación de embeddings de imagen para tareas de recuperación y búsqueda visual.
- Clasificación zero-shot de imágenes cuando se combina con un codificador de texto compatible de la familia SigLIP 2.
- Base para ajuste fino en tareas de visión por computador (detección, segmentación, clasificación).
- No soporta tool calling ni function calling (no es un modelo generativo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto, código ni matemáticas.
- Capacidades multilingües: no aplica directamente al codificador visual; el emparejamiento texto-imagen depende del codificador de texto que se use junto a él.

## Casos de uso

- Búsqueda visual por similitud: indexar un catálogo de imágenes con los embeddings de 256x256 que produce el modelo y recuperar las más cercanas a una consulta mediante distancia coseno; el tamaño reducido en float16 permite mantener el índice en memoria de forma económica.
- Clasificación zero-shot de imágenes: combinado con el codificador de texto SigLIP 2 correspondiente, permite etiquetar imágenes sin entrenamiento específico comparando embeddings imagen-texto.
- Filtrado y moderación de contenido visual: extraer features de imágenes subidas por usuarios y clasificarlas contra categorías predefinidas en un pipeline de moderación.
- Preprocesamiento para modelos multimodales: usar el codificador como extractor de features visuales congelado en arquitecturas visión-lenguaje que necesiten un encoder ligero.
- Ajuste fino en dominios específicos: al ser un ViT base con licencia Apache-2.0, sirve como inicialización para tareas de clasificación médica, industrial o de teledetección con datasets propios.
- Prototipado en hardware de consumo: el fichero de 186,5 MB en float16 cabe holgadamente en GPUs de consumo (por ejemplo, RTX 5060 Ti, usada en la verificación), lo que facilita experimentación local sin infraestructura de datacenter.
- Extracción de embeddings para sistemas de recomendación visual: generar vectores de producto para motores de recomendación basados en similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación de equivalencia numérica entre esta conversión y el original float32:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,01248 / 0,06287 (límite 0,019 / 0,095) | last_hidden_state: 0,01248 / 0,06287 (límite 0,019 / 0,095) | idéntica | PASS |
| kernels | last_hidden_state: 0,02629 / 0,1315 (límite 0,04 / 0,2) | last_hidden_state: 0,02629 / 0,1315 (límite 0,04 / 0,2) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para el modelo en float16 (186,5 MB de pesos más activaciones y buffers); en la verificación se ejecutó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; también funciona en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 3060, RTX 4060, RTX 5060 Ti, etc.).
- Opciones de despliegue: carga directa con safetensors y `load_state_dict` (que convierte los tensores float16 al dtype del modelo); el runner de fastforks lo usa directamente en float16 sobre CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| siglip2-b16-256-fp16 (este) | no disponible (ViT base, patch 16) | 256x256 | Apache-2.0 | Hugging Face (fastforks) | Conversión float16 verificada, 186,5 MB |
| timm/vit_base_patch16_siglip_256.v2_webli (original) | mismo modelo | 256x256 | Apache-2.0 | Hugging Face (timm) | Float32, 371,7 MB, referencia upstream |
| SigLIP 2 variantes mayores (so400m, etc.) | no disponible | mayor resolución | Apache-2.0 | Hugging Face (Google) | Mayor capacidad, mayor coste de memoria; no comparado numéricamente aquí |
| CLIP ViT-B/16 | no disponible | 224x224 | MIT/Apache según checkpoint | Hugging Face (OpenAI) | Alternativa clásica de contraste; sin datos comparativos en esta ficha |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo devuelve representaciones visuales.
- La model card no documenta sesgos del dataset WebLI ni evaluación de equidad; se desconoce el comportamiento en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en tareas de recuperación fuera de dominio.
- La conversión a float16 mantiene 107 tensores en float32 por seguridad numérica; no es una cuantización agresiva (no hay int8 ni int4), por lo que el ahorro es de aproximadamente la mitad del tamaño, no mayor.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original permanecen con sus autores; el aviso NOTICE del repo describe el cambio.
- fastforks no está afiliado a los autores originales; esta conversión no ha sido validada por Google ni por timm.
- Para usar el modelo sin fastforks, es necesario que `load_state_dict` convierta los tensores float16 al dtype del modelo; no se garantiza compatibilidad con runners que esperen float32 estrictamente.
- No se documentan idiomas soportados ni evaluación multilingüe en esta ficha.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/fastforks/siglip2-b16-256-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit referenciado): `tools/convert_fp16.py` en el repositorio fastforks, commit `ab4505eba`
