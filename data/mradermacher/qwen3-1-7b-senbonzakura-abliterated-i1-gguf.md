# mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen3-1.7B-Senbonzakura-Abliterated, publicado por el usuario mradermacher. Se trata de una derivación del modelo base Qwen3 de 1.700 millones de parámetros (familia Qwen3 de Alibaba), sobre la que el proyecto senbonzakura-ai ha aplicado una técnica de "abliteration" (eliminación selectiva de direcciones de rechazo en los pesos) y que mradermacher ha convertido posteriormente a formato GGUF con cuantización ponderada usando matrices de importancia (imatrix).

El modelo resuelve el problema de desplegar en hardware modesto una variante del Qwen3 de 1.7B con las restricciones de rechazo atenuadas, ofreciendo 24 niveles de cuantización distintos (desde IQ1_S hasta Q6_K, pasando por Q2, Q3, Q4, Q5 y formatos heredados Q4_0/Q4_1) para ajustar el compromiso entre tamaño y calidad. La relevancia ahora radica en que permite ejecutar un modelo de la familia Qwen3 en CPU o GPU de consumo mediante llama.cpp, Ollama u otros runners compatibles con GGUF.

El repositorio se creó el 25 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, con un tamaño de repositorio de 0,0 GB en los metadatos del Hub. Los datos de arquitectura, licencia e idiomas no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de la variante abliterated no disponibles) |
| Parámetros totales | 1.700 millones (metadatos del Hub: 1.034.740 tensores de pesos; cifra exacta de parámetros no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 24 variantes GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (quantize_version: 2; convert_type: hf; output_tensor_quantised: 1) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni del proceso de abliteration. Por los metadatos del repositorio se deduce que se parte de un checkpoint en formato Hugging Face (convert_type: hf) que se convierte a GGUF con cuantización versión 2 y tensores cuantizados (output_tensor_quantised: 1). Las cuantizaciones son de tipo ponderado por importancia (weighted/imatrix), lo que habitualmente mejora la fidelidad de las cuantizaciones de baja precisión respecto a cuantizaciones sin matriz de importancia, aunque la información proporcionada no detalla la metodología exacta ni el dataset usado.

El modelo de origen es Qwen3-1.7B-Senbonzakura-Abliterated, del proyecto senbonzakura-ai, que aplica abliteration sobre Qwen3-1.7B. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. No hay información sobre innovaciones técnicas específicas más allá de la cuantización imatrix.

## Capacidades

- Generación de texto en el checkpoint base Qwen3-1.7B (capacidades específicas de la variante abliterated no documentadas en la información disponible).
- Las capacidades de tool calling, razonamiento multi-paso, agentes, código y matemáticas del Qwen3 base son de conocimiento general de la familia Qwen3, pero no están confirmadas en la documentación proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial de la variante: abliteration, que reduce los mecanismos de rechazo del modelo al eliminar direcciones en el espacio de activaciones; no se documenta su impacto concreto.
- Las cuantizaciones GGUF son compatibles con los motores de inferencia estándar compatibles con este formato.

## Casos de uso

- Ejecución local en equipos de consumo: las variantes de baja cuantización (IQ2/IQ3/Q4) permiten ejecutar un modelo de 1.7B parámetros en CPU o en GPUs de gama media/baja mediante llama.cpp u Ollama.
- Análisis de restricciones y sesgos de seguridad: útil para investigar cómo la abliteration afecta a los mecanismos de rechazo en modelos de la familia Qwen3 en un tamaño reducido.
- Prototipado de aplicaciones de texto con presupuesto de memoria reducido: la disponibilidad de 24 niveles de cuantización permite ajustar la huella de memoria según el dispositivo.
- Integración en pipelines de CI/CD que requieran inferencia local de modelos pequeños para tareas auxiliares (resúmenes, extracción de información) sin dependencias de la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece desde IQ1_S hasta Q6_K, lo que permite estudiar el compromiso entre calidad y tamaño en un mismo modelo.
- Investigación de seguridad de modelos cuantizados: observar si la abliteration y la cuantización de baja precisión interactúan y cómo afectan al comportamiento del modelo.
- Fine-tuning o generación aumentada en entornos sin GPU de alta gama: las versiones Q4/Q5 permiten servir un modelo de 1.7B con requisitos de VRAM muy moderados en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 1.7B parámetros, las cuantizaciones de Q2/Q3 ocupan aproximadamente 0,5-0,8 GB, las de Q4/Q5 aproximadamente 1,0-1,2 GB y Q6_K en torno a 1,3-1,4 GB. Valores aproximados; no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: por el tamaño del modelo (1.7B) y las cuantizaciones GGUF, es esperable que quepa en GPUs consumer como GTX 1660, RTX 3060, RTX 4060, etc., aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el uso de imatrix es la metodología declarada para la cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF | 1.7B | No disponible | No disponible | GGUF | Hub de Hugging Face (mradermacher) |
| Qwen3-1.7B-Senbonzakura-Abliterated | 1.7B (base del repositorio) | No disponible | No disponible | Hugging Face (según convert_type) | Hub de Hugging Face (senbonzakura-ai) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de alternativas verificadas de la misma categoría.

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; no se documenta el alcance de este efecto.
- La licencia no está indicada en los metadatos, por lo que no se puede confirmar el uso comercial del modelo ni la compatibilidad con la licencia del Qwen3 base.
- El tamaño del repositorio según el Hub es 0,0 GB, lo que puede indicar que los archivos GGUF no están presentes o son de tamaño muy reducido, o que los metadatos no se han actualizado; conviene verificar los archivos reales antes de usar.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS) suelen degradar la calidad del modelo de forma notable, aunque no hay datos específicos para este modelo.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de 1.7B parámetros tienen una capacidad limitada en tareas complejas de razonamiento.
- No se dispone de información sobre el contexto máximo soportado, los idiomas cubiertos ni los sesgos conocidos.
- La fecha de creación del repositorio (2026-12-25) y el contador de 0 descargas indican que es un recurso muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
