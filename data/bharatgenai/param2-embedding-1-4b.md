# bharatgenai/Param2-Embedding-1.4B

## Resumen

Param2-Embedding-1.4B es un modelo de embeddings de 1.420.918.784 parámetros (aproximadamente 1,4 mil millones) desarrollado por BharatGen AI, orientado a tareas de recuperación de información (retrieval) y extracción de características (feature-extraction). Forma parte de la familia Param2 de BharatGen, un proyecto centrado en modelos de inteligencia artificial para lenguas de la India, y su propósito principal es generar representaciones vectoriales de texto de alta calidad para búsqueda semántica, RAG (generación aumentada por recuperación) y sistemas de ranking.

El modelo destaca por su cobertura multilingüe: además del inglés, soporta 22 lenguas de la India, incluyendo hindi, asamés, bengalí, guyaratí, canarés, malabar, maratí, nepalí, oriya, panyabí, sánscrito, tamil, telugu y urdu, entre otras. Esta amplitud lo hace relevante para aplicaciones de búsqueda y recuperación en contextos lingüísticos indios, donde la mayoría de los modelos de embeddings comerciales tienen un rendimiento limitado.

La arquitectura se distribuye en formato safetensors con código personalizado (custom_code) y está preparada para su despliegue con vLLM. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. El tamaño del repositorio es de 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para embeddings; detalles internos no disponibles |
| Parametros totales | 1.420.918.784 (aproximadamente 1,4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Inglés y 22 lenguas de la India: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |
| Dimension de embedding | No disponible |
| Libreria | vLLM |
| Pipeline | feature-extraction |
| Tamano del repositorio | 3,2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que Param2-Embedding-1.4B es un modelo de embeddings basado en arquitectura transformer, con 1.420.918.784 parámetros y pesos en formato safetensors. El repositorio incluye código personalizado (custom_code), lo que sugiere que la implementación del modelo requiere módulos específicos más allá de la definición estándar de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla la dimensión de los vectores de embedding generados ni la función de pooling empleada. Todos estos datos figuran como no disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación y búsqueda semántica.
- Extracción de características (feature-extraction) para representaciones vectoriales.
- Soporte multilingüe en inglés y 22 lenguas de la India, incluyendo lenguas de bajos recursos como brx, doi, ks, kok, mai, mni, sat y sd.
- Capacidad de ejecución mediante vLLM, lo que facilita el despliegue en servidores de inferencia.
- Aplicable a pipelines de ranking y similitud semántica.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Búsqueda semántica multilingüe en lenguas de la India: el modelo genera embeddings para consultas y documentos en 22 lenguas indias además del inglés, permitiendo sistemas de búsqueda que recuperan documentos relevantes aunque la consulta y el documento estén en idiomas distintos.
- RAG (generación aumentada por recuperación) para asistentes en hindi y otras lenguas indias: los vectores del modelo se usan para recuperar fragmentos de una base de conocimiento antes de pasarlos a un modelo generativo, mejorando la precisión de las respuestas en contextos lingüísticos locales.
- Clasificación y clustering de documentos: los embeddings sirven como entrada para clasificadores o algoritmos de agrupamiento en tareas de organización de corpus multilingües.
- Sistemas de recomendación de contenido: la similitud entre embeddings permite recomendar artículos, noticias o productos a usuarios en función de sus intereses expresados en lengua local.
- Deduplicación y detección de contenido duplicado: la comparación de embeddings facilita identificar documentos casi idénticos en grandes corpus multilingües.
- Moderación y filtrado de contenido: los vectores permiten detectar similitud con patrones conocidos de contenido no deseado en múltiples lenguas.
- Evaluación de modelos de recuperación: el modelo puede servir como componente de referencia en benchmarks tipo MTEB para lenguas indias, dado que el repositorio incluye la etiqueta mteb.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,42B parámetros en precisión completa (FP32) se requieren aproximadamente 5,7 GB de VRAM; en FP16/BF16, unos 2,8 GB; en cuantización de 8 bits, alrededor de 1,4 GB; en 4 bits, aproximadamente 0,7 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos confirmados por el autor.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en FP16; para despliegues de producción se recomiendan A100, H100 o L40S si se requiere alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en FP16 (con margen para el contexto y el overhead de inferencia).
- Opciones de despliegue: vLLM (librería declarada en el repositorio), y potencialmente transformers con código personalizado; no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Param2-Embedding-1.4B | 1,42B | No disponible | Inglés + 22 lenguas de la India | Apache 2.0 | Gated en Hugging Face |
| BGE-M3 | Aproximadamente 568M | 8.192 tokens | Más de 100 idiomas | MIT | Público en Hugging Face |
| multilingual-e5-large | Aproximadamente 560M | 512 tokens | Más de 100 idiomas | MIT | Público en Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a modelos de embeddings multilingües ampliamente utilizados; no se dispone de datos de rendimiento comparativo (MTEB u otros) para Param2-Embedding-1.4B en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede añadir fricción en pipelines automatizados.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación (relevante solo si se usa como generador, no como embedding) ni limitaciones de contexto.
- La longitud de contexto no está documentada, lo que impide planificar el truncado de documentos largos con precisión.
- El modelo requiere código personalizado (custom_code), lo que puede complicar la integración con librerías estándar y exigir versiones específicas de dependencias.
- No se han publicado benchmarks que permitan validar su rendimiento frente a alternativas consolidadas como BGE-M3 o multilingual-e5.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos adicionales del acceso gated en Hugging Face.
- El número de descargas y likes es muy bajo (0 descargas, 1 like en el momento de la consulta), lo que sugiere un modelo recién publicado y con poca validación comunitaria.
- La fecha de creación (2026-12-15) indica que se trata de un lanzamiento muy reciente, con posible inestabilidad en la documentación y el soporte.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
