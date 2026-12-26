# jayant-taneja/uce-gemma-ONNX

## Resumen

UCE Gemma es un modelo de Universal Concept Encoder desarrollado por Kenny Peng, Jon Kleinberg y Nikhil Garg, que mapea texto a un conjunto de conceptos etiquetados y semanticamente interpretables. Esta ficha cubre la conversion no oficial a ONNX en int8 publicada por jayant-taneja, que empaqueta el modelo en un unico grafo ONNX de 368 MB (frente a los 734 MB de la version original en punto flotante). El modelo recibe IDs de token y devuelve logits para 62.311 conceptos etiquetados, ademas de un embedding de 768 dimensiones.

La arquitectura combina un backbone EmbeddingGemma 2 congelado, con mean pooling y normalizacion L2, y una capa lineal final de 62.311 x 768 con sigmoide independiente por concepto. El modelo es relevante porque permite ejecutar extraccion de conceptos interpretables en el navegador mediante ONNX Runtime con WebGPU o WebAssembly, sin depender de GPU dedicada, algo poco habitual en modelos de interpretabilidad.

La conversion cuantiza los pesos a int8 en bloques de 32 y mantiene las activaciones en float32. Segun el autor, la concordancia con el modelo original en float32 sobre 2.948 textos publicos es del 99,2 % de conceptos activos conservados, con un 1,1 % de conceptos anadidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone EmbeddingGemma 2 congelado (transformer) + capa lineal de conceptos con sigmoide independiente |
| Parametros totales | No disponible de forma explicita; la capa de conceptos es de 62.311 x 768 (aproximadamente 47,9 M de pesos) y el repo ocupa 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens por texto |
| Tipos de cuantizacion | Int8 en bloques de 32 (MatMulNBits) con escala por bloque; activaciones en float32 |
| Idiomas soportados | No disponibles de forma oficial; la evaluacion del autor incluye textos cortos en 20 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx y .onnx_data) y safetensors (concepts.q8.safetensors, opcional) |

## Arquitectura y entrenamiento

El modelo usa un backbone EmbeddingGemma 2 congelado que transforma el texto en un embedding `x` de 768 dimensiones mediante mean pooling y normalizacion L2. Sobre ese embedding se aplica una unica capa lineal con sigmoide independiente por concepto: `score = sigmoid(Wx + b)`, con `W` de dimensiones 62.311 x 768. Un concepto se considera activo si esta en el top 128 y su score supera 0,92278, umbral global establecido por los autores de UCE. Los scores no estan calibrados.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion int8 se aplica en bloques de 32 con una escala por bloque y un zero point adicional en los bloques del backbone; las activaciones se mantienen en float32 para evitar el desbordamiento de rango que se produce con float16 en EmbeddingGemma 2. El modelo requiere el prefijo `title: none | text: ` en la entrada. La salida incluye `logits` (62.311 por texto) y `sentence_embedding` (768 dimensiones, normalizado L2). Cada concepto tiene asociado un tipo: 0 semantico, 1 lexico y 2 de estructura de lenguaje.

## Capacidades

- Extraccion de conceptos etiquetados e interpretables a partir de texto, con 62.311 conceptos posibles.
- Generacion de embeddings de texto de 768 dimensiones, normalizados L2.
- Clasificacion multietiqueta con umbral global y seleccion por top 128.
- Ejecucion en navegador mediante ONNX Runtime con WebGPU o WebAssembly.
- Procesamiento de textos de hasta 8.192 tokens.
- Distincion entre conceptos semanticos, lexicos y de estructura de lenguaje.
- Uso de la capa de conceptos de forma independiente con embeddings precalculados (concepts.q8.safetensors).
- No dispone de generacion de texto, razonamiento conversacional, tool calling, vision ni audio.

## Casos de uso

- Analisis de contenido en el navegador: gracias a su formato ONNX int8 de 368 MB, el modelo puede ejecutarse en clientes web con WebGPU o WebAssembly para etiquetar texto localmente sin enviar datos a un servidor.
- Moderacion y clasificacion de contenido: la salida de conceptos activos permite filtrar textos por categorias semanticas y lexicas con umbrales configurables.
- Investigacion en interpretabilidad: la estructura de conceptos permite analizar que representaciones activa un texto y comparar el comportamiento del backbone EmbeddingGemma 2 frente a otros modelos.
- Indexacion semantica y busqueda: el embedding de 768 dimensiones permite construir indices vectoriales para recuperacion de documentos.
- Monitorizacion de discurso en redes sociales: los conceptos de tipo lexico y semantico permiten detectar temas y patrones en tweets y noticias, tal como se uso en la evaluacion del autor sobre 2.948 textos.
- Analisis multilingue de textos cortos: segun la evaluacion del autor, el modelo procesa textos en 20 idiomas, adecuado para clasificar preguntas o comentarios breves de usuarios.
- Clasificacion de resenas y encuestas: la salida por conceptos permite derivar etiquetas de sentimiento y tematica en resenas de cine o preguntas de clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta unicamente una evaluacion de concordancia con el modelo original en float32 sobre 2.948 textos publicos y 34.046 conceptos activos:

| Metrica | Este modelo (int8 ONNX) | Original en bfloat16 |
|---|---|---|
| Conceptos activos conservados | 99,2 % | 99,2 % |
| Conceptos activos anadidos | 1,1 % | 0,8 % |

Esta metrica mide la concordancia con el original, no la correccion de los conceptos.

## Requisitos de hardware

- Tamano del modelo cuantizado: 368 MB en int8, frente a 734 MB en la version original; el repositorio completo ocupa 0,5 GB.
- VRAM estimada: no disponible de forma explicita; al tratarse de un grafo ONNX de 368 MB con activaciones en float32, es ejecutable en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponibles; el autor indica compatibilidad con ONNX Runtime en WebGPU y WebAssembly, sin especificar modelos de GPU.
- Cabe en GPU consumer: si, por el tamano reducido del grafo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (Python y navegador), con ejecucion en WebGPU o WebAssembly.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jayant-taneja/uce-gemma-ONNX | No disponible (repo de 0,5 GB; capa de conceptos de 62.311 x 768) | 8.192 tokens | Concept encoder interpretable en int8 ONNX | Apache 2.0 | Hugging Face |
| klpeng/uce-gemma | No disponible | No disponible | UCE Gemma original | Apache 2.0 | Hugging Face |
| onnx-community/embeddinggemma-2-ONNX | No disponible | No disponible | Embeddings de texto (backbone base) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Es una conversion no oficial: el modelo original es obra de Kenny Peng, Jon Kleinberg y Nikhil Garg, y la cuantizacion del backbone proviene de onnx-community.
- Los scores de conceptos no estan calibrados; la activacion depende del umbral global 0,92278 y del top 128.
- La evaluacion de concordancia mide acuerdo con el original, no correccion de los conceptos.
- Requiere el prefijo exacto `title: none | text: ` en la entrada; omitirlo puede alterar los resultados.
- Evitar float16: las activaciones de EmbeddingGemma 2 superan su rango.
- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- Licencia Apache 2.0, pero Google solicita que los despliegues sigan la Gemma Prohibited Use Policy.
- No apto para generacion de texto, razonamiento o tareas conversacionales.
- Idiomas soportados no documentados oficialmente mas alla de la mencion a 20 idiomas en la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/jayant-taneja/uce-gemma-ONNX
- Modelo base: https://huggingface.co/klpeng/uce-gemma
- Pagina del metodo UCE: https://kennypeng.me/uce
- Backbone cuantizado: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Video explicativo: https://huggingface.co/jayant-taneja/uce-gemma-ONNX/resolve/main/uce-structure.mp4
