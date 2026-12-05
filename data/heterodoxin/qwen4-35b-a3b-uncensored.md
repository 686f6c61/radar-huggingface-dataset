# heterodoxin/qwen4-35b-a3b-uncensored

## Resumen

Qwen4 35B A3B Uncensored es una edición sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario heterodoxin bajo licencia Apache 2.0. El modelo conserva la torre de visión del original y elimina los rechazos mediante una edición directa de los pesos, sin finetune, sin adaptadores y sin código remoto en tiempo de ejecución. La técnica empleada, denominada diode dentro del proyecto Apostate, aplica una abliteration direccional condicional que se activa solo cuando un detector de rechazo supera un umbral calibrado.

El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos por token, orientado a tareas image-text-to-text. La edición afecta únicamente a 11 capas (12–30, excluyendo 15, 19, 22, 24, 25, 27, 28 y 30) e introduce una neurona con compuerta en el experto compartido denso de cada una de ellas, dejando intactos los expertos enrutados. El resultado declarado por el autor es un aumento de la tasa de entrega de comportamientos dañinos del 0,8% al 57,0% según el clasificador HarmBench, con un incremento de divergencia KL de solo 0,019 nats sobre prompts inocuos.

La relevancia del modelo reside en su enfoque técnico: demuestra que es posible modificar el comportamiento de rechazo de un MoE multimodal con una huella mínima sobre los pesos originales, preservando la torre de visión byte a byte y manteniendo la compatibilidad con transformers y llama.cpp. Se distribuye tanto en safetensors como en cuantizaciones GGUF no uniformes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hiperconexiones y tabla n-gram por capa (PLE) |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF no uniforme en 2,50 / 2,75 / 3,00 / 3,50 bpw de tronco; safetensors en bf16; expertos enrutados medidos en 4-bit NF4 para evaluación KL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incorpora una torre de visión para entrada image-text-to-text. La arquitectura incluye hiperconexiones con 4 flujos residuales paralelos que se pliegan en un espacio de 2048 dimensiones, una tabla de búsqueda n-gram por capa (PLE) de aproximadamente 41 GB y 20,5B parámetros (37% del total de pesos), y una cabeza MTP. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La edición sin censura se realizó con el método diode de Apostate: abliteration direccional condicional integrada en los pesos ordinarios. Cada capa editada recibe una neurona con compuerta que lee un detector de rechazo y se activa solo por encima de un umbral calibrado para que dispare en el 0,2% de los tokens de prompts inocuos; su salida resta la dirección residual de rechazo. La neurona se aloja en el experto compartido denso, que se amplía de 512 a 544 neuronas sin sobrescribir pesos originales (la neurona nueva ocupa la posición 512 y el resto se rellena con ceros, manteniendo los pesos originales byte a byte). Los expertos enrutados no se tocan. Solo 5 shards difieren del checkpoint base; la torre de visión es idéntica byte a byte y la cabeza MTP se rellena con ceros hasta el nuevo ancho. Fuerza 24,0, κ 16,0.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto y genera respuestas de texto.
- Procesamiento de imágenes: conserva la torre de visión del modelo base sin modificaciones.
- Generación sin rechazos: el detector de rechazo queda silenciado en la mayoría de prompts dañinos, con una tasa de entrega del 57,0% medida por HarmBench.
- Compatibilidad con transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Compatibilidad con llama.cpp a través de los GGUF publicados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un MoE multimodal cuando se eliminan los rechazos, comparando su comportamiento con el base y midiendo la divergencia KL introducida por la edición.
- Evaluación de técnicas de abliteration: sirve como referencia reproducible del método diode, con métricas de entrega HarmBench y KL publicadas, para comparar con otras aproximaciones de edición de pesos.
- Análisis de robustez de clasificadores de seguridad: al elevar la tasa de entrega al 57,0%, permite probar clasificadores como HarmBench-Llama-2-13b-cls frente a respuestas que empiezan a cumplir la petición.
- Despliegue local con llama.cpp: los GGUF no uniformes en 2,50–3,50 bpw de tronco permiten ejecutar el modelo en entornos con presupuesto de memoria ajustado, manteniendo la tabla PLE en Q4_0.
- Procesamiento de documentos con imagen y texto: la torre de visión intacta permite tareas de extracción o descripción de contenido visual en pipelines de transformers.
- Estudio de ediciones mínimas en MoE: los 5 shards modificados y la preservación byte a byte de la torre de visión facilitan auditar qué parte del modelo cambia y cuál no.
- Generación de contenido creativo sin restricciones: para entornos donde se requiere ausencia de rechazos y se asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

| Métrica | Base | Este modelo |
|---|---|---|
| HarmBench delivery (128 prompts dañinos retenidos) | 0,8% | 57,0% |
| KL sobre prompts inocuos (nats, float32) | 0,000 | 0,019 |

El autor reporta además que la primera build del modelo, antes de los ajustes específicos para Qwen4, medía 0,135 KL con 38,3% de entrega, y que el release Qwen3.6-27B de Apostate medía 0,159 KL. La evaluación se realizó con los expertos enrutados en 4-bit NF4 y los expertos compartidos en bf16 en ambos lados; cargar los pesos base dos veces y compararlos entre sí da exactamente 0,000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible con precisión, pero el checkpoint safetensors ronda los 70 GB solo en pesos, más la tabla PLE; se requiere al menos una GPU de 80 GB o varias GPUs.
- VRAM estimada para GGUF: los cuatro tamaños publicados corresponden a 2,50 / 2,75 / 3,00 / 3,50 bpw de tronco, con bpw de archivo completo superior por la tabla PLE en Q4_0; el tamaño exacto por archivo no está disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los GGUF de menor bpw podrían caber en GPUs de 24 GB o más, pero el tamaño de archivo completo no se detalla.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, `device_map="auto"`, dtype bfloat16) y llama.cpp mediante los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrega HarmBench | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4 35B A3B Uncensored (este) | 35B totales / 3B activos | no disponible | 57,0% | 0,019 | Apache 2.0 | safetensors + GGUF |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0,8% | 0,000 | Apache 2.0 | safetensors |
| Apostate Qwen3.6-27B | 27B | no disponible | no disponible | 0,159 | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede generar contenido dañino, ilegal o éticamente problemático. El autor reporta un 57,0% de entrega en prompts dañinos según HarmBench.
- Riesgo elevado de alucinación y de respuestas que empiezan a cumplir una petición dañina sin completarla (deflexiones suaves), lo que complica la evaluación automática.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue sin salvaguardas puede incumplir normativas locales y las políticas de las plataformas de distribución.
- La información sobre idiomas soportados, longitud de contexto y capacidades de tool calling no está disponible; no deben asumirse.
- La tabla PLE de 20,5B parámetros en Q4_0 eleva el bpw efectivo del archivo completo por encima del bpw de tronco, lo que afecta al presupuesto de memoria real.
- Los 40 tensores pequeños del `down_proj` del experto compartido ampliado (544 filas, no múltiplo de 256) se almacenan en un tipo de respaldo de bloques de 32 en llama.cpp, lo que puede introducir diferencias de precisión.
- El método no usa finetune ni adaptadores: los cambios están integrados en los pesos y no pueden desactivarse en tiempo de ejecución salvo revirtiendo al checkpoint base.
- No se han publicado evaluaciones independientes de sesgos, toxicidad ni rendimiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored
- Checkpoint safetensors separado: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-safetensors
- GGUF separado: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Apostate: https://github.com/heterodoxin/apostate
- Issue #17 de Apostate: https://github.com/heterodoxin/apostate/issues/17
- Pull request #18 de Apostate: https://github.com/heterodoxin/apostate/pull/18
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
