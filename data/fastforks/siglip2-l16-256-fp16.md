# fastforks/siglip2-l16-256-fp16

## Resumen

`siglip2-l16-256-fp16` es una conversion a float16 del checkpoint `timm/vit_large_patch16_siglip_256.v2_webli`, un modelo de vision Transformer (ViT-Large, parche 16, resolucion 256) de la familia SigLIP 2 publicado originalmente por Google y reempaquetado por la libreria `timm`. El modelo original es un codificador de imagenes y texto entrenado con objetivo SigLIP (sigmoide sobre pares imagen-texto), pensado para producir embeddings multimodales alineados y servir como columna vertebral (backbone) en tareas de vision-lenguaje.

Esta ficha concreta no es un modelo nuevo ni un reentrenamiento: es un artefacto de pesos en precision reducida (float16) generado por el proyecto `fastforks`, cuyo objetivo es acelerar la carga y la inferencia en CUDA reduciendo el tamano del fichero de 1263,9 MB a 633,1 MB. El autor declara que la conversion es determinista, que no se ha reentrenado nada y que las salidas verificadas son identicas a las del original en float32.

Su relevancia es practica: permite desplegar el codificador SigLIP 2 Large con la mitad de memoria de pesos y sin perdida medible de calidad en las comprobaciones publicadas, lo que facilita su uso como extractor de caracteristicas en pipelines de busqueda multimodal, clasificacion zero-shot o como torre de vision en sistemas VLM. La licencia Apache-2.0 del checkpoint original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolucion 256), familia SigLIP 2 |
| Parametros totales | no disponible (repo de 633,1 MB en float16; el original float32 ocupa 1263,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no se especifica longitud de texto) |
| Tipos de cuantizacion | float16 (103 de 306 tensores en float16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`siglip2-l16-256-fp16.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de tipo ViT-Large con parches de 16x16 y entrada de 256x256 pixeles, correspondiente al checkpoint `vit_large_patch16_siglip_256.v2_webli` de `timm`. Se trata de la variante SigLIP 2 (v2) entrenada sobre el dataset WebLI, con objetivo de aprendizaje contrastivo sigmoide en lugar de softmax, lo que permite entrenar con pares imagen-texto sin necesidad de normalizacion global por lote. El modelo actua como codificador de imagenes (y, en su forma completa, tambien de texto) para generar embeddings alineados.

El artefacto de esta ficha no aporta entrenamiento nuevo: es una conversion de precision. Segun la model card, cada valor float16 es el redondeo del float32 original, y se conservan en float32 los tensores que float16 degradaria de forma apreciable (estadisticas de normalizacion, embeddings de posicion y de tokens, tensores 0-d y 1-d, y matrices con valores fuera de rango o error relativo superior a 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian. El script de conversion (`convert_fp16.py`, commit `8041d39f4` del repositorio `fastforks`) es determinista.

## Capacidades

- Extraccion de caracteristicas visuales: genera `last_hidden_state` y embeddings de imagen utilizables para tareas downstream.
- Alineamiento imagen-texto: al proceder de SigLIP 2, soporta similitud imagen-texto para busqueda y clasificacion zero-shot (siempre que se use junto con la torre de texto correspondiente).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Base para sistemas de recuperacion multimodal (image retrieval, text-to-image).
- Uso como torre de vision en arquitecturas VLM que requieran un codificador SigLIP 2 Large.
- Inferencia en float16 sobre CUDA con resultados identicos al original en las pruebas publicadas.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Busqueda de imagenes por texto: usar los embeddings de imagen del modelo junto con la torre de texto SigLIP 2 para indexar un catalogo y recuperar imagenes por consulta semantica; el formato float16 reduce el coste de memoria del indice y de la inferencia.
- Clasificacion zero-shot en produccion: etiquetar imagenes sin entrenamiento especifico comparando embeddings de imagen con prompts de clase, aprovechando la precision float16 para servir en GPUs de gama media.
- Moderacion de contenido visual: calcular embeddings de imagenes entrantes y compararlos contra un conjunto de referencia de contenido no permitido, con latencia reducida gracias al checkpoint fp16.
- Backbone en pipelines VLM: integrar el codificador como torre de vision en un sistema multimodal propio, sustituyendo el float32 por este fichero para ahorrar VRAM sin cambiar el codigo de carga (`load_state_dict` castea automaticamente).
- Deduplicacion y clustering de imagenes: generar embeddings y agrupar por similitud coseno en conjuntos de datos grandes; el menor tamano del fichero facilita el despliegue en multiples nodos.
- Prototipado en estaciones de trabajo con GPU consumer: cargar el modelo en una RTX 5060 Ti u similar en float16, tal como valido el autor, para experimentar con recuperacion multimodal sin infraestructura dedicada.
- Extraccion de caracteristicas para modelos downstream: usar `last_hidden_state` como entrada de clasificadores o detectores ligeros entrenados sobre las representaciones de SigLIP 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet, COCO, etc.) en la informacion disponible. La model card unicamente reporta verificaciones de equivalencia numerica entre este fichero y el original float32:

| Modo | Este fichero: error medio / maximo | Original: error medio / maximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,006765 / 0,03579 (cota 0,011 / 0,054) | last_hidden_state: 0,006765 / 0,03579 (cota 0,011 / 0,054) | identica | PASS |
| kernels | last_hidden_state: 0,01865 / 0,1003 (cota 0,028 / 0,16) | last_hidden_state: 0,01865 / 0,1003 (cota 0,028 / 0,16) | identica | PASS |

La verificacion se realizo el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB para los pesos en float16 (633,1 MB de fichero) mas activaciones y buffers; el original float32 requiere el doble de pesos (1263,9 MB).
- GPU recomendadas: cualquier GPU CUDA con al menos 2-4 GB de VRAM para inferencia en float16; el autor valido el modelo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con soporte CUDA (RTX 30xx, 40xx, 50xx y equivalentes).
- Opciones de despliegue: la libreria `fastforks` (carga nativa en float16 sobre CUDA); alternativamente, cualquier framework que cargue safetensors y aplique `load_state_dict` con casteo al dtype del modelo (PyTorch, timm). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/siglip2-l16-256-fp16` | ViT-Large (no detallado) | 256x256 | float16 mixto | Apache-2.0 | Hugging Face |
| `timm/vit_large_patch16_siglip_256.v2_webli` (original) | ViT-Large (no detallado) | 256x256 | float32 | Apache-2.0 | Hugging Face |
| SigLIP 2 Base (variante menor) | ViT-Base (no detallado) | 256x256 | float32 | Apache-2.0 | Hugging Face (timm / Google) |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. Frente al checkpoint original, la diferencia es exclusivamente de precision y tamano, con equivalencia numerica verificada; frente a la variante Base, el modelo Large ofrece mayor capacidad a cambio de mas computo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; es un codificador de caracteristicas. No debe evaluarse con benchmarks de generacion.
- La conversion a float16 mantiene 203 de 306 tensores en float32; el ahorro de memoria es real pero no total.
- Riesgo de sesgo: el entrenamiento original sobre WebLI puede incorporar sesgos de los datos web; no se documenta ninguna mitigacion en esta ficha.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud imagen-texto puede producir falsos positivos en clasificacion zero-shot.
- Limitaciones de idioma: no se especifican idiomas soportados para la torre de texto.
- Licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversion es de los mantenedores de `fastforks`.
- `fastforks` no esta afiliado a los autores originales; el artefacto es una re-publicacion no oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- Para usar el modelo fuera de la libreria `fastforks` hay que castear manualmente los tensores float16 al dtype del modelo al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/siglip2-l16-256-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/vit_large_patch16_siglip_256.v2_webli/tree/19c59e9f40a22029e4116ea7a0f03e38e13a17c3
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Referencia de licencia en timm (variante Base): https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
