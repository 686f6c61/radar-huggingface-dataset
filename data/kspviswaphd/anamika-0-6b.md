# kspviswaphd/anamika-0.6b

## Resumen

Anamika-0.6b es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3-0.6B para una tarea muy concreta: reescribir un pasaje de texto de forma que no sobreviva ningún dato personal, manteniendo el significado y la prosa. Lo desarrolla Viswa Kumar (ByteBanyan Labs) en el marco de la Halo Competition, pista `ft-hf`. El modelo no es un LLM de propósito general, sino un componente especializado en desidentificación de texto.

El problema que aborda es la eliminación de información personal identificable (PII) en 55 categorías: nombres, direcciones, teléfonos, correos, identificadores fiscales y gubernamentales, cuentas bancarias, tarjetas, credenciales, cookies, direcciones IP y MAC, y atributos sensibles como religión, ideología política, etnia o sexualidad. La propuesta es una reescritura generativa que borra esos elementos en lugar de enmascararlos con etiquetas.

Técnicamente es un adaptador LoRA de rango 64 sobre las siete proyecciones de Qwen3-0.6B, con 22.642 pares de entrenamiento y 551 pasos. El resultado declarado es una tasa de fuga del 0,24% frente al 75,51% del modelo base con prompting, sobre un conjunto de evaluación de 2.503 filas con 7.066 spans plantados. Es relevante ahora por su enfoque determinista de borrado y por publicar el corpus y el script de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) + adaptador LoRA (rango 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (max length con packing); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. El adaptador se inserta en las siete proyecciones del bloque de atención y se entrena con rango 64 y alpha 128. El checkpoint publicado es `checkpoint-551`, que debe cargarse con `subfolder="checkpoint-551"`; cargar la raíz del repositorio no encuentra los pesos.

El entrenamiento consistió en una época sobre 22.642 pares, con learning rate 1e-4, schedule coseno con 32 pasos de warmup, longitud máxima 1024 con packing, batch 16 y 551 pasos totales, ejecutado en una H200 con la imagen `halo:hopper-1.3.0`. Los datos provienen de `kspviswaphd/anamika-corpus` (25.145 pares): prosa de informes de caso clínico de MultiCaRe con valores identificadores de Nemotron-PII insertados por inserción. El objetivo de entrenamiento es el pasaje limpio con los identificadores eliminados, por lo que la tarea se aproxima más a un borrado determinista que a una generación creativa; la pérdida de entrenamiento de 0,0016 refleja ese objetivo determinista, no una habilidad general. La partición train/test se hace por informe, no por fila, de modo que ningún informe contribuye a ambos lados.

## Capacidades

- Reescritura de texto para eliminar PII en 55 categorías: nombres, direcciones, teléfonos, fax, correo electrónico, identificadores gubernamentales y fiscales, cuentas bancarias, números de tarjeta, credenciales, cookies, direcciones IP y MAC.
- Eliminación de atributos sensibles: religión, ideología política, etnia y sexualidad.
- Preservación del significado y de la prosa: el modelo no enmascara con etiquetas, reescribe el pasaje.
- Generación de texto condicionada por un system prompt específico de desidentificación.
- Modo sin thinking: el ejemplo de uso invoca `enable_thinking=False` en la plantilla de chat.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma declarada.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de visión, audio ni agentes.

## Casos de uso

- Desidentificación de informes clínicos antes de compartirlos con investigadores o de almacenarlos en repositorios: el modelo fue entrenado y evaluado sobre prosa de informes de caso, por lo que es el escenario con evidencia directa.
- Preprocesado de notas de pacientes para entrenar modelos secundarios sin exponer PII: se aplica la reescritura al corpus antes de la anonimización adicional y se revisa la salida con un detector independiente.
- Publicación de casos de estudio médicos en abierto: se pasa el texto por el adaptador para eliminar nombres, fechas y números de historia clínica antes de la revisión editorial.
- Cumplimiento de minimización de datos en pipelines internos: como paso previo a logs o analítica, siempre con verificación humana y auditoría de fugas.
- Generación de conjuntos de datos sintéticos a partir de textos reales: la reescritura elimina identificadores y conserva la estructura narrativa del caso.
- Filtro de segunda pasada tras un detector de PII basado en reglas o NER: el modelo reescribe los fragmentos marcados y un revisor confirma que no queda información identificable.
- Prototipado de sistemas de privacidad en dominios no médicos, tratando el rendimiento como desconocido y validando con un conjunto propio etiquetado.

## Benchmarks y rendimiento

Conjunto de evaluación retenido de 2.503 filas y 7.066 spans de identificadores plantados, nunca vistos en entrenamiento. Mismos datos, semilla y decodificación (temperatura 0,7, top_p 0,95) para ambas columnas.

| Modelo | Tasa de fuga | Filas totalmente limpias | Token F1 | Retención |
|---|---|---|---|---|
| Qwen3-0.6B con prompting, sin entrenamiento | 75,51% | 17,5% | 0,791 | 78,7% |
| anamika-0.6b | 0,24% | 99,5% | 0,923 | 85,7% |

La desviación estándar de la tasa de fuga entre semillas fue de 0,41 puntos para el base y 0,01 para anamika. La tasa de fuga mide la proporción de spans plantados que sobreviven literalmente; por sí sola premiaría a un modelo que lo borra todo, de ahí que se acompañe de token F1 contra una reescritura de referencia y de retención del contenido original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3-0.6B en bfloat16 requiere aproximadamente 1,2 GB de VRAM, y en cuantización de 8 bits o 4 bits cabe holgadamente en GPUs de consumo.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs de gama baja con cuantización.
- GPU de referencia del entrenamiento: una H200; para inferencia no se necesita hardware de datacenter.
- Despliegue mediante transformers + PEFT (el ejemplo oficial), y potencialmente vLLM, TGI o llama.cpp tras fusionar el adaptador con el base y convertir a GGUF; estas últimas opciones no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anamika-0.6b | 0,6B + LoRA | 1024 en entrenamiento | Reescritura generativa de PII, 55 categorías | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-0.6B (base) | 0,6B | contexto nativo de Qwen3 | LLM general; con prompting logra 75,51% de fuga | apache-2.0 | Hugging Face |
| Detectores NER/reglas de PII | variable | variable | Enmascarado o etiquetado, no reescritura | variable | variable |

La comparación relevante es contra el propio base con prompting, que es el único contraste medido por el autor con los mismos datos y decodificación. Frente a soluciones basadas en NER o reglas, la propuesta de anamika es una reescritura que elimina el span en lugar de sustituirlo por una etiqueta, lo que cambia el tipo de salida y el riesgo residual; no se dispone de una comparación numérica directa con esas herramientas en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha medido sobre informes de caso clínico; el rendimiento en correo, chats, formularios u otros textos es desconocido.
- Los pasajes de entrenamiento contienen exactamente tres identificadores cada uno, extraídos de una mezcla de etiquetas equilibrada; el texto real tiene muchos más y distribuidos de forma desigual.
- Solo inglés.
- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y seguir identificando a una persona por los detalles restantes; nada en la evaluación mide eso.
- Todas las métricas cuentan valores plantados; la información identificable que nunca se plantó no se mide.
- La reescritura de referencia para el token F1 es una salida de programa, no una edición humana; la legibilidad no fue evaluada por una persona.
- El objetivo de entrenamiento es determinista (borrado), por lo que la baja pérdida no implica habilidad general.
- Licencia apache-2.0, que permite uso comercial; conviene verificar igualmente las condiciones del modelo base Qwen3-0.6B y del corpus de entrenamiento.
- En producción, usar siempre con un detector de PII independiente y revisión humana; no confiar en una única pasada del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kspviswaphd/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/kspviswaphd/anamika-corpus
- Repositorio Halo (fork del autor): https://github.com/kspviswa/halo/tree/work
- ByteBanyan Labs: https://bytebanyan.com/labs/
