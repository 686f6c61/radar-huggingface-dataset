# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit

## Resumen

LFM3-1.7B-Uncensored-MLX-6bit es una variante cuantizada a 6 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. El modelo base es un transformer hibrido de Liquid AI con 1,73B de parametros repartidos en 24 capas: 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. La version publicada en este repo ha sido modificada con Abliterix para reducir los rechazos del modelo original y exportada a 6 bits para ejecucion en Apple Silicon mediante MLX.

El modelo resuelve tareas de generacion de texto, extraccion de campos en JSON y generacion de tool calls en un formato ligero apto para despliegue local. La ventana de contexto nominal del modelo base es de 262.144 tokens, aunque el contexto realmente aprovechable depende del entorno de ejecucion y de la memoria disponible. Es relevante para quienes quieren ejecutar un modelo compacto con capacidad de agentes y salida estructurada en portatiles Mac sin depender de la nube.

La licencia del modelo es LFM Open License v1.0 (categoria "other" en Hugging Face) y los idiomas declarados en el repo son chino e ingles, aunque la model card indica que el modelo original de Liquid AI cubre 16 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (13 convoluciones cortas con compuerta, 5 capas de atencion sliding window, 6 capas de atencion global), 24 capas |
| Parametros totales | 1,73B (modelo base; cuantizado a 6 bits en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) compartidos entre entrada y salida (especificacion del modelo base) |
| Tipos de cuantizacion | 6-bit MLX (unica variante publicada en este repo) |
| Idiomas soportados | zh, en declarados en el repo; la model card menciona soporte de 16 idiomas en el modelo base |
| Licencia | lfm-open-license-v1.0 (campo "license: other" en Hugging Face) |
| Formato de pesos | safetensors para MLX (1 archivo de pesos, ~1.325 GiB) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI combina convoluciones cortas con compuerta y atencion hibrida: 13 capas de convolucion, 5 capas de atencion de ventana deslizante y 6 capas de atencion global en un total de 24 capas. Esta mezcla busca reducir el coste computacional de la atencion completa manteniendo capacidad de modelado de contexto largo, con una ventana nominal de 262.144 tokens.

El entrenamiento del modelo base incluye datos para uso de herramientas (tool use) y salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos compatibles con una definicion de funcion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La modificacion de GCSA-AiLab se realizo con Abliterix sobre la version BF16: sobre un conjunto fijo de 100 prompts, el modelo original rechazo 15, y en 100 prompts benignos independientes la divergencia media KL entre el modelo original y el exportado fue de aproximadamente 0,022028 en la distribucion de siguiente token en una posicion por prompt.

## Capacidades

- Generacion de texto en ingles y chino (declarados en el repo), y en hasta 16 idiomas segun el modelo base.
- Tool calling y function calling con argumentos conformes a la definicion de la funcion.
- Salida estructurada: extraccion de campos en JSON, con valores nulos para campos ausentes.
- Conversaciones multi-turno dentro del contexto disponible en tiempo de ejecucion.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Reduccion de rechazos respecto al modelo original (15 rechazos en 100 prompts del conjunto fijo de Abliterix).
- No se declaran capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Extraccion de campos estructurados: convertir conversaciones en JSON con propietario, tarea y plazo, usando null para valores ausentes, tal como muestra el prompt de ejemplo de la model card.
- Agentes locales en Apple Silicon: ejecutar un asistente que decide y emite llamadas a herramientas dentro de un flujo acotado, con el coste de memoria de un modelo de 1,7B en 6 bits.
- Automatizacion de clavado de argumentos a APIs: generar payloads conformes a esquemas de funciones para pipelines internos.
- Clasificacion y enrutado de correos o tickets: asignar etiquetas y responsables a partir de texto libre en un flujo por lotes.
- Reescritura y normalizacion de textos: corregir y reformatear textos breves sin filtros de contenido estrictos en entornos de investigacion.
- Prototipado de asistentes en Mac sin conexion: desarrollo de demos y pruebas con MLX donde no se requiere el rendimiento de un modelo mayor.
- Generacion de respuestas de caracter abierto en entornos controlados de investigacion sobre comportamiento de modelos sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita es la de rechazos (15 de 100 en el conjunto fijo de Abliterix para el BF16 original) y la divergencia media KL de 0,022028 en 100 prompts benignos comparando el modelo original y el exportado en una posicion por prompt. Esa KL no mide diferencias de respuesta completa ni el porcentaje de capacidad retenida.

## Requisitos de hardware

- Almacenamiento en disco: el repo ocupa 1,4 GB; los pesos son un unico archivo de aproximadamente 1.325 GiB.
- Inferencia con MLX en Apple Silicon; el repo no publica requisitos de VRAM concretos para 6 bits.
- GPU consumer: al ser MLX, el despliegue previsto es en Mac con chip serie M (unificado). No se confirma compatibilidad con GPUs NVIDIA en este repo.
- Entorno de ejecucion: se requiere un runtime de texto con soporte explicito para LFM3 segun la model card; no se indican exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-6bit | 1,73B (6 bits) | 262.144 tokens (base) | MLX safetensors | LFM Open License v1.0 | Sin filtros de rechazo reducidos; solo zh/en en repo |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | safetensors BF16 | LFM Open License v1.0 | Modelo base con salvaguardas |
| Otros modelos del mismo rango | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa; el modelo puede generar contenido sensible o inapropiado. No se recomienda en entornos publicos ni con usuarios menores de edad.
- El propio autor recomienda uso de investigacion, pruebas o entornos controlados y evitar produccion o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion y de precision limitada en tareas complejas: la model card indica que el modelo es apto para tareas acotadas y puede fallar en razonamiento multi-paso o programacion autonoma.
- Los idiomas declarados en el repo son zh y en; no se confirma el comportamiento en castellano.
- La licencia LFM Open License v1.0 debe revisarse antes de cualquier uso comercial; requiere conservar avisos de licencia, copyright y atribucion.
- Los resultados de evaluacion de Abliterix corresponden al modelo BF16 original, no a esta exportacion de 6 bits; la KL medida no mide capacidad retenida.
- El contexto utilizable depende del runtime y de la memoria disponible, no de los 262.144 tokens nominales.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/LICENSE
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- README original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/docs/fr.md
