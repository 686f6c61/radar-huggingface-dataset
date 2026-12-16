# hara1226/Qwen3.5-2B-Base-MED

## Resumen

Qwen3.5-2B-Base-MED es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario hara1226. Se trata de un ajuste fino (SFT) del modelo base Qwen3.5-2B de la familia Qwen, entrenado con la librería TRL de Hugging Face, lo que sugiere un proceso de supervisión fine-tuning sobre datos conversacionales. El modelo cuenta con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y un tamaño de repositorio de 4,4 GB, lo que indica pesos en precisión de 16 bits.

La relevancia de este modelo radica en su carácter de ajuste comunitario de bajo coste computacional: al estar basado en un modelo de 2B parámetros con capacidad multimodal, puede ejecutarse en GPUs de consumo y desplegarse en entornos con recursos limitados. Sin embargo, la model card está generada automáticamente y carece de información sustantiva sobre datos de entrenamiento, licencia, idiomas o evaluación, por lo que cualquier uso en producción debe realizarse con cautela y validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), no disponible en detalle |
| Parámetros totales | 2.213.241.664 (~2,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de 2B parámetros, con capacidad de procesamiento conjunto de imagen y texto (pipeline image-text-to-text). Los metadatos del Hub indican el tag `qwen3_5`, lo que confirma la familia arquitectónica, pero no se dispone de detalles sobre número de capas, dimensión de atención, mecanismo de visión (ViT, projector, etc.) ni longitud de contexto nativa.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con la librería TRL, según los tags `trl` y `sft` del repositorio. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni hiperparámetros. La model card no documenta ninguna innovación técnica específica más allá de lo heredado del modelo base Qwen3.5-2B.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `conversational`).
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Ajuste fino supervisado para tareas de diálogo (SFT).
- Compatibilidad con la librería transformers y con endpoints compatibles (`endpoints_compatible`).
- Capacidades de tool calling, agentes, matemáticas avanzadas o thinking mode: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar diálogos con entrada de imágenes en entornos con GPUs de consumo, gracias a sus ~2,2B parámetros y pesos en safetensors de 4,4 GB.
- Prototipado de aplicaciones visión-lenguaje: útil para experimentar con pipelines image-text-to-text en investigación académica o pruebas de concepto sin requerir infraestructura de gran escala.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo pequeño ya ajustado con SFT, sirve como punto de partida para nuevos ajustes en tareas de nicho con presupuesto computacional reducido.
- Despliegue en edge o entornos con VRAM limitada: su tamaño permite inferencia en GPUs de 8-12 GB con cuantización, adecuado para demos o servicios de baja concurrencia.
- Evaluación comparativa de ajustes comunitarios: útil como referencia en estudios sobre el impacto del SFT en modelos base de 2B.
- Integración en pipelines de transformers: al ser compatible con la librería estándar, puede incorporarse en flujos existentes de generación multimodal sin cambios mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,5-5 GB en fp16/bf16 (pesos de 4,4 GB más overhead de activaciones y KV cache); ~2,5-3 GB en cuantización de 4 bits (no confirmada su disponibilidad).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia en fp16; A100/H100 no necesarias pero válidas para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en fp16, y potencialmente en 6 GB con cuantización.
- Opciones de despliegue: transformers (confirmado), vLLM y TGI (compatibles con arquitecturas Qwen, no verificados para este checkpoint), llama.cpp/Ollama (requeriría conversión a GGUF, no disponible en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-MED | ~2,2B | No disponible | Image-text-to-text | No disponible | Hugging Face (hara1226) |
| Qwen2-VL-2B | ~2,2B | 32K (típico en la familia) | Image-text-to-text | Apache 2.0 (según familia Qwen) | Hugging Face (Qwen) |
| SmolVLM-2B | ~2,2B | No disponible | Image-text-to-text | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| InternVL2-2B | ~2,2B | No disponible | Image-text-to-text | MIT (según familia) | Hugging Face (OpenGVLab) |

Nota: los datos de los modelos comparables provienen de conocimiento general de la familia; no se han verificado en la información proporcionada para este modelo concreto.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, riesgos ni limitaciones específicas.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen3.5-2B.
- Riesgo de alucinación inherente a modelos de 2B parámetros ajustados con SFT; sin evaluación publicada no hay garantías de fiabilidad.
- Longitud de contexto e idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- El ajuste SFT con TRL sugiere datos conversacionales posiblemente limitados o de dominio específico ("MED" en el nombre podría indicar dominio médico, pero no está confirmado); el rendimiento fuera de ese dominio es desconocido.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación ni reportes de uso.
- No se dispone de cuantizaciones GGUF ni de scripts de despliegue optimizados; el uso en producción requeriría trabajo adicional de conversión y validación.
- El tag `arxiv:1910.09700` corresponde a la calculadora de impacto ambiental de Lacoste et al., no a un paper del modelo; no debe interpretarse como referencia técnica del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/hara1226/Qwen3.5-2B-Base-MED
- Paper de impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
