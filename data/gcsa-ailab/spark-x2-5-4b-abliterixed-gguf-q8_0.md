# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) de un derivado comunitario del modelo base XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab. Se trata de un modelo de generación de texto de aproximadamente 4.112 millones de parámetros, pensado para ejecutarse en llama.cpp y runtimes compatibles con GGUF, lo que facilita su despliegue en entornos locales y en hardware de consumo.

La particularidad del modelo es que incorpora ajustes experimentales de "abliterix" (v24, trial 3) orientados a modificar el comportamiento de rechazo del modelo base. Esto lo convierte en una herramienta de investigación sobre comportamiento de modelos más que en un modelo de producción listo para usar. La model card advierte explícitamente de que no es una versión oficial del proveedor del modelo base y de que los ajustes pueden alterar las salvaguardas originales.

Es relevante ahora porque los modelos de 4B cuantizados en Q8_0 ofrecen un equilibrio interesante entre calidad y requisitos de memoria (unos 4,4 GB en disco), permitiendo inferencia local en GPUs de consumo y en CPU con llama.cpp. La licencia Apache-2.0 del modelo base facilita su redistribución y uso comercial, siempre que se respeten las atribuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura de texto personalizada `spark2_5` (detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | No disponible (la model card incluye documentación en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués, pero no especifica idiomas de inferencia) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q8_0.gguf`, ~4,075 GiB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de texto personalizada denominada `spark2_5`, que requiere un runtime con soporte explícito para dicha arquitectura. La model card no detalla la estructura interna (número de capas, dimensiones de atención, tipo de atención, uso de normalización, etc.), por lo que estos datos deben considerarse no disponibles.

El modelo base XHToken/Spark-X2.5-4B fue presumiblemente entrenado por XHToken, pero no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La variante "Abliterixed" (v24, trial 3) es un derivado comunitario que aplica ajustes experimentales para reducir el comportamiento de rechazo, una técnica conocida como "abliteration". No se especifica la metodología exacta ni el impacto cuantitativo de estos ajustes sobre las capacidades del modelo.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en los metadatos del Hub).
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).
- Ejecutable en llama.cpp y runtimes que soporten GGUF.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (aunque la documentación del repo está en siete idiomas, no se confirma el soporte multilingüe del modelo).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Investigación sobre comportamiento de modelos: el modelo está diseñado explícitamente para "model-behavior research" y evaluación autorizada, por lo que su uso principal es estudiar cómo los ajustes de abliteration afectan al comportamiento de rechazo y a la calidad de las respuestas.
- Inferencia local en hardware de consumo: con ~4,4 GB en disco y Q8_0, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, o incluso en CPU con llama.cpp) para prototipos y pruebas de concepto.
- Experimentos de despliegue compatible con GGUF: sirve para validar pipelines de llama.cpp, Ollama u otros backends que soporten la arquitectura `spark2_5`.
- Evaluación comparativa de cuantizaciones: al ser una cuantización Q8_0 de un modelo de 4B, puede usarse como referencia para comparar la pérdida de calidad frente a otros formatos (Q4_K_M, Q5_K_M, etc.) del mismo modelo base.
- Generación de texto conversacional en entornos controlados: para tareas de chat o generación de texto donde se acepte el riesgo de salvaguardas alteradas y se validen las salidas manualmente.
- Docencia y formación: como ejemplo práctico de cómo se publica y despliega un modelo cuantizado en GGUF con licencia Apache-2.0 y atribuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0 (el archivo pesa ~4,075 GiB; el runtime añade overhead de contexto y buffers).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 con contexto moderado (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100). En GPUs con menos VRAM puede ejecutarse parcialmente en CPU mediante offloading en llama.cpp.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM; también en CPU con llama.cpp (rendimiento dependiente del número de núcleos y del ancho de banda de memoria).
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, y cualquier runtime que soporte GGUF y la arquitectura personalizada `spark2_5`. La model card advierte de que es necesario revisar el código personalizado antes de cargar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es XHToken/Spark-X2.5-4B (mismo tamaño, ~4,1 B de parámetros, licencia Apache-2.0), del cual esta es una cuantización Q8_0 con ajustes de abliteration. No se han encontrado en la información proporcionada otros modelos de 4B comparables con datos verificables.

## Limitaciones y advertencias

- El modelo incluye ajustes experimentales de abliteration que pueden alterar las salvaguardas del modelo base; la model card recomienda validar las salidas y las medidas de seguridad antes de usarlo.
- Reducir el rechazo no implica mejorar la precisión ni mantener las capacidades originales; las salidas pueden ser inexactas.
- Es un derivado comunitario no oficial de GCSA-AiLab, no una versión oficial de XHToken.
- Requiere un runtime con soporte para la arquitectura personalizada `spark2_5`; la model card advierte de revisar el código personalizado antes de cargarlo.
- La licencia Apache-2.0 exige conservar los avisos de copyright y la atribución al redistribuir; el uso comercial está permitido bajo esa licencia, pero el usuario debe cumplir también con las leyes aplicables y no usar el modelo para actividades ilícitas o dañinas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma, ni sobre el impacto cuantitativo de la cuantización Q8_0 en la calidad.
- Los archivos se proporcionan "AS IS", sin garantías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guía original (README de la variante anterior): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivos fuente (commit 7125465a): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/pt.md
- Archivo GGUF: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q8_0.gguf
