# Amoralchik/endless-2b-v2

## Resumen

Endless 2B v2 es un modelo de generación de texto de 1.881 millones de parámetros (aproximadamente 1,88 B) desarrollado por Amoralchik como un LoRA fine-tune de Qwen3.5 2B, fusionado y convertido a GGUF. Está especializado en corrección de errores ortográficos y gramaticales y en reescritura estilística de mensajes en inglés, ucraniano y ruso.

El modelo está pensado para Endless Write, una aplicación que ejecuta modelos localmente con llama.cpp para que el texto del usuario no salga de su ordenador. La versión v2-b mejora respecto a la anterior en un aspecto concreto: deja intactos los textos que ya son correctos con mucha más frecuencia (590 de 600 textos cortos correctos frente a 563, y 98 de 100 textos largos correctos frente a 79).

Su relevancia radica en que ofrece una tarea muy acotada (corrección y reescritura) en un modelo pequeño que cabe en GPU de consumo y se distribuye en cuantizaciones Q4_K_M (1,3 GB) y Q8_0 (2,0 GB), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5 2B, fusionado y convertido) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (1,3 GB) y Q8_0 (2,0 GB) en GGUF |
| Idiomas soportados | Ingles (en), ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B y se ha ajustado mediante LoRA, fusionando después los adaptadores y convirtiendo los pesos a GGUF. No se detalla en la información disponible el número de tokens de entrenamiento ni la configuración exacta del ajuste.

Los datos de entrenamiento incluyen Tatoeba (CC BY 2.0 FR), UA-GEC de Grammarly (CC BY 4.0), CoEdIT de Grammarly (Apache 2.0), Surzhyk Correction (CC BY 4.0), Russian Grammar Error Correction (CC BY 4.0), OmniGEC con Reddit-MultiGEC y WikiEdits-MultiGEC (MIT, solo correcciones pequeñas), datos sintéticos generados por Mistral 5 Flash (incluidas unas 4.000 reescrituras nuevas verificadas para no alterar hechos, nombres, números ni negaciones) y errores tipográficos y textos largos y desordenados generados por script. Los conjuntos se filtraron y acortaron, y no se usó texto tecleado por usuarios de Endless Write.

Una innovación operativa destacable es que el modelo se usa con las etiquetas think desactivadas (`--reasoning-budget 0` o `enable_thinking: false`) y con el texto del usuario encapsulado entre etiquetas `<text>` y `</text>` en el mensaje de usuario, lo que reduce el riesgo de que el modelo interprete como instrucciones el contenido a corregir.

## Capacidades

- Corrección de errores ortográficos y gramaticales en inglés, ucraniano y ruso.
- Reescritura de mensajes según una instrucción de estilo definida en el mensaje de sistema.
- Conversión de surzhyk (mezcla ruso-ucraniano) a ucraniano estándar.
- Preservación de elementos como nombres, números, enlaces, menciones, código, emoji y saltos de línea cuando así se le indica.
- Detección de texto ya correcto y devolución sin cambios (comportamiento reforzado en v2-b).
- Generación de texto conversacional (pipeline text-generation).
- Diseñado para desactivar el modo de razonamiento (etiquetas think desactivadas).

## Casos de uso

- Corrección ortográfica y gramatical en editores locales: integrado en Endless Write o en un cliente llama.cpp, recibe el texto entre etiquetas `<text>` y devuelve la versión corregida con cambios mínimos.
- Reescritura de mensajes de chat antes de enviarlos: con una instrucción de estilo en el mensaje de sistema (por ejemplo, "Make it polite and short"), reescribe mensajes en inglés, ucraniano o ruso manteniendo nombres, números y enlaces.
- Soporte a hablantes no nativos: corrige redacción con errores típicos de aprendices en los tres idiomas soportados.
- Normalización de texto en ruso y ucraniano: resuelve errores gramaticales (F0.5 de 0,91 en ruso gramatical) y convierte surzhyk a ucraniano estándar (F0.5 de 0,51 frente a 0,24 de la versión anterior).
- Privacidad en el correo o documentos: al ejecutarse localmente con llama.cpp, el texto no sale del equipo, lo que resulta adecuado para contenido sensible.
- Uso en aplicaciones de escritorio con recursos limitados: sus 1,3 GB en Q4_K_M permiten inferencia en GPU de consumo o incluso CPU en equipos modestos.

## Benchmarks y rendimiento

Resultados de la model card, comparando ambos modelos en Q4_K_M, con el mensaje de sistema de correcciones, razonamiento desactivado, temperatura 0 y llama.cpp b10964.

| Prueba | Endless 2B (`endless-2b-v2`) | Este modelo |
|---|---|---|
| Textos cortos correctos dejados intactos | 563 de 600 | 590 de 600 |
| Textos largos correctos dejados intactos | 79 de 100 | 98 de 100 |
| Textos difíciles correctos dejados intactos | 55 de 60 | 58 de 60 |
| Mensajes de chat escritos a mano, corregidos | 69 de 75 | 70 de 75 |
| Gramática, corregida | 46 de 59 | 49 de 59 |
| Redacción de no nativos, corregida | 38 de 56 | 40 de 56 |
| Surzhyk a ucraniano, F0.5 | 0,24 | 0,51 |
| Gramática rusa, F0.5 | 0,82 | 0,91 |
| JFLEG (inglés), GLEU | 0,604 | 0,607 |

El autor advierte que las pruebas de surzhyk y ruso provienen en parte de los mismos conjuntos de entrenamiento, lo que favorece a este modelo, y que las diferencias en mensajes de chat, gramática, redacción no nativa y JFLEG son pequeñas y compatibles con el azar. En 300 textos con errores escritos por aprendices reales, el modelo acertó completamente en 99; modelos mucho más grandes rinden mejor en esa tarea. El archivo Q8_0 dio resultados similares al Q4_K_M dejando intactos los mismos textos cortos y largos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB para Q4_K_M y 2,2-2,7 GB para Q8_0, incluyendo overhead del entorno.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también funciona en CPU con llama.cpp.
- Cabe sin problema en GPU de consumo de gama media y entrada.
- Opciones de despliegue: llama.cpp (probado en build b10964), disponibles no documentadas para Ollama, vLLM o TGI en la información proporcionada.
- Latencia y throughput: no disponibles; el autor indica que Q8_0 es "un poco más lento" que Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Endless 2B v2 (`endless-2b-v2-b`) | 1,88 B | No disponible | Apache 2.0 | Corrección e reescritura en en/uk/ru | Hugging Face (GGUF) |
| Endless 2B original (`endless-2b-v2`) | 1,88 B | No disponible | Apache 2.0 | Corrección e reescritura en en/uk/ru | Hugging Face |
| Qwen3.5 2B (modelo base) | 2 B (aprox.) | No disponible | Apache 2.0 | Generación de texto general | Hugging Face |

La comparativa se limita a estas alternativas porque no hay datos en la información disponible sobre otros modelos de corrección gramatical de tamaño similar. Las cifras de los dos modelos Endless proceden de la tabla de resultados del autor; los datos de Qwen3.5 2B como modelo base son los indicados en la model card.

## Limitaciones y advertencias

- Puede quedarse repitiendo las mismas palabras hasta que se corta; el autor recomienda fijar un límite de longitud de la respuesta. Se observó en 4 de unas 4.400 respuestas de prueba con Q4_K_M (2 de ellas en 210 reescrituras) y en 2 de unas 1.700 con Q8_0 (1 en una reescritura).
- En 300 textos con errores escritos por aprendices reales solo acertó completamente en 99; modelos mucho más grandes rinden mejor.
- Aunque se entrenó para mejorar la reescritura, en una comparación a ciegas con la versión anterior no se observó una mejora clara en esa tarea.
- Puede cambiar el significado del texto; el propio autor recomienda revisar la salida antes de enviarla.
- Sin contexto documentado; no se indica la longitud máxima de secuencia.
- Sesgos idiomáticos: los textos de surzhyk y ruso provienen en parte de los datos de entrenamiento, lo que puede inflar los resultados publicados.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; los datos de entrenamiento tienen licencias mixtas (CC BY, MIT, Apache).
- Es un modelo muy especializado: fuera de la corrección y la reescritura en en/uk/ru, su comportamiento no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amoralchik/endless-2b-v2
- Modelo base Qwen3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión anterior: https://huggingface.co/Amoralchik/endless-2b
- Aplicación Endless Write: https://github.com/Amoralchik/endless-write
- Tatoeba: https://tatoeba.org
- UA-GEC: https://github.com/grammarly/ua-gec
- CoEdIT: https://huggingface.co/datasets/grammarly/coedit
- Surzhyk Correction: https://huggingface.co/datasets/FashchilinA/surzhyk-correction
- Russian Grammar Error Correction: https://huggingface.co/datasets/dreuxx26/russian_gec
- Reddit-MultiGEC: https://huggingface.co/datasets/lang-uk/Reddit-MultiGEC
- WikiEdits-MultiGEC: https://huggingface.co/datasets/lang-uk/WikiEdits-MultiGEC
