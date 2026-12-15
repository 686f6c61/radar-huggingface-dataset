# alphaedge-ai/siglip2-so400m-patch16-512-asm-32768

## Resumen

`alphaedge-ai/siglip2-so400m-patch16-512-asm-32768` es una variante podada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, en su configuracion So400m con parches de 16x16 a 512 pixeles. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, optimizandolo para el idioma asamés (codigo `as`). El resultado es un modelo un 22,63% mas pequeno en parametros (879.392.434 frente a 1.136.555.698) y con un repo de 3,5 GB.

El modelo resuelve tareas de clasificacion de imagenes zero-shot y similitud texto-imagen mediante embeddings, y se distribuye con la libreria `sentence-transformers` y pesos en safetensors bajo licencia Apache 2.0. Su relevancia radica en que demuestra una via practica para adaptar encoders multimodales grandes a idiomas de bajos recursos reduciendo el coste de memoria sin reentrenar desde cero. La poda se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana de texto no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | asamés (`as`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano de vocabulario | 32.768 tokens (original: 256.000) |
| Resolucion de parche | 16x16, entrada 512 px |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador vision-lenguaje que combina un encoder de vision con un encoder de texto y se entrena con una funcion de perdida sigmoide (frente al softmax de CLIP). La variante So400m con patch16-512 procesa imagenes de 512 pixeles con parches de 16x16. No se dispone de detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

La innovacion principal de esta ficha es el proceso de trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el asamés y se recorto el vocabulario del tokenizador de 256.000 a 32.768 tokens (una reduccion del 87,20%). Esto elimina 257.163.264 parametros de la matriz de embeddings, reduciendo el tamano total un 22,63%. El autor advierte que el modelo puede rendir peor en otros idiomas distintos del asamés porque se eliminaron tokens poco frecuentes en el idioma objetivo.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna una imagen a etiquetas candidatas en texto sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagenes y textos comparables para recuperacion y ranking.
- Codificacion multimodal: produce representaciones vectoriales utiles para busqueda semantica cross-modal.
- Soporte multilingue limitado al asamés; el rendimiento en otros idiomas no esta garantizado.
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers` (`encode` y `similarity`).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision generativa ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en asamés: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en asamés para categorizar fotos de producto o contenido en plataformas locales sin entrenar un clasificador supervisado.
- Busqueda semantica cross-modal: generar embeddings de imagenes y descripciones en asamés con `sentence-transformers` para construir un indice vectorial que permita buscar imagenes mediante consultas textuales.
- Moderacion de contenido visual: comparar imagenes contra etiquetas de categorias sensibles en asamés para filtrar contenido en plataformas dirigidas a ese idioma.
- Organizacion de archivos multimedia: agrupar y etiquetar bibliotecas de imagenes por similitud de embeddings en un corpus en asamés, aprovechando el menor consumo de memoria del modelo podado.
- Sistemas de recomendacion visual: calcular similitudes entre imagenes y descripciones textuales para sugerir contenido relevante en aplicaciones en asamés.
- Investigacion en vision-lenguaje para idiomas de bajos recursos: servir como punto de partida para experimentos de adaptacion de encoders multimodales a idiomas con poca representacion, gracias a la reduccion de parametros y al menor coste de despliegue.
- Deteccion de duplicados y near-duplicates visuales: usar los embeddings de imagen para identificar imagenes repetidas o similares en un corpus en asamés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 879.392.434 parametros; en precision FP16/BF16 requiere aproximadamente 1,8 GB de pesos mas overhead de activaciones y el encoder de vision, por lo que se estima un consumo de 3-4 GB en FP16. En FP32 rondaria los 3,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; GPU de datacenter como A100, H100 o L40S para inferencia por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores; en GPUs de 8 GB puede requerir cuantizacion o precision reducida.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers (por ejemplo, TEI o vLLM en modo embedding si se convierte). No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-asm-32768 | 879.392.434 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | no disponible | Apache 2.0 (segun modelo base) | Hugging Face |
| SigLIP 2 So400m (otras variantes podadas) | variable | variable | no disponible | Apache 2.0 | Hugging Face |

La diferencia clave frente al modelo base de Google es el tamano: el podado reduce parametros un 22,63% y vocabulario un 87,20%, a cambio de perder cobertura multilingue fuera del asamés. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar optimizado para asamés y recortado el vocabulario, el modelo puede sesgar sus representaciones hacia ese idioma y degradar el rendimiento en otros.
- Riesgo de alucinacion: al ser un modelo de embeddings y clasificacion, no genera texto, pero las etiquetas zero-shot pueden asignarse con confianza erronea si las etiquetas candidatas no son representativas.
- Limitaciones de contexto e idioma: el rendimiento fuera del asamés no esta garantizado; el autor lo advierte explicitamente. La longitud de contexto del encoder de texto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia del modelo base de Google.
- Caveats para produccion: el modelo tiene pocas descargas (33) y 0 likes, por lo que su validacion en produccion es limitada; no se han publicado benchmarks ni evaluaciones independientes. La cuantizacion no esta documentada, lo que puede complicar el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-asm-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
