# elrashid/Llama-3.2-3B-Instruct-AWQ-4bit

## Resumen

Llama-3.2-3B-Instruct-AWQ-4bit es una cuantización de 4 bits del modelo Llama-3.2-3B-Instruct, publicada por el usuario elrashid en Hugging Face. El modelo base es la versión Instruct de Llama 3.2 de 3.000 millones de parámetros, desarrollada originalmente por Meta, aquí redistribuida a través del repositorio alpindale/Llama-3.2-3B-Instruct. La cuantización se ha realizado con la técnica AWQ (Activation-aware Weight Quantization) mediante la herramienta GPTQModel 7.12.2.

El propósito de esta ficha es reducir el peso del modelo de aproximadamente 6 GB en precisión completa a unos 2,3 GB en formato de 4 bits, manteniendo en la medida de lo posible la calidad del original. Esto permite desplegar un modelo de instrucciones de 3B parámetros en hardware de consumo y en entornos con VRAM limitada, donde la versión en bf16 no cabría con comodidad.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado ni información sobre idiomas soportados. La model card es mínima: solo documenta el proceso de cuantización, el grupo de tamaño 128 y el conjunto de calibración utilizado. Toda la información sobre arquitectura, entrenamiento y capacidades debe inferirse del modelo base Llama-3.2-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a 4 bits con AWQ |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128K tokens) |
| Tipos de cuantizacion | AWQ 4 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. La model card no detalla la arquitectura del modelo base, pero al tratarse de una cuantización directa, conserva la estructura, el tokenizador y el comportamiento del original.

El proceso de cuantización se realizó con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2, aplicando AWQ con group size 128. El conjunto de calibración fue mit-han-lab/pile-val-backup en la revisión 2f5e46ae6a69cf0dce4b12f78241c408936ca0e4, con semilla 42. El repositorio incluye un fichero calibration_record.txt con el número de piezas de calibración y la marca temporal de la cuantización. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que estos corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generación de texto e instrucciones en el estilo del modelo Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 3B parámetros.
- Generación de código y tareas de programación sencillas, heredadas del modelo base.
- Aritmética y matemáticas de nivel básico a intermedio.
- Soporte de conversaciones multi-turno con formato de chat de Llama 3.
- Capacidad multilingüe heredada del modelo base (no verificada en esta cuantización).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información proporcionada.

## Casos de uso

- Despliegue en portátiles y equipos de consumo: con 2,3 GB de pesos en 4 bits, el modelo cabe en GPUs con 4-6 GB de VRAM, lo que permite ejecutar un asistente de instrucciones local sin conexión.
- Prototipado rápido de aplicaciones de chat: sirve para validar prompts, formatos de conversación y flujos de UI antes de migrar a un modelo mayor, gracias a su bajo coste de inferencia.
- Generación de texto asistida en entornos con recursos limitados: resúmenes, reescritura y clasificación de documentos cortos donde no se justifica un modelo de 7B o superior.
- Educación y experimentación: permite a estudiantes e investigadores probar técnicas de cuantización AWQ y comparar la degradación frente al modelo en bf16.
- Tareas de código ligero: autocompletado, explicación de fragmentos y generación de tests unitarios simples en entornos de desarrollo con GPU modesta.
- Filtrado y etiquetado de datos: clasificación de textos, extracción de entidades y generación de metadatos en pipelines por lotes donde el throughput importa más que la calidad máxima.
- Base para fine-tuning con QLoRA: al estar en 4 bits, puede servir como punto de partida para adaptaciones de bajo rango en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad, perplejidad ni comparaciones con el modelo en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con los pesos en 4 bits y overhead de activaciones y KV cache para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; en datacenter, A10, L4, A100 o H100 para despliegues por lotes.
- Cabe en GPUs de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU con los kernels adecuados, aunque con mayor latencia.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), transformers con AutoAWQ o GPTQModel.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-3B-Instruct-AWQ-4bit | 3,21B | no disponible | AWQ 4 bits | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (original) | 3,21B | 128K | bf16/fp16 | llama3.2 | Hugging Face, Meta |
| Qwen2.5-3B-Instruct | 3,09B | 32K | bf16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128K | bf16, GPTQ, GGUF | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantización AWQ a 4 bits introduce una degradación de calidad respecto al modelo en bf16, especialmente en tareas de razonamiento y matemáticas; no se han publicado métricas que cuantifiquen esa pérdida.
- El modelo base Llama 3.2 3B tiene un conocimiento limitado y una tendencia notable a la alucinación en preguntas factuales; la cuantización puede agravarla.
- No hay información sobre idiomas soportados en esta ficha; el comportamiento multilingüe debe validarse empíricamente.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Llama 3.2 antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validación por parte de la comunidad.
- La model card no documenta el pipeline, los idiomas ni resultados de evaluación, lo que limita la confianza para uso en producción.
- Al ser una cuantización de un repositorio de terceros (alpindale/Llama-3.2-3B-Instruct), conviene verificar que ese modelo base sea fiel al original de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-AWQ-4bit
- Modelo base en Hugging Face: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de calibración: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Herramienta de cuantización GPTQModel: https://github.com/ModelCloud/GPTQModel
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
