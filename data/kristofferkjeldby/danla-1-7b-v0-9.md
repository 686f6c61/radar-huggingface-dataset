# kristofferkjeldby/Danla-1.7B-v0.9

## Resumen

Danla-1.7B-v0.9 es un modelo de lenguaje compacto centrado en el danés, desarrollado por kristofferkjeldby a partir de Qwen/Qwen3-1.7B-Base. Se construye mediante preentrenamiento continuado sobre un corpus en danés, seguido de ajuste por instrucciones con datos conversacionales y de tareas en danés, y una pasada final de SFT correctivo orientada a reducir construcciones léxicas mal formadas.

El objetivo es ofrecer un modelo pequeño, abierto y ejecutable en local que lea y escriba danés natural para clasificación, extracción, resumen y conversación cotidiana. Con 1.720.574.976 parámetros, está pensado para correr en hardware de consumo y se distribuye con licencia Apache 2.0.

Es relevante porque cubre un nicho poco servido: modelos de ~1.7B con enfoque específico en danés y con higiene declarada de benchmarks (no se usó material de test ni validación de EuroEval en ninguna fase de entrenamiento). Se trata de una versión preliminar (v0.9), por lo que los pesos y la model card pueden cambiar antes de la v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B-Base); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y gguf) |
| Idiomas soportados | Danés (da); otros idiomas no ajustados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base y se entrena en tres fases: (1) preentrenamiento continuado (CPT) sobre un corpus en danés con contenido enciclopédico, prosa de estilo periodístico y texto web general; (2) ajuste por instrucciones (SFT) con una mezcla de datos instrucción-respuesta en danés, incluyendo datasets sintéticos del propio autor (sentido de palabras, expresiones idiomáticas, gramática, conocimiento, resumen e instrucciones) y una muestra de datos en danés con licencia abierta; y (3) SFT correctivo final sobre salidas del modelo editadas mínimamente para corregir el danés, reduciendo construcciones mal formadas sin alterar la voz del modelo.

El autor declara que no se empleó material de test ni de validación de EuroEval en ninguna etapa del entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La arquitectura interna concreta (atención, capas, cabezas) no está documentada en la información disponible.

## Capacidades

- Generación de texto en danés con formato de chat ChatML (`<|im_start|>user` / `<|im_start|>assistant`).
- Conversación cotidiana multi-turno en danés.
- Clasificación de texto y extracción de información en danés.
- Resumen de documentos en danés.
- Ajuste de instrucciones y tareas guiadas por prompt en danés.
- Capacidades específicas reforzadas por los datasets sintéticos del autor: sentido de palabras, expresiones idiomáticas, gramática y conocimiento general en danés.
- Aritmética y razonamiento multi-paso: no fiables según el propio autor.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible / no fiable.
- Capacidades multilingües: limitadas al danés; otros idiomas no están ajustados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Atención al cliente en danés: el modelo gestiona conversaciones multi-turno con el formato ChatML y unas temperaturas recomendadas (0.4) que favorecen respuestas estables; es adecuado por su tamaño reducido y su enfoque específico en danés natural.
- Clasificación y enrutado de tickets o correos en danés: con prompts de instrucción y salida estructurada, puede etiquetar categorías o prioridades; los datasets sintéticos del autor incluyen datos de instrucción y clasificación en danés.
- Extracción de información de documentos en danés: extracción de entidades, fechas o campos clave de textos periodísticos o administrativos; el CPT incluyó prosa de estilo periodístico y texto web.
- Resumen de artículos o informes en danés: resumen extractivo o generativo de documentos cortos; el autor publicó datasets de resumen en danés usados en el SFT.
- Asistente local de escritura en danés: corrección de gramática y sugerencias de estilo; el SFT correctivo se entrenó específicamente sobre errores de corrección en danés.
- RAG en danés: existe una variante Danla-1.7B-v0.9-RAG fine-tuneada para responder con contexto recuperado, con una demo Space asociada; adecuada para preguntas sobre documentos propios en danés.
- Despliegue en hardware de consumo: al ser un modelo de 1.7B con pesos GGUF, puede ejecutarse en portátiles o equipos sin GPU dedicada para prototipos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un modelo de 1.7B en FP16 se estima del orden de 3.5-4 GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 para despliegue con mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más, según cuantización.
- Opciones de despliegue: el autor menciona compatibilidad con llama.cpp/Ollama, vLLM y servidores de estilo OpenAI; el repo incluye pesos en safetensors y GGUF, y la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Danla-1.7B-v0.9 | 1.72B | No disponible | Danés | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3-1.7B-Base | 1.7B (aprox.) | No disponible en la información | Multilingüe general | Apache 2.0 | Hugging Face |
| Danla-1.7B-v0.9-RAG | 1.72B (aprox.) | No disponible | Danés con grounding RAG | Apache 2.0 | Hugging Face + Space |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Otras alternativas de modelos pequeños centrados en danés no están documentadas en la información disponible.

## Limitaciones y advertencias

- Alucinación de hechos: con 1.7B parámetros, el propio autor advierte que inventa nombres, lugares y números; no debe usarse como fuente de conocimiento.
- Aritmética y razonamiento multi-paso poco fiables, según el autor.
- Enfoque exclusivo en danés: otros idiomas no están ajustados y su rendimiento será deficiente.
- Penalizaciones de repetición fuertes (por ejemplo, 1.2) empujan al modelo fuera de palabras danesas comunes y producen compuestos mal formados; se recomienda temperatura 0.4, min_p 0.05 y repetition_penalty 1.05, con una frequency penalty aditiva de ~0.4 si el stack lo permite.
- Versión preliminar (v0.9): los pesos y la model card pueden cambiar antes de la v1.0.
- Licencia Apache 2.0 heredada de Qwen3-1.7B-Base; los datos añadidos son sintéticos o con licencia abierta según el autor.
- No se documentan sesgos específicos más allá de los propios de un modelo entrenado principalmente en danés.
- No hay información sobre tool calling, agentes ni contexto máximo, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kristofferkjeldby/Danla-1.7B-v0.9
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante RAG: https://huggingface.co/kristofferkjeldby/Danla-1.7B-v0.9-RAG
- Demo Space: https://huggingface.co/spaces/kristofferkjeldby/Danla-1.7B-v0.9
- Datasets del autor: https://huggingface.co/kristofferkjeldby
