# minhphune/qwen3-vl-2b-ocr-v01-smoke

## Resumen

El modelo `minhphune/qwen3-vl-2b-ocr-v01-smoke` es un adaptador LoRA (PEFT) publicado por el usuario minhphune sobre el modelo base `unsloth/Qwen3-VL-2B-Instruct`. Se trata de un ajuste fino supervisado (SFT) con un nombre que sugiere un propósito de reconocimiento óptico de caracteres (OCR), aunque la model card no documenta explícitamente la tarea ni los datos de entrenamiento. El repositorio ocupa 0,1 GB, lo que corresponde al tamaño típico de los pesos de un adaptador y no a un modelo completo.

El modelo base, Qwen3-VL-2B-Instruct, es un modelo multimodal de la familia Qwen3-VL de Alibaba, con 2.000 millones de parámetros y capacidades de visión y lenguaje. Este adaptador hereda por tanto la arquitectura y las capacidades del modelo base, y se distribuye como pesos PEFT que deben cargarse junto a dicho modelo base. El nombre "smoke" sugiere que se trata de una ejecución de prueba o de validación del pipeline de entrenamiento más que de un artefacto de producción.

La relevancia de esta ficha es limitada: el autor no ha documentado el modelo, no hay resultados de evaluación, no se especifica licencia y el número de descargas es cero. Se trata, por tanto, de un artefacto experimental cuyo interés principal es como ejemplo del flujo de trabajo Unsloth + TRL + PEFT sobre un modelo multimodal pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3-VL-2B-Instruct); adaptador LoRA sobre el modelo base |
| Parametros totales | 2.000 millones (modelo base); el adaptador LoRA no disponible en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT con las librerías TRL y Unsloth sobre el modelo base `unsloth/Qwen3-VL-2B-Instruct`. La arquitectura subyacente es la de Qwen3-VL-2B-Instruct, un transformer multimodal que procesa texto e imágenes; el adaptador añade matrices de bajo rango sobre determinadas capas, aunque la model card no detalla qué módulos se han adaptado, el rango utilizado ni los hiperparámetros de entrenamiento. La versión de PEFT registrada es 0.22.0.

No se documenta el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El nombre del repositorio ("ocr") sugiere un ajuste orientado a tareas de reconocimiento de texto en imágenes, pero esta información no está confirmada en la model card. Tampoco se especifican técnicas de decodificación especulativa, atención lineal ni otras innovaciones.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-VL-2B-Instruct.
- Procesamiento de imágenes y texto (modelo multimodal), según las capacidades del modelo base.
- Posible especialización en OCR o extracción de texto de imágenes, a juzgar por el nombre del repositorio, aunque no confirmado en la documentación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Extracción de texto en imágenes: si el ajuste cumple su propósito nominal, podría emplearse para digitalizar documentos escaneados o capturas, cargando el adaptador sobre el modelo base y enviando imágenes junto con instrucciones de transcripción.
- Prototipado de pipelines OCR: el tamaño reducido del modelo base (2B) permite desplegar el adaptador en entornos con recursos limitados para validar flujos de extracción de texto antes de escalar a modelos mayores.
- Experimentación con fine-tuning multimodal: sirve como ejemplo reproducible del flujo Unsloth + TRL + PEFT para adaptar modelos de visión-lenguaje pequeños a tareas específicas.
- Asistencia en la digitalización de formularios: combinado con el modelo base, podría extraer campos de texto de formularios escaneados en un pipeline de preprocesado.
- Evaluación comparativa de adaptadores: útil para investigadores que quieran comparar el efecto de un ajuste LoRA sobre el modelo base en tareas de visión.
- Docencia y formación: como caso práctico de entrenamiento SFT con PEFT sobre un modelo multimodal pequeño en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B parámetros en precisión bf16 requiere aproximadamente 4-5 GB de VRAM; en cuantización de 4 bits, alrededor de 2 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para el modelo base en bf16; GPUs de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6-8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores PEFT en estos servidores depende de su soporte específico.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minhphune/qwen3-vl-2b-ocr-v01-smoke | 2B (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3-VL-2B-Instruct | 2B | No disponible | No disponible | Hugging Face |
| Qwen3-VL-2B-Instruct (original) | 2B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no documenta propósito, datos, evaluación ni licencia, lo que impide evaluar su calidad o idoneidad.
- El nombre "smoke" sugiere una ejecución de prueba; no hay evidencia de que el adaptador esté listo para producción.
- Licencia no especificada: no se puede garantizar el uso comercial; además, la licencia del modelo base (Qwen3-VL-2B-Instruct) condiciona el uso del adaptador.
- Riesgo de alucinación y sesgos: no documentados; se heredan los del modelo base, que tampoco se detallan aquí.
- Idiomas soportados no disponibles; el rendimiento multilingüe es incierto.
- Cero descargas y cero likes: no hay validación por parte de la comunidad.
- El adaptador debe cargarse junto al modelo base exacto (`unsloth/Qwen3-VL-2B-Instruct`); usar otro checkpoint puede producir resultados incorrectos.
- No se especifican limitaciones de contexto ni de idioma más allá de las del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/minhphune/qwen3-vl-2b-ocr-v01-smoke
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
