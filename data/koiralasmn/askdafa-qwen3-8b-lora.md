# koiralasmn/askdafa-qwen3-8b-lora

## Resumen

AskDafa es un adaptador LoRA para el modelo Qwen3-8B de Alibaba, desarrollado por el usuario koiralasmn y orientado a responder preguntas cotidianas sobre el impuesto sobre la renta, las retenciones (TDS), el impuesto sobre salarios y el IVA de Nepal, a partir de fragmentos de la legislación. El adaptador se entrena para responder con un estilo de "primero el trabajo, después la respuesta", mostrando el razonamiento antes de la conclusión final. Se publica como versión de investigación y no constituye asesoramiento fiscal ni legal.

El modelo base es Qwen3-8B, un transformer denso de 8.230 millones de parámetros con una ventana de contexto de 32.768 tokens (extensible), y el adaptador añade 43,6 millones de parámetros entrenables (0,53 % del total). El adaptador no se distribuye como modelo autónomo: está diseñado para funcionar dentro del sistema AskDafa, junto con su biblioteca legislativa y su motor de búsqueda, que selecciona los ocho fragmentos de ley relevantes para cada consulta.

La relevancia de esta ficha es doble: por un lado, ilustra el patrón de adaptación LoRA sobre modelos abiertos para dominios legales muy específicos y de bajos recursos; por otro, sus propios resultados muestran que la mayor parte de la calidad proviene de la recuperación aumentada (RAG) y no del adaptador, cuyas mejoras sobre el modelo base quedan dentro del margen de azar. Es, por tanto, un caso útil para evaluar con rigor el valor real de un ajuste fino ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.230 millones (modelo base) + 43.646.976 entrenables en el adaptador (0,53 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no se especifica extensión en el adaptador); entrenamiento con longitud máxima de 20.000 tokens |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantización durante el entrenamiento (QLoRA); el adaptador se publica en safetensors; se documenta la conversión a GGUF Q4_K_M para Ollama |
| Idiomas soportados | Inglés (en) y nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF generado por el usuario mediante fusión y conversión |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-8B, un transformer denso con atención estándar y capacidad de modo de razonamiento (thinking mode). El ajuste se realiza mediante QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantización y cómputo en bfloat16, y se añaden matrices LoRA de rango 16 y alpha 32, con dropout de 0,05 y sin sesgo, aplicadas a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El total de parámetros entrenables asciende a 43.646.976, un 0,53 % del modelo.

El conjunto de datos de entrenamiento consta de 451 ejemplos (35 reservados para validación), con 1 época, 113 pasos de optimizador, tasa de aprendizaje de 1e-4 con AdamW, calentamiento de 3 pasos y decaimiento coseno, tamaño de lote de 1 ejemplo con acumulación de gradiente de 4, y una longitud máxima de 20.000 tokens sin descartar ningún ejemplo. La pérdida se calcula únicamente sobre los tokens de la respuesta, y bajó de 1,81 a 0,68 en el conjunto de validación. Los datos de entrenamiento (486 respuestas trabajadas sobre preguntas fiscales nepalíes, no publicados) incluyen el mensaje de sistema, los fragmentos de ley recuperados y la pregunta, y la respuesta elaborada. El entrenamiento se realizó con el modo de razonamiento desactivado (bloque de etiquetas think vacío), mientras que la evaluación se hizo con el modo activado.

## Capacidades

- Generación de texto y razonamiento en el dominio fiscal nepalí: responde consultas sobre el impuesto sobre la renta, retenciones (TDS), impuesto sobre salarios y IVA a partir de fragmentos legislativos.
- Estilo de respuesta "work first, answer last": muestra el razonamiento antes de la línea final que comienza por `Answer:`.
- Modo de razonamiento (thinking mode) del modelo base, con las etiquetas think correspondientes.
- Capacidad de recuperación aumentada (RAG): el adaptador está diseñado para consumir ocho pasajes seleccionados por el motor de búsqueda de AskDafa.
- Soporte bilingüe inglés-nepalí.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia fiscal para ciudadanos nepalíes: el sistema responde preguntas cotidianas sobre tramos de renta, retenciones y salarios usando los ocho fragmentos de ley recuperados por el buscador, lo que permite respuestas fundamentadas en la normativa vigente del ejercicio fiscal 2083/84.
- Consulta de tipos de TDS: un usuario puede preguntar, por ejemplo, el tipo de retención aplicable al alquiler pagado a una persona física, y el adaptador responde citando el pasaje legal correspondiente.
- Soporte a profesionales contables: como capa de primera línea en un flujo RAG, permite resolver dudas rutinarias antes de escalar a un asesor humano, reduciendo el volumen de consultas repetitivas.
- Educación y divulgación fiscal: el estilo "primero el trabajo, después la respuesta" hace visible el razonamiento, lo que resulta útil en materiales formativos que explican cómo se aplica la ley.
- Investigación sobre adaptación LoRA en dominios legales de bajos recursos: el adaptador y su conjunto de datos público de prueba sirven como referencia metodológica para estudiar el peso relativo del ajuste fino frente al RAG.
- Prototipado de asistentes legales bilingües: la combinación inglés-nepalí permite desplegar interfaces en ambos idiomas sobre el mismo adaptador, siempre dentro de un pipeline con biblioteca legislativa y búsqueda.
- Evaluación comparativa de pipelines RAG: el conjunto de 100 preguntas públicas con claves de respuesta permite medir el efecto de cambios en el recuperador o en el prompt sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba público de 100 preguntas (50 de consulta directa y 50 de aplicación simple) del ejercicio fiscal 2083/84, con modo de razonamiento activado y ambos modelos ejecutados en Ollama como GGUF Q4_K_M con la misma búsqueda y prompt:

| Modelo | Aprobadas (de 100) | Consultas (50) | Aplicación (50) |
|---|---|---|---|
| Este adaptador + búsqueda AskDafa | 69 | 39 | 30 |
| Qwen3-8B + búsqueda AskDafa | 63 | 39 | 24 |
| Este adaptador solo, sin búsqueda | 1 | no disponible | no disponible |
| Qwen3-8B solo, sin búsqueda | 0 | 0 | 0 |

El propio autor señala que la ventaja de 6 puntos sobre Qwen3-8B queda dentro del margen de azar y que la mayor parte de la calidad proviene de la biblioteca legislativa y del motor de búsqueda. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 20 GB para cargar el modelo base en bfloat16 junto con el adaptador; menos si se carga el base en 4 bits.
- GPU recomendadas: A100 (40 GB o 80 GB) o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bfloat16 justo, y con cuantización 4-bit cabría en GPU de consumo con 12-16 GB.
- Despliegue: PEFT + Transformers para el adaptador; llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF (el autor documenta la conversión a Q4_K_M, ya que Ollama no pudo reducir el modelo por sí mismo). No se mencionan vLLM ni TGI en la información disponible.
- Almacenamiento: se necesitan unos 100 GB de disco libre para construir el GGUF; el modelo fusionado ocupa aproximadamente 16 GB antes de la conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AskDafa adapter (este) | 8,23 B base + 43,6 M adaptador | 32.768 tokens (base) | LoRA sobre Qwen3-8B para fiscalidad nepalí con RAG | Apache 2.0 | Adaptador en Hugging Face; requiere modelo base y biblioteca legislativa |
| Qwen3-8B | 8,23 B | 32.768 tokens | Modelo generalista multilingüe con thinking mode | Apache 2.0 | Pesos completos en Hugging Face |
| Gemma 4 26B (usado por AskDafa desde diciembre de 2026) | 26 B (no confirmado en la información disponible) | no disponible | Modelo generalista usado sin adaptador en el sistema AskDafa | no disponible | no disponible |

La comparación directa más relevante es con Qwen3-8B sin adaptador: según los resultados del propio autor, la diferencia de 6 puntos sobre 100 preguntas está dentro del azar, por lo que el adaptador no aporta una ventaja demostrable frente al modelo base cuando ambos operan con la misma búsqueda.

## Limitaciones y advertencias

- El adaptador no funciona de forma autónoma: sin la biblioteca legislativa y el motor de búsqueda de AskDafa, su rendimiento cae a 1 acierto de 100, frente a 69 con el pipeline completo.
- La mejora sobre Qwen3-8B sin adaptador (69 frente a 63) está dentro del margen de azar según el propio autor; no debe presentarse como una ganancia demostrada.
- Es una versión de investigación y no constituye asesoramiento fiscal ni legal; no debe usarse como fuente de verdad normativa en producción sin revisión humana.
- Riesgo de alucinación: aunque el estilo de respuesta obliga a razonar antes de concluir, el modelo puede citar o interpretar incorrectamente pasajes legales, especialmente fuera de los ocho fragmentos recuperados.
- Cobertura limitada al ejercicio fiscal 2083/84 y a la legislación nepalí; los cambios normativos posteriores no están contemplados.
- Idiomas limitados a inglés y nepalí; no se documenta soporte para otros idiomas.
- El adaptador se entrenó con el modo de razonamiento desactivado pero se evaluó con él activado, lo que introduce una discrepancia entre entrenamiento y uso.
- Los datos de entrenamiento no se han publicado, lo que dificulta la reproducibilidad y la auditoría del ajuste.
- No se publica un GGUF listo para usar; el usuario debe fusionar y convertir el adaptador, un proceso que requiere unos 100 GB de disco y conocimientos técnicos.
- No se documentan evaluaciones de sesgo ni de robustez frente a preguntas adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koiralasmn/askdafa-qwen3-8b-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Conjunto de datos y prueba pública: https://huggingface.co/datasets/koiralasmn/askdafa-nepal-tax-law
- Repositorio de código: https://github.com/koiralasumann/askdafa
- Sitio web del proyecto: https://askdafa.com
