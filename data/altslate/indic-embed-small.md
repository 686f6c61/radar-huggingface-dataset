# altslate/indic-embed-small

## Resumen

indic-embed-small es un modelo de embeddings de frases de 140 millones de parámetros desarrollado por altslate, diseñado específicamente para las lenguas de la India tal y como la gente las escribe realmente: en escritura nativa, en forma romanizada ("kal meeting cancel ho gayi") y con mezcla de código, además de inglés. El problema que resuelve es concreto: hasta ahora, buscar documentos en escritura nativa con consultas romanizadas (o al revés) obligaba a transliterar previamente, lo que introducía errores y fricción. Este modelo hace que una frase romanizada, su original en escritura nativa y su traducción al inglés queden próximas en el espacio vectorial, de modo que la búsqueda cruzada funciona directamente.

Técnicamente es una destilación de BAAI/bge-m3 (568M) sobre la arquitectura jhu-clsp/mmBERT-small, con una cabeza de proyección que produce vectores de 1024 dimensiones normalizados en L2 (coseno equivalente a producto escalar). La longitud máxima de entrada usada en entrenamiento es de 128 tokens. Cubre once idiomas: hindi, bengalí, tamil, telugu, marati, guyaratí, canarés, malabar, panyabí, urdu e inglés.

La relevancia actual del modelo reside en su enfoque en el multilingüismo real de la India, donde la mezcla de código y la escritura romanizada son la norma en mensajería y redes sociales, no la excepción. La revisión comercial-limpia de diciembre de 2026 eliminó un dataset cuya licencia no era confirmable para uso comercial, retrenando desde cero con la misma receta y obteniendo resultados iguales o ligeramente mejores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) con cabeza de proyección |
| Parametros totales | 140.493.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (máximo usado en entrenamiento) |
| Tipos de cuantizacion | fp32, fp16, ONNX (fp32 y fp16); int8 descartado por pérdida de calidad |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 140M de parámetros, sobre el que se añade una cabeza de proyección que transforma los estados de tokens en un vector de frase de 1024 dimensiones, normalizado en L2. La innovación principal es el esquema de destilación: se entrena para que las entradas romanizadas y nativas mapeen al embedding del profesor (BAAI/bge-m3) de la frase nativa, y para que las entradas en lenguas indias mapeen al embedding del profesor de su traducción al inglés. Esto alinea en un mismo espacio vectorial la forma romanizada, la nativa y la traducción inglesa.

El entrenamiento se realizó en cuatro rondas, seleccionando el checkpoint final sobre los splits de desarrollo. La revisión comercial-limpia de diciembre de 2026 retrenó desde cero tras eliminar el dataset findnitai/english-to-hinglish (licencia no confirmada para uso comercial), sustituyendo sus pares Hinglish→inglés por chat Hinglish generado con Ornith-1.5-35B-A3B (MIT), el split de entrenamiento de COMI-LINGUA MT y el split de entrenamiento de PHINC (ambos CC BY 4.0). No se menciona uso de RLHF ni DPO; el objetivo es puramente de similitud contrastiva destilada.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Búsqueda cruzada entre escritura nativa y romanizada sin transliteración previa.
- Búsqueda cruzada entre lenguas indias e inglés (consultas en inglés sobre documentos en hindi, tamil, etc.).
- Manejo de mezcla de código (code-mixing) y hinglish, frecuente en mensajería y redes sociales.
- Vectores de 1024 dimensiones normalizados en L2, listos para similitud coseno.
- No requiere prefijo ni instrucción en la consulta.
- Compatible con sentence-transformers, transformers.js (navegador y Node) y text-embeddings-inference.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No tiene visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda en centros de atención al cliente: indexar conversaciones y tickets en escritura nativa (hindi, tamil, bengalí) y permitir que los agentes consulten en romanizado o en inglés, sin transliterar manualmente. El modelo garantiza que "kal meeting cancel ho gayi" recupere el ticket original en devanagari.
- Moderación de contenido en redes sociales: detectar mensajes duplicados o similares entre distintas escrituras y lenguas, incluyendo hinglish y mezcla de código, para agrupar reportes del mismo contenido tóxico escrito de formas distintas.
- Búsqueda semántica en comercio electrónico: consultas de producto escritas en romanizado ("sasta phone chahiye") contra catálogos en escritura nativa, con recuperación directa sin capa de transliteración.
- Deduplicación de corpus multilingües: agrupar documentos casi idénticos que aparecen en distintas lenguas indias y en inglés, usando la alineación cross-lingual del espacio vectorial.
- Enrutamiento de soporte multilingüe: clasificar la intención de un mensaje entrante comparándolo con embeddings de plantillas de intención en inglés, independientemente de la lengua y escritura del usuario.
- Búsqueda en aplicaciones web sin backend pesado: desplegar el modelo en ONNX fp16 (282 MB) con transformers.js en el navegador para búsqueda local sobre documentos del usuario, sin enviar datos a servidores.
- Agrupación de noticias regionales: clusterizar titulares de distintos medios en varias lenguas indias para detectar la misma historia cubierta en hindi, tamil y telugu.

## Benchmarks y rendimiento

Los test sets están retenidos: ninguna frase de ellos ni de sus splits de desarrollo se usó en entrenamiento. Recall@1 se promedia en ambas direcciones y sobre los 10 idiomas; STS es Spearman × 100.

| Modelo | Params | Romanizado ↔ nativo (Dakshina) | Inglés ↔ indio (FLORES) | Inglés ↔ indio romanizado (FLORES) | STS inglés ↔ indio | STS inglés |
|---|---|---|---|---|---|---|
| **altslate/indic-embed-small** (esta revisión) | 140M | **0.993** | 0.999 | **0.996** | 53.0 | 84.1 |
| revisión anterior (v2, f8207bb) | 140M | 0.992 | 0.999 | 0.996 | 53.0 | 83.9 |
| primera versión (v1) | 140M | 0.993 | 0.999 | 0.996 | 53.0 | 80.0 |
| Horizon-Labs/multilingual-embedding-base | 307M | 0.610 | 0.998 | 0.399 | 48.5 | 77.9 |
| Horizon-Labs/multilingual-embedding-small | 140M | 0.569 | 0.998 | 0.364 | 46.5 | 78.4 |

La ventaja es especialmente marcada en la recuperación romanizado ↔ nativo (0.993 frente a 0.569–0.610 de los competidores) y en inglés ↔ indio romanizado (0.996 frente a 0.364–0.399). En STS inglés ↔ indio la diferencia es menor pero favorable (53.0 frente a 46.5–48.5).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en fp32, 0.3 GB en fp16, más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; en servidor, A100 o H100 no aportan ventaja significativa por el pequeño tamaño, salvo para alto throughput por lotes.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (probado con 5.1.2/transformers 4.57.6 y 6.3.0/transformers 5.24.0), transformers.js (probado con @huggingface/transformers 4.3.2 en Node 22), text-embeddings-inference y ONNX Runtime.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible. El tamaño reducido y la ventana de 128 tokens sugieren latencias de milisegundos por frase en GPU consumer, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Romanizado ↔ nativo | STS inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| altslate/indic-embed-small | 140M | 128 tokens | 0.993 | 84.1 | apache-2.0 | Hugging Face, ONNX, transformers.js |
| Horizon-Labs/multilingual-embedding-small | 140M | no disponible | 0.569 | 78.4 | no disponible | Hugging Face |
| Horizon-Labs/multilingual-embedding-base | 307M | no disponible | 0.610 | 77.9 | no disponible | Hugging Face |
| BAAI/bge-m3 (profesor) | 568M | 8192 tokens | no disponible | no disponible | MIT | Hugging Face |

La comparación con bge-m3 es relevante porque es el modelo profesor: indic-embed-small lo destila a un cuarto de tamaño, sacrificando contexto largo (128 frente a 8192 tokens) pero ganando en el caso de uso específico de romanizado y mezcla de código, que bge-m3 no cubre de forma nativa.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 128 tokens, suficiente para frases y párrafos breves, pero insuficiente para documentos largos o conversaciones multi-turno sin trocear.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo genera embeddings.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en similitud cuando dos frases comparten vocabulario pero difieren en significado.
- La cuantización int8 degrada la calidad de forma notable (coseno medio 0.94 frente a fp32), por lo que no se ofrece archivo int8; en fp16 la pérdida es mínima (coseno mínimo 0.9997).
- No usar el pipeline feature-extraction: haría mean-pooling de los estados de 384 dimensiones y omitiría la cabeza de proyección, produciendo vectores incorrectos.
- Cobertura limitada a once idiomas; otras lenguas indias o dialectos no están soportados.
- La licencia apache-2.0 permite uso comercial, pero la revisión comercial-limpia eliminó un dataset por incertidumbre de licencia; conviene revisar la procedencia de los datos si se requiere trazabilidad legal estricta.
- El rendimiento en STS inglés ↔ indio (53.0) es moderado en términos absolutos, aunque superior a los competidores; para tareas de similitud fina en ese par conviene validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-embed-small
- Demo de búsqueda romanizada: https://huggingface.co/spaces/altslate/indic-romanized-search
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
- Horizon-Labs/multilingual-embedding-base: https://huggingface.co/Horizon-Labs/multilingual-embedding-base
- Horizon-Labs/multilingual-embedding-small: https://huggingface.co/Horizon-Labs/multilingual-embedding-small
