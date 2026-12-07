# fastforks/deit-base-patch16-224-fb-in1k-fp16

## Resumen

deit-base-patch16-224-fb-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes DeiT-Base (Data-efficient Image Transformer), originalmente publicado por Facebook AI y reempaquetado por timm con pesos entrenados en ImageNet-1k. Lo desarrolla el proyecto fastforks, que se limita a convertir el checkpoint original de float32 a float16 sin reentrenar ni modificar la arquitectura. El resultado es un fichero safetensors de 173,7 MB frente a los 346,3 MB del original, pensado para reducir el uso de memoria y acelerar la inferencia en GPU.

El modelo subyacente es un transformer de visión con parches de 16x16 sobre imágenes de 224x224 píxeles, con aproximadamente 86 millones de parámetros. No es un modelo generativo ni conversacional: es un clasificador de imágenes de propósito general que devuelve logits sobre las 1.000 clases de ImageNet-1k. Su relevancia es práctica: permite desplegar un backbone ViT-Base en entornos con VRAM limitada manteniendo una fidelidad numérica verificada frente al original en float32.

La conversión es selectiva: solo 50 de las 152 tensores en coma flotante se almacenan en float16; el resto (estadísticas de normalización, embeddings de posición y de tokens, tensores 0-d y 1-d, y matrices que float16 alteraría de forma apreciable) permanecen en float32. El autor documenta una verificación en la que la salida del fichero convertido es idéntica a la del original cargado y casteado a float16 en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) estilo DeiT, patch size 16x16, resolución 224x224 |
| Parametros totales | aproximadamente 86 millones (DeiT-Base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | float16 (conversion selectiva; 50 de 152 tensores en coma flotante en fp16, resto en fp32) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero unico de 173,7 MB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo DeiT-Base: divide la imagen de entrada en parches de 16x16 píxeles, los proyecta linealmente, añade embeddings de posición y los procesa con una pila de bloques transformer con atención multi-cabeza. La cabeza de clasificación produce logits sobre las 1.000 clases de ImageNet-1k. El checkpoint base, `timm/deit_base_patch16_224.fb_in1k`, corresponde a los pesos de DeiT entrenados con destilación (de ahí "Data-efficient") sobre ImageNet-1k.

Sobre el entrenamiento original no se aportan en esta información detalles adicionales (número exacto de tokens, composición del dataset, uso de RLHF/DPO), y al tratarse de un modelo de clasificación supervisada esos elementos no aplican del mismo modo que en un LLM. La innovación de esta ficha concreta no está en el entrenamiento, sino en el proceso de conversión: fastforks aplica un criterio determinista que redondea a float16 solo los tensores que no sufren degradación relevante (descarta valores con |x| > 65504 o error relativo > 1e-3), conserva nombres de claves, formas y tensores enteros, y documenta la verificación con un test golden cuyos errores medios y máximos en logits coinciden exactamente con los del original en float32 casteado.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Extracción de características visuales (backbone ViT-Base reutilizable para tareas downstream).
- Inferencia en float16 en CUDA con fidelidad numérica verificada frente al original.
- Carga directa como safetensors estándar mediante `load_state_dict` fuera del ecosistema fastforks.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes a escala en producción: el modelo devuelve logits sobre 1.000 clases y su tamaño reducido (173,7 MB) permite servirlo en GPU modestas con menor huella de memoria que el checkpoint float32.
- Backbone para fine-tuning downstream: al ser un ViT-Base estándar con nombres de claves intactos, se puede inicializar con estos pesos y ajustar para clasificación médica, industrial o de producto.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de ingestión para descartar o etiquetar categorías antes de un análisis más costoso.
- Extracción de embeddings visuales: usar las representaciones internas como entrada para búsqueda por similitud o clustering de imágenes.
- Prototipado e investigación en visión: punto de partida ligero para experimentos de interpretabilidad o comparación de arquitecturas ViT sin cargar el modelo en float32.
- Despliegue en entornos con VRAM limitada: la conversión selectiva a float16 reduce el peso del checkpoint a la mitad manteniendo la salida idéntica al original en CUDA, útil en GPUs de consumo como la RTX 5060 Ti empleada en la verificación.
- Validación de pipelines de conversión: sirve como caso de referencia para comprobar que una herramienta de cuantización no altera las salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la verificación numérica de la conversión, no métricas de precisión sobre ImageNet ni comparativas de rendimiento:

| Modo | Error medio / máximo en logits (este fichero) | Error medio / máximo en logits (original) | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | 0,00195 / 0,006228 (cota 0,02 / 0,08) | 0,00195 / 0,006228 (cota 0,02 / 0,08) | idéntica | PASS |
| kernels | 0,00223 / 0,007096 (cota 0,02 / 0,08) | 0,00223 / 0,007096 (cota 0,02 / 0,08) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 173,7 MB en disco; en memoria, con activaciones para lotes pequeños a 224x224, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para float16; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060 Ti, etc.) e incluso en GPUs de gama baja.
- Opciones de despliegue: carga directa con fastforks en float16 sobre CUDA; fuera de fastforks, safetensors estándar con `load_state_dict` y casteo al dtype del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| deit-base-patch16-224-fb-in1k-fp16 (este) | aprox. 86 M | 224x224, patch 16 | Apache-2.0 | safetensors fp16 selectivo (173,7 MB) | Conversion de timm/deit_base_patch16_224.fb_in1k sin reentrenar |
| timm/deit_base_patch16_224.fb_in1k (original) | aprox. 86 M | 224x224, patch 16 | Apache-2.0 | safetensors fp32 (346,3 MB) | Checkpoint de referencia; misma arquitectura y pesos |
| Otros ViT-Base de ImageNet-1k (por ejemplo, variantes ViT-B/16 de timm) | aprox. 86 M | 224x224, patch 16 | variable segun checkpoint | safetensors | Misma familia arquitectonica; no se dispone de datos comparativos de rendimiento en esta informacion |

No se dispone de datos de benchmarks que permitan comparar la precisión de este modelo frente a alternativas; la única comparación documentada es la equivalencia numérica con el checkpoint original.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a 1.000 clases de ImageNet-1k: no genera texto, no responde preguntas y no admite instrucciones.
- No apto para tareas generativas, agentes, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de los pesos originales de DeiT; no se documenta ningún análisis de sesgo en esta información.
- Riesgo de clasificación errónea fuera de la distribución de ImageNet (imágenes médicas, industriales o de dominios muy específicos) sin fine-tuning previo.
- La conversión a float16 es selectiva y verificada, pero solo se ha validado en CUDA con una GPU concreta; el comportamiento en otros backends o dispositivos no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero la autoría de los pesos originales sigue siendo de sus autores; el aviso NOTICE del repositorio describe el cambio realizado.
- Proyecto fastforks no afiliado a los autores originales; soporte y mantenimiento limitados (0 descargas y 0 likes en el momento de la consulta).
- No hay información sobre idiomas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/deit-base-patch16-224-fb-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/deit_base_patch16_224.fb_in1k/tree/b78cc5532a69df6bcad9c3a8d76653fd20b31ac6
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
