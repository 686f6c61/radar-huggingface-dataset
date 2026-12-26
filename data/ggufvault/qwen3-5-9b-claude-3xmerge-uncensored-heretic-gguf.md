# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario ggufvault el 20 de diciembre de 2026, a partir del modelo base xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic. Todo apunta a un merge de tres variantes ajustadas sobre Qwen3.5-9B, con los sufijos "UNCENSORED" y "heretic" que suelen indicar la eliminación o reducción de los mecanismos de rechazo (abliteration) del modelo original. El repositorio tiene 2.203 descargas y un tamaño de 22,6 GB.

Los metadatos del Hub declaran 9.197.093.888 parámetros en los pesos completos, pipeline de image-text-to-text, biblioteca transformers y licencia Apache 2.0. La model card del repositorio es mínima: solo contiene la licencia y una línea de fecha de actualización, por lo que no hay información sobre datos de entrenamiento, ajustes realizados ni evaluación.

Su relevancia ahora mismo es la de cualquier cuantización GGUF de un merge de 9B: permite ejecutar un modelo de ese tamaño en hardware de consumo (tarjetas de 8-12 GB con cuantizaciones de 4-6 bits) mediante llama.cpp, Ollama o runtimes compatibles, con un contexto largo si se respeta la arquitectura Qwen3.5. La advertencia principal es que el contenido de la ficha se basa en metadatos del Hub y no en una documentación técnica del autor, que es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B (inferida del nombre del modelo base; no documentada en la model card) |
| Parametros totales | 9.197.093.888 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; los niveles concretos (Q4_K_M, Q5_K_M, Q8_0, etc.) no están listados en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 22,6 GB); el modelo base declara biblioteca transformers |
| Pipeline | image-text-to-text |
| Modelo base | xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic |
| Descargas / likes | 2.203 / 0 |
| Fecha de creación / actualización | 2026-12-20 / 2026-12-26 |

## Arquitectura y entrenamiento

No hay documentación técnica en la model card. Por el nombre del artefacto y de su modelo base se deduce que se trata de un merge de tres modelos ajustados sobre Qwen3.5-9B (un modelo denso de aproximadamente 9,2 mil millones de parámetros), con el epiteto "UNCENSORED-heretic" que indica que alguna de las ramas fue sometida a abliteración o a un ajuste deliberado para eliminar las negativas aprendidas. El merge suele hacerse con métodos como SLERP, ties o dare-ties, pero la información proporcionada no especifica cuál se utilizó.

No se publican datos sobre tokens de entrenamiento, composición del dataset, si hubo RLHF o DPO, ni innovaciones técnicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.). Tampoco hay detalle sobre si el ajuste de chat emplea etiquetas think al estilo de la familia Qwen3; el repositorio no lo indica. Cualquier afirmación sobre el procedimiento de entrenamiento quedaría fuera de lo constatado.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del repositorio.
- Procesamiento de imagen y texto, según el pipeline declarado "image-text-to-text"; convenientemente, el repositorio GGUF no incluye el proyector (mmproj), por lo que en la práctica la multimodalidad solo estaría activa si se dispone de él por separado.
- La referencia al modelo base Qwen3.5 sugiere capacidades de razonamiento y código propias de esa familia, pero no están verificadas en esta información.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la lista de idiomas no se proporciona).
- Modo de razonamiento explícito con etiquetas think: no disponible.

## Casos de uso

- Despliegue local de un chat de 9B en tarjetas de consumo: el formato GGUF permite usar llama.cpp, Ollama o LM Studio con cuantizaciones de 4 a 6 bits, lo que encaja en GPU de 8-12 GB y en CPU con memoria suficiente.
- Experimentación en investigación sobre alineación y abliteración: este artefacto sirve para comparar el comportamiento de un merge "uncensored" frente al Qwen3.5-9B original en pruebas de seguridad y adherencia a políticas, siempre en un entorno aislado.
- Generación de texto en entornos con red restringida: al estar empaquetado en GGUF y bajo Apache 2.0, puede distribuirse y ejecutarse offline en estaciones de trabajo sin depender de un servicio en la nube.
- Prototipado rápido de asistentes conversacionales: con los endpoints compatibles (tag "endpoints_compatible") puede servirse mediante un runtime que exponga la API de OpenAI y conectarse a un front-end de chat.
- Evaluación comparativa de merges comunitarios: útil como baseline para medir el efecto de fusionar tres variantes frente a una sola, usando las mismas cuantizaciones y el mismo motor.
- Integración en pipelines de transformación de texto (resumen, reescritura, clasificación) en lotes, con coste fijo y sin depender de API externas.
- Clasificación o descripción de imágenes si se añade el proyector multimodal correspondiente al modelo base y el runtime lo soporta (por ejemplo, llama.cpp con mmproj); no obstante, la funcionalidad no está garantizada por el artefacto publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 9,2 mil millones de parámetros, en Q4_K_M se sitúa alrededor de 5-6 GB de pesos más overhead de contexto; en Q5_K_M, 6,5-7,5 GB; en Q8_0, aproximadamente 9,5-10 GB. El repo completo, sin cuantizar, ocupa 22,6 GB, lo que apunta a pesos en fp16/bf16.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para cuantizaciones bajas con contexto largo; A100/H100 solo si se necesita throughput alto con batching o contexto muy extenso; L4 o RTX A4000 (16-24 GB) son adecuadas para inferencia de un solo usuario.
- GPU de consumo: cabe en RTX 4060 Ti de 16 GB y en RTX 3060 de 12 GB en Q4_K_M o Q5_K_M; en tarjetas de 8 GB solo con cuantizaciones más agresivas (Q3/Q2) y contexto reducido, con degradación de calidad.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (importando el GGUF), LM Studio, koboldcpp; vLLM con backend GGUF no se recomienda para este formato, y transformers con el modelo base requiere el repositorio original en safetensors.
- Latencia y throughput: no disponibles; sin valores publicados para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B original (referencia de la familia) | ~9B | No disponible | Apache 2.0 (según la información del repositorio) | Disponible en Hugging Face vía la familia Qwen |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (base sin cuantizar) | 9.197.093.888 | No disponible | Apache 2.0 | Disponible en Hugging Face |
| Este repositorio (GGUF) | 9.197.093.888 | No disponible | Apache 2.0 | Disponible en Hugging Face |

No se dispone de datos de benchmarks ni de información suficiente para comparar el rendimiento numérico de estas variantes; la única diferencia documentada es el formato de pesos (GGUF frente a los pesos completos del modelo base) y la procedencia comunitaria del merge.

## Limitaciones y advertencias

- El sufijo "UNCENSORED-heretic" indica que se ha reducido o eliminado el rechazo aprendido; el modelo puede generar contenido que los modelos alineados rechazan, incluido material sensible o potencialmente dañino. No debe usarse en productos expuestos al público sin filtros adicionales.
- Riesgo de alucinación: no hay ninguna evaluación publicada que lo cuantifique; al ser un merge sin entrenamiento posterior documentado, conviene tratarlo como un modelo de calidad incierta.
- La tarjeta del autor no documenta datos de entrenamiento, ajuste, cuantizaciones ni idioma, por lo que cualquier decisión en producción debe apoyarse en pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la procedencia de las ramas fusionadas, el cumplimiento de las licencias de los modelos originales ni sobre posibles sesgos heredados.
- La pipeline declarada es image-text-to-text, pero el repositorio solo contiene pesos GGUF del LLM; sin el proyector multimodal, la capacidad de visión no está disponible por defecto.
- No hay información sobre el contexto efectivo, y las cuantizaciones bajas (Q3/Q2) pueden degradar notablemente la coherencia y la utilidad del merge, que ya parte de una configuración experimental.
- Cero likes y una tarjeta actualizada únicamente con fines de mantenimiento sugieren que el repositorio no cuenta con revisión comunitaria ni con una cadena de validación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
