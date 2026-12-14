# alphaedge-ai/embeddinggemma-nld-32768

## Resumen

embeddinggemma-nld-32768 es una version podada (trimming) del modelo de embeddings google/embeddinggemma-300m, desarrollada por alphaedge-ai y optimizada especificamente para el idioma neerlandes (nl). La poda se ha realizado mediante reduccion del vocabulario: se ha pasado de 262.144 tokens a 32.768 tokens, lo que reduce el numero de parametros del modelo de 307.581.696 a 131.420.928 (un 57,27% menos). El modelo resultante ocupa aproximadamente 0,5 GB en el repositorio y esta pensado para tareas de similitud semantica y recuperacion de informacion en neerlandes.

El modelo se apoya en la arquitectura gemma3_text propia de EmbeddingGemma, un modelo de representaciones textuales ligeras publicado por Google en 2025 (paper arXiv:2509.20354). Al reducir el vocabulario al subconjunto relevante para neerlandes, se disminuye el tamano de la matriz de embeddings y, con ello, el coste de memoria y de computo en inferencia, manteniendo la capacidad de generar representaciones densas para busqueda semantica.

Es relevante ahora porque demuestra una tecnica practica de compresion de modelos de embeddings para idiomas concretos: en lugar de desplegar un modelo multilingue de 300M de parametros, se obtiene un modelo especializado de 131M con una huella mucho menor, adecuado para entornos con recursos limitados o para despliegues en produccion centrados en corpus neerlandeses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings, derivado de EmbeddingGemma) |
| Parametros totales | 131.420.928 (segun model card); 126.702.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La intervencion realizada es un proceso de trimming (poda de vocabulario) documentado en el blog de Hugging Face "Introduction to Trimming": se seleccionan los tokens del vocabulario original (262.144) mas relevantes para el neerlandes, reduciendo el vocabulario final a 32.768 tokens. Este recorte afecta principalmente a la matriz de embeddings de entrada, lo que explica la reduccion del 57,27% en parametros totales.

Para determinar que tokens conservar se utilizo un conjunto de mineria de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de ajuste adicional (RLHF/DPO). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio metodo de trimming.

## Capacidades

- Generacion de embeddings de texto densos para similitud semantica y recuperacion de informacion en neerlandes.
- Soporte de codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document` de sentence-transformers.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Uso como modelo de sentence-similarity en pipelines de busqueda semantica y RAG.
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- Capacidades multilingues: limitadas al neerlandes segun la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus neerlandeses: el modelo genera embeddings de consultas y documentos para recuperar fragmentos relevantes por similitud coseno, con una huella de memoria reducida gracias a sus 131M de parametros.
- Sistemas RAG en neerlandes: se integra en pipelines de recuperacion aumentada para alimentar a un LLM generador con los fragmentos mas relevantes de una base documental en neerlandes.
- Clasificacion y clustering de textos: los embeddings permiten agrupar documentos neerlandeses por tematica o entrenar clasificadores ligeros sobre las representaciones.
- Deduplicacion y deteccion de near-duplicates: comparar embeddings de documentos para identificar contenido duplicado o muy similar en bases de datos neerlandesas.
- Recomendacion de contenido: calcular similitudes entre articulos, noticias o productos descritos en neerlandes para sugerir elementos relacionados.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB y tener 131M de parametros, es adecuado para servidores modestos o contenedores con poca memoria, donde un modelo multilingue de 300M seria excesivo.
- Filtrado y enrutamiento de consultas: usar la similitud con un conjunto de prototipos para dirigir consultas de usuarios neerlandeses al modulo o departamento correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131M de parametros en precision completa (fp32) el modelo ronda los 0,5 GB de pesos, y en fp16/bf16 aproximadamente 0,25-0,3 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, por su tamano reducido es compatible con GPUs consumer como RTX 3060, RTX 4060 o superiores, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: sentence-transformers (libreria declarada), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-nld-32768 (este) | 131.420.928 | 32.768 | neerlandes | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para neerlandes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con su modelo base: este modelo reduce el vocabulario un 87,50% y los parametros un 57,27% respecto a google/embeddinggemma-300m, a cambio de restringir el soporte idiomatico al neerlandes. No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo multilingue podado, puede heredar sesgos del modelo base y del corpus de mineria.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero las representaciones pueden producir similitudes erroneas en dominios muy especializados.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para neerlandes; su rendimiento en otros idiomas puede degradarse gravemente debido al recorte de vocabulario. La longitud de contexto no esta documentada.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar y aceptar dichos terminos para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: no se han publicado benchmarks que validen la perdida de calidad frente al modelo original; conviene evaluar el modelo en el dominio concreto antes de desplegarlo. La discrepancia entre el numero de parametros de la model card (131.420.928) y los metadatos del Hub (126.702.336) debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nld-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
