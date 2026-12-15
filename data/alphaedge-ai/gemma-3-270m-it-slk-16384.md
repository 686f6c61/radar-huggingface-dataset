# alphaedge-ai/gemma-3-270m-it-slk-16384

## Resumen

`gemma-3-270m-it-slk-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`. La poda consiste en reducir el vocabulario del tokenizer de 262.144 a 16.384 tokens, conservando los tokens mas frecuentes en eslovaco (sk) y eliminando el resto. El resultado es un modelo un 58,67 % mas pequeno en parametros (110.811.776 frente a 268.098.176) y un 93,75 % menos de vocabulario, con una huella en disco de aproximadamente 0,2 GB.

El modelo mantiene la arquitectura `gemma3_text` original (transformer decoder-only) y el ajuste conversacional (it) del modelo base, pero su rendimiento queda restringido practicamente al eslovaco, ya que los tokens de otros idiomas fueron eliminados del vocabulario. Es relevante para escenarios de despliegue en el borde (edge) o en entornos con recursos muy limitados donde se necesita generacion de texto en eslovaco con un modelo de menos de 120 millones de parametros.

La ficha se basa en la informacion disponible en el Hub y en la model card; no se han publicado resultados de benchmarks especificos para esta version podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base soporta cuantizacion estandar de transformers) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3. La modificacion aplicada es la poda de vocabulario (trimming): se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en eslovaco y se recorto el vocabulario de 262.144 a 16.384 tokens. Esto reduce tanto la matriz de embeddings como la cabeza de salida (lm_head), que en modelos de vocabulario grande representan una fraccion significativa de los parametros totales.

No se indica en la informacion disponible si hubo un reentrenamiento posterior a la poda (fine-tuning de recuperacion) ni el numero de tokens de entrenamiento del modelo base. Tampoco se detallan tecnicas como RLHF o DPO en esta ficha; el sufijo `-it` indica que el modelo base ya estaba ajustado para instrucciones y conversacion. La innovacion tecnica destacable es precisamente la reduccion de vocabulario, que permite un modelo mucho mas ligero manteniendo (segun el autor) un comportamiento similar al original en el idioma objetivo.

## Capacidades

- Generacion de texto conversacional en eslovaco, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del modelo base `gemma-3-270m-it`.
- Generacion de codigo y matematicas: capacidad limitada por el tamano (270M en el base) y por la poda de vocabulario, que puede afectar a tokens de programacion no frecuentes en eslovaco.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al eslovaco; el autor advierte explicitamente que el rendimiento en otros idiomas puede degradarse.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es solo de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en eslovaco en dispositivos con recursos limitados: el modelo ocupa aproximadamente 0,2 GB en disco y 110M de parametros, por lo que puede ejecutarse en CPU o en GPU de gama baja para tareas de generacion de texto o resumen en eslovaco.
- Prototipado rapido de chatbots en eslovaco: al ser un modelo conversacional (`-it`) con plantilla de chat, permite montar un asistente basico en eslovaco con muy poca infraestructura.
- Clasificacion y etiquetado de texto en eslovaco: se puede usar para generar etiquetas o respuestas cortas en pipelines de procesamiento de texto eslovaco.
- Relleno de plantillas y generacion de respuestas cortas: adecuado para tareas de generacion de texto breve (correos, descripciones, respuestas FAQ) en eslovaco.
- Pruebas de concepto de despliegue en el borde: sirve para validar pipelines de inferencia (transformers, TGI) con un modelo minimo antes de escalar a modelos mayores.
- Educacion e investigacion sobre trimming de vocabulario: el modelo es un ejemplo practico de la tecnica de poda de vocabulario descrita en el blog de Hugging Face, util para estudiar el impacto de reducir el vocabulario en el rendimiento.
- Generacion de texto en entornos sin GPU: al ser tan pequeno, puede ejecutarse en CPU con latencia aceptable para generacion de texto corto en eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (fp32) y menos de 0,5 GB en fp16/bf16, dado que el modelo tiene 110,8M de parametros y el repo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria indicada en el Hub), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente `llama.cpp`/`Ollama` si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-slk-16384` | 110,8M | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268,1M | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `google/gemma-3-270m-it`: la version podada reduce parametros un 58,67 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingue y potencialmente rendimiento en tokens poco frecuentes en eslovaco.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 270M de parametros; el tamano reducido aumenta la probabilidad de respuestas incorrectas o incoherentes.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para eslovaco; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en eslovaco. La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use; es necesario revisar y aceptar dichos terminos para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene un numero muy bajo de descargas (38) y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad; se recomienda evaluar su calidad en el caso de uso concreto antes de desplegarlo en produccion. La poda de vocabulario puede afectar a la tokenizacion de terminos tecnicos, nombres propios o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-slk-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
