# mangaba-ai/Mangaba-Gemma-4-26B-A4B-it-GGUF

## Resumen

Mangaba-Gemma-4-26B-A4B-it-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-26B-A4B-it, distribuida por mangaba-ai (Mangaba AI) y orientada a inferencia local en CPU y Apple Silicon mediante llama.cpp, LM Studio, Ollama o el denominado Mangaba Gateway. El modelo base es un Gemma 4 de 26B con arquitectura Mixture-of-Experts (A4B indica aproximadamente 4.000 millones de parámetros activos), y los metadatos del Hub registran 25.233.142.046 parámetros totales en los pesos.

La ficha de Hugging Face acumula 825 descargas y un tamaño de repositorio de 17,0 GB, lo que corresponde a un conjunto de cuantizaciones GGUF de distintos niveles de precisión generadas con el método imatrix. El repositorio está etiquetado con los idiomas portugués y inglés, con foco declarado en portugués de Brasil, y hereda la licencia apache-2.0 del modelo original, lo que permite uso comercial.

Su relevancia radica en que permite ejecutar un MoE de 26B en hardware de consumo o en servidores sin GPU, manteniendo el etiquetado conversacional (it) del modelo instruido original. La cuantización GGUF derivada se atribuye al equipo de Unsloth, mientras que la curación y el branding corresponden a Mangaba AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; la nomenclatura A4B sugiere Mixture-of-Experts) |
| Parámetros totales | 25.233.142.046 (metadatos del Hub) |
| Parámetros activos | no disponible (no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; el autor declara cuantización con imatrix, niveles concretos no especificados |
| Idiomas soportados | portugués (pt, con foco en pt-br) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible describe este repositorio como una cuantización GGUF del modelo google/gemma-4-26B-A4B-it, no como un entrenamiento propio. No se detallan en la model card los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), ni innovaciones técnicas específicas más allá de la cuantización con imatrix y el uso orientado a llama.cpp.

El modelo base pertenece a la familia Gemma 4 de Google y se distribuye en variante instruct (it), etiquetada como conversacional. La cuantización GGUF derivada se atribuye al trabajo del equipo de Unsloth, con atribución mantenida según la licencia; la curación y el branding del repositorio son de Mangaba AI. No consta información adicional sobre arquitectura interna, mecanismos de atención o estrategias de decodificación en los materiales proporcionados.

## Capacidades

- Generación de texto en modo conversacional (pipeline text-generation, etiqueta conversational).
- Soporte de los idiomas portugués (con foco en portugués de Brasil) e inglés.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecución local mediante llama.cpp y herramientas compatibles con GGUF (LM Studio, Ollama).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portugués de Brasil: el modelo puede desplegarse con llama.cpp o LM Studio en estaciones de trabajo sin GPU dedicada, aprovechando el formato GGUF y el etiquetado instruct del modelo base.
- Procesamiento de documentos sobre infraestructura on-premises: al ejecutarse en CPU o Apple Silicon, encaja en escenarios con requisitos de soberanía de datos descritos por el propio autor (datacenters en Brasil).
- Integración en endpoints compatibles: la etiqueta endpoints_compatible permite exponer el modelo a través de servidores de inferencia que hablan el protocolo de OpenAI, facilitando su incorporación en aplicaciones existentes.
- Prototipado y evaluación comparativa: con 17,0 GB de repositorio, es posible descargar las cuantizaciones y medir latencia y calidad en el hardware objetivo antes de decidir un despliegue en producción.
- Aplicaciones bilingües portugués-inglés: la combinación de idiomas declarada lo hace adecuado para tareas de traducción asistida o atención al cliente en mercados lusófonos.
- Inferencia en equipos de desarrollo con Apple Silicon: el formato GGUF y la disponibilidad de cuantizaciones permiten ejecutar el modelo en portátiles Apple sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del nivel de cuantización concreto elegido entre los archivos del repositorio (tamaño total del repo: 17,0 GB).
- GPU recomendadas: no especificadas en la información proporcionada.
- Ejecución en GPU de consumo: el autor indica uso recomendado en inferencia local en CPU/Apple Silicon, por lo que no se recomienda como objetivo principal una GPU de consumo.
- Opciones de despliegue: llama.cpp (incluido `llama-cli -hf`), LM Studio, Ollama y el denominado Mangaba Gateway.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Gemma-4-26B-A4B-it-GGUF | 25.233.142.046 | no disponible | apache-2.0 | Hugging Face (mangaba-ai) |
| google/gemma-4-26B-A4B-it | no disponible en la información proporcionada | no disponible | apache-2.0 | Hugging Face (Google) |
| Otras cuantizaciones GGUF del mismo modelo base | no disponible | no disponible | apache-2.0 | no disponible |

Otros modelos comparables de la misma categoría (tamaño o tarea): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta una evaluación específica en la model card; procede validar en el despliegue.
- Idiomas: la información solo declara soporte de portugués e inglés; no se garantiza cobertura de otros idiomas, incluido el castellano.
- Contexto: no publicado, lo que impide planificar tareas de ventana larga sin verificar el modelo base.
- Licencia: apache-2.0 en el modelo base y en la cuantización; se permite uso comercial. El autor reserva la propiedad intelectual sobre la cuantización, el card y el branding de Mangaba AI, así como el uso de sus marcas.
- Entidad legal: según la model card, Mangaba AI está en constitución y la titularidad figura registrada a nombre de su fundador, lo que conviene verificar antes de depender del proyecto en producción.
- Procedencia de la cuantización: el propio autor indica que la cuantización GGUF deriva del trabajo del equipo de Unsloth, por lo que la calidad de los niveles concretos depende de ese trabajo original.
- Número de descargas reducido (825) y ausencia de likes, tratándose de un modelo reciente: madurez y soporte comunitario limitados.
- No se proporcionan detalles de cuantización (Q4_K_M, Q8_0, etc.), por lo que el rendimiento y la memoria exactos deben medirse al descargar los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Colección general de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://mangaba.ia.br
- Banner del repositorio: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png
