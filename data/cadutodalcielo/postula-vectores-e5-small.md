# cadutodalcielo/postula-vectores-e5-small

## Resumen

postula-vectores-e5-small es un modelo de embeddings de frases (sentence-transformers) desarrollado por el usuario cadutodalcielo para el buscador de empleo Postula (postula.aguipi.com). Se trata de un afinado de intfloat/multilingual-e5-small, un transformer BERT de 117,6 millones de parámetros, especializado en alinear consultas coloquiales de búsqueda de trabajo en español de Chile con los títulos de los avisos laborales correspondientes. El problema que resuelve es el desajuste entre cómo busca la gente («cortar pelo», «busco pega de guardia») y cómo se titulan las ofertas («Peluquero/a», «Guardia de seguridad»).

La relevancia del modelo es acotada pero clara: demuestra que un fine-tuning pequeño y específico de dominio sobre un modelo base multilingüe de 117 millones de parámetros puede superar a embedding models mucho más grandes (Qwen3-Embedding-0.6B, gte-multilingual-base) en una tarea vertical concreta. Genera vectores normalizados de 384 dimensiones que se comparan por similitud coseno, y mantiene la convención de prefijos `query:` y `passage:` propia de la familia e5.

El modelo se publica bajo licencia MIT, con un repositorio de 0,5 GB, y está pensado exclusivamente para títulos de avisos en español de Chile. No es un modelo generativo: es un encoder de recuperación (feature-extraction / sentence-similarity) que se integra en pipelines de búsqueda semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de multilingual-e5-small; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | es (español de Chile) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 (normalizado, comparación por coseno) |
| Prefijos requeridos | `query: ` para consultas, `passage: ` para documentos |
| Libreria | sentence-transformers |
| Compatibilidad despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 117,6 millones de parámetros derivado de intfloat/multilingual-e5-small, afinado con la librería sentence-transformers. Produce embeddings de 384 dimensiones normalizados, comparables mediante similitud coseno, y conserva el esquema de prefijos de la familia e5: `query: ` para la consulta y `passage: ` para cada documento indexado.

El entrenamiento se realizó en una sola pasada con pérdida contrastiva sobre aproximadamente 214.000 pares extraídos únicamente de avisos de trabajo publicados en Chile (títulos, oficio y otros nombres del cargo). La composición del dataset incluye otros nombres de un oficio emparejados con el título de un aviso de ese oficio, búsquedas coloquiales generadas por un modelo de lenguaje, títulos del mismo oficio y búsquedas de condiciones laborales (jornada, turno). Los negativos de cada tanda se tomaron de los avisos de la misma tanda, excluyendo como negativo un aviso del mismo oficio. Se usó tanda de 128 y tasa de aprendizaje 3e-5. La pérdida se aplicó también sobre los primeros 256 números del vector (entrenamiento Matryoshka), de modo que el embedding es truncable. La mitad de los documentos se presentaron solo como título y la otra mitad con oficio y otros nombres. No se emplearon datos de personas ni búsquedas reales.

## Capacidades

- Generación de embeddings de frases para recuperación semántica (sentence-similarity).
- Alineación de consultas coloquiales en español de Chile con títulos de avisos laborales.
- Codificación de documentos con dos modos: título solo o título con oficio y otros nombres del cargo.
- Embeddings Matryoshka: la pérdida se aplicó sobre los primeros 256 de los 384 números, lo que permite truncar el vector.
- Integración con sentence-transformers y con text-embeddings-inference.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un encoder.
- Capacidad multilingüe limitada al español de Chile; no se probó fuera de ese dominio.

## Casos de uso

- Buscador de empleo vertical: indexar los títulos de los avisos como `passage:` y codificar las consultas de los usuarios como `query:` para recuperar ofertas por similitud coseno. Es el caso para el que fue entrenado y donde muestra la mayor ventaja (búsquedas por lo que se hace, sin el nombre del cargo).
- Normalización de taxonomías de oficios: agrupar títulos equivalentes («Peluquero/a», «Barbero», «Auxiliar de corte») en un mismo oficio usando la cercanía de sus embeddings.
- Deduplicación de avisos: detectar ofertas duplicadas o casi duplicadas comparando los vectores de sus títulos con un umbral de coseno.
- Búsqueda por condiciones laborales: codificar consultas de jornada o turno y recuperar avisos compatibles, gracias a los pares de condiciones incluidos en el entrenamiento.
- Recomendación de ofertas relacionadas: dado el vector de un aviso, recuperar los títulos más próximos para sugerir alternativas al candidato.
- Enrutamiento de candidaturas: clasificar consultas entrantes hacia categorías de oficio mediante vecino más cercano sobre un conjunto de vectores de referencia.
- Filtrado previo en pipelines de matching: usar el embedding truncado a 256 dimensiones (Matryoshka) como primera etapa barata antes de un re-ranking más costoso.

## Benchmarks y rendimiento

Evaluación contra un banco propio de 260 búsquedas inventadas con avisos juzgados de 0 a 3, ordenando los avisos juzgados de cada búsqueda (nDCG@10):

| Modelo | nDCG@10, título solo | nDCG@10, título con oficio |
|---|---|---|
| Qwen3-Embedding-0.6B | 70,0 | 77,5 |
| gte-multilingual-base | 72,4 | 77,8 |
| multilingual-e5-small (base) | 68,6 | 77,1 |
| postula-vectores-e5-small | 82,9 | 86,2 |

La mejora se concentra en las búsquedas por lo que se hace, sin el nombre del cargo. Los juicios del banco de evaluación fueron generados por un modelo de lenguaje, no por personas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (117,6 millones de parámetros, ~0,47 GB de pesos) y en torno a 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en CPU para volúmenes moderados.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (declarado compatible), endpoints_compatible. No se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (título solo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| postula-vectores-e5-small | 117,6 M | no disponible | 82,9 | MIT | Hugging Face |
| multilingual-e5-small (base) | ~118 M | no disponible | 68,6 | MIT | Hugging Face |
| gte-multilingual-base | no disponible | no disponible | 72,4 | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | 70,0 | no disponible | Hugging Face |

La comparación se limita al benchmark propio del autor sobre su banco de 260 búsquedas en español de Chile; no hay resultados en benchmarks públicos estándar (MTEB, etc.) en la información disponible.

## Limitaciones y advertencias

- Entrenado y probado solo para títulos de avisos en español de Chile; su comportamiento fuera de ese dominio e idioma no se evaluó.
- Los juicios del banco de evaluación son de un modelo de lenguaje, no de anotadores humanos, lo que introduce sesgo en las métricas reportadas.
- Solo conoce los oficios presentes en los avisos de diciembre de 2026; oficios nuevos o poco frecuentes pueden quedar mal representados.
- Empeora en algunas faltas de ortografía de palabras poco comunes y en cargos con matiz («contador general jefe» recupera contadores generales).
- Es un encoder de recuperación: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en la recuperación por similitud.
- Licencia MIT, que permite uso comercial sin restricciones adicionales declaradas; aun así, conviene verificar las condiciones del modelo base intfloat/multilingual-e5-small.
- No se documentan sesgos demográficos ni de género en la información disponible; el modelo se entrenó sin datos de personas ni búsquedas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cadutodalcielo/postula-vectores-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Buscador Postula: https://postula.aguipi.com
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
