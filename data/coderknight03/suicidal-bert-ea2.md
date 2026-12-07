# CoderKnight03/suicidal-bert-EA2

## Resumen

`CoderKnight03/suicidal-bert-EA2` es un modelo de clasificación de texto basado en la arquitectura BERT, publicado en Hugging Face por el usuario CoderKnight03. El identificador y el nombre sugieren un ajuste fino orientado a la detección de contenido relacionado con conducta suicida, aunque la model card no documenta explícitamente el propósito, el dataset ni el procedimiento de entrenamiento. El repositorio se creó y actualizó el 7 de diciembre de 2026 y, en el momento de la consulta, registra cero descargas y cero likes.

El modelo cuenta con 109.483.778 parámetros totales (aproximadamente 109,5 millones), lo que lo sitúa en el rango de un BERT-base. Los pesos se distribuyen en formato safetensors con un tamaño de repositorio de 0,4 GB, lo que es coherente con pesos en precisión de 32 bits o 16 bits para ese número de parámetros. La librería declarada es transformers y el pipeline es text-classification.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card es la plantilla automática de Hugging Face sin cumplimentar, sin licencia declarada, sin idiomas especificados y sin resultados de evaluación. Cualquier uso en producción requeriría una validación independiente del modelo y de sus datos de entrenamiento, especialmente dada la sensibilidad del dominio aparente (salud mental).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, según tag `bert`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT, según el tag `bert` del repositorio y el pipeline de clasificación de texto. Con 109,5 millones de parámetros, el tamaño coincide con el de un BERT-base (110M), lo que implica un encoder transformer de 12 capas con atención bidireccional y una cabeza de clasificación sobre el token `[CLS]`. No hay indicios de que sea un modelo MoE, SSM ni híbrido.

No se dispone de información sobre el entrenamiento: la model card no especifica el dataset, el número de tokens, la composición de los datos, si hubo ajuste fino supervisado, RLHF o DPO, ni los hiperparámetros utilizados. Tampoco se documenta el modelo base del que parte el ajuste fino. El nombre `suicidal` sugiere un ajuste fino sobre un corpus de textos etiquetados como relacionados con suicidalidad, pero esto no está confirmado por el autor. No se describe ninguna innovación técnica destacable.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que el modelo emite etiquetas y puntuaciones de probabilidad sobre un texto de entrada.
- Detección de contenido relacionado con conducta suicida (inferido del identificador; no confirmado por la model card).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponible.
- Generación de texto: no aplicable; es un modelo encoder de clasificación, no un modelo generativo.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede clasificar publicaciones o comentarios de usuarios para señalar textos que requieran revisión humana por posible riesgo de autolesión, integrándose en un pipeline de moderación con revisión posterior.
- Triaje en foros de salud mental: uso como primera capa de filtrado para priorizar mensajes que un equipo de moderadores o profesionales debería revisar antes, nunca como sustituto de la evaluación clínica.
- Investigación en NLP clínico: servir como línea base o punto de comparación en estudios sobre detección de lenguaje de riesgo, siempre que se valide su comportamiento sobre el corpus de interés.
- Análisis de redes sociales a escala: clasificación por lotes de grandes volúmenes de texto para estudios epidemiológicos o de salud pública, con las cautelas éticas y de privacidad correspondientes.
- Enrutado en sistemas de atención: derivar automáticamente mensajes a recursos de ayuda o a colas de atención especializada cuando la clasificación supere un umbral de confianza.
- Filtrado previo en datasets: etiquetar corpus para excluir o aislar contenido sensible antes de usarlo en el entrenamiento de otros modelos.

En todos los casos, la falta de documentación sobre entrenamiento, licencia e idiomas obliga a una validación empírica previa y a un diseño con revisión humana en el bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 109,5 millones de parámetros ocupan aproximadamente 0,44 GB; en fp16, unos 0,22 GB. Con overhead de activaciones y del runtime, el consumo real es de aproximadamente 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una T4, L4, RTX 3060 o superior cubre el caso con holgura. Para alto throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 2060 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, Text Embeddings Inference (declarado en los tags), endpoints compatibles, y potencialmente ONNX Runtime o TorchServe. No se confirma soporte de vLLM ni llama.cpp (no aplica a modelos encoder de clasificación en el caso de llama.cpp).
- Latencia y throughput: no disponible; para un BERT-base en una GPU moderna se espera un throughput del orden de cientos a miles de secuencias cortas por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables específicos en el dominio de detección de suicidalidad publicados por el mismo autor ni de resultados que permitan una comparación rigurosa. Como referencia de arquitectura, un BERT-base estándar tiene 110M de parámetros y contexto de 512 tokens, pero no se han verificado las especificaciones de este ajuste concreto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoderKnight03/suicidal-bert-EA2 | 109,5M | no disponible | no disponible | Hugging Face |
| BERT-base (referencia de arquitectura) | 110M | 512 tokens | Apache 2.0 (original) | Hugging Face |
| Alternativas específicas del dominio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto, lo que impide evaluar su fiabilidad.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; en ausencia de licencia, debe asumirse que no hay permiso explícito.
- Idiomas no declarados: se desconoce si el modelo funciona en castellano o solo en el idioma de sus datos de entrenamiento.
- Riesgo de alucinación y falsos positivos/negativos: en un dominio sensible como la salud mental, un falso negativo o un falso positivo puede tener consecuencias graves; el modelo no debe usarse como único criterio de decisión.
- Sesgos potenciales: desconocidos, pero probables en cualquier clasificador entrenado sobre datos no documentados; pueden afectar de forma desigual a distintos grupos demográficos.
- Sin benchmarks ni validación publicada: no hay evidencia de rendimiento que respalde su uso en producción.
- Cero descargas y cero likes: no hay señal de adopción ni de revisión por parte de la comunidad.
- Uso ético: cualquier aplicación en detección de riesgo suicida debe acompañarse de protocolos de derivación a recursos profesionales y de revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoderKnight03/suicidal-bert-EA2
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de Machine Learning: https://mlco2.github.io/impact
