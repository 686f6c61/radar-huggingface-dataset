# cbc-528a/vietextract-1.5b-gguf

## Resumen

ViExtract-EC 1.5B GGUF es una compilación en formato GGUF del modelo ViExtract-EC 1.5B, un ajuste fino de Qwen2.5-1.5B-Instruct orientado a la extracción de información estructurada en vietnamita. Lo publica el usuario cbc-528a y está pensado para despliegue en CPU y GPU de gama baja mediante llama.cpp, lo que lo hace accesible sin necesidad de hardware especializado.

El modelo resuelve un problema concreto: convertir texto libre en vietnamita (conversaciones de comercio electrónico y atención al cliente) en JSON que respeta un esquema declarado por el usuario. El esquema puede incluir escalares nulos, objetos anidados o arrays con prototipos de ítem, y el modelo debe devolver valores literales sin normalización ni coerción de tipos.

Es relevante para equipos que necesitan extracción de datos fiable en vietnamita con un modelo pequeño (1.543.714.304 parámetros, aproximadamente 1,5B) que quepa en 2-4 GB de VRAM o funcione directamente en CPU. La ventana de entrenamiento es de 1536 tokens como máximo, y la model card recomienda configurar `-c 2560` en llama.cpp para dar margen al prompt y la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado a un máximo de 1536 tokens; la model card sugiere `-c 2560` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (no se publica GGUF fp16) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio de referencia en transformers usa safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de aproximadamente 1,5B parámetros, y se ajusta de forma supervisada para una tarea de extracción guiada por esquema. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card solo indica que los datos son sintéticos y del dominio de comercio electrónico y atención al cliente en vietnamita.

La innovación principal no está en la arquitectura sino en el contrato de salida: el prompt declara la forma esperada mediante un frame en JSON (`null` para escalar, `{...}` para objeto, `[{...}]` para array de prototipos), y el modelo debe devolver JSON codicioso con valores literales, `null` para campos ausentes y `[]` para arrays ausentes, sin normalizar ni convertir tipos. El modelo espera el bloque literal `### Instruction:` / `### Response:` y no debe usarse con plantilla de chat. Existe un guard opcional que anula los valores no encontrados en la conversación, que afecta a aproximadamente el 0,6% de las ranuras nulas.

## Capacidades

- Extracción de información guiada por esquema en vietnamita: genera JSON que respeta la forma declarada (escalares, objetos y arrays).
- Manejo de esquemas complejos: arrays y conversaciones de grupo, donde el modelo de 0,5B pierde precisión.
- Salida determinista con decodificación codiciosa (`temperature=0.0`) y parada en `### Instruction:`.
- Respeto del contrato de valores literales: sin normalización, sin coerción de tipos, `null` para ausente y `[]` para array ausente.
- Resolución de correcciones: ante valores corregidos en la conversación, devuelve el último valor acordado.
- Capacidad multilingüe limitada al vietnamita; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Extracción de pedidos desde chats de comercio electrónico: el modelo recibe la conversación y un esquema con campos como producto, cantidad, dirección y método de pago, y devuelve un JSON con los valores literales. Es adecuado porque está entrenado sobre datos sintéticos de este dominio y mantiene una validez de forma del 99,5%.
- Procesamiento de conversaciones de grupo: con esquemas de array de prototipos, extrae un ítem por participante o por pedido, con un Item F1 de 0,863 en la referencia fp16.
- Normalización de formularios de atención al cliente en CPU: con Q4_K_M (941 MiB) se ejecuta en un i7 de sobremesa a 15-25 tok/s, suficiente para extracciones de hasta 200 tokens de salida en pocos segundos.
- Enriquecimiento de tickets de soporte: extrae campos estructurados (motivo, producto, estado, notas) de transcripciones y los inserta en una base de datos, aplicando el guard opcional para anular valores no presentes en el texto.
- Preprocesado para pipelines de analítica: convierte texto libre en vietnamita en registros JSON tabulares antes de cargarlos en un almacén de datos, con salida determinista y repetible.
- Despliegue en entornos con recursos limitados: al caber en 2-4 GB de VRAM o ejecutarse enteramente en CPU, sirve para prototipos y servicios de bajo volumen donde no hay GPU disponible.
- Validación de extracciones en producción: la alta validez de forma permite usar la salida directamente en parsers JSON sin capas de reparación, y el 0,6% de fabricación acota la revisión manual.

## Benchmarks y rendimiento

Resultados de la model card sobre el modelo de referencia fp16, con los mismos registros que el 0,5B:

| Metrica | 0.5B | 1.5B |
|---|---|---|
| Validez de forma | 99,5% | 99,5% |
| Leaf F1 estricto | 0,815 | 0,839 |
| Leaf F1 tolerante | 0,880 | 0,897 |
| Item F1 | 0,828 | 0,863 |
| Conteo exacto de items | 69,9% | 74,7% |
| Fabricacion | 0,4% | 0,6% |

Por dificultad (F1 tolerante): D1 0,946; D2 0,844; D3 0,912; D4 0,939.

Rendimiento en CPU con Q4_K_M: aproximadamente 15-25 tok/s de generación en un i7 de sobremesa; una extracción típica de hasta 200 tokens de salida tarda unos pocos segundos. La descarga de capas a GPU (`n_gpu_layers=-1`) escala directamente si hay VRAM disponible.

## Requisitos de hardware

- VRAM estimada: 2-4 GB con Q4_K_M (941 MiB de pesos más overhead de contexto); 1,05 GiB con Q5_K_M; 1,53 GiB con Q8_0.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para Q4_K_M; con `n_gpu_layers=-1` se descargan todas las capas si la VRAM lo permite. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama_cpp.Llama`), GGUF compatible con Ollama y otros runners de llama.cpp. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: 15-25 tok/s en CPU con Q4_K_M en un i7; extracciones típicas de hasta 200 tokens en pocos segundos.
- Configuración recomendada: `-c 2560 -n 512 --temp 0`, sin plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViExtract-EC 1.5B GGUF | 1,54B | Entrenado a 1536 tokens | Extracción guiada por esquema en vietnamita | Apache-2.0 | GGUF en Hugging Face |
| ViExtract-EC 0.5B | 0,5B (aprox.) | No disponible | Extracción guiada por esquema en vietnamita | No disponible en la información | Referenciado en la model card; pierde precisión en esquemas complejos |
| Qwen2.5-1.5B-Instruct | 1,54B | No disponible en la información | Modelo generalista de instrucciones | Apache-2.0 | Safetensors en Hugging Face |

La comparación con el 0,5B se basa en la tabla de evaluación de la model card: el 1,5B mejora el Leaf F1 estricto de 0,815 a 0,839, el Item F1 de 0,828 a 0,863 y el conteo exacto de ítems de 69,9% a 74,7%, a costa de subir la fabricación de 0,4% a 0,6%. Frente a Qwen2.5-1.5B-Instruct, el ajuste fino especializa el modelo en el contrato de extracción, pero no se dispone de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Dominio limitado: entrenado con datos sintéticos de comercio electrónico y atención al cliente en vietnamita; el rendimiento fuera de ese dominio no está documentado.
- Arrays: siguen siendo la forma más débil incluso en el dominio, con un 73% de conteo exacto de ítems, atribuido a un límite de definición de etiquetado y no a capacidad del modelo.
- Campos de tiempo y notas: concentran la mayoría de los errores de span restantes.
- Contexto corto: entrenado a un máximo de 1536 tokens; conversaciones más largas requieren truncado o segmentación.
- Fabricación: 0,6% de valores inventados en la referencia fp16; se recomienda el guard opcional que anula valores no encontrados en la conversación.
- Plantilla de chat: no debe usarse plantilla de chat; el modelo espera el bloque literal `### Instruction:` / `### Response:`, y usar la plantilla por defecto de llama.cpp puede degradar la salida.
- Idioma: solo vietnamita; no se documenta soporte de castellano ni de otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Formato: no se publica GGUF fp16; para precisión de referencia hay que usar el repositorio de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbc-528a/vietextract-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de referencia fp16 (enlace de la model card, sin verificar): https://huggingface.co/YOUR_ORG/vietextract-1.5b
- llama.cpp: https://github.com/ggerganov/llama.cpp
