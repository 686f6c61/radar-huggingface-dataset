# mradermacher/StreamAPD-9B-GGUF

## Resumen

StreamAPD-9B-GGUF es una conversión a formato GGUF del modelo StreamAPD-9B, publicada por el usuario mradermacher, especializado en generar cuantizaciones estáticas de modelos para su uso con llama.cpp y herramientas compatibles. El modelo base fue publicado por el usuario Alexislhb. La nomenclatura "9B" sugiere un modelo de aproximadamente 9 mil millones de parámetros, aunque el dato real de safetensors reportado en el repositorio es de 456.010.480 parámetros, una discrepancia significativa que no puede resolverse con la información disponible y que conviene tener en cuenta antes de planificar su despliegue.

El repositorio contiene únicamente archivos cuantizados en formato GGUF (sin pesos originales en safetensors), con un tamaño total de 1,5 GB, lo que es coherente con un modelo de tamaño reducido más que con uno de 9B. No se dispone de información sobre la arquitectura del modelo base, los datos de entrenamiento, la licencia ni los idiomas soportados.

La relevancia de esta ficha es limitada: se trata de una conversión de un modelo del que no hay model card sustantiva ni documentación técnica, sin descargas ni interacciones registradas en el momento de la consulta. Se documenta lo que puede verificarse y se marcan explícitamente los vacíos de información.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 456.010.480 (según safetensors reportado); la nomenclatura del nombre indica "9B" (discrepancia no resuelta) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); no se incluyen safetensors en este repositorio |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base StreamAPD-9B. La model card del repositorio de cuantización no incluye descripción arquitectónica, número de tokens de entrenamiento, composición del dataset ni detalles sobre fases de alineación (RLHF, DPO u otras). Los metadatos del proceso de cuantización indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que la conversión se realizó desde pesos en formato Hugging Face mediante la herramienta de cuantización de mradermacher.

La única información técnica verificable es la lista de cuantizaciones generadas (desde x-f16 hasta Q2_K, incluyendo IQ4_XS) y el tamaño del repositorio (1,5 GB). Este tamaño, junto con el recuento de parámetros de safetensors (456 millones), apunta a un modelo mucho menor que los 9B que sugiere el nombre, pero no es posible confirmar la arquitectura subyacente ni las innovaciones técnicas del modelo base sin acceso a su model card original.

## Capacidades

- No se dispone de información documentada sobre las capacidades del modelo en la información proporcionada.
- No hay confirmación de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay confirmación de capacidades multilingües ni de modos especiales (thinking mode, visión, audio).
- No hay confirmación de capacidades de generación de código, matemáticas o razonamiento.
- La única capacidad implícita es la inferencia de texto en formato GGUF mediante llama.cpp y herramientas compatibles, derivada del propio formato de los pesos.

## Casos de uso

Dado que no se dispone de documentación sobre capacidades, contexto ni licencia, los casos de uso solo pueden plantearse de forma condicional y genérica para un modelo GGUF de este tamaño:

- Inferencia local en CPU o GPU de gama baja: el formato GGUF y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo con llama.cpp en equipos sin GPU dedicada, siempre que el recuento real de parámetros sea el de 456 millones.
- Prototipado rápido de pipelines de generación de texto: la disponibilidad de múltiples niveles de cuantización permite ajustar el equilibrio entre calidad y consumo de memoria en entornos de desarrollo.
- Despliegue en dispositivos con memoria limitada: las cuantizaciones Q2_K y Q3_K reducen el peso del modelo para entornos embebidos, a costa de una pérdida de calidad no cuantificada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir el impacto de la cuantización en la calidad de salida para este modelo concreto.
- Integración en Ollama o llama.cpp como backend de pruebas: el formato GGUF es directamente compatible con estas herramientas.
- Filtrado o clasificación de texto simple: si el modelo base está afinado para ello (no confirmado), las cuantizaciones de mayor calidad (Q6_K, Q8_0) permitirían su uso en tareas de clasificación ligera.

No se recomienda su uso en producción sin antes verificar la licencia, el recuento real de parámetros y las capacidades del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Si el recuento real es de 456 millones de parámetros, las cuantizaciones Q4_K_M ocuparían del orden de 0,3–0,5 GB, y la x-f16 en torno a 0,9–1 GB. Si el modelo fuese realmente de 9B, las cifras serían aproximadamente 20 veces mayores (Q4_K_M en torno a 5–6 GB, x-f16 en torno a 18 GB).
- GPU recomendadas: no disponible. Para un modelo de 456M, cualquier GPU consumer con 2 GB o más sería suficiente; para un modelo de 9B, se requeriría una RTX 3060 de 12 GB o superior para cuantizaciones Q4/Q5.
- Cabida en GPU consumer: probablemente sí en ambos escenarios, pero la incertidumbre sobre el tamaño real impide confirmarlo.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). No se ha confirmado compatibilidad con vLLM o TGI, que requieren pesos en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables de la misma categoría (mismo tamaño o misma tarea) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre ("9B") y el recuento de parámetros de safetensors (456 millones): debe verificarse el tamaño real antes de cualquier despliegue.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Idiomas soportados no documentados: riesgo de rendimiento deficiente fuera del idioma de entrenamiento, que se desconoce.
- Sin model card sustantiva ni documentación de arquitectura, entrenamiento o alineación: no hay base para evaluar sesgos, alucinación o robustez.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad.
- Sin descargas ni interacciones registradas: no hay señal de validación por parte de la comunidad.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; no se ha medido esa degradación.
- El repositorio contiene solo GGUF, no los pesos originales; para reproducir o reentrenar hay que acudir al modelo base.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/StreamAPD-9B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-9B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
