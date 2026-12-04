# mt628754/ruri-v3-reranker-310m-ja-pair

## Resumen

ruri-v3-reranker-310m-ja-pair es un modelo de reranking especializado en japones, desarrollado por el usuario mt628754, que parte del modelo cl-nagoya/ruri-v3-reranker-310m y lo afina para una tarea concreta: puntuar si un par de documentos (A + B concatenados) sirve como evidencia para responder a una pregunta. Esta orientado a escenarios de RAG con razonamiento multi-hop, donde la respuesta no reside en un unico fragmento sino en la combinacion de dos fuentes.

Arquitectonicamente se trata de un modelo basado en ModernBERT reutilizado como clasificador de secuencias (text-classification), con 315.203.329 parametros totales y pesos en safetensors. El autor no modifica la estructura del modelo base: el ajuste consiste en un entrenamiento completo de todos los pesos durante 2 epocas con una tasa de aprendizaje de 1e-05, seguido de una media aritmetica 0.5:0.5 con los pesos originales, una tecnica de interpolacion habitual para preservar capacidades del modelo de partida.

Su relevancia es acotada pero clara: es un componente de recuperacion para pipelines RAG en japones, no un modelo generativo. Se publica bajo licencia Apache-2.0 y esta etiquetado como compatible con text-embeddings-inference y endpoints, lo que facilita su despliegue como servicio de ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), reutilizado como clasificador de secuencias para ranking |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la estructura de cl-nagoya/ruri-v3-reranker-310m, un encoder ModernBERT de aproximadamente 310 millones de parametros adaptado a la tarea de reranking. La cabeza de clasificacion produce una puntuacion de relevancia para el par (consulta, documento compuesto). No hay cambios estructurales respecto al modelo base: la innovacion esta en el regimen de entrenamiento y en el formato de entrada.

El ajuste se realizo sobre el dataset cl-nagoya/auto-wiki-qa, filtrado y reformateado, junto con un conjunto de fragmentos de Wikipedia en japones extraidos y reformateados como contextos de recuperacion. Se entrenaron todos los pesos durante 2 epocas con learning rate 1e-05 y, posteriormente, se promediaron al 50 por ciento con los pesos del modelo original. Este promediado actua como regularizacion y reduce el olvido catastrofico del comportamiento de ranking general del modelo base. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares de evidencia.

## Capacidades

- Puntuacion de relevancia de pares de documentos para una consulta dada, orientada a evidencia multi-hop.
- Reranking de resultados de recuperacion en pipelines RAG en japones.
- Clasificacion de secuencias (text-classification) con salida de una unica puntuacion por par.
- Integracion con transformers via AutoModelForSequenceClassification y AutoTokenizer.
- Compatibilidad declarada con text-embeddings-inference y endpoints.
- Capacidad de combinar dos fragmentos como unidad de evidencia, en lugar de evaluar documentos aislados.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- RAG multi-hop sobre Wikipedia en japones: dado un par de fragmentos recuperados, el modelo puntua si conjuntamente sustentan la respuesta; se usa como segunda etapa tras un retriever de primera fase.
- Verificacion de evidencia en asistentes documentales: antes de generar una respuesta, se filtra el par de pasajes que respalda la afirmacion, reduciendo respuestas sin soporte.
- Busqueda juridica o tecnica en japones: cuando la respuesta requiere cruzar dos secciones de un mismo corpus, el modelo prioriza pares coherentes frente a fragmentos aislados de alta similitud lexica.
- Reordenacion de candidatos en motores de busqueda internos: se aplica sobre los top-k resultados de un retriever denso o BM25 para mejorar la precision del ranking final.
- Construccion de datasets de entrenamiento: sirve para etiquetar pares de documentos como evidencia valida o invalida en la creacion de datos para otros modelos de razonamiento.
- Filtrado en pipelines de atencion al cliente con base de conocimiento japonesa: descarta pares de articulos que no cubren conjuntamente la consulta del usuario antes de la generacion.
- Despliegue como microservicio de ranking: al ser compatible con text-embeddings-inference, puede exponerse como endpoint HTTP independiente del generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7 GB solo de pesos (315 M de parametros), mas overhead de activaciones y tokenizer; en la practica, 1-2 GB por instancia.
- En cuantizacion de 8 bits, el peso baja a unos 0,35 GB; en 4 bits, a unos 0,2 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien cabe en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer y en entornos con poca VRAM.
- Opciones de despliegue: transformers, text-embeddings-inference (soporte declarado), endpoints compatibles; vLLM, llama.cpp u Ollama no estan indicados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| mt628754/ruri-v3-reranker-310m-ja-pair | 315 M | no disponible | japones | Apache-2.0 | Reranker de pares para RAG multi-hop |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | japones | Apache-2.0 | Reranker general japones (modelo base) |
| cl-nagoya/ruri-v3-310m | ~310 M | no disponible | japones | Apache-2.0 | Embedding para recuperacion densa |

La comparativa se limita al ecosistema ruri v3 porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia clave frente al modelo base es la especializacion en pares de documentos; frente al modelo de embeddings, la funcion es distinta (ranking frente a recuperacion).

## Limitaciones y advertencias

- Entrenado exclusivamente para japones; su rendimiento fuera de ese idioma no esta documentado y previsiblemente sera deficiente.
- Disenado para pares de documentos; su uso con documentos individuales no ha sido validado y puede degradar respecto al modelo base.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos: puede puntuar alto un par que no sustenta realmente la respuesta.
- El promediado 0.5:0.5 con el modelo base puede diluir la especializacion multi-hop; no se documenta una evaluacion que cuantifique el efecto.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento (CC BY-SA 4.0) imponen obligaciones de atribucion y comparticion si se redistribuyen derivados de esos datos; el autor no redistribuye los datasets.
- Modelo con muy pocas descargas y sin likes en el momento de la ficha; no hay validacion comunitaria.
- No se especifica la longitud maxima de contexto, un dato critico para dimensionar los pares de documentos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt628754/ruri-v3-reranker-310m-ja-pair
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de contextos de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
