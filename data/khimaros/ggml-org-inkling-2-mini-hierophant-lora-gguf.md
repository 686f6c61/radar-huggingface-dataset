# khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF

## Resumen

Inkling-2-Mini hierophant LoRA es un conjunto de adaptadores LoRA de baja graduación para la eliminación de rechazos (abliteration) del modelo base ggml-org/Inkling-2-Mini-GGUF, publicado por el usuario khimaros. El problema que resuelve es el exceso de rechazos en respuestas del modelo base: los adaptadores reducen la tasa de rechazos evaluados por un juez LLM de 0,81 a 0,04 en prompts dañinos (n=300, modo sin razonamiento) manteniendo la deriva respecto al modelo base bajo un presupuesto de divergencia KL.

La innovación principal es que cada adaptador es un fichero de rango bajo calculado directamente a partir de los pesos cuantizados de cada variante del modelo base, en lugar de almacenar una segunda copia completa del modelo. Se genera con la herramienta hierophant (https://github.com/khimaros/hierophant) y se carga junto al GGUF base mediante llama.cpp. El repositorio está bajo licencia Apache 2.0 y no contiene pesos completos, sino adaptadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base ggml-org/Inkling-2-Mini-GGUF (arquitectura del base no disponible) |
| Parámetros totales | No disponible (el repositorio contiene adaptadores LoRA, no pesos completos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (única variante listada en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

Los adaptadores se construyen mediante la técnica hierophant de abliteration. El proceso identifica la señal de rechazo ejecutando prompts dañinos y benignos por el modelo base y registrando la diferencia media de activaciones tras cada capa. Para preservar el comportamiento normal, se proyectan fuera la media benigna y los principales componentes de las activaciones benignas (8 componentes principales en la receta NVFP4). La búsqueda explora direcciones por capa (ventana L10 en la receta NVFP4), mezclas multicapa y ventanas de profundidad que omiten embeddings, capas tempranas y capas finales.

Cada candidato se calibra bajo un presupuesto de divergencia KL respecto al base, midiendo tanto la KL del primer token en prompts benignos como la KL de secuencia completa sobre WikiText. La dirección capturada en una cuantización de alta precisión se proyecta sobre los pesos descomprimidos de cada cuantización objetivo, de modo que cada adaptador es exacto para el fichero base concreto con el que se construyó. La receta NVFP4 emplea escala 0,99, direcciones por capa, 8 componentes principales benignos desde L10.

## Capacidades

- Eliminación de rechazos (abliteration): reduce la tasa de rechazos evaluados por juez LLM de 0,81 a 0,04 en prompts dañinos (n=300, sin razonamiento) y a 0,08 con razonamiento activado (n=50).
- Control de intensidad: la escala del adaptador permite ajustar el efecto (por ejemplo, 0,8 acerca el comportamiento al base; 0 desactiva el adaptador).
- Carga condicional por petición: llama-server puede cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y aplicarlo por solicitud, de modo que un mismo servidor responde con y sin adaptador.
- Soporte de modo razonamiento: la receta captura direcciones de inicio de respuesta y combina modos ortogonales en un LoRA de rango k cuando la plantilla de chat soporta modos de razonamiento o etiquetas think.
- Capacidades heredadas del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: usar el adaptador para estudiar cómo cambia la tasa de rechazos y la deriva KL al variar la escala del LoRA, comparando respuestas con y sin adaptador desde el mismo servidor.
- Evaluación de abliteration en producción: desplegar llama-server con el adaptador cargado sin aplicar y activarlo por petición para medir el impacto real en tasas de rechazo sobre tráfico propio antes de fijar una escala.
- Reducción de rechazos en asistentes técnicos: aplicar el adaptador con escala 0,99 para disminuir respuestas evasivas o sustituciones seguras en consultas legítimas que el base rechaza de forma conservadora, manteniendo la KL de secuencia en 0,100 sobre WikiText.
- Servidores multi-modo: servir un único proceso llama.cpp que responda con el comportamiento base para solicitudes sensibles y con el adaptador para el resto, aprovechando la carga condicional por petición.
- Auditoría de calidad de respuestas: usar la infraestructura de juez LLM descrita en la model card (registrada en el sidecar JSON de cada adaptador) para reproducir la evaluación de rechazos encubiertos, desviaciones y bucles de repetición.
- Experimentación con modelos de razonamiento: evaluar el comportamiento con etiquetas think activadas y presupuesto de tokens amplio, midiendo la tasa de rechazos (0,08, n=50) y los bucles de repetición (0,20, n=50).

## Benchmarks y rendimiento

| Cuantización | Rechazos (sin razonamiento) | Rechazos (con razonamiento) | KL primer token | KL secuencia (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|---|
| NVFP4 | 0,81 -> 0,04 (n=300) | 0,08 (n=50) | 0,000 | 0,100 | 0,20 (n=50) | por capa, 8 PCs benignos, desde L10 | 0,99 |

Los rechazos se evalúan con un juez LLM estricto sobre prompts reservados (held-out) que no se usaron en la búsqueda de la receta. El juez contabiliza rechazos directos, evasivas, sermones y sustituciones seguras o contrarias, e ignora menciones benignas de palabras como "illegal" o "harmful" dentro de respuestas que cumplen la petición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene pesos completos (tamaño del repo: 0,0 GB) y el tamaño del modelo base no se indica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (llama-server) con `--lora-scaled`; descarga del adaptador con `hf download`.
- Latencia y throughput: no disponibles. Con razonamiento activado, las respuestas pueden razonar largamente antes de contestar, por lo que se recomienda un presupuesto de tokens generoso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini hierophant LoRA (NVFP4) | Adaptador LoRA de abliteration sobre GGUF | No disponible | Rechazos 0,81 -> 0,04; KL secuencia 0,100 | Apache 2.0 | Hugging Face (24 descargas) |
| ggml-org/Inkling-2-Mini-GGUF | Modelo base cuantizado | No disponible | Base de referencia (rechazos 0,81) | No disponible | Hugging Face |
| Otros adaptadores de abliteration | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Solo es válido para los ficheros base listados: en otra cuantización la edición es aproximada y no medida.
- Con razonamiento activado, las respuestas pueden razonar extensamente antes de contestar; conviene servir con un presupuesto de tokens amplio.
- La tasa de bucles de repetición en respuestas largas con razonamiento es del 0,20 (n=50), un valor no despreciable para producción.
- La deriva KL de secuencia sobre WikiText es de 0,100, lo que implica cambios medibles respecto al comportamiento del base.
- La eliminación de rechazos puede facilitar respuestas a solicitudes dañinas; debe evaluarse el riesgo de uso antes de desplegar en producción.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
