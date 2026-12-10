# minhphune/qwen3-vl-2b-ocr-v30-v5ood6000-r32-2ep

## Resumen

El modelo `minhphune/qwen3-vl-2b-ocr-v30-v5ood6000-r32-2ep` es un adaptador LoRA (Low-Rank Adaptation) de tipo SFT (Supervised Fine-Tuning) construido sobre el modelo base `unsloth/Qwen3-VL-2B-Instruct`. Lo desarrolla el usuario de Hugging Face `minhphune` y su propósito declarado, a juzgar por el identificador, es la especialización en tareas de OCR (reconocimiento óptico de caracteres) sobre el modelo multimodal Qwen3-VL de 2 mil millones de parámetros. Se trata, por tanto, de un ajuste fino ligero que no redistribuye los pesos completos del modelo base, sino únicamente los del adaptador.

El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors bajo la librería PEFT. El modelo base es la variante instructiva de Qwen3-VL de 2B, un transformer multimodal con capacidades de visión y lenguaje. El adaptador se entrenó con el stack Unsloth/TRL, lo que sugiere un flujo de trabajo orientado a la eficiencia en memoria y velocidad de entrenamiento. El rango LoRA indicado en el nombre es 32 (r32) y el número de épocas es 2 (2ep).

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación/experimentación temprana (0 descargas, 0 likes, creado en diciembre de 2026) que no cuenta con model card sustantiva. El autor no ha rellenado los campos de la plantilla estándar de Hugging Face, por lo que la mayor parte de los metadatos técnicos no están disponibles y deben tratarse como desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal Qwen3-VL-2B-Instruct |
| Parametros totales | no disponible (el adaptador LoRA con r32 es de orden de decenas de millones; el modelo base tiene 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct; no especificada en la información) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL, no documentadas aquí) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 entrenado mediante SFT sobre el modelo `unsloth/Qwen3-VL-2B-Instruct`. La arquitectura subyacente es la del modelo base: un transformer multimodal de la familia Qwen3-VL que combina un codificador visual con un decodificador de lenguaje de 2 mil millones de parámetros. El adaptador modifica un subconjunto de matrices del modelo base mediante descomposición de bajo rango, lo que reduce drásticamente el número de parámetros entrenables y el coste de almacenamiento (0,2 GB frente a los varios GB que ocuparían los pesos completos en precisión completa).

Los detalles de entrenamiento no están documentados en la model card: no se especifica el número de tokens de entrenamiento, la composición del dataset (aunque el sufijo "v5ood6000" sugiere un conjunto de 6000 ejemplos, posiblemente con datos out-of-distribution), la precisión usada, ni si hubo etapas de RLHF o DPO. El nombre indica 2 épocas de entrenamiento y rango 32. La herramienta declarada es PEFT 0.22.0 junto con TRL y Unsloth. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las que aporte el modelo base.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): el identificador del modelo apunta a especialización en extracción de texto a partir de imágenes, aunque no hay evaluación publicada que lo confirme.
- Generación de texto: heredada del modelo base Qwen3-VL-2B-Instruct.
- Comprensión de imágenes: al estar construido sobre un modelo visión-lenguaje, conserva (sujeto a posible degradación por el ajuste) la capacidad de procesar entradas visuales.
- Conversación multi-turno: el modelo base es de tipo instruct, por lo que el adaptador se integra en un pipeline conversacional.
- Tool calling / function calling: no disponible de forma explícita; dependiente del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible; dependiente del modelo base.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización de documentos escaneados: el adaptador se usaría para extraer texto de facturas, formularios o PDFs rasterizados, aprovechando la especialización OCR declarada en el nombre del modelo. Adecuado por su tamaño reducido (2B) y su enfoque específico en reconocimiento de texto.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 2B, puede desplegarse en GPUs de gama media para pipelines de OCR masivo donde un modelo mayor resultaría prohibitivo.
- Preprocesado de datos para pipelines de NLP: extracción de texto de imágenes para alimentar sistemas de búsqueda, indexación o análisis posteriores.
- Prototipado rápido de aplicaciones de lectura de documentos: investigadores que quieran evaluar la viabilidad de un enfoque OCR basado en VLM sin entrenar desde cero.
- Investigación sobre ajuste fino eficiente: el artefacto sirve como ejemplo de adaptador LoRA r32 entrenado con Unsloth/TRL sobre un VLM, útil para estudiar el efecto del ajuste en tareas de visión.
- Clasificación y extracción de campos estructurados: con el prompting adecuado, podría emplearse para extraer pares clave-valor de documentos, aunque sin evaluación publicada que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base Qwen3-VL-2B-Instruct. En fp16, el modelo base ronda los 4-5 GB de VRAM; en cuantización de 4 bits, aproximadamente 2-3 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados para este artefacto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 del modelo base; RTX 3060/4060 o superiores para cuantización 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se cuantice el modelo base.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base), vLLM (si soporta el modelo base y la carga de adaptadores LoRA), TGI. llama.cpp/Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| minhphune/qwen3-vl-2b-ocr-v30-v5ood6000-r32-2ep | 2B (base) + adaptador LoRA | no disponible | no disponible | Hugging Face | Adaptador OCR experimental, sin evaluación |
| unsloth/Qwen3-VL-2B-Instruct | 2B | no disponible | no disponible | Hugging Face | Modelo base instructivo multimodal |
| Qwen3-VL (familia) | varios tamaños | no disponible | no disponible | Hugging Face | Familia oficial de VLMs de Qwen |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card vacía: el autor no ha documentado sesgos, riesgos, datos de entrenamiento ni evaluación; no hay garantías sobre el comportamiento del adaptador.
- Sin evaluación publicada: no existen benchmarks que confirmen que el ajuste mejora el OCR respecto al modelo base; podría incluso degradar capacidades generales del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo base (Qwen3-VL) y del adaptador por separado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en OCR, puede manifestarse como texto inventado en imágenes de baja calidad.
- Idiomas no especificados: se desconoce si el ajuste OCR cubre castellano u otros idiomas distintos del inglés o del vietnamita (por el nombre del autor).
- Artefacto de investigación: 0 descargas y 0 likes en el momento de la ficha; sin comunidad que lo valide.
- Dependencia del modelo base: requiere cargar Qwen3-VL-2B-Instruct, con sus propias limitaciones de contexto y licencia.
- Fecha de creación futura (2026-12-10): metadato a verificar; puede tratarse de un error de la plataforma o de un artefacto de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/minhphune/qwen3-vl-2b-ocr-v30-v5ood6000-r32-2ep
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Paper de referencia citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
