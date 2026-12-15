# alphaedge-ai/siglip2-so400m-patch16-512-swh-16384

## Resumen

`siglip2-so400m-patch16-512-swh-16384` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por alphaedge-ai. El modelo original pertenece a la familia SigLIP 2 de Google, que combina un encoder de imagenes ViT con un encoder de texto para tareas de similitud imagen-texto y clasificacion zero-shot. La poda consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, conservando los tokens mas frecuentes en suajili (swh).

El resultado es un modelo un 24,29% mas pequeno en numero de parametros (860,5 millones frente a 1.136,5 millones) y con una huella de memoria notablemente menor, pensado para despliegues en entornos con recursos limitados y para el idioma suajili. La reduccion del vocabulario implica que el modelo puede degradarse en otros idiomas, ya que se han eliminado tokens poco frecuentes en la lengua objetivo.

Es relevante porque demuestra una tecnica practica de compresion de modelos multimodales sin reentrenamiento completo, util para equipos que necesitan servir modelos de vision-lenguaje en produccion con restricciones de VRAM y un dominio linguistico acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder de vision ViT + encoder de texto, patch 16, resolucion 512) |
| Parametros totales | 860.518.066 (original: 1.136.555.698) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | suajili (swh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2: un encoder de imagenes basado en Vision Transformer con parches de 16x16 a resolucion 512 y un encoder de texto, entrenados de forma conjunta con una funcion de perdida sigmoidea sobre pares imagen-texto. El modelo base fue entrenado por Google con datos multilingues y tecnicas de localizacion y comprension semantica descritas en el paper de SigLIP 2 (arXiv:2502.14786).

Sobre ese modelo base, alphaedge-ai aplico el metodo de trimming documentado por Hugging Face: se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en suajili y se recorto el vocabulario de 256.000 a 16.384 entradas (reduccion del 93,60%). No se indica si hubo reentrenamiento adicional de los pesos tras la poda, ni datos sobre RLHF o DPO; al tratarse de un modelo de embeddings y clasificacion, estos metodos no aplican de forma habitual.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en suajili.
- Generacion de embeddings de imagen y de texto para calculo de similitud coseno.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Busqueda semantica multimodal en suajili.
- Integracion con las librerias `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento conversacional.
- No dispone de tool calling ni soporte de agentes.
- Capacidad multilingue limitada al suajili por la reduccion de vocabulario.

## Casos de uso

- Clasificacion automatica de imagenes en suajili: el pipeline de zero-shot permite etiquetar fotos con categorias definidas por el usuario sin entrenamiento adicional, util en catalogacion de archivos o moderacion de contenido en paises de habla suajili.
- Busqueda visual en comercio electronico: generar embeddings de producto (imagen y descripcion en suajili) para recuperacion semantica en un motor de busqueda, aprovechando el menor consumo de memoria del modelo podado.
- Organizacion de archivos fotograficos: indexar grandes volumenes de imagenes con etiquetas en suajili y permitir consultas por similitud texto-imagen.
- Moderacion de contenido multimodal: comparar imagenes entrantes con descripciones de categorias prohibidas en suajili para filtrar contenido en plataformas regionales.
- Accesibilidad: generar descripciones o etiquetas de imagenes para usuarios suajiliparlantes en aplicaciones de lectura asistida.
- Investigacion en vision-lenguaje de bajos recursos: servir como punto de partida para experimentos de adaptacion de modelos SigLIP 2 a idiomas africanos con presupuesto de GPU reducido.
- Despliegue en el borde: al ocupar aproximadamente 3,4 GB en safetensors (y menos cuantizado), es viable en GPUs de consumo para inferencia por lotes de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de compresion (reduccion de vocabulario del 93,60% y de parametros del 24,29%) y afirma que el modelo podado "deberia rendir de forma similar" al original en suajili, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 3,5 GB para los pesos, mas overhead de activaciones; en fp16/bf16 aproximadamente 1,8-2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp16; A100, H100 o L40S para servir en produccion con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 o incluso GPUs integradas con 4-6 GB en cuantizacion de 8 bits.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y exportacion a ONNX o TensorRT para inferencia optimizada. No se documenta soporte especifico de vLLM, llama.cpp u Ollama (no son formatos GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-swh-16384 | 860,5 M | 16.384 | suajili | Apache 2.0 | no disponible |
| google/siglip2-so400m-patch16-512 | 1.136,5 M | 256.000 | multilingue | Apache 2.0 | no disponible |
| SigLIP 2 base (so400m) sin podar | 1.136,5 M | 256.000 | multilingue | Apache 2.0 | no disponible |
| CLIP ViT-L/14 (referencia) | ~428 M | 49.152 | ingles | MIT | 77 tokens de texto |

La ventaja principal del modelo podado es el menor consumo de memoria y un vocabulario especializado en suajili; la contrapartida es la perdida de cobertura multilingue frente al SigLIP 2 original. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens puede degradar el rendimiento en idiomas distintos del suajili, tal como advierte la propia model card.
- Riesgo de alucinacion en etiquetas: al ser un modelo de similitud, puede asignar etiquetas erroneas con puntuaciones altas si las categorias candidatas no estan bien definidas.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, codigo o dialogo.
- No se han publicado evaluaciones cuantitativas que confirmen el rendimiento tras la poda.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del dataset de minado.
- El modelo tiene muy pocas descargas y ningun "like", lo que sugiere poca validacion comunitaria; se recomienda evaluar en el caso de uso concreto antes de llevarlo a produccion.
- No se documenta la longitud de contexto del encoder de texto ni el numero maximo de tokens por descripcion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-swh-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
