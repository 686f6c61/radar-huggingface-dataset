# GCSA-AiLab/LFM3-1.7B-Uncensored-INT4

## Resumen

LFM3-1.7B-Uncensored-INT4 es una variante cuantizada a INT4 del modelo LFM3-1.7B de LiquidAI, publicada por GCSA-AiLab. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros disenado para despliegue en el borde (edge deployment) y agentes locales, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. La variante "Uncensored" aplica una modificacion de tipo abliteration sobre el modelo base para reducir las tasas de rechazo ante solicitudes que el modelo original podria declinar.

La relevancia de esta ficha reside en dos aspectos: por un lado, la cuantizacion INT4 mediante compressed-tensors reduce el tamano del repositorio a 1,3 GB, lo que facilita su ejecucion en hardware modesto; por otro, la modificacion abliterada cambia el perfil de comportamiento del modelo, lo que exige evaluar con cuidado su idoneidad para entornos de produccion. El modelo base soporta 16 idiomas segun LiquidAI, aunque la model card de esta variante declara solo zh y en como idiomas soportados.

La arquitectura del modelo base combina capas de convolucion corta con puerta (13), capas de atencion de ventana deslizante (5) y capas de atencion global (6) a lo largo de 24 capas, lo que lo aleja de un transformer denso convencional y lo acerca a un diseno hibrido orientado a eficiencia en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1,73B (segun especificacion upstream del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | INT4 (compressed-tensors) |
| Idiomas soportados | zh, en (declarados en esta variante); el modelo base declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de LiquidAI emplea una arquitectura hibrida de 24 capas que combina 13 convoluciones cortas con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla busca reducir el coste computacional de la atencion en secuencias largas manteniendo capacidad de modelado global, lo que explica la ventana de contexto de 262.144 tokens. El entrenamiento del modelo base incluye datos para uso de herramientas (tool use) y salida estructurada, segun la model card.

La variante publicada por GCSA-AiLab aplica una modificacion de tipo abliteration (etiqueta "abliterix") sobre el modelo BF16 original y posteriormente lo cuantiza a INT4 con compressed-tensors. La model card reporta que, sobre un conjunto fijo de 100 prompts de Abliterix, el modelo BF16 de origen rechazo 15. Tambien se midio la divergencia KL media entre las distribuciones de siguiente token del modelo original y el exportado en 100 prompts benignos, con un valor aproximado de 0,022028 en una posicion por prompt. Este dato mide solo la divergencia en una posicion, no la diferencia en respuestas completas ni el porcentaje de capacidad retenida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en zh y en (segun la declaracion de esta variante).
- Soporte de tool calling y function calling: el modelo base fue entrenado para extraer campos de conversaciones y generar argumentos que coincidan con una definicion de funcion.
- Salida estructurada: generacion de JSON y datos estructurados a partir de conversaciones.
- Razonamiento de un solo paso y tareas acotadas; la model card advierte que el modelo puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- Capacidades multilingues: el modelo base declara 16 idiomas, aunque esta variante solo declara zh y en.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Extraccion de campos estructurados: el modelo puede recibir una conversacion o un texto y devolver JSON con campos como propietario, tarea y fecha limite, usando null para valores ausentes. Es adecuado porque el modelo base fue entrenado especificamente para tool use y salida estructurada.
- Agentes locales en el borde: con 1,3 GB de repositorio y cuantizacion INT4, el modelo puede ejecutarse en dispositivos con recursos limitados para tareas de agente acotadas, como clasificar intenciones o invocar funciones.
- Generacion de argumentos para function calling: en un pipeline de agentes, el modelo puede transformar una peticion en lenguaje natural en los argumentos de una funcion definida, gracias a su entrenamiento en tool use.
- Procesamiento de documentos largos en chino o ingles: la ventana de 262.144 tokens permite pasar documentos extensos y extraer informacion acotada, siempre que la tarea no requiera razonamiento complejo.
- Prototipado de asistentes conversacionales: util para pruebas de concepto de chat multi-turno en zh y en con coste de computo bajo.
- Clasificacion y etiquetado de texto: tareas de clasificacion de intenciones o etiquetado de campos en conversaciones, donde el modelo devuelve una estructura fija.
- Filtrado o moderacion con comportamiento permisivo: en escenarios donde se requiere reducir rechazos ante contenido sensible, la variante abliterada presenta una tasa de rechazo menor (15 de 100 en el conjunto de prueba del modelo BF16), aunque esto conlleva riesgos que se detallan mas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion reportada en la model card es la tasa de rechazo sobre 100 prompts de Abliterix (15 rechazos en el modelo BF16 de origen) y la divergencia KL media de aproximadamente 0,022028 entre el modelo original y el exportado en 100 prompts benignos, medida en una posicion por prompt. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,3 GB en disco con cuantizacion INT4, por lo que el uso de memoria depende del runtime y de la longitud de contexto. Con contexto corto, la huella de pesos es aproximadamente 1,2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es plausible su ejecucion en GPU consumer, pero no se confirma en la model card.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el etiquetado "edge-deployment" sugiere que el modelo esta pensado para hardware de borde.
- Opciones de despliegue: transformers con un runtime que soporte lfm3 e INT4 (compressed-tensors). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-INT4 | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face |
| Alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base LiquidAI/LFM3-1.7B, del que esta variante deriva. La diferencia principal es la cuantizacion INT4 y la modificacion abliterada, con una tasa de rechazo reducida (15 de 100 en el conjunto de prueba del modelo BF16 de origen). No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion abliterada reduce los rechazos, lo que implica un comportamiento menos restrictivo ante solicitudes sensibles; esto puede ser inadecuado para entornos de produccion con requisitos de seguridad o moderacion.
- La model card advierte que el modelo es pequeno y esta pensado para tareas acotadas; puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- Riesgo de alucinacion: no se reportan datos especificos, pero la model card recomienda incluir material de referencia para tareas intensivas en conocimiento.
- Limitacion de idiomas: esta variante declara solo zh y en, aunque el modelo base declara 16 idiomas.
- La evaluacion de divergencia KL (0,022028) se midio en una sola posicion por prompt y no mide la diferencia en respuestas completas ni el porcentaje de capacidad retenida; los resultados de la variante cuantizada pueden diferir de los del modelo BF16.
- La licencia lfm-open-license-v1.0 esta etiquetada como "other"; deben revisarse sus terminos para uso comercial antes de desplegar el modelo.
- La tasa de rechazo no mide la exactitud ni la completitud de las respuestas.
- No se han publicado benchmarks estandar, por lo que no hay evidencia cuantitativa de rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/be680a468060b4a4626b5f84bb85b6b4aa7aa7af/Int4
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/pt.md
