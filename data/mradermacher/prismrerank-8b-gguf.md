# mradermacher/PrismRerank-8B-GGUF

## Resumen

PrismRerank-8B-GGUF es la versión cuantizada en formato GGUF del modelo PrismRerank-8B, un reranker (modelo de reordenación de resultados de búsqueda) desarrollado por flintglass y publicado bajo licencia Apache 2.0. La cuantización corre a cargo de mradermacher, un conocido autor de conversiones GGUF en Hugging Face. El modelo está diseñado específicamente para tareas de recuperación de información (retrieval) y generación aumentada por recuperación (RAG), reordenando documentos candidatos según su relevancia respecto a una consulta.

El modelo base emplea una arquitectura derivada de Qwen3 (según las etiquetas del repositorio), con 8.188.548.096 parámetros totales (aproximadamente 8,2 mil millones). Está entrenado sobre el corpus flintglass/PrismRetrieve-Hard-Corpus y etiquetado como "commercial-safe", lo que indica que su uso comercial está permitido bajo los términos de la licencia Apache 2.0. Soporta múltiples idiomas, incluyendo inglés, árabe, bengalí, finés, indonesio, japonés, coreano, ruso, suajili, telugu y tailandés.

La relevancia de esta ficha radica en que ofrece una alternativa de reranking de 8B parámetros con licencia permisiva, cuantizada para despliegue en hardware de consumo, lo que facilita su integración en pipelines RAG sin depender de APIs propietarias. La versión GGUF permite ejecución local con llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según etiquetas del repositorio) |
| Parametros totales | 8.188.548.096 (8,2 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q4_K_S (según la model card; se mencionan otras en comentarios: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS) |
| Idiomas soportados | multilingual, en, ar, bn, fi, id, ja, ko, ru, sw, te, th |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base PrismRerank-8B está construido sobre una arquitectura transformer derivada de Qwen3, con 8,2 mil millones de parámetros. Está especializado como reranker, es decir, recibe una consulta y un conjunto de documentos candidatos y produce una puntuación de relevancia para reordenarlos. El entrenamiento se realizó sobre el dataset flintglass/PrismRetrieve-Hard-Corpus, un corpus orientado a recuperación en condiciones difíciles.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye información sobre innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta "zero-ms-marco" sugiere una evaluación o entrenamiento relacionado con el benchmark MS MARCO, pero no se aportan datos concretos al respecto.

## Capacidades

- Reordenación de documentos (reranking) para pipelines de recuperación de información y RAG.
- Puntuación de relevancia consulta-documento en múltiples idiomas (inglés, árabe, bengalí, finés, indonesio, japonés, coreano, ruso, suajili, telugu, tailandés).
- Integración en sistemas de búsqueda híbrida (retrieval + reranking).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte conversacional (etiqueta conversational).
- No se dispone de información sobre soporte de tool calling, agentes o modos de razonamiento extendido.
- No se dispone de información sobre capacidades de visión o audio.

## Casos de uso

- RAG en producción: el modelo reordena los fragmentos recuperados por un buscador vectorial antes de pasarlos al generador, mejorando la precisión de las respuestas. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Búsqueda empresarial multilingüe: adecuado para organizaciones con documentación en varios de los idiomas soportados (inglés, japonés, coreano, árabe, etc.), reordenando resultados de búsqueda interna.
- Atención al cliente con base de conocimiento: integrado en un pipeline que recupera artículos de ayuda y los reordena según la consulta del usuario, reduciendo respuestas irrelevantes.
- Motores de búsqueda de código o documentación técnica: reordenación de resultados en repositorios de documentación o bases de código, aprovechando su capacidad de puntuación semántica.
- Filtrado de candidatos en sistemas de recomendación de contenido: reordenación de artículos o recursos según la consulta o el perfil del usuario.
- Evaluación de calidad de recuperación: uso como componente de referencia para medir y comparar la calidad de distintos retrievers en un pipeline experimental.
- Despliegue local con llama.cpp: gracias a la cuantización Q4_K_S (4,9 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta, útil para prototipos y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con cuantización Q4_K_S (4,9 GB de pesos) y alrededor de 16,5 GB con f16.
- GPU recomendadas: para Q4_K_S, una GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 3070) es suficiente; para f16 se recomienda una GPU con 24 GB o más (RTX 3090, RTX 4090, A100).
- Cabe en GPU de consumo: sí, con cuantización Q4_K_S en GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismRerank-8B-GGUF | 8,2 B | no disponible | Apache 2.0 | GGUF | Reranker multilingüe, cuantizado |
| BGE Reranker v2 (m3) | ~0,6 B | no disponible | MIT | safetensors | Reranker multilingüe ligero, ampliamente usado |
| Cohere Rerank | no disponible | no disponible | Propietaria (API) | API | Servicio comercial, sin pesos abiertos |
| Jina Reranker v2 | ~0,3 B | no disponible | CC BY-NC 4.0 | safetensors | Reranker multilingüe, no comercial |

La comparación con alternativas se basa en categoría (reranking) y no en datos de rendimiento verificados, ya que no se han publicado benchmarks para PrismRerank-8B en la información disponible. Los modelos BGE y Jina son alternativas de menor tamaño con licencias distintas; Cohere Rerank es una opción propietaria vía API.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación: como modelo de puntuación, puede asignar relevancia alta a documentos incorrectos si el corpus de entrenamiento no cubre el dominio de uso.
- Longitud de contexto no documentada: se desconoce el límite máximo de tokens de entrada, lo que dificulta planificar su uso con documentos largos.
- Cobertura idiomática limitada a los idiomas listados; no se garantiza rendimiento en otros idiomas.
- La cuantización Q4_K_S introduce pérdida de precisión respecto al modelo base en f16; para aplicaciones sensibles a la calidad de ranking conviene evaluar ambas versiones.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base original y del dataset de entrenamiento antes de un despliegue comercial a gran escala.
- No hay información sobre latencia ni throughput, por lo que se recomienda realizar pruebas de carga antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validación comunitaria aún.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/PrismRerank-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRerank-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Página de conveniencia del cuantizador: https://hf.tst.eu/model#PrismRerank-8B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
