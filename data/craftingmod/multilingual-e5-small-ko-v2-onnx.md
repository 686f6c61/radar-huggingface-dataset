# craftingmod/multilingual-e5-small-ko-v2-onnx

## Resumen
`craftingmod/multilingual-e5-small-ko-v2-onnx` es una conversión a ONNX del modelo de embeddings de texto `dragonkue/multilingual-e5-small-ko-v2`, una adaptación al coreano de la familia Multilingual E5 Small de Microsoft. El modelo original pertenece a la serie E5 (Embeddings from bidirectional Encoders, en su variante small), basada en una arquitectura BERT con 12 capas y parametros en el rango de las decenas de millones. Su proposito principal es generar representaciones vectoriales densas para busqueda semantica, recuperacion de informacion y agrupamiento de textos en coreano.

La conversión corre a cargo del usuario `craftingmod`, que publica pesos en formato ONNX con cuantización INT8 y FP16 parcial, lo que reduce el tamano del repositorio a unos 0,4 GB. Esto facilita el despliegue en entornos de inferencia en produccion como ONNX Runtime, sin necesidad de dependencias de PyTorch. Es relevante para desarrolladores que necesitan un encoder de embeddings ligero para pipelines RAG, sistemas de busqueda o clasificacion de textos en coreano sobre infraestructura CPU o GPU modesta.

Al tratarse de un modelo de embeddings y no de un modelo generativo, no dispone de ventana de contexto conversacional en el sentido habitual, sino de una longitud maxima de secuencia limitada (tipicamente 512 tokens en la familia E5). El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder bidireccional, base de la familia Multilingual E5 Small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se asume la de la familia E5 Small, tipicamente 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | INT8 y FP16 (conversion parcial de pesos) |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo subyacente, `dragonkue/multilingual-e5-small-ko-v2`, es una adaptacion al coreano de la familia Multilingual E5 Small, una serie de encoders BERT entrenados con un objetivo de aprendizaje contrastivo para generar embeddings de frase y pasaje. La model card del repositorio no aporta detalles sobre el proceso de entrenamiento, el volumen de tokens utilizados ni si se aplicaron tecnicas de ajuste como distillation o contrastive fine-tuning especificas para el coreano.

La contribucion de este repositorio no es el entrenamiento, sino la conversion a ONNX. Segun la model card, los pesos se han convertido a INT8 y FP16 (solo para algunos de los pesos), reduciendo el tamano del repositorio a aproximadamente 0,4 GB. No se indica que se haya aplicado cuantizacion dinamica o estatica, ni si el archivo ONNX resultante es compatible con las salidas de embedding estandar del modelo original.

## Capacidades
- Generacion de embeddings densos para textos en coreano.
- Busqueda semantica y recuperacion de informacion (retrieval) sobre documentos en coreano.
- Agrupamiento (clustering) y deduplicacion de textos por similitud vectorial.
- Clasificacion de textos por similitud con etiquetas o ejemplos de referencia (zero-shot classification).
- Soporte para pipelines RAG como componente de recuperacion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode) ni procesamiento de audio.

## Casos de uso
- Busqueda semantica en coreano: el modelo genera embeddings de consultas y pasajes para un motor de retrieval vectorial, permitiendo recuperar documentos por significado y no solo por coincidencia de palabras clave. Es adecuado por su tamano reducido y su foco en el idioma coreano.
- Pipelines RAG para documentacion en coreano: se utiliza el encoder para indexar fragmentos de documentos en una base vectorial (FAISS, Qdrant, etc.) y recuperar los fragmentos relevantes antes de pasarlos a un modelo generativo.
- Deduplicacion de noticias o registros: se calculan embeddings de cada texto y se agrupan por similitud coseno para detectar duplicados o contenidos casi identicos en un corpus coreano.
- Clasificacion zero-shot de feedback de usuarios: se comparan embeddings de comentarios con embeddings de categorias predefinidas (queja, sugerencia, incidencia tecnica) para enrutar tickets sin entrenamiento supervisado.
- Despliegue en entornos sin PyTorch: al estar en ONNX, el modelo puede ejecutarse con ONNX Runtime en servidores con recursos limitados o en entornos de produccion donde no se desea cargar el stack completo de PyTorch.
- Indexacion offline de grandes colecciones: la cuantizacion INT8 y el formato ONNX facilitan ejecutar la extraccion de embeddings en lotes sobre CPU, reduciendo el coste frente a un modelo de mayor tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta. Con un repo de 0,4 GB en ONNX (INT8/FP16 parcial), la inferencia puede ejecutarse en CPU y en GPU con menos de 1 GB de memoria en la mayoria de configuraciones.
- GPU recomendadas: no se especifican. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o GPU de datacenter (A100, H100, T4) puede ejecutar el modelo; el cuello de botella sera el throughput de lotes, no la memoria.
- Compatibilidad con GPU consumer: si, el modelo cabe sobradamente en cualquier GPU consumer moderna dada su huella de memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y potencialmente servidores de embeddings compatibles con ONNX como Triton Inference Server. No se confirma soporte directo en vLLM, Ollama, TGI ni llama.cpp (este ultimo no aplica a encoders ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| craftingmod/multilingual-e5-small-ko-v2-onnx | no disponible | no disponible | no disponible | Apache 2.0 | ONNX, repositorio de 0,4 GB |
| dragonkue/multilingual-e5-small-ko-v2 (original) | no disponible | no disponible | no disponible | no disponible en la info | Hugging Face, PyTorch |
| multilingual-e5-small (Microsoft) | no disponible en la info del repositorio | no disponible | no disponible | Apache 2.0 (segun familia E5, no confirmado en esta ficha) | Hugging Face |
| e5-small (intfloat) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks especificos para esta conversion ni para el modelo base en la informacion proporcionada. La comparativa con alternativas como `intfloat/multilingual-e5-small` solo puede establecerse a nivel de familia, sin cifras verificables.

## Limitaciones y advertencias
- La model card no detalla el proceso de cuantizacion; la cuantizacion INT8 puede introducir perdida de precision en los embeddings frente al modelo original en FP32.
- El modelo esta orientado exclusivamente al idioma coreano (tag `ko`); su uso en castellano u otros idiomas puede degradar la calidad de los embeddings.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo representaciones vectoriales.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- Al tratarse de un repositorio con 0 descargas y 0 likes en el momento de la ficha, no existe validacion comunitaria del funcionamiento de la conversion.
- La longitud maxima de secuencia no se indica; textos largos podrian truncarse sin aviso segun la configuracion del pipeline.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base (`dragonkue/multilingual-e5-small-ko-v2`) mantiene la misma licencia, ya que la model card no la explicita.
- En produccion, es recomendable comparar la similitud coseno de este modelo ONNX cuantizado frente al modelo original antes de sustituirlo en un pipeline existente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/craftingmod/multilingual-e5-small-ko-v2-onnx
- Modelo base: https://huggingface.co/dragonkue/multilingual-e5-small-ko-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
