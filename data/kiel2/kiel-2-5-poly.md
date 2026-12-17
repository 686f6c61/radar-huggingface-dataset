# kiel2/Kiel-2.5-Poly

## Resumen

Kiel-2.5-Poly es un modelo de embeddings densos multilingue desarrollado por KielTech, construido sobre `BAAI/bge-m3` y afinado mediante QLoRA acelerado con Unsloth. Su funcion es proyectar frases, bloques de codigo y descripciones de vulnerabilidades de seguridad en un espacio vectorial denso para tareas de similitud semantica, recuperacion y busqueda.

El modelo cubre tres dominios que rara vez se abordan conjuntamente en un mismo encoder: texto multilingue, codigo Python y razonamiento sobre seguridad (trazas de analisis de vulnerabilidades como JWT, SQLi, XSS y path traversal). Esto lo orienta a pipelines de RAG, auditoria automatizada de codigo y recuperacion cross-lingue.

La relevancia practica reside en que hereda la ventana de contexto de 8.192 tokens de bge-m3 y la reduce a un vector de 768 dimensiones, lo que abarata el almacenamiento en indices vectoriales frente a alternativas de mayor dimensionalidad. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (backbone de `BAAI/bge-m3`), encoder tipo transformer |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens |
| Tipos de cuantizacion | 4-bit (bitsandbytes, QLoRA en el ajuste); no se documentan otras |
| Idiomas soportados | multilingue y ingles (etiquetas `multilingual`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

Datos adicionales: dimensionalidad de salida de 768, funcion de similitud coseno, pipeline `feature-extraction`, libreria `sentence-transformers`, compatible con Text Embeddings Inference (TEI) y endpoints.

## Arquitectura y entrenamiento

El modelo parte del backbone XLM-RoBERTa de `BAAI/bge-m3`, un encoder transformer multilingue, y se ajusta con QLoRA en 4 bits mediante Unsloth. La funcion de perdida empleada es Multiple Negatives Ranking Loss, habitual en el entrenamiento de modelos de recuperacion densa con tripletas.

El conjunto de ajuste consta de 40.000 muestras equilibradas en cuatro dominios: tripletas QQP (parafrasis y similitud semantica), corpus All-NLI (implicacion logica), CodeSearchNet (alineamiento entre codigo Python y documentacion) y un corpus curado de trazas de razonamiento sobre seguridad (analisis y mitigacion de vulnerabilidades en JWT, SQLi, XSS y path traversal). No se documentan datos sobre numero total de tokens de entrenamiento, composicion exacta por dominio ni fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases, parrafos y bloques de codigo.
- Similitud semantica cross-lingue sobre texto multilingue.
- Recuperacion densa para RAG sobre corpus multilingues.
- Alineamiento codigo-documentacion en Python (heredado del ajuste con CodeSearchNet).
- Recuperacion y comparacion de descripciones de vulnerabilidades y trazas de analisis de seguridad.
- Compatible con indices vectoriales y con el pipeline de `sentence-transformers` (metodos `encode` y `similarity`).
- Soporte de despliegue via Text Embeddings Inference y endpoints compatibles.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM; su papel en un agente es el de recuperador.

## Casos de uso

- RAG multilingue: indexar documentacion en varios idiomas y recuperar los fragmentos mas relevantes para la consulta del usuario, aprovechando la ventana de 8.192 tokens para trocear documentos largos sin perder contexto.
- Busqueda semantica de codigo: localizar funciones o fragmentos Python relevantes a partir de una descripcion en lenguaje natural, gracias al ajuste sobre CodeSearchNet.
- Auditoria de seguridad asistida: recuperar avisos, patrones y mitigaciones similares a una vulnerabilidad detectada (JWT mal validado, SQLi, XSS, path traversal) para alimentar un informe o un asistente de revision.
- Deduplicacion y agrupacion de incidencias: comparar descripciones de tickets o alertas de seguridad y agrupar las que representan el mismo problema mediante similitud coseno.
- Clasificacion y enrutado de consultas: usar los embeddings como entrada de un clasificador ligero para dirigir peticiones a colas o equipos especializados.
- Construccion de indices vectoriales de bajo coste: al producir vectores de 768 dimensiones en lugar de otros mayores, reduce el espacio en memoria y el coste de busqueda en bases como FAISS, Qdrant o Milvus.
- Filtrado previo en pipelines de revision de codigo: recuperar documentacion o fragmentos relacionados con un cambio propuesto antes de pasarlo a un revisor humano o a un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un encoder XLM-RoBERTa de la familia bge-m3 en precision FP16 ocupa del orden de 1-2 GB de pesos; el repo ocupa 0,7 GB en safetensors. Cualquier cifra concreta debe medirse en el entorno de despliegue.
- GPU recomendadas: no se especifican. Por tamano, el modelo es apto para GPU consumer (RTX 3060, RTX 4090) y para GPU de datacenter (A100, H100) cuando se requiere alto throughput por lotes.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16; no confirmado por el autor.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles; el autor no documenta recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el ejemplo de la model card incluye un parche de compatibilidad que simula el paquete `torchao` para satisfacer la comprobacion de version de PEFT. Conviene revisar la version de `peft`, `torchao` y `sentence-transformers` antes de desplegar, ya que ese parche es un workaround y no una dependencia estable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-2.5-Poly | no disponible | 8.192 tokens | 768 | Apache 2.0 | Ajuste sobre bge-m3 con foco en codigo Python y seguridad |
| BAAI/bge-m3 | no disponible | 8.192 tokens | 1.024 | MIT | Modelo base; multilingue, denso, disperso y multi-vector |
| Modelos de la familia bge-m3 ajustados | no disponible | 8.192 tokens | variable | variable | Depende del autor del ajuste |
| Otros encoders multilingues de recuperacion | no disponible | variable | variable | variable | No se dispone de datos verificados en la informacion proporcionada |

La comparativa cuantitativa de rendimiento no esta disponible porque el autor no publica resultados de benchmarks.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no razona de forma autonoma y no soporta tool calling ni agentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de recuperaciones erroneas si el corpus de indexado es ruidoso o si la consulta cae fuera del dominio de ajuste.
- Sesgos conocidos: no documentados por el autor; al heredar el backbone XLM-RoBERTa y los corpus de ajuste (QQP, All-NLI, CodeSearchNet), puede arrastrar los sesgos de esos conjuntos.
- Cobertura de idiomas: la etiqueta declara `multilingual` y `en`, pero no se detalla la lista de idiomas evaluados ni su calidad relativa.
- Dominio de codigo: el ajuste se realizo sobre Python (CodeSearchNet); el rendimiento en otros lenguajes de programacion no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene conservar el aviso de licencia y el archivo NOTICE si se redistribuye.
- Caveat de produccion: el codigo de ejemplo de la model card parchea `importlib.metadata` y registra modulos falsos de `torchao` en `sys.modules`. Es un workaround fragil que puede romper con actualizaciones de dependencias; no debe copiarse tal cual a produccion sin revisar versiones.
- Repo con muy poca traccion (8 descargas, 0 likes en el momento de la consulta) y sin evaluacion publica independiente; conviene validar el modelo en el dominio propio antes de adoptarlo.
- La dimension de salida declarada en el texto es 768, mientras que el ejemplo de codigo imprime una forma `[3, 1024]`; hay una inconsistencia en la model card que debe verificarse ejecutando el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/Kiel-2.5-Poly
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Libreria sentence-transformers: https://www.sbert.net/
- Unsloth: https://github.com/unslothai/unsloth
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
