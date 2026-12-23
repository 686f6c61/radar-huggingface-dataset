# kiel2/Kiel-2-OCR

## Resumen

Kiel-2-OCR es un modelo de visión-lenguaje (VLM) especializado en OCR y extracción de texto de documentos, desarrollado por KielTech mediante ajuste fino con LoRA sobre la arquitectura Qwen/Qwen2.5-VL-3B-Instruct. Su propósito es el parseo de documentos con diseños complejos, extracción de tablas, reconocimiento de texto manuscrito y lectura de bloques densos de texto en imágenes, facturas, recibos y formularios.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formatos safetensors y GGUF, lo que facilita tanto su uso con la librería transformers como su despliegue en entornos con llama.cpp u Ollama. Al heredar la arquitectura de Qwen2.5-VL-3B, incorpora capacidad de conversación multimodal y procesamiento de instrucciones en formato chat.

Su relevancia actual radica en que ofrece una alternativa ligera (3B parámetros) y de código abierto para tareas de document AI que normalmente requieren modelos de mayor tamaño, manteniendo la compatibilidad con endpoints y pipelines estándar de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en Qwen2.5-VL-3B-Instruct (transformer multimodal) |
| Parámetros totales | 3B (heredados del modelo base; no se especifica el recuento exacto tras el ajuste LoRA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos safetensors y GGUF) |
| Idiomas soportados | Multilingüe: inglés y los idiomas soportados por Qwen (no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-OCR se construye mediante ajuste fino con adaptadores de bajo rango (LoRA) sobre el modelo Qwen/Qwen2.5-VL-3B-Instruct, utilizando el framework TRL de Hugging Face. La arquitectura subyacente es un transformer multimodal de 3B parámetros que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente el método de ajuste (PEFT/LoRA) y el framework empleado (TRL), sin detallar hiperparámetros ni datos de entrenamiento.

## Capacidades

- Extracción automática de texto de documentos estructurados y no estructurados (capturas de PDF, recibos, facturas, formularios).
- Lectura de diseños complejos, notas manuscritas y bloques densos de texto.
- Comprensión de tablas y extracción de datos clave-valor.
- Conversación multimodal en formato chat (pipeline image-text-to-text).
- Procesamiento multilingüe (inglés y los idiomas soportados por Qwen).
- Compatibilidad con endpoints estándar de Hugging Face.
- No se documentan capacidades de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae texto y campos clave-valor de imágenes de documentos financieros, aprovechando su ajuste específico en OCR y comprensión de tablas para alimentar sistemas contables o ERP.
- Procesamiento de formularios escaneados: se emplea para leer campos manuscritos e impresos en formularios administrativos, reduciendo la necesidad de transcripción manual en flujos de back-office.
- Extracción de tablas en informes: el modelo puede identificar y transcribir estructuras tabulares en capturas de PDF o informes, facilitando la conversión a formatos estructurados como CSV o JSON.
- Automatización de atención al cliente con documentos adjuntos: integrado en un pipeline multimodal, permite interpretar imágenes enviadas por usuarios (por ejemplo, comprobantes o capturas) y responder con la información extraída.
- Digitalización de archivos históricos o manuscritos: su capacidad para leer notas manuscritas lo hace adecuado para proyectos de preservación documental con volúmenes moderados.
- Preprocesamiento en pipelines de document AI: como modelo ligero de 3B parámetros, puede actuar como primera etapa de extracción de texto antes de pasar la información a un LLM de mayor tamaño para razonamiento o clasificación.
- Verificación de documentos en procesos KYC: extracción de datos de documentos de identidad o comprobantes de domicilio en flujos de validación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3B parámetros, se estima un consumo aproximado de 6-8 GB en precisión fp16, y menor en cuantizaciones GGUF (no se proporcionan cifras oficiales).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más de VRAM en cuantización, aunque no se confirma oficialmente.
- Opciones de despliegue: transformers (con Qwen2_5_VLForConditionalGeneration y AutoProcessor), llama.cpp u Ollama mediante los pesos GGUF distribuidos, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kiel-2-OCR | 3B (base Qwen2.5-VL-3B) | No disponible | Apache 2.0 | OCR y document AI ajustado con LoRA |
| Qwen2.5-VL-3B-Instruct | 3B | No disponible en la información | Apache 2.0 | VLM generalista multimodal |
| Otros modelos OCR open source de tamaño similar | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos OCR comparables en la información proporcionada. Kiel-2-OCR se diferencia de Qwen2.5-VL-3B-Instruct por su ajuste específico para tareas de OCR y extracción documental.

## Limitaciones y advertencias

- Hereda las limitaciones nativas de la arquitectura Qwen2.5-VL.
- El rendimiento en esquemas técnicos muy densos o texto de baja resolución depende en gran medida de la resolución de entrada configurada durante la inferencia.
- No se documentan sesgos conocidos específicos del ajuste.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en texto ambiguo o de baja calidad.
- No se detalla la lista completa de idiomas soportados ni el rendimiento por idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- La información sobre longitud de contexto, cuantizaciones y benchmarks es escasa, lo que limita la evaluación previa a producción.
- El repositorio tiene 440 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-OCR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio alternativo citado en la model card: https://huggingface.co/kieltech-models/Kiel-2-OCR
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/transformers/tasks/car.jpg
