# GiaphuNg/qwen3vl-2b-htkt-ocr-lora-v1

## Resumen

GiaphuNg/qwen3vl-2b-htkt-ocr-lora-v1 es un adaptador LoRA (PEFT) publicado por el usuario GiaphuNg sobre el modelo base unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit, una versión cuantizada a 4 bits del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba. El nombre del repositorio sugiere que el ajuste fino está orientado a tareas de OCR (reconocimiento óptico de caracteres), aunque la model card no documenta explícitamente el objetivo, el dataset ni la metodología empleada.

El artefacto publicado no es un modelo completo, sino únicamente los pesos del adaptador LoRA en formato safetensors (0,2 GB), que deben cargarse junto con el modelo base cuantizado mediante la librería PEFT y Transformers. La model card es la plantilla por defecto de Hugging Face sin rellenar: todos los campos relevantes (autoría, licencia, idiomas, datos de entrenamiento, evaluación) aparecen como "More Information Needed".

Por tanto, esta ficha describe un adaptador experimental de nicho, con escasa documentación y sin métricas publicadas, cuya evaluación rigurosa requeriría reproducir el pipeline de carga y probar el modelo en tareas de OCR reales. Es relevante para desarrolladores interesados en especializar modelos visión-lenguaje pequeños (2B) mediante LoRA de bajo coste, pero no debe considerarse listo para producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Qwen3-VL-2B-Instruct, vision-lenguaje) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA ocupa 0,2 GB en disco (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-VL-2B-Instruct; no confirmada) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (bitsandbytes 4 bits); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, unsloth |
| Modelo base | unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit |
| Tamano del repo | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre Qwen3-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parámetros que combina un codificador visual con un decodificador de lenguaje. El modelo base utilizado está cuantizado a 4 bits con bitsandbytes y optimizado por Unsloth, lo que reduce los requisitos de memoria para el ajuste fino. El adaptador en sí se distribuye como pesos PEFT en safetensors y se aplica sobre las capas del modelo base en tiempo de carga.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el régimen de precisión (fp16, bf16, etc.), la duración del entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "htkt-ocr" del nombre sugiere un ajuste orientado a OCR, presumiblemente sobre imágenes con texto, pero esta hipótesis no está confirmada por la documentación. Tampoco se documentan innovaciones técnicas específicas del adaptador.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen3-VL-2B-Instruct.
- Procesamiento de imágenes y texto (modelo visión-lenguaje), potencialmente orientado a extracción de texto en imágenes (OCR) según el nombre del repositorio.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 2B parámetros del modelo base.
- Soporte de tool calling y function calling: no confirmado para este adaptador; el modelo base Qwen3-VL podría soportarlo, pero no está documentado aquí.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo "thinking" u otras capacidades especiales: no documentadas.

## Casos de uso

- Extracción de texto en documentos escaneados: el adaptador, si cumple su propósito declarado en el nombre, podría digitalizar facturas, recibos o formularios a partir de imágenes, aprovechando la componente visual del modelo base Qwen3-VL-2B.
- Prototipado rápido de pipelines OCR: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 2B, permite experimentar con OCR especializado en hardware modesto antes de invertir en modelos mayores.
- Investigación en ajuste fino multimodal: sirve como ejemplo reproducible de cómo especializar un modelo visión-lenguaje pequeño con LoRA y Unsloth para una tarea concreta.
- Procesamiento de documentos en el borde (edge computing): un modelo de 2B cuantizado a 4 bits puede desplegarse en GPUs de consumo, lo que facilitaría OCR local en entornos con requisitos de privacidad.
- Preprocesado de datos para RAG: extracción de texto de imágenes y PDFs escaneados para alimentar un sistema de recuperación aumentada, siempre que la calidad del OCR se valide empíricamente.
- Evaluación comparativa de adaptadores LoRA: útil como caso de estudio para medir el impacto de un ajuste fino de bajo rango sobre un modelo base multimodal en tareas de reconocimiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador LoRA y el codificador visual, se estima un consumo de 4-6 GB en fp16 y 2-4 GB en 4 bits, aunque no hay mediciones oficiales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente en cuantización 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, dado el tamaño de 2B parámetros.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador), Unsloth para entrenamiento e inferencia optimizada; vLLM, llama.cpp u Ollama no están confirmados para este adaptador concreto (llama.cpp requeriría conversión a GGUF, no disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GiaphuNg/qwen3vl-2b-htkt-ocr-lora-v1 | 2B (base) + LoRA | no disponible | no disponible | safetensors (PEFT) | Adaptador OCR no documentado, sin benchmarks |
| Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | no disponible | safetensors, GGUF (versiones de la comunidad) | Modelo visión-lenguaje oficial de Alibaba, con documentación y evaluación publicadas |
| Qwen2.5-VL-3B-Instruct | 3B | 32K (según documentación pública de la familia) | Apache 2.0 (según versión oficial) | safetensors | Alternativa multimodal de tamaño similar con licencia permisiva |
| SmolVLM-2B | 2B | 8K (según documentación pública) | Apache 2.0 | safetensors | Modelo visión-lenguaje pequeño de Hugging Face, orientado a eficiencia |

Nota: los datos de los modelos comparativos provienen de documentación pública general y pueden variar según la versión; verificar en las fuentes oficiales antes de usarlos en producción.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos de entrenamiento, licencia, idiomas ni evaluación, lo que impide conocer las condiciones de uso legal.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje de 2B parámetros, especialmente en OCR donde puede inventar texto no presente en la imagen.
- El adaptador solo funciona junto con el modelo base exacto indicado (unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit); combinarlo con otras versiones puede degradar el rendimiento.
- Sin benchmarks publicados: no hay evidencia objetiva de que mejore el OCR respecto al modelo base sin ajustar.
- Posibles sesgos del modelo base Qwen3-VL, no evaluados en este adaptador.
- Al ser un repositorio con 0 descargas y 0 likes, no hay validación comunitaria ni informes de errores.
- El contexto máximo no está confirmado; no asumir ventanas largas sin verificarlo empíricamente.
- Para producción, se recomienda validar el adaptador con un conjunto de prueba propio de imágenes y comparar contra el modelo base y alternativas consolidadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GiaphuNg/qwen3vl-2b-htkt-ocr-lora-v1
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Paper de PEFT/LoRA (referencia citada en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
