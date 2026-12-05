# CSI-lab/US-state-law-EmbeddingGemma-2-GGUF

## Resumen

US-State-Law-EmbeddingGemma-2-GGUF es un modelo de embeddings especializado en recuperación de información jurídica (legal IR) sobre el Código Revisado del Estado de Washington (Revised Code of Washington, RCW). Lo desarrolla el Complex Social Interactions Lab (CSI-lab) mediante un ajuste fino con LoRA sobre google/embeddinggemma-2, y esta variante concreta se distribuye en formato GGUF cuantizado a 4 bits (q4_k_m) para despliegue en CPU y hardware de consumo.

El problema que resuelve es la brecha semántica entre el lenguaje natural de las consultas (por ejemplo, "¿qué importe convierte un hurto en delito grave de primer grado?") y el legalese formal de los estatutos. Los modelos de embeddings genéricos rinden por debajo en este dominio; este modelo mapea consultas en inglés llano, escenarios jurídicos y borradores de documentos a los artículos RCW correspondientes.

La relevancia actual está en su eficiencia: el modelo base text tiene 270M parámetros (271.002.648 según safetensors) y produce vectores de 768 dimensiones, de modo que la versión GGUF de 4 bits cabe en 0,2 GB de repositorio y se ejecuta en portátiles, dispositivos móviles y entornos sin GPU. Está pensado para búsqueda semántica, RAG, clasificación y clustering sobre normativa de Washington.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (base: google/embeddinggemma-2, encoder de texto de 270M) |
| Parametros totales | 271.002.648 (modelo de texto); el sistema multimodal completo de EmbeddingGemma 2 suma 740M (270M texto + 170M vision + 300M audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits, variante q4_k_m |
| Idiomas soportados | Ingles (dominio juridico, RCW de Washington) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,2 GB); libreria declarada transformers |
| Dimension del embedding | 768 |
| Funcion de similitud | Similitud coseno |
| Funcion de perdida | MultipleNegativesRankingLoss |
| Tarea (pipeline) | feature-extraction / sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2, un modelo de embeddings multimodal de Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio en un espacio vectorial unificado de 768 dimensiones. La parte de texto es un encoder de 270M parametros; los encoders de vision (170M) y audio (300M) son modulares. Sobre esta base, CSI-lab aplico un ajuste fino con LoRA (referencia arXiv 2106.09685) orientado a recuperacion juridica en el estado de Washington, y despues cuantizo a GGUF de 4 bits (q4_k_m) para reducir huella de memoria y habilitar inferencia en CPU.

El dataset de entrenamiento declarado es CSI-lab/RCW_2025_Positive_Query_Pairs, formado por pares positivos consulta-documento sobre el codigo RCW. La funcion de perdida es MultipleNegativesRankingLoss, habitual en el entrenamiento de sentence-transformers para recuperacion densa. La model card cita tambien los papers arXiv 1908.10084 (Sentence-BERT) y arXiv 2509.20354. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para busqueda semantica y recuperacion densa.
- Mapeo de consultas en ingles llano, escenarios juridicos y borradores de documentos a articulos del RCW de Washington.
- Busqueda semantica y sentence-similarity mediante similitud coseno.
- Soporte de RAG (retrieval-augmented generation) como componente de recuperacion.
- Clasificacion y clustering de documentos juridicos por representacion vectorial.
- Analisis de preemption legal (segun la model card).
- Inferencia en CPU y en hardware de consumo gracias a la cuantizacion de 4 bits.
- Capacidad multimodal heredada del modelo base (texto, imagenes, video, audio) segun la model card de EmbeddingGemma 2; no se detalla si el ajuste fino conserva o evalua estas modalidades.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Busqueda juridica para ciudadanos y profesionales: recibir una pregunta en ingles llano ("¿que importe convierte un hurto en delito grave de primer grado?") y devolver los articulos RCW relevantes, aprovechando el ajuste fino que cierra la brecha entre lenguaje natural y legalese.
- RAG sobre normativa de Washington: usar el modelo como recuperador en un pipeline que alimente a un LLM generativo con fragmentos RCW correctos, reduciendo alucinaciones normativas en asistentes juridicos.
- Asistencia a la redaccion legislativa: comparar un borrador de texto legal con el corpus RCW para detectar solapamientos, conflictos o preemption con normativa vigente.
- Clasificacion y etiquetado de documentos: agrupar expedientes, resoluciones o consultas por similitud vectorial para triaje en bufetes, departamentos juridicos o administraciones publicas.
- Despliegue en edge y dispositivos moviles: la version q4_k_m (0,2 GB) permite busqueda semantica offline en portatiles y moviles sin GPU, util para aplicaciones de consulta en juzgados o trabajo de campo.
- Sistemas de atencion al ciudadano: enrutar consultas sobre tramites o infracciones a la seccion RCW correspondiente dentro de un chatbot o portal administrativo.
- Investigacion academica en NLP juridico: servir de baseline especializado en un dominio y una jurisdiccion concretos para experimentos de recuperacion legal.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el dataset CSI-lab/RCW_2025_Positive_Query_Pairs (validacion RCW), tarea de information retrieval:

| Metrica | Valor |
|---|---|
| Accuracy@1 | 0,3994 |
| Accuracy@3 | 0,2595 |
| Accuracy@5 | 0,7156 |
| Accuracy@10 | 0,8789 |
| Precision@10 | 0,0879 |
| Recall@10 | 0,8789 |
| NDCG@10 | 0,6464 |
| MRR@10 | 0,5709 |
| MAP@100 | 0,5757 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de embeddings en los benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo de recuperacion.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio GGUF ocupa 0,2 GB; con la cuantizacion q4_k_m la inferencia cabe holgadamente en menos de 1 GB de memoria, aunque la cifra exacta no esta disponible.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna; tambien en portatiles y dispositivos moviles segun la model card.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (Ollama, entre otros); la libreria declarada es transformers. No se confirma soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card afirma baja latencia en CPU y edge, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CSI-lab/US-State-Law-EmbeddingGemma-2-GGUF | 271M (texto) | 768 | no disponible | Apache 2.0 | GGUF q4_k_m | Especializado en RCW de Washington, optimizado para CPU |
| CSI-lab/US-State-Law-EmbeddingGemma-2 | 271M (texto) | 768 | no disponible | Apache 2.0 | safetensors | Misma especializacion, mayor precision, para hardware de consumo |
| CSI-lab/Washington-state-law-embedding-model-Large | no disponible | 1024 | no disponible | no disponible | no disponible | Variante "large" del mismo laboratorio para RCW |
| CSI-lab/Washington-state-law-embedding-model-Base | no disponible | 768 | no disponible | no disponible | no disponible | Variante "base" del mismo laboratorio para RCW |
| google/embeddinggemma-2 (base) | 740M totales (270M texto + 170M vision + 300M audio) | 768 | no disponible | Apache 2.0 | no disponible | Modelo multimodal generico; peor rendimiento en legalese segun el autor |

## Limitaciones y advertencias

- Dominio y jurisdiccion restringidos: solo cubre el RCW del estado de Washington; no es aplicable a otras jurisdicciones ni a derecho federal sin reentrenamiento.
- Solo ingles: no soporta consultas ni documentos en castellano u otros idiomas.
- No es un modelo generativo: no responde preguntas ni redacta texto; solo produce embeddings.
- Riesgo de recuperacion incorrecta: con Accuracy@1 de 0,3994 y MRR@10 de 0,5709, la primera respuesta es correcta en menos de la mitad de los casos; en produccion conviene recuperar top-k amplio y reordenar.
- Precision@10 baja (0,0879) coherente con un corpus grande de candidatos; util para recall, no para precision directa.
- Benchmarks no verificados: los resultados del model-index estan marcados como no verificados y proceden del propio autor.
- La cuantizacion q4_k_m puede degradar ligeramente la calidad de los embeddings frente a la version safetensors; el autor no publica la comparacion.
- No se dispone de informacion sobre sesgos, longitud de contexto ni comportamiento fuera del corpus RCW.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/embeddinggemma-2 y la calidad juridica de las respuestas antes de usarlo en asesoramiento legal real.
- No sustituye asesoramiento juridico profesional; cualquier salida debe validarse contra el texto oficial del RCW.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/CSI-lab/US-state-law-EmbeddingGemma-2-GGUF
- Modelo en Hugging Face (safetensors): https://huggingface.co/CSI-lab/US-State-Law-EmbeddingGemma-2
- Variante Large: https://huggingface.co/CSI-lab/Washington-state-law-embedding-model-Large
- Variante Base: https://huggingface.co/CSI-lab/Washington-state-law-embedding-model-Base
- GitHub del laboratorio: https://github.com/ComplexSocialInteractionsLab
- Blog de lanzamiento: https://complexsocialinteractionslab.github.io/Initiatives/US-State-Law-EmbeddingGemma-2-GGUF.html
- Documentacion de EmbeddingGemma (Google): https://ai.google.dev/gemma/docs/embeddinggemma
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de entrenamiento: https://huggingface.co/datasets/CSI-lab/RCW_2025_Positive_Query_Pairs
- Paper Sentence-BERT (arXiv 1908.10084): https://arxiv.org/abs/1908.10084
- Paper LoRA (arXiv 2106.09685): https://arxiv.org/abs/2106.09685
- Paper arXiv 2509.20354: https://arxiv.org/abs/2509.20354
