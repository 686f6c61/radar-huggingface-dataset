# mechnugget/hodor-3b-gguf

## Resumen

Hodor 3B GGUF es una conversión a formato GGUF del modelo Qwen/Qwen2.5-VL-3B-Instruct, un modelo multimodal de 3.085.938.688 parámetros desarrollado originalmente por Alibaba Qwen y redistribuido por el usuario mechnugget en el Hub de Hugging Face. Su propósito es facilitar la ejecución local y en hardware de consumo mediante cuantización GGUF, compatible con motores como llama.cpp y Ollama, manteniendo las capacidades conversacionales y de visión del modelo base.

El modelo resuelve el problema de desplegar un asistente multimodal de tamaño reducido (aproximadamente 3B parámetros) en entornos con recursos limitados, donde no es viable cargar el modelo en precisión completa. Al estar etiquetado como `endpoints_compatible` y `conversational`, está pensado para su uso en APIs de inferencia y aplicaciones de chat.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para tareas de visión-lenguaje y conversación, con un tamaño de repositorio de 1,9 GB que cabe en GPUs de consumo. La model card es mínima y no documenta detalles adicionales de entrenamiento ni de cuantización específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen2.5-VL-3B-Instruct; arquitectura transformer multimodal) |
| Parametros totales | 3.085.938.688 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Se conoce únicamente que deriva de Qwen/Qwen2.5-VL-3B-Instruct, un modelo multimodal de la familia Qwen2.5-VL, lo que implica un backbone transformer con capacidad de procesamiento de visión y lenguaje. El tamaño de pesos completos reportado por el Hub es de 3.085.938.688 parámetros.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas ni el proceso de cuantización empleado por el autor para generar los archivos GGUF.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Capacidades de visión y lenguaje heredadas del modelo base Qwen2.5-VL-3B-Instruct (procesamiento de imágenes junto con texto).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución local mediante formatos GGUF en motores compatibles.
- No se documentan capacidades específicas de tool calling, agentes, modo de razonamiento ni multilingüismo en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en entornos de escritorio o servidores pequeños gracias a su tamaño de 3B parámetros y formato GGUF, que permiten ejecutarlo en hardware de consumo.
- Análisis de imágenes en aplicaciones de accesibilidad: al heredar capacidades de visión del modelo base, puede describir imágenes o responder preguntas sobre ellas en un dispositivo local.
- Prototipado rápido de aplicaciones multimodales: los archivos GGUF de 1,9 GB permiten iterar en el desarrollo de demos de visión-lenguaje sin necesidad de GPUs de datacenter.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso en servicios de inferencia gestionados o autoalojados.
- Educación e investigación: adecuado para experimentar con modelos multimodales pequeños en laboratorios con recursos limitados.
- Chatbots de bajo coste en producción: la licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el tamaño reducido facilita el despliegue en instancias modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,9 GB, por lo que la cuantización incluida permite cargar el modelo en GPUs con aproximadamente 2-4 GB de VRAM según el nivel de cuantización y el contexto.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4 GB o más de VRAM, aunque no se documenta el nivel de cuantización concreto.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; otros motores compatibles con GGUF no están confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mechnugget/hodor-3b-gguf | 3.085.938.688 | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | ~3B | No disponible en esta ficha | Apache 2.0 | Safetensors (original) | Hugging Face |
| Alternativas comparables de 3B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con su modelo base, Qwen/Qwen2.5-VL-3B-Instruct, del que hereda parámetros y licencia; la diferencia principal es el formato GGUF cuantizado, orientado a inferencia local.

## Limitaciones y advertencias

- La model card es mínima: no documenta sesgos, idiomas soportados ni detalles de cuantización, lo que dificulta evaluar su comportamiento en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B parámetros, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma no documentadas; se desconoce la ventana de contexto efectiva tras la cuantización.
- Al ser una cuantización GGUF, puede haber pérdida de precisión respecto al modelo base en tareas sensibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- No se documenta el proceso de cuantización ni el nivel de cuantización de los archivos, lo que impide garantizar la fidelidad respecto al original.

## Enlaces

- Hugging Face: https://huggingface.co/mechnugget/hodor-3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
