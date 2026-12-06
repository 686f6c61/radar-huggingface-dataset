# AdiThorat19/qwen2.5-1.5b-salesforce-toolcalling-lora

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario AdiThorat19. El objetivo del adaptador es especializar el modelo base en tareas de function calling y tool use, es decir, la capacidad de generar llamadas estructuradas a funciones externas a partir de instrucciones en lenguaje natural. El adaptador se ha entrenado utilizando el dataset Salesforce/xlam-function-calling-60k, un conjunto de datos ampliamente utilizado para el ajuste fino en tareas de invocación de herramientas.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Cloud, con una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen2.5). Este adaptador no modifica la arquitectura del modelo base, sino que añade pesos de bajo rango entrenados específicamente para la tarea de tool calling, lo que permite un despliegue ligero manteniendo las capacidades generales del modelo original.

La relevancia de este adaptador radica en su tamaño reducido (aproximadamente 0,1 GB en el repositorio) y en que puede ejecutarse en hardware de consumo, lo que lo hace útil para prototipado rápido de pipelines de agentes y function calling en entornos con recursos limitados. Sin embargo, la información pública disponible es muy escasa: no se han publicado métricas de evaluación, detalles del proceso de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un subconjunto reducido de parámetros (rango no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | en (inglés, según la model card); el modelo base Qwen2.5 soporta múltiples idiomas, pero el adaptador se ha entrenado solo con datos en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza la técnica LoRA, que congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas del transformer para adaptar el comportamiento del modelo a una tarea concreta. En este caso, el entrenamiento se ha realizado sobre el dataset Salesforce/xlam-function-calling-60k, que contiene aproximadamente 60.000 ejemplos de invocación de funciones con descripciones de herramientas, argumentos y respuestas esperadas. No se dispone de información sobre el rango (rank) del adaptador, el valor de alpha, las capas objetivo, la tasa de aprendizaje, el número de épocas ni si se aplicaron técnicas adicionales como DPO o RLHF.

No se han publicado detalles sobre el proceso de entrenamiento más allá de la referencia al dataset. Se desconoce si se utilizó decodificación especulativa, atención lineal u otras optimizaciones. El adaptador hereda la arquitectura del modelo base Qwen2.5-1.5B-Instruct, que emplea atención con RoPE, SwiGLU en las capas feed-forward y normalización RMSNorm.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Function calling y tool use: el adaptador está especializado en generar llamadas estructuradas a funciones a partir de descripciones en lenguaje natural, siguiendo el formato del dataset XLAM.
- Razonamiento multi-paso en el contexto de invocación de herramientas (selección de función, extracción de argumentos y generación de la llamada).
- Soporte de conversaciones multi-turno (heredado del modelo base Instruct).
- Capacidad de seguir instrucciones en inglés.
- No se ha documentado soporte específico de visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés en el adaptador, aunque el modelo base soporta más idiomas.

## Casos de uso

- Prototipado de agentes con function calling: el adaptador permite construir rápidamente un agente que seleccione y ejecute funciones externas (APIs, bases de datos, herramientas de cálculo) en entornos de desarrollo con recursos limitados, gracias a su tamaño reducido y a su especialización en tool use.
- Automatización de consultas a APIs: se puede integrar en un pipeline que reciba peticiones en lenguaje natural y genere llamadas estructuradas a endpoints REST, extrayendo parámetros del texto del usuario.
- Asistentes de atención al cliente con acciones: el modelo puede gestionar conversaciones multi-turno y, cuando sea necesario, invocar funciones como consultar el estado de un pedido o crear un ticket, usando el formato de function calling aprendido del dataset XLAM.
- Extracción estructurada de información: el adaptador puede utilizarse para convertir texto libre en llamadas a funciones de extracción de entidades o campos, útil en pipelines de procesamiento de documentos.
- Enrutamiento de intenciones en chatbots: dado un mensaje de usuario, el modelo puede seleccionar la herramienta o función adecuada entre un conjunto predefinido, lo que sirve como clasificador de intenciones con salida estructurada.
- Educación y experimentación: por su licencia Apache 2.0 y su pequeño tamaño, es adecuado para investigar el comportamiento de adaptadores LoRA en tareas de tool calling y para comparar con otros enfoques de ajuste fino.
- Despliegue en entornos con GPU de consumo: al requerir poca VRAM (el adaptador se suma al modelo base de 1.5B), puede ejecutarse en tarjetas como RTX 3060 o superiores para pruebas locales de pipelines de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para pruebas locales; A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 4 GB o más de VRAM, especialmente con cuantización.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), llama.cpp (convirtiendo el adaptador a GGUF), Ollama (mediante importación de modelo y adaptador), TGI (con soporte PEFT) y transformers + PEFT para inferencia directa.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Para un modelo de 1.5B en una RTX 4090, se pueden esperar decenas de tokens por segundo, pero no hay datos publicados específicos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdiThorat19/qwen2.5-1.5b-salesforce-toolcalling-lora | 1.5B (base) + LoRA | 32.768 | Function calling (XLAM) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Salesforce/xLAM-1b-fc-r | 1B | no disponible | Function calling | CC-BY-NC-4.0 (no comercial) | Hugging Face |
| MadeAgents/Hammer2.1-1.5b | 1.5B | 32.768 | Function calling | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación, por lo que se desconoce su rendimiento real en tareas de function calling frente al modelo base u otras alternativas.
- El adaptador se ha entrenado únicamente con datos en inglés (dataset XLAM), lo que puede degradar el rendimiento en otros idiomas aunque el modelo base sea multilingüe.
- Riesgo de alucinación: como todo modelo generativo, puede inventar nombres de funciones, argumentos o valores no presentes en la descripción de herramientas.
- La información sobre el proceso de entrenamiento (rango LoRA, hiperparámetros, épocas) no está disponible, lo que dificulta la reproducibilidad.
- El repositorio tiene muy pocas descargas y likes, y fue creado recientemente; no hay evidencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador debe verificarse también con la licencia del modelo base (Qwen2.5-1.5B-Instruct es Apache 2.0, por lo que en principio es compatible).
- El adaptador está pensado para el formato de function calling del dataset XLAM; puede no generalizar bien a otros formatos de herramientas o esquemas de llamadas.
- No se ha documentado el comportamiento en contextos largos más allá de los 32.768 tokens del modelo base, ni su estabilidad en conversaciones multi-turno extensas.

## Enlaces

- Hugging Face: https://huggingface.co/AdiThorat19/qwen2.5-1.5b-salesforce-toolcalling-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Documentación de PEFT: https://huggingface.co/docs/peft
