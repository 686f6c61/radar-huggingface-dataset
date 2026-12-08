# MrBlox/Noxy-luna

## Resumen

Noxy-luna es un ajuste fino (fine-tune) del modelo Phi-3.5-mini-instruct de Microsoft, publicado por el usuario MrBlox en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de tipo conversacional, derivado específicamente de la versión cuantizada en 4 bits de Unsloth (unsloth/Phi-3.5-mini-instruct-bnb-4bit), lo que sugiere que el entrenamiento se realizó mediante las herramientas de fine-tuning optimizadas de Unsloth sobre pesos ya cuantizados.

El modelo cuenta con aproximadamente 3.821 millones de parámetros (3,82 mil millones), coherente con la familia Phi-3.5-mini de Microsoft, una arquitectura transformer densa orientada a eficiencia en dispositivos con recursos limitados. El repositorio ocupa 7,6 GB en formato safetensors y está etiquetado para su uso con transformers y text-generation-inference, además de ser compatible con endpoints.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo comunitario de nicho (227 descargas, 0 likes en el momento de la consulta), con acceso restringido mediante gating, sin model card pública sustancial ni benchmarks publicados. Resulta útil como ejemplo de fine-tuning ligero sobre Phi-3.5-mini y para quienes busquen un modelo conversacional pequeño con licencia permisiva, aunque su falta de documentación limita seriamente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-3.5-mini-instruct) |
| Parametros totales | 3.821.079.552 (~3,82 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Phi-3.5-mini soporta 128K, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | pesos base en bnb-4bit; se desconoce si el repo incluye otras variantes (no disponible) |
| Idiomas soportados | no disponible (etiqueta "en" en los tags, sin confirmacion oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Noxy-luna hereda la arquitectura del modelo Phi-3.5-mini-instruct de Microsoft: un transformer denso decoder-only de aproximadamente 3,8 mil millones de parámetros, diseñado para equilibrar calidad y eficiencia computacional. El fine-tune parte de la variante cuantizada en 4 bits publicada por Unsloth (unsloth/Phi-3.5-mini-instruct-bnb-4bit), lo que implica que el entrenamiento se realizó sobre pesos ya comprimidos mediante quantización de bloques (bitsandbytes 4-bit) y, presumiblemente, con las optimizaciones de memoria y velocidad de Unsloth (kernels de atención y proyecciones fusionadas).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos, ni si se aplicaron técnicas de alineación como RLHF o DPO en este ajuste. Tampoco se documentan innovaciones técnicas propias más allá del uso de la infraestructura de Unsloth. La etiqueta "conversational" sugiere un entrenamiento orientado a diálogo, pero no hay model card que detalle el proceso. El modelo base Phi-3.5-mini incorpora mejoras de Microsoft en datos de entrenamiento y alineación, pero esas características no se pueden atribuir automáticamente a este fine-tune sin documentación.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Phi-3.5-mini-instruct.
- Razonamiento y respuesta a instrucciones generales (capacidad presumible del modelo base, no verificada en este fine-tune).
- Generación de código y matemáticas básicas (capacidad del modelo base, no confirmada para este ajuste).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la etiqueta "en" sugiere orientación al inglés, pero no hay confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponible; Phi-3.5-mini-instruct es texto únicamente, por lo que se descarta visión y audio en este derivado.
- Compatibilidad con endpoints y text-generation-inference (según tags del repositorio).

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede gestionar diálogos multi-turno en inglés gracias a su naturaleza conversacional y su tamaño reducido, adecuado para entornos de desarrollo con recursos limitados.
- Experimentación académica con fine-tuning: sirve como punto de partida para investigadores que quieran estudiar el ajuste de modelos Phi-3.5-mini cuantizados en 4 bits con Unsloth.
- Despliegue en hardware de consumo: con ~3,8 mil millones de parámetros, es viable en GPUs de gama media-alta (por ejemplo, RTX 3060 de 12 GB o superiores) para tareas de generación de texto en local.
- Generación de texto en aplicaciones de bajo throughput: adecuado para chatbots internos, resúmenes o respuestas a preguntas simples donde no se requiera máxima calidad.
- Integración en pipelines con text-generation-inference: los tags indican compatibilidad con TGI, lo que facilita su despliegue en infraestructura de inferencia estándar.
- Base para ajustes específicos de dominio: al ser un fine-tune pequeño con licencia Apache 2.0, puede reajustarse para dominios concretos (soporte técnico, FAQ) sin restricciones de licencia.
- Evaluación comparativa de fine-tunes comunitarios: útil como caso de estudio de modelos de nicho con documentación escasa y acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización 4-bit (si se mantiene el formato bnb-4bit), 7-8 GB en FP16 y 15-16 GB en FP32. Estas cifras son estimaciones basadas en el número de parámetros, no en mediciones del repositorio.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en cuantización 4-bit u 8-bit.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (según tags), potencialmente llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo), y vLLM si se convierte el modelo.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Para un modelo de ~3,8B en una RTX 4090, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Noxy-luna (MrBlox) | ~3,82B | no disponible | Apache 2.0 | Gated en HF | Fine-tune de Phi-3.5-mini, sin benchmarks |
| Phi-3.5-mini-instruct (Microsoft) | ~3,82B | 128K | MIT | Abierto en HF | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct (Alibaba) | ~3,09B | 32K | Apache 2.0 | Abierto en HF | Alternativa de tamaño similar con documentación completa |
| Llama-3.2-3B-Instruct (Meta) | ~3,21B | 128K | Llama 3.2 Community License | Gated en HF | Alternativa popular con benchmarks y amplio ecosistema |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento para Noxy-luna. El modelo base Phi-3.5-mini-instruct y las alternativas de Qwen y Llama cuentan con documentación y evaluaciones públicas que Noxy-luna no ofrece.

## Limitaciones y advertencias

- Ausencia de model card sustancial: no se documentan datos de entrenamiento, hiperparámetros, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventada; la falta de benchmarks impide cuantificar su fiabilidad.
- Sesgos desconocidos: al no documentarse el dataset de fine-tuning, no se pueden identificar sesgos específicos de género, raza, idioma o dominio.
- Limitaciones de idioma: la etiqueta "en" sugiere orientación al inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para su adopción y automatización.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Phi-3.5-mini-instruct tiene licencia MIT; conviene verificar la compatibilidad de la cadena de licencias antes de un despliegue comercial.
- Cuantización de origen: al partir de pesos bnb-4bit, la calidad puede ser inferior a la del modelo base en FP16, y no se documenta si el fine-tune se realizó con QLoRA u otra técnica que afecte a la fidelidad de los pesos.
- Sin garantías de soporte: modelo comunitario con 0 likes y 227 descargas; no hay mantenimiento, issues resueltos ni comunidad activa.
- Contexto no confirmado: aunque el modelo base soporta 128K tokens, no se garantiza que este fine-tune conserve esa ventana; no hay documentación al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/MrBlox/Noxy-luna
- Modelo base (Unsloth, cuantizado 4-bit): https://huggingface.co/unsloth/Phi-3.5-mini-instruct-bnb-4bit
- Modelo original de Microsoft: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Phi-3.5-mini: https://huggingface.co/microsoft/Phi-3.5-mini-instruct (model card oficial)
- No se han encontrado papers, blogs, demos o repositorios adicionales específicos de Noxy-luna en la información proporcionada.
