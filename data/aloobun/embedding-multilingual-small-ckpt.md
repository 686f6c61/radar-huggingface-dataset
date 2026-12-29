# aloobun/Embedding-multilingual-small-ckpt

## Resumen

Embedding-multilingual-small-ckpt es un modelo de embeddings de frases (sentence-transformers) experimental y de tamaño reducido, publicado por el usuario aloobun el 26 de diciembre de 2026. Resuelve la tarea de similitud semántica y recuperación de información multilingüe, cubriendo diez idiomas: hindi, inglés, malayo, maratí, guyaratí, bengalí, tamil, cannáda, nepalí y urdu. Está pensado para entornos donde el coste de inferencia o el tamaño del despliegue son críticos.

El modelo cuenta con 47.788.416 parámetros totales, está basado en arquitectura BERT y se distribuye en formato safetensors dentro de un repositorio de 0,5 GB. Su entrenamiento se apoya en el dataset ai4bharat/sangraha, orientado a lenguas de la India, y su licencia MIT permite uso comercial sin restricciones relevantes.

Su relevancia actual es acotada: se trata de un checkpoint experimental con 34 descargas y 0 likes en el momento de redactar esta ficha, por lo que debe considerarse como una prueba de concepto de destilación de modelos diminutos más que un modelo listo para producción. Además, el autor advierte explícitamente de que es un experimento y pide retroalimentación sobre fallos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parámetros totales | 47.788.416 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (safetensors; cuantizable a GGUF/ONNX por herramientas externas) |
| Idiomas soportados | hi, en, ml, mr, gu, bn, ta, kn, ne, ur |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | sentence-similarity |
| Librería | sentence-transformers |
| Tamaño del repositorio | 0,5 GB |
| Prefijos requeridos | "query: " y "passage: " |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT, un encoder transformer bidireccional, configurado como modelo de embeddings de frases mediante la librería sentence-transformers. Con casi 48 millones de parámetros, se sitúa en la categoría de modelos pequeños tipo MiniLM/distilBERT, adecuados para codificación de texto rápida y de bajo consumo de memoria.

El entrenamiento se realizó sobre el dataset ai4bharat/sangraha, un corpus multilingüe orientado a lenguas de la India. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, el proceso de destilación ni si se aplicaron técnicas de RLHF o DPO. El autor describe el modelo como un experimento de destilación de modelos diminutos, sin detallar la metodología de destilación empleada. El uso requiere prefijar las entradas con "query: " para consultas y "passage: " para pasajes, lo que sugiere un entrenamiento con objetivos de contraste tipo bi-encoder.

## Capacidades

- Generación de embeddings de frases normalizados para similitud semántica.
- Recuperación de información (retrieval) y búsqueda semántica mediante bi-encoder.
- Multilingüismo sobre diez idiomas: hindi, inglés, malayo, maratí, guyaratí, bengalí, tamil, cannáda, nepalí y urdu.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Integración nativa con la librería sentence-transformers.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en bases de conocimiento: codificar documentos en hindi, tamil o urdu como "passage: " y consultas del usuario como "query: " para recuperar pasajes relevantes sin importar el idioma de la consulta.
- Sistemas de preguntas frecuentes para servicios públicos en la India: el modelo permite emparejar preguntas en lenguaje coloquial (por ejemplo, en guyaratí o bengalí) con respuestas predefinidas en hindi o inglés.
- Deduplicación de contenidos: calcular similitud entre artículos o fichas de producto en distintos idiomas para detectar duplicados antes de indexarlos.
- Clasificación de texto por vecino más cercano: usar los embeddings como entrada de un clasificador ligero (kNN o regresión logística) para categorizar quejas o tickets en diez idiomas.
- Reranking económico en pipelines de RAG: por sus 48 millones de parámetros, puede actuar como primera etapa de filtrado antes de un modelo mayor, reduciendo el coste de inferencia.
- Despliegue en dispositivos con poca memoria: al ocupar 0,5 GB en safetensors, es viable mediante text-embeddings-inference, ONNX o llama.cpp en máquinas sin GPU dedicada, cubriendo la codificación de lotes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta "mteb", que indica intención de evaluar en dicho benchmark, pero no consta ningún resultado numérico publicado en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 47,8 millones de parámetros en FP32 se requieren unos 190 MB de pesos; en FP16 unos 95 MB. El tamaño completo del repositorio (0,5 GB) incluye otros artefactos, pero la inferencia real es muy ligera.
- GPU recomendadas: cualquiera con más de 1 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A10, A100 y H100, aunque su tamaño no justifica el uso de GPUs de gama alta salvo para lotes masivos.
- Consumo CPU: viable en CPU para lotes moderados, incluso en portátiles o instancias pequeñas.
- Opciones de despliegue: sentence-transformers (vía Python), text-embeddings-inference (soportado explícitamente), exportación a ONNX o GGUF mediante herramientas externas.
- Latencia y throughput: no disponible; no se publican datos de rendimiento.
- Compatibilidad con endpoints: marcado con endpoints_compatible, por lo que puede desplegarse en infraestructura compatible con la API de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Evaluación |
|---|---|---|---|---|---|
| aloobun/Embedding-multilingual-small-ckpt | 47,8 M | no disponible | 10 (hi, en, ml, mr, gu, bn, ta, kn, ne, ur) | MIT | experimental, 34 descargas |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | 50+ | Apache 2.0 | modelo consolidado con benchmarks públicos |
| multilingual-e5-small | ~118 M | 512 tokens | 100+ | MIT | con resultados reportados en MTEB |

Los modelos comparables citados son referencias de mercado de la misma categoría (embeddings multilingües pequeños); no se dispone de datos de benchmarks del modelo evaluado para establecer comparaciones numéricas.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que es "un experimento" y solicita retroalimentación ante fallos; no hay garantía de estabilidad.
- Sin benchmarks publicados: no se puede avalar su calidad frente a alternativas consolidadas.
- Longitud de contexto no documentada: no se especifica el límite de tokens; conviene asumir límites de BERT estándar (típicamente 512) hasta verificación.
- Requiere prefijos obligatorios ("query: " y "passage: "): omitirlos degrada la calidad de los embeddings.
- Cobertura idiomática limitada: los diez idiomas listados no incluyen castellano, por lo que no es adecuado para usuarios hispanohablantes sin traducción previa.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero puede producir vecinos semánticos incorrectos si el entrenamiento con sangraha no cubre el dominio de aplicación.
- Sesgos: el entrenamiento con un corpus centrado en la India puede sesgar las representaciones hacia ese contexto cultural y lingüístico.
- Adopción mínima: 34 descargas y 0 likes implican ausencia de validación comunitaria.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes; se recomienda conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/aloobun/Embedding-multilingual-small-ckpt
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/sangraha
- Repositorio de la librería: https://github.com/UKPLab/sentence-transformers
