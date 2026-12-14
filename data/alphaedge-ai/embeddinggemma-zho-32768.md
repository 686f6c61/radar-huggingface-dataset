# alphaedge-ai/embeddinggemma-zho-32768

## Resumen

embeddinggemma-zho-32768 es una version recortada (trimmed) de google/embeddinggemma-300m, un modelo de embeddings de texto desarrollado originalmente por Google. Lo publica el usuario alphaedge-ai en Hugging Face y aplica la tecnica de trimming de vocabulario para especializarlo en chino (zh), reduciendo el vocabulario de 262.144 a 32.768 tokens. El resultado es un modelo un 57,27% mas pequeno en parametros (de 307,5M a 131,4M) y un 87,50% menos de vocabulario.

El modelo resuelve el problema de desplegar un encoder de embeddings multilingue en entornos con recursos limitados cuando solo se necesita un idioma concreto: al eliminar los tokens no relevantes para chino, se reduce el peso del repositorio a 0,5 GB y se acelera la inferencia sin perder la arquitectura original. Es relevante ahora porque el trimming se ha consolidado como una tecnica practica de compresion de modelos de embeddings, y este checkpoint sirve como ejemplo reproducible aplicado a un modelo de Google publicado en 2025.

Se distribuye en formato sentence-transformers con pesos safetensors, bajo licencia Gemma, y esta pensado para tareas de similitud semantica y recuperacion de informacion en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), encoder para embeddings de texto |
| Parametros totales | 126.702.336 (metadatos Hub); 131.420.928 segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el sufijo 32768 del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; el modelo base figura como quantized en los metadatos) |
| Idiomas soportados | Chino (zh) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Pipeline | sentence-similarity |
| Libreria | sentence-transformers |
| Modelo base | google/embeddinggemma-300m |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de EmbeddingGemma, un encoder basado en Gemma 3 (gemma3_text) disenado para generar representaciones vectoriales de texto. Sobre esa base, el autor aplico trimming de vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes para chino y se recorto el vocabulario de 262.144 a 32.768 tokens, eliminando el 87,50% de las entradas. Esto reduce los parametros del modelo un 57,27%, pasando de 307,5M a 131,4M.

No se detalla en la informacion disponible si hubo reentrenamiento adicional tras el recorte, ni datos sobre el proceso de preentrenamiento original de EmbeddingGemma (numero de tokens, composicion del dataset, RLHF/DPO). El modelo base emplea las tecnicas de entrenamiento descritas en el paper de EmbeddingGemma (arXiv:2509.20354), pero esta ficha no dispone de esos detalles. La innovacion destacable de este checkpoint concreto es la aplicacion de trimming como metodo de compresion orientado a un solo idioma.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y busqueda.
- Codificacion diferenciada de consultas y documentos mediante encode_query y encode_document.
- Recuperacion de informacion (retrieval) y ranking por similitud coseno.
- Especializacion en chino: el vocabulario recortado esta optimizado para texto en chino.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo exclusivamente de embeddings.
- No dispone de modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en chino dentro de aplicaciones corporativas: el modelo genera embeddings de consultas y documentos para un motor de recuperacion, con un repositorio de solo 0,5 GB facil de desplegar en servidores modestos.
- Sistemas de preguntas y respuestas sobre base documental (RAG) en chino: se usa encode_query y encode_document para indexar fragmentos y recuperar los mas relevantes antes de pasar el contexto a un LLM generativo.
- Deduplicacion y agrupacion de documentos chinos: los embeddings permiten calcular similitudes y agrupar textos casi identicos en pipelines de limpieza de datos.
- Clasificacion de textos por similitud con prototipos: se generan embeddings de etiquetas o ejemplos representativos y se asigna la clase mas cercana a cada documento nuevo.
- Recomendacion de contenido en chino: se indexan articulos o productos y se recomiendan los mas similares a la consulta o al historial del usuario.
- Moderacion y deteccion de duplicados en foros o comentarios: la similitud entre embeddings permite identificar mensajes repetidos o spam sin necesidad de un modelo generativo.
- Despliegue en edge o entornos con poca memoria: al ser un 57,27% mas pequeno que el original, cabe en contenedores ligeros y reduce el coste de inferencia en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 126,7M de parametros; en fp32 ocupa aproximadamente 0,5 GB de pesos, en fp16 unos 0,25 GB y en int8 unos 0,13 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja o integradas.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference, endpoints de Hugging Face; tambien es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| embeddinggemma-zho-32768 | 126,7M-131,4M | 32.768 | zh | Gemma | No disponible |
| google/embeddinggemma-300m | 307,5M | 262.144 | Multilingue | Gemma | No disponible |
| Otros modelos de embeddings en chino | No disponible | No disponible | zh | No disponible | No disponible |

El modelo base google/embeddinggemma-300m es la alternativa directa: conserva el vocabulario completo y el soporte multilingue, pero pesa un 57,27% mas. Para tareas exclusivamente en chino, el checkpoint recortado ofrece un despliegue mas ligero a cambio de perder cobertura de otros idiomas. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en chino; su rendimiento en otros idiomas no esta garantizado y probablemente sea degradado tras el recorte de vocabulario.
- Es un modelo de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa del impacto del trimming en la calidad de las representaciones.
- La licencia Gemma impone restricciones de uso comercial y obliga a aceptar los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- El proceso de trimming puede haber eliminado tokens utiles para dominios especializados en chino (terminologia tecnica, nombres propios, jerga), lo que puede afectar a la calidad en esos casos.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero si puede producir similitudes poco fiables en textos fuera de dominio.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar el limite real antes de indexar documentos largos.
- El repositorio tiene pocas descargas (23) y ningun like, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-zho-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
