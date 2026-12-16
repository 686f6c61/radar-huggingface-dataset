# GCSA-AiLab/LFM3-1.7B-Uncensored

## Resumen

LFM3-1.7B-Uncensored es una variante de la comunidad del modelo LiquidAI/LFM3-1.7B, publicado por GCSA-AiLab. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros que emplea una arquitectura hibrida de Liquid AI combinando capas de convolucion corta con puerta (gated short convolutions), atencion de ventana deslizante y atencion global, en lugar de un transformer puramente atencional.

El modelo original fue disenado por Liquid AI para agentes locales y aplicaciones especializadas, con soporte de tool calling y salida estructurada, y una ventana de contexto de 262.144 tokens. Esta version concreta aplica modificaciones de "abliteration" (Abliterix) sobre las proyecciones de atencion, lo que altera el comportamiento de rechazo y las salvaguardas del modelo original.

Es relevante como ejemplo de modelo compacto orientado a despliegue en el borde (edge) con contexto muy largo, y como caso de estudio de derivados comunitarios que eliminan mecanismos de seguridad. La licencia es LFM Open License v1.0, con restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | BF16; compressed-tensors (segun la model card) |
| Idiomas soportados | zh, en (el modelo base declara 16 idiomas, incluidos ingles, chino y japones) |
| Licencia | LFM Open License v1.0 (license_name: lfm-open-license-v1.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla hibrida de 24 capas: 13 capas de convolucion corta con puerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Este diseno busca reducir el coste computacional frente a un transformer denso de atencion completa, manteniendo capacidad de modelado de secuencias largas, lo que permite sostener la ventana de contexto de 262.144 tokens.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card del derivado indica que el modelo original fue entrenado especificamente para uso de herramientas y salida estructurada, y que puede ajustarse con datos de dominio para terminologia y formatos concretos. La modificacion de esta version consiste en cambios de tipo Abliterix en las proyecciones de atencion, orientados a reducir el comportamiento de rechazo del modelo base.

## Capacidades

- Generacion de texto en ingles y chino (el modelo base declara soporte para 16 idiomas).
- Salida estructurada: extraccion de campos a partir de conversaciones y generacion de argumentos que coinciden con una definicion de funcion.
- Tool calling y function calling, segun las especificaciones del modelo base.
- Orientado a agentes locales y aplicaciones de despliegue en el borde, con ventana de contexto de 256K tokens.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Comportamiento de rechazo modificado respecto al modelo original (abliteration en proyecciones de atencion).

## Casos de uso

- Agentes locales de extraccion de informacion: el modelo puede procesar conversaciones largas (hasta 256K tokens) y devolver campos estructurados, aprovechando su entrenamiento en salida estructurada y tool calling.
- Generacion de argumentos para funciones: integrado en un orquestador de herramientas, el modelo produce llamadas con parametros conformes a la definicion de la funcion, util en pipelines de automatizacion.
- Despliegue en el borde: con 1,73B de parametros, es viable en equipos con recursos limitados, sirviendo como asistente de texto o clasificador de intenciones en local.
- Ajuste fino de dominio: al ser un modelo pequeno y con licencia abierta (con condiciones), puede reentrenarse para terminologia sectorial y formatos de salida concretos.
- Procesamiento de documentos largos: la ventana de 256K permite resumir o consultar documentos extensos sin troceado agresivo, siempre que el runtime y la memoria lo permitan.
- Investigacion sobre seguridad y abliteration: como derivado sin salvaguardas, es util para estudiar el efecto de las modificaciones en las proyecciones de atencion sobre el comportamiento de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,5 GB solo para pesos (1,73B x 2 bytes), mas overhead de activaciones y cache KV; con cuantizacion de 8 bits, en torno a 2 GB, y en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) para BF16; GPUs de datacenter (A100, H100) solo si se necesita contexto muy largo o alto throughput.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 6 GB o mas en BF16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no confirmadas en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored (este) | 1,73B | 262.144 | LFM Open License v1.0 | Hugging Face, derivado comunitario |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | LFM Open License v1.0 | Hugging Face, modelo oficial |
| Qwen2.5-1.5B | 1,5B | 32.768 (ampliable) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,24B | 131.072 | Llama 3.2 Community License | Hugging Face |

El modelo oficial LiquidAI/LFM3-1.7B es la referencia directa; este derivado se diferencia por la modificacion de abliteration y por no incluir salvaguardas. Frente a Qwen2.5-1.5B y Llama 3.2 1B, la ventaja principal es la ventana de contexto de 256K y el entrenamiento especifico para tool calling y salida estructurada; la desventaja es una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- La modificacion de abliteration altera el comportamiento de rechazo y las salvaguardas del modelo original; puede producir respuestas que el modelo base rechazaria.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- La model card del derivado solo declara zh y en como idiomas, aunque el modelo base declara 16; el rendimiento multilingue real no esta verificado en esta version.
- La licencia LFM Open License v1.0 impone condiciones; debe revisarse antes de uso comercial.
- El contexto usable depende de los archivos, el runtime y la memoria disponibles, no solo de la especificacion de 256K tokens.
- Validar el formato exacto de salida y el comportamiento de rechazo en la tarea concreta antes de usar en produccion.
- Modelo con muy pocas descargas (13) y sin likes; no hay evidencia comunitaria de calidad ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/README_zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/README_zh-Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/pt.md
- Notas tecnicas (ingles): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/technical-en.md
- Notas tecnicas (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/docs/technical-zh-CN.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored/blob/main/LICENSE
