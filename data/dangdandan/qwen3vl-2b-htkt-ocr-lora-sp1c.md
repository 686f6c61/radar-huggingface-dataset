# DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1c

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen3-VL-2B-Instruct, en su variante cuantizada a 4 bits publicada por Unsloth. El nombre del repositorio sugiere un ajuste orientado a tareas de reconocimiento óptico de caracteres (OCR), aunque la model card no documenta explícitamente el conjunto de datos, el objetivo ni el procedimiento de entrenamiento. Lo publica el usuario DangDanDan y se distribuye como pesos PEFT (formato safetensors) con un tamaño de repositorio de aproximadamente 0,2 GB, coherente con un adaptador y no con un modelo completo.

El modelo base, Qwen3-VL-2B-Instruct, es un modelo vision-language de la familia Qwen3-VL con aproximadamente 2.000 millones de parámetros, capaz de procesar entradas de imagen y texto. El adaptador hereda por tanto las capacidades multimodales del modelo base, si bien el ajuste fino se ha realizado sobre una versión cuantizada a 4 bits, lo que condiciona el formato de carga y las herramientas de despliegue compatibles.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una publicación de un tercero, sin métricas de evaluación, sin licencia declarada y sin documentación técnica en la model card. Es útil para quien quiera experimentar con un adaptador OCR ligero sobre Qwen3-VL-2B, pero no constituye una referencia lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-language Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible (modelo base ~2B; el adaptador LoRA no declara su rango ni el número de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (4 bits, bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se acopla a las capas del modelo base Qwen3-VL-2B-Instruct. El modelo base es un transformer multimodal de la familia Qwen3-VL, con un codificador visual y un decodificador de lenguaje de aproximadamente 2.000 millones de parámetros. El adaptador se ha entrenado con la librería TRL (SFT) sobre el modelo base cuantizado a 4 bits de Unsloth, según los tags del repositorio (`lora`, `sft`, `transformers`, `trl`, `unsloth`). La versión de PEFT declarada en la model card es 0.22.0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango de la LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales (RLHF/DPO). El nombre del repositorio (`htkt-ocr-sp1c`) sugiere un ajuste para OCR, pero la model card no lo confirma ni detalla el corpus utilizado. Tampoco se documentan innovaciones técnicas propias más allá del uso de cuantización 4-bit en el modelo base para reducir los requisitos de memoria durante el entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-VL-2B-Instruct.
- Procesamiento de imágenes (visión) y texto combinados, al ser el modelo base un modelo vision-language.
- Reconocimiento óptico de caracteres (OCR): el nombre del repositorio indica un ajuste específico para esta tarea, aunque sin métricas que lo confirmen.
- Soporte de tool calling / function calling: no confirmado para este adaptador; depende del modelo base y del formato de prompt utilizado.
- Razonamiento multi-paso y uso como agente: no documentado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking o etiquetas think: no documentado en la información proporcionada.

## Casos de uso

- Extracción de texto de documentos escaneados: el adaptador, si el ajuste OCR es efectivo, podría emplearse para digitalizar facturas, formularios o recibos, procesando la imagen y devolviendo texto estructurado. Requiere validación previa con un conjunto propio, dado que no hay métricas publicadas.
- Digitalización de archivos históricos o manuscritos: el modelo base multimodal permite enviar la imagen directamente y obtener una transcripción; útil en proyectos de preservación documental con presupuesto de cómputo reducido.
- Preprocesado en pipelines de RAG documental: conversión de PDFs e imágenes a texto antes de la indexación en un sistema de recuperación aumentada, aprovechando el tamaño reducido del modelo (2B) para despliegue en una sola GPU.
- Prototipado rápido de aplicaciones de visión-lenguaje: al ser un adaptador ligero (0,2 GB) sobre un modelo de 2B, permite iterar en entornos con recursos limitados, como una estación de trabajo con una GPU de consumo.
- Asistencia en la revisión de documentos con contexto visual: por ejemplo, responder preguntas sobre el contenido de una imagen o captura de pantalla, combinando OCR y comprensión del layout.
- Experimentación académica con LoRA y cuantización 4-bit: sirve como ejemplo reproducible de ajuste fino eficiente sobre un modelo vision-language, útil para investigar el impacto de la cuantización en tareas de OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador LoRA y los buffers de activación, se estima un consumo de 3-5 GB para contextos moderados, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en 4 bits; se sugiere RTX 3060/4060, RTX 4090, A100 o H100 según el volumen de peticiones.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, dado el tamaño del modelo base cuantizado.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo cuantizado con bitsandbytes, la carga debe hacerse con Transformers + PEFT + bitsandbytes. No se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM sin reconvertir el modelo base y fusionar el adaptador. TGI no está confirmado para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1c | Adaptador LoRA sobre ~2B | No disponible | No disponible | Hugging Face (0 descargas) | Ajuste OCR no documentado, sin métricas |
| Qwen3-VL-2B-Instruct (modelo base) | ~2B | No disponible en esta ficha | Según familia Qwen (no confirmada aquí) | Hugging Face | Modelo vision-language oficial, con model card completa |
| Adaptadores OCR sobre modelos pequeños (p. ej. Donut, TrOCR) | 0,2-1B | Depende del modelo | Variable (MIT, Apache-2.0 en muchos casos) | Hugging Face | Especializados en OCR, con benchmarks publicados en muchos casos |

La comparación se limita a categorías generales porque no se dispone de datos de rendimiento de este adaptador ni de una licencia declarada que permita comparar condiciones de uso.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no documenta datos de entrenamiento, hiperparámetros, evaluación ni uso previsto, lo que impide validar su calidad.
- No se declara licencia, por lo que el uso comercial es incierto y jurídicamente arriesgado sin consultar al autor y al modelo base.
- El ajuste se ha realizado sobre una versión cuantizada a 4 bits del modelo base; fusionar el adaptador con los pesos originales en precisión completa puede degradar o alterar el comportamiento aprendido.
- Riesgo de alucinación inherente a los modelos de 2B, especialmente en OCR de documentos densos o con tipografías poco comunes.
- No hay información sobre sesgos, idiomas soportados ni robustez ante imágenes de baja calidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-10) es posterior a la fecha habitual de publicación; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1c
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
