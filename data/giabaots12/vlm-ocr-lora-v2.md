# giabaots12/vlm-ocr-lora-v2

## Resumen

vlm-ocr-lora-v2 es un ajuste fino (fine-tuning) mediante LoRA del modelo multimodal Qwen2-VL-2B-Instruct, publicado por el usuario giabaots12 en Hugging Face. El modelo parte de la versión cuantizada en 4 bits preparada por Unsloth (unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth y TRL, según indica la propia model card. Por el nombre y la base elegida, el objetivo declarado es tareas de OCR (reconocimiento óptico de caracteres) sobre imágenes, aunque la model card no detalla el dataset de entrenamiento ni los resultados obtenidos.

Se trata de un modelo de visión-lenguaje (VLM) de pequeño tamaño: 2.000 millones de parámetros, arquitectura Qwen2-VL con encoder visual y decoder transformer, y una ventana de contexto que hereda del modelo base (hasta 32.768 tokens según la documentación oficial de Qwen2-VL, aunque no se confirma en la información proporcionada). Su relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, y la documentación es mínima, por lo que debe considerarse un experimento de ajuste fino más que un modelo listo para producción.

La licencia Apache 2.0 facilita su uso comercial, pero la ausencia de benchmarks, de descripción del dataset y de instrucciones de uso hace recomendable una evaluación propia antes de integrarlo en cualquier flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-VL (transformer multimodal con encoder visual y decoder de lenguaje) |
| Parametros totales | 2.000 millones (modelo base Qwen2-VL-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2-VL-2B soporta hasta 32.768 tokens segun su documentacion oficial) |
| Tipos de cuantizacion | el modelo base de partida esta en 4 bits (bnb-4bit); el adaptador LoRA se distribuye en safetensors; no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen2-VL-2B-Instruct, un VLM que combina un encoder visual con un decoder de lenguaje basado en la familia Qwen2. La variante de partida está cuantizada en 4 bits (bnb-4bit) y preempaquetada por Unsloth para reducir el consumo de memoria durante el entrenamiento. El ajuste se realizó con las librerías Unsloth y TRL, que según la model card permiten un entrenamiento "2x más rápido", aunque no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

No se documenta ninguna innovación técnica adicional más allá del propio ajuste LoRA. Se desconoce igualmente si se congelaron las capas visuales, qué módulos se adaptaron (attention, MLP, proyección visual) y qué hiperparámetros se emplearon. Toda esta información sería necesaria para reproducir el entrenamiento o evaluar su calidad.

## Capacidades

- Generación de texto a partir de imágenes y de prompts de texto, heredada del modelo base Qwen2-VL-2B-Instruct.
- Reconocimiento óptico de caracteres (OCR) sobre imágenes, que es el propósito declarado por el nombre del modelo, aunque no se aportan métricas que lo confirmen.
- Comprensión de documentos e imágenes con texto, en la medida en que lo permite el modelo base.
- Soporte multilingüe limitado al inglés según la model card, aunque el base Qwen2-VL es multilingüe (no confirmado para este ajuste).
- Tool calling y function calling: no disponible en la información proporcionada para este ajuste concreto.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Digitalización de facturas y recibos: el modelo puede extraer texto de imágenes de documentos y devolverlo como texto plano, aprovechando su naturaleza VLM y su pequeño tamaño para ejecutarse en hardware modesto.
- Extracción de datos de formularios escaneados: útil en pipelines de back-office donde se necesita convertir imágenes de formularios en campos estructurados, siempre que se valide la precisión con un conjunto propio.
- Lectura de matrículas o etiquetas en imágenes: para tareas de OCR acotadas donde el vocabulario es reducido y se puede ajustar el prompt.
- Preprocesado de documentos para RAG: usar el modelo para transcribir imágenes de páginas antes de indexarlas en un sistema de recuperación, como paso previo a un modelo de lenguaje mayor.
- Prototipado rápido en entornos con GPU de consumo: al tratarse de un modelo de 2B parámetros cuantizado en 4 bits, permite experimentar con OCR en una RTX 3060 o similar sin infraestructura dedicada.
- Investigación sobre ajuste fino de VLMs: sirve como ejemplo reproducible de cómo adaptar Qwen2-VL-2B con LoRA y Unsloth para una tarea concreta, aunque la documentación es escasa.
- Evaluación comparativa de OCR: puede emplearse como línea base frente a modelos OCR dedicados (Tesseract, PaddleOCR) en pruebas internas, midiendo CER/WER sobre un dataset propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors ocupa 0,2 GB, pero requiere cargar el modelo base Qwen2-VL-2B. En precisión completa (fp16) se estiman en torno a 4-5 GB de VRAM; en cuantización 4 bits, alrededor de 2-3 GB (estimación basada en el tamaño del base, no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM si se usa el base cuantizado en 4 bits.
- Opciones de despliegue: transformers (librería indicada en los tags), text-generation-inference (tag presente), y previsiblemente vLLM y llama.cpp para el base, aunque no se confirma compatibilidad del adaptador con estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vlm-ocr-lora-v2 (este) | 2B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste LoRA para OCR, documentación mínima |
| Qwen2-VL-2B-Instruct | 2B | 32.768 tokens (según documentación oficial) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, sin ajuste específico de OCR |
| Qwen2-VL-7B-Instruct | 7B | 32.768 tokens (según documentación oficial) | Apache 2.0 | Hugging Face | Mayor capacidad a costa de más VRAM |
| PaddleOCR | no aplica (OCR clásico) | no aplica | Apache 2.0 | GitHub | Especializado en OCR, sin capacidades generativas |

La comparación con modelos de la misma categoría (VLMs de 2B) queda limitada porque no hay benchmarks publicados para este ajuste. Frente a PaddleOCR, un sistema dedicado exclusivamente a OCR, este modelo ofrece la ventaja de combinar OCR con generación de texto, pero carece de métricas que permitan afirmar que lo supera en precisión.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en tareas de OCR.
- Documentación mínima: se desconoce el dataset de entrenamiento, los hiperparámetros y el procedimiento exacto, lo que impide reproducir o auditar el ajuste.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente con documentos de baja calidad o tipografías poco habituales.
- Sesgos: no documentados; al heredar del base Qwen2-VL, puede arrastrar sesgos de los datos de preentrenamiento, pero no se han analizado.
- Idioma: la model card declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y el adaptador cumplan las condiciones (el base Qwen2-VL también es Apache 2.0, lo que facilita la compatibilidad).
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Formato del adaptador: al ser un LoRA, requiere cargar el modelo base por separado; no es un modelo autónomo listo para usar con una sola descarga.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene tratar la información con cautela y verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giabaots12/vlm-ocr-lora-v2
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación oficial de Qwen2-VL: https://huggingface.co/docs/transformers/main/en/model_doc/qwen2_vl
- Repositorio de TRL: https://github.com/huggingface/trl
