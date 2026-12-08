# bascilly-pebble/Pebble-25M

## Resumen

Pebble-25M es un modelo de generación de texto de pequeño tamaño (25,7 millones de parámetros) desarrollado por bascilly AI y distribuido a través de su suborganización bascilly-pebble en Hugging Face. Se trata de un modelo base (no ajustado por instrucciones ni alineado) que emplea una arquitectura híbrida con una proporción 3:1 entre capas Mamba2 y capas de atención, lo que lo sitúa en la familia de modelos de espacio de estados combinados con transformer.

El modelo resuelve el problema de disponer de un modelo de lenguaje extremadamente ligero para experimentación, prototipado rápido y despliegue en entornos con recursos muy limitados. Con solo 25,7 millones de parámetros y un repositorio de 0,1 GB, es viable ejecutarlo en CPU, en GPUs de gama baja o incluso en dispositivos embebidos, lo que lo hace útil para pruebas de arquitecturas híbridas Mamba2/atención.

Su relevancia actual radica en que las arquitecturas híbridas de espacio de estados están ganando tracción como alternativa eficiente a los transformers puros para contextos largos y bajo coste computacional. Pebble-25M permite a investigadores estudiar este tipo de arquitectura a escala reducida. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención (proporción 3:1) |
| Parámetros totales | 25.731.894 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, custom_code |

## Arquitectura y entrenamiento

Pebble-25M emplea una arquitectura híbrida que combina capas Mamba2 (modelo de espacio de estados selectivo) con capas de atención transformer en una proporción de 3:1. Este diseño busca aprovechar la eficiencia lineal de Mamba2 en el procesamiento de secuencias largas mientras conserva la capacidad de atención exacta para dependencias que requieren recuperación precisa de información. El repositorio requiere `custom_code`, lo que indica que la implementación de la arquitectura no está incluida en la librería estándar de transformers y debe cargarse con código personalizado del autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes de alineación. La model card no documenta detalles del proceso de entrenamiento más allá de la atribución de autoría a bascilly AI. Este repositorio es un espejo de la suborganización oficial, y todos los pesos y la arquitectura original pertenecen a `bascilly-ai/Pebble-25M`.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base sin ajuste por instrucciones.
- Procesamiento de secuencias mediante capas Mamba2, potencialmente eficiente en contextos largos (longitud exacta no documentada).
- Capacidad de atención en una de cada cuatro capas, para dependencias que requieren recuperación precisa.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Experimentación con arquitecturas híbridas Mamba2/atención: investigadores pueden estudiar el comportamiento de la proporción 3:1 a escala reducida, analizando cómo se distribuyen las representaciones entre capas de estado y capas de atención, con un coste computacional mínimo.
- Prototipado rápido de pipelines de generación de texto: al ocupar 0,1 GB y 25,7M de parámetros, permite validar integraciones de inferencia (tokenizadores, generación, decodificación) antes de escalar a modelos mayores.
- Despliegue en dispositivos con recursos muy limitados: el tamaño reducido permite ejecución en CPU, Raspberry Pi o GPUs integradas, útil para demos y pruebas de concepto en entornos sin aceleradores dedicados.
- Generación de texto de dominio específico tras fine-tuning: al ser un modelo base Apache 2.0, puede ajustarse con datasets pequeños para tareas concretas como clasificación de texto, generación de plantillas o autocompletado.
- Educación y docencia: sirve como ejemplo didáctico de arquitectura híbrida y de cómo cargar modelos con `custom_code` en transformers, con un coste de cómputo accesible para estudiantes.
- Investigación sobre eficiencia de entrenamiento: su tamaño permite realizar experimentos de ablación (variar la proporción Mamba2/atención, el número de capas, etc.) con presupuestos de cómputo reducidos.
- Base para comparativas de arquitectura: permite contrastar el rendimiento de un híbrido Mamba2/atención frente a un transformer puro de parámetros equivalentes en tareas de lenguaje controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (25,7M de parámetros × 4 bytes ≈ 103 MB de pesos, más overhead de activaciones y caché). En fp16, aproximadamente 51 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere hardware de gama alta.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: al requerir `custom_code`, es necesario cargar el modelo con `trust_remote_code=True` en transformers. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la compatibilidad con estas herramientas no está confirmada.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, se espera una latencia muy baja en CPU y GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M | 25,7M | no disponible | Híbrida Mamba2 + atención (3:1) | Apache 2.0 | Hugging Face |
| Mamba-130M | 130M | no disponible | Mamba (SSM puro) | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no se dispone de benchmarks de Pebble-25M que permitan contrastar su rendimiento con estas alternativas. Los modelos citados difieren en tamaño y arquitectura, por lo que la comparación debe tomarse como referencia de categoría, no como evaluación de rendimiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está alineado para seguir instrucciones ni para conversación; su uso directo en aplicaciones de usuario requiere fine-tuning o prompting específico.
- Sesgos conocidos: no documentados, pero al ser un modelo base entrenado probablemente con datos web en inglés, es esperable que reproduzca sesgos presentes en esos datos.
- Riesgo de alucinación: alto en un modelo de este tamaño y sin alineación; no debe usarse para generación de información factual sin verificación.
- Limitaciones de idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: se desconoce la ventana máxima efectiva, lo que limita su uso en tareas que requieran contexto largo sin validación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda conservar la atribución a bascilly AI y revisar los términos de los datos de entrenamiento (no documentados).
- Dependencia de `custom_code`: la carga del modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar dicho código antes de usarlo en producción.
- Repositorio espejo: este repositorio es una copia de la suborganización; la fuente original y el mantenimiento corresponden a `bascilly-ai/Pebble-25M`, por lo que pueden producirse desincronizaciones.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-25M
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-25M
- Organización bascilly AI: https://huggingface.co/bascilly-ai
