# alphaedge-ai/gemma-3-270m-it-snd-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-snd-16384` es una version podada (trimmed) de `google/gemma-3-270m-it`, adaptada al idioma sindi mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El modelo resultante conserva la arquitectura original de Gemma 3 (transformer decoder-only) pero reduce el numero total de parametros de 268.098.176 a 110.811.776, lo que supone un 58,67% menos de parametros y una huella de memoria mucho menor (el repositorio ocupa 0,2 GB en safetensors).

La poda se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en sindi. El resultado es un modelo de generacion de texto conversacional (etiqueta `conversational`, formato de chat) pensado para despliegues ligeros en entornos con recursos limitados y para el idioma sindi. Su relevancia practica radica en que permite ejecutar un modelo de la familia Gemma 3 en hardware muy modesto, aunque a costa de perder cobertura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en metadatos del Hub) |
| Idiomas soportados | sindi (`sd`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 16.384 tokens (reduccion del 93,75% respecto al original) |
| Modelo base | google/gemma-3-270m-it |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`: un transformer decoder-only de la familia Gemma 3, con 268.098.176 parametros en su version original. Sobre esa base se aplico un proceso de trimming de vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original (262.144 entradas) eran relevantes para el sindi, y se recortaron las filas correspondientes de la matriz de embeddings y de la capa de salida (LM head). Esto explica que el numero de parametros caiga a 110.811.776 sin cambiar la profundidad ni el ancho de las capas internas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio metodo de trimming. La model card advierte explicitamente de que el modelo podria no funcionar bien en otros idiomas distintos del sindi, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.

## Capacidades

- Generacion de texto conversacional en sindi, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base `gemma-3-270m-it`.
- Generacion de codigo y matematicas: no disponible de forma verificada tras el trimming; la poda de vocabulario puede degradar el rendimiento en tokens de programacion y simbolos numericos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al sindi; el resto de idiomas del modelo original pierden cobertura por la reduccion de vocabulario.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en sindi en dispositivos con poca memoria: el modelo ocupa 0,2 GB en safetensors y 110,8 M de parametros, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto y chat en sindi.
- Prototipado rapido de asistentes conversacionales en sindi: la plantilla de chat integrada permite montar un chatbot basico con `transformers` y `apply_chat_template` sin infraestructura adicional.
- Fine-tuning ligero sobre datos en sindi: al tener un vocabulario de solo 16.384 tokens, el coste de ajuste fino (LoRA o full fine-tuning) es mucho menor que el del modelo original de 268 M de parametros.
- Despliegue en el borde (edge) o en entornos sin GPU: el tamano reducido hace viable la inferencia en Raspberry Pi, moviles o contenedores pequenos para tareas de generacion de texto en sindi.
- Generacion de contenido educativo y divulgativo en sindi: puede emplearse para redactar resumenes, respuestas a preguntas frecuentes o textos breves en ese idioma.
- Evaluacion comparativa de tecnicas de trimming: sirve como caso de estudio reproducible para medir el impacto de reducir el vocabulario de 262.144 a 16.384 tokens en un modelo Gemma 3.
- Servicio de inferencia compatible con Text Generation Inference y endpoints: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo detras de una API estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 110,8 M de parametros; en fp32 ocupa aproximadamente 0,44 GB, en fp16/bf16 unos 0,22 GB y en cuantizacion de 8 bits o 4 bits por debajo de 0,15 GB. El repositorio en safetensors ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter (A100, H100) aunque estas estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documentan GGUF ni Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-snd-16384 | 110.811.776 | 16.384 | sindi | Gemma Terms of Use | no disponible |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | multilingue | Gemma Terms of Use | no disponible |
| Otros modelos podados de Gemma 3 (mismo metodo) | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

El modelo comparativo directo es `google/gemma-3-270m-it`: mismo linaje y licencia, pero con 157,3 M de parametros adicionales y un vocabulario 16 veces mayor. La version podada sacrifica cobertura multilingue y posiblemente rendimiento en tokens especializados (codigo, simbolos) a cambio de un 58,67% menos de parametros y una huella de memoria mucho menor.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan sesgos especificos tras el trimming.
- Riesgo de alucinacion: presente, como en cualquier modelo de 110 M de parametros; el tamano reducido limita la capacidad de razonamiento y de verificacion factual.
- Limitaciones de idioma: el modelo esta optimizado para sindi; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Restricciones de licencia: se rige por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial de dicha licencia. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: la poda de vocabulario puede degradar tareas que dependan de tokens de codigo, matematicas o simbolos; no hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo original. El modelo tiene 59 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-snd-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
