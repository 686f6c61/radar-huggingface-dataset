# GanatullahKhaled/egypt-rag-arabic-llm

## Resumen

Egypt RAG Arabic LLM es un modelo de generacion de texto en arabe obtenido mediante un ajuste fino con LoRA (posteriormente fusionado) de un modelo base de la familia Qwen2, desarrollado por GanatullahKhaled en colaboracion con la Facultad de Arqueologia de la Universidad de El Cairo. Su proposito es actuar como generador dentro de un chatbot RAG (retrieval-augmented generation) que responde preguntas en arabe sobre patrimonio, artefactos y artesanias tradicionales del antiguo Egipto.

El modelo esta disenado para responder a partir del contexto recuperado que se le inyecta en el prompt (base vectorial ChromaDB con embeddings `intfloat/multilingual-e5-base`), y no de conocimiento memorizado propio. Es un caso de uso muy acotado de ajuste fino de bajo rango sobre un transformer decoder-only, orientado a despliegue local en CPU con Transformers en float32 y con integracion opcional de verificacion de alucinaciones via Groq y entrada de voz con Whisper.

Su relevancia es limitada pero ilustrativa: muestra un patron de adaptacion dominio-especifica (arqueologia egipcia en arabe) con LoRA sobre un base pequeno y de licencia restrictiva, publicado con cero descargas y sin evaluacion publicada, lo que lo convierte en un artefacto de investigacion o demo mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, ajuste fino LoRA fusionado) |
| Parametros totales | No disponible (el autor no publica el recuento; el repo pesa 3,1 GB, dato no verificable como tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card solo menciona ejecucion en float32 en CPU |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | `other` (sujeta a los terminos del modelo base) |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de la familia Qwen2 y ha sido ajustado mediante LoRA, cuyas adaptaciones se han fusionado en los pesos finales (merged). No se especifica el checkpoint base exacto, ni el numero de tokens de entrenamiento, ni la composicion del dataset arabe utilizado, ni si hubo etapas de RLHF o DPO. La model card tampoco detalla hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la estrategia de prompting durante el ajuste.

La integracion en el pipeline RAG es la innovacion practica del proyecto: las respuestas se anclan al contexto recuperado de una base de conocimiento sobre patrimonio egipcio, con verificacion opcional de alucinaciones delegada a Groq y entrada de voz mediante Whisper. El repositorio incluye despliegue Docker. No se documentan tecnicas avanzadas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en arabe, orientada a preguntas y respuestas.
- Respuesta condicionada al contexto recuperado (RAG) sobre patrimonio, artefactos y artesanias del antiguo Egipto.
- Integracion con embeddings multilingues (`intfloat/multilingual-e5-base`) y ChromaDB para la recuperacion.
- Verificacion opcional de alucinaciones mediante una API externa (Groq) en el pipeline.
- Entrada de voz opcional con Whisper en la aplicacion de referencia.
- Despliegue local en CPU con Hugging Face Transformers (float32).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Chatbot de museo o exposicion: responder a visitantes en arabe sobre piezas y periodos del antiguo Egipto usando el catalogo como base de recuperacion, de modo que cada respuesta se ancle a fichas verificadas del corpus.
- Apoyo a investigacion arqueologica: consultas en arabe sobre tipologias de artefactos y tecnicas de artesania, delegando la precision al corpus curado por la Facultad de Arqueologia.
- Demo educativa de RAG en arabe: proyecto didactico para mostrar el flujo completo (embeddings E5, ChromaDB, generador LoRA, verificacion de alucinaciones) sin coste de GPU.
- Prototipo de guia turistica digital: linea de preguntas frecuentes en arabe sobre patrimonio egipcio con despliegue local en CPU y empaquetado Docker.
- Pruebas de evaluacion de alucinacion: el pipeline con verificacion Groq permite generar y detectar respuestas no soportadas por el contexto, util como banco de pruebas en investigacion RAG.
- Asistente multilingue con voz: combinado con Whisper para consultas habladas en arabe en entornos con recursos limitados de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que el modelo no ha sido evaluado con metricas publicadas y que la inferencia en CPU tarda minutos por respuesta.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no publica el recuento de parametros y advierte de que no debe inferirse el tamano de los pesos a partir de los metadatos.
- GPU recomendadas: no disponibles. El flujo documentado es ejecucion en CPU con Transformers en float32.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer GPU; el repo pesa 3,1 GB, lo que sugiere un despliegue modesto en memoria, pero el dato no es concluyente.
- Opciones de despliegue: Hugging Face Transformers (float32) y Docker segun el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta minutos por respuesta en CPU; no hay cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados (benchmarks, contexto, parametros) en la informacion proporcionada. La model card no identifica modelos alternativos ni resultados frente a ellos. A modo orientativo, cualquier comparacion con otros modelos ajustados para RAG en arabe requeriria datos no disponibles en esta ficha.

## Limitaciones y advertencias

- La inferencia en CPU es lenta (minutos por respuesta segun el autor).
- La calidad depende de la base de conocimiento recuperada; preguntas fuera del corpus pueden producir respuestas no soportadas.
- Sin evaluacion publicada con metricas: no hay evidencia cuantitativa de rendimiento ni de tasa de alucinacion.
- Licencia `other` y restricciones heredadas del modelo base: antes de redistribuir o usar comercialmente hay que revisar los terminos del checkpoint base Qwen2.
- El checkpoint base exacto no se identifica, lo que dificulta auditar el linaje y la licencia aplicable.
- Alcance lingüistico limitado al arabe (`ar`); no se documenta soporte de otros idiomas.
- Publicacion con 0 descargas y sin historial de uso, lo que refuerza que se trata de un artefacto experimental.
- No se documenta soporte de tool calling ni despliegue optimizado, lo que limita su uso en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm
- Repositorio GitHub del chatbot: https://github.com/ganatullahkhaled/egypt-rag-chatbot
- Modelo de embeddings utilizado: https://huggingface.co/intfloat/multilingual-e5-base
- No se han encontrado mas enlaces relevantes (papers, blogs o demos) en la informacion disponible.
