# alphaedge-ai/siglip2-so400m-patch16-512-ita-32768

## Resumen

`siglip2-so400m-patch16-512-ita-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada para italiano mediante reduccion del vocabulario de 256.000 a 32.768 tokens. El resultado es un modelo un 22,63% mas pequeno en parametros (879.392.434 frente a 1.136.555.698) con una huella de memoria notablemente menor, pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del italiano y eliminar el resto del vocabulario. El modelo conserva la arquitectura y los pesos del original salvo por la capa de embeddings recortada, por lo que se espera un rendimiento similar al original en italiano, pero degradado en otros idiomas.

Es relevante porque demuestra una via practica de reducir el coste de despliegue de encoders vision-lenguaje multilingues en entornos de produccion con un solo idioma objetivo, manteniendo licencia Apache 2.0 y compatibilidad con `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT + encoder de texto) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos del Hub: tamano del repo 3,5 GB, libreria `sentence-transformers`, pipeline `zero-shot-image-classification`, region `eu`, 29 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del original `google/siglip2-so400m-patch16-512`: un codificador de vision tipo ViT con parches de 16x16 y resolucion de entrada 512x512, junto con un codificador de texto, entrenados de forma conjunta con la funcion de perdida sigmoidea de SigLIP 2 (que sustituye al softmax por pares imagen-texto). El articulo de referencia es *SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features* (arXiv:2502.14786).

La innovacion respecto al original es exclusivamente la poda del vocabulario: se pasa de 256.000 a 32.768 tokens (reduccion del 87,20%), lo que reduce el numero total de parametros un 22,63%. La seleccion de tokens se hizo minando 200.000 textos en italiano del dataset `lbourdois/fineweb-2-trimming`. No se ha realizado un reentrenamiento completo posterior a la poda segun la informacion disponible; el modelo resultante es una version cuantizada/podada del base, tal como indica el tag `base_model:quantized`.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en italiano.
- Similitud texto-imagen mediante embeddings (compatible con `SentenceTransformer.encode` y `similarity`).
- Generacion de embeddings de imagen y de texto para busqueda multimodal y recuperacion.
- Capacidades multilingues: limitadas al italiano; el vocabulario recortado elimina tokens de otros idiomas.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos de producto en italiano: el modelo permite asignar etiquetas candidatas en italiano sin entrenamiento adicional, gracias a su pipeline `zero-shot-image-classification`.
- Moderacion de contenido visual con etiquetas en italiano: se pueden definir categorias (por ejemplo, "contenido violento", "desnudos", "armas") y obtener puntuaciones de similitud para filtrar imagenes.
- Busqueda multimodal en italiano: indexar imagenes mediante embeddings y recuperarlas a partir de consultas textuales en italiano usando la similitud coseno de `sentence-transformers`.
- Organizacion de archivos fotograficos o bibliotecas de medios: clasificar lotes de imagenes en categorias definidas por el usuario en italiano, reduciendo el coste de almacenamiento frente al modelo original.
- Deteccion de imagenes relevantes en flujos de redes sociales o foros italianos: filtrar y priorizar contenido visual segun etiquetas predefinidas antes de pasarlo a un sistema de revision humana.
- Sistemas de recomendacion visual: calcular embeddings de imagenes y textos en italiano para emparejar productos con descripciones, aprovechando la reduccion de memoria para despliegue en servidores modestos.
- Anotacion asistida de datasets: preetiquetar imagenes con categorias en italiano para acelerar la creacion de conjuntos de datos supervisados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB de pesos, mas overhead de activaciones; en fp16/bf16 alrededor de 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (RTX 3050, RTX 4060, RTX 3060, etc.) en fp16; en cuantizacion de 8 bits o 4 bits puede caber en GPUs con 2-3 GB.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a ONNX o TensorRT para produccion; no se menciona soporte especifico de vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-ita-32768` | 879.392.434 | 32.768 | italiano | Apache 2.0 | no disponible |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | no disponible |
| Otros modelos SigLIP 2 podados (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos podados comparables. La diferencia principal es la reduccion del 22,63% en parametros y del 87,20% en vocabulario, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no italianos, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, razonamiento, codigo ni agentes.
- Riesgo de alucinacion en clasificacion zero-shot: las etiquetas candidatas deben ser claras y en italiano; etiquetas ambiguas o fuera de dominio pueden producir puntuaciones poco fiables.
- Sesgos heredados del modelo base SigLIP 2 y de los datos de entrenamiento originales; no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- El modelo se publica como version podada sin reentrenamiento posterior segun la informacion disponible; conviene validar el rendimiento en el dominio concreto antes de produccion.
- No se dispone de datos de benchmarks que avalen la equivalencia de rendimiento frente al original en italiano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-ita-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2: https://arxiv.org/abs/2502.14786
