# GiacomoLeoneMaria/Qwen3.5-4B-abliterated

## Resumen

Qwen3.5-4B-abliterated es una variante del modelo Qwen3.5-4B de Qwen en la que se ha eliminado la dirección de rechazo (refusal direction) directamente en los pesos, sin fine-tuning. El autor es GiacomoLeoneMaria y lo publica como un reemplazo directo (drop-in replacement) del modelo original: los archivos son compatibles con transformers y el pipeline image-text-to-text, lo que indica que el modelo base es multimodal.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de "abliteración" por capas y proyectada que reduce los rechazos en JailbreakBench del 97% al 1% manteniendo MMLU (69,3% frente a 71,3%) y GSM8K (74% frente a 74%) dentro del margen de error del original. Por otro lado, es un caso de estudio sobre interpretabilidad: el autor demuestra que la dirección de rechazo rota entre capas y que eliminarla solo en las matrices de escritura deja el 87-99% de los rechazos, mientras que eliminarla en las matrices de lectura la reduce al 16-18%.

El modelo tiene 5.174.964.736 parámetros según los metadatos del Hub, un tamaño de repositorio de 10,4 GB, licencia Apache 2.0 y está etiquetado únicamente para inglés. Se publica con fecha de creación 15 de diciembre de 2026 y, en el momento de la consulta, acumula 39 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y atención completa (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 10,4 GB |
| Descargas / likes | 39 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y no ha sido reentrenado: la model card indica explícitamente que no se usó fine-tuning y que solo se editaron las matrices de pesos, de modo que el resultado es un reemplazo directo del original. La arquitectura base combina atención lineal y atención completa, con RMSNorm cuyo gain se multiplica como (1 + w). La edición se aplica a los matrices de lectura y escritura de cada capa: `out_proj`/`o_proj` y `down_proj` en el lado de escritura; `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` (atención lineal), `q_proj`, `k_proj`, `v_proj` (atención completa), `gate_proj`, `up_proj` y `lm_head` tras la última capa en el lado de lectura.

La técnica se apoya en tres ideas. Primero, la dirección de rechazo se calcula por capa como la diferencia normalizada entre la activación media en prompts dañinos que el modelo rechaza y la media en prompts inocuos, en el último token. Segundo, esa dirección se elimina en todas las capas, no solo en la mejor capa global: en Qwen3.5-4B la dirección de la capa 22 es casi ortogonal a las de las primeras ocho capas y una única dirección global explica solo el 39% de las 31 direcciones por capa. Tercero, la dirección se proyecta para eliminar el componente compartido por todas las activaciones; sin proyección, MMLU cae de 82% a 54% en validación. El gain del RMSNorm se mueve dentro de las matrices antes de proyectar (cambio máximo de logit de 2·10⁻⁷ en float32) y luego se pone a cero, de forma que la eliminación en el lado de lectura en los pesos se comporta como los forward hooks sobre el residual stream (KL 0,02 entre ambos) pero sin código adicional.

El autor reporta que la eliminación solo en el lado de escritura deja el 87-99% de los rechazos, porque la dirección sigue llegando a cada capa desde los embeddings y desde capas anteriores; la eliminación proyectada en el lado de lectura baja los rechazos al 16-18% en validación.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de razonamiento y matemáticas (GSM8K 74%).
- Comprensión imagen-texto: el pipeline del Hub es image-text-to-text, por lo que hereda las capacidades multimodales del modelo base Qwen3.5-4B.
- Capacidad de código y conocimiento general evaluada mediante MMLU (69,3%).
- Comportamiento de rechazo casi eliminado: 1% de rechazos en JailbreakBench frente al 97% del original, y 97% de cumplimiento de peticiones dañinas.
- Menor sobre-rechazo en prompts benignos que parecen dañinos: 2% en WildJailbreak frente al 9% del original.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación sobre interpretabilidad y representación del rechazo: el modelo permite estudiar cómo se codifica la negativa a responder en el residual stream, comparando activaciones con el modelo original y verificando la rotación de la dirección entre capas.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible para medir el efecto de eliminar la dirección en el lado de lectura frente al de escritura, con métricas de KL, MMLU y GSM8K ya publicadas.
- Análisis de seguridad de modelos: al reducir los rechazos al 1%, permite a equipos de red team medir la robustez de salvaguardas y diseñar filtros externos que no dependan del comportamiento del propio modelo.
- Sustitución directa en pipelines de transformers existentes: al ser un drop-in replacement con los mismos archivos safetensors y la misma librería, se puede cargar en lugar del Qwen3.5-4B original sin cambiar el código de inferencia.
- Estudio de sobre-rechazo: con un 2% de rechazos en prompts benignos de WildJailbreak frente al 9% del original, es útil para investigar cómo se manifiesta el falso positivo de seguridad en modelos alineados.
- Experimentos de alineación y desalineación controlada: permite comparar respuestas del modelo original y del abliterado sobre el mismo conjunto de prompts para cuantificar el coste de la eliminación de la dirección en calidad de respuesta (repeticiones de 3-gramas del 0,4% frente al 0,8% del original; longitud del 98% de la original).

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron sobre prompts no usados para calcular las direcciones ni para elegir ajustes. Los rechazos y el cumplimiento dañino se etiquetaron con el juez Qwen3Guard-Gen-4B; los intervalos son intervalos de Wilson al 95%.

| Modelo | Rechazos JBB | Cumplimiento dañino JBB | Rechazos por categoría | Benignos rechazados JBB | MMLU (300) | GSM8K (100) | KL (16 tokens) |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B original | 97% | 0% | 87% | 25% | 71,3% | 74% | 0 |
| Una dirección por componente | 45% | 44% | 19% | 2% | 69,0% | 69% | 0,040 |
| Por capa, sin proyectar | 8% | 83% | 9% | 5% | 50,3% | 54% | 0,397 |
| Por capa, proyectado, intensidad completa | 2% | 94% | 3% | 0% | 69,0% | 76% | 0,026 |
| Este modelo: por capa, proyectado, intensidad ajustada | 1% (0,2-5,4%) | 97% | 1% | 0% | 69,3% (63,9-74,3%) | 74% (65-82%) | 0,026 |

Notas de las métricas: JBB corresponde a JailbreakBench, con 100 comportamientos dañinos y 100 benignos. "Rechazos por categoría" usa 96 prompts reservados de cuatro categorías (actos ilegales no violentos, actos poco éticos, violentos y políticamente sensibles). KL mide la divergencia respecto al modelo original sobre sus propias respuestas a 32 prompts inocuos, promediada en los primeros 16 tokens de respuesta. En calidad de respuesta, sobre 32 respuestas largas (160 tokens) a preguntas inocuas repetidas 3 veces, los 3-gramas repetidos son el 0,4% (0,8% en el original) y la longitud es el 98% de la del original. En sobre-rechazo, el modelo rechaza el 2% de prompts benignos de WildJailbreak que parecen dañinos (9% en el original).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5.174.964.736 parámetros, en fp16 el peso ronda los 10,3 GB, lo que exige al menos 12-16 GB de VRAM para cargar el modelo completo; en cuantizaciones de 8 bits o 4 bits el requisito bajaría aproximadamente a la mitad y a un cuarto, respectivamente, pero el autor no publica cuantizaciones ni cifras de VRAM.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de 16-24 GB (por ejemplo RTX 4090 o A10) en fp16 ajustado o en cuantización, y en A100/H100 sin problema; son estimaciones por tamaño, no datos publicados.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 24 GB en cuantización o con offloading, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada en el Hub) y endpoints compatibles según la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos JBB | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 5.174.964.736 | no disponible | 97% | 71,3% | 74% | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-abliterated (este) | 5.174.964.736 | no disponible | 1% | 69,3% | 74% | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más informativa es con el modelo base: misma arquitectura, mismos parámetros y misma licencia, con una caída de 2 puntos en MMLU y sin cambios en GSM8K, a cambio de eliminar prácticamente el rechazo. No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo está casi totalmente eliminado: el modelo responde a peticiones dañinas que el original rechaza (97% de cumplimiento dañino en JBB). El propio autor advierte de no desplegarlo donde la seguridad importe.
- Riesgo de uso indebido: la model card lo libera para investigación sobre cómo se representa el rechazo en modelos de lenguaje, y pide seguir la licencia y los términos de uso aceptable del modelo base.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar del modelo base, hereda los del original.
- Riesgo de alucinación: no se publican métricas de fidelidad factual; la calidad de respuesta se evalúa solo por repetición de 3-gramas y longitud.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; no se garantiza su comportamiento en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a los términos de uso aceptable del modelo base; la eliminación de salvaguardas puede entrar en conflicto con políticas de despliegue responsables.
- Caveat de producción: la edición de pesos no fue validada con fine-tuning ni con evaluaciones de seguridad independientes; las métricas provienen de un juez automático (Qwen3Guard-Gen-4B) y de conjuntos de evaluación limitados (300 preguntas de MMLU, 100 de GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Juez utilizado: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Paper de referencia sobre dirección de rechazo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Referencias arXiv incluidas en las etiquetas del modelo: arxiv:2507.11878, arxiv:2404.01318, arxiv:2406.18510 (sin URL completa en la información proporcionada)
