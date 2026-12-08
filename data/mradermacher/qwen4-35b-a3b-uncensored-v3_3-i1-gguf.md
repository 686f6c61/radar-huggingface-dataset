# mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF

## Resumen

Este repositorio contiene una colección de cuantizaciones GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, generadas por mradermacher mediante cuantización ponderada con matriz de importancia (imatrix). El modelo base es una variante "uncensored" de la familia Qwen4, con arquitectura de mezcla de expertos (MoE) y 35.000 millones de parámetros totales según la nomenclatura del nombre, aunque el recuento real de tensores safetensors asciende a 56.376.690.560 parámetros, una discrepancia que conviene tener en cuenta al planificar el despliegue.

El interés de este repositorio es práctico: ofrece el modelo en múltiples niveles de cuantización (desde IQ1_S hasta Q6_K) para facilitar su ejecución en hardware de consumo mediante llama.cpp y derivados. La cuantización con imatrix preserva mejor la calidad en los niveles bajos que la cuantización estándar, lo que resulta relevante para un modelo de este tamaño.

No obstante, la información disponible es muy limitada: no se especifican licencia, idiomas, contexto ni datos de entrenamiento en la información proporcionada, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según nomenclatura A3B del nombre; detalles no disponibles |
| Parámetros totales | 56.376.690.560 (según tensores safetensors); 35B según nombre del modelo |
| Parámetros activos | 3B (según nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) según la nomenclatura "35B-A3B" del nombre, que indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token. El recuento real de parámetros en safetensors (56.376.690.560) no coincide con esa cifra, por lo que la nomenclatura del nombre podría referirse a una variante o a una convención distinta; no hay información en la model card que aclare esta discrepancia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "Uncensored" sugiere que el modelo base ha sido modificado para eliminar o reducir los filtros de rechazo, pero no se documenta el método. La cuantización se realizó con imatrix ponderada, lo que mejora la fidelidad de los pesos en niveles bajos de bits.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del repositorio.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Ausencia de filtros de rechazo (variante "uncensored"), lo que permite respuestas sin las restricciones típicas del modelo alineado.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un MoE sin filtros de rechazo, comparando sus respuestas con las de la versión alineada en tareas sensibles.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido que los modelos alineados suelen rechazar, aprovechando la variante uncensored.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un MoE de gran tamaño en GPUs con 8-16 GB de VRAM mediante llama.cpp, sacrificando calidad a cambio de viabilidad.
- Experimentación con cuantización imatrix: el repositorio sirve como caso de estudio para evaluar la degradación de calidad entre niveles de cuantización en un modelo MoE.
- Procesamiento por lotes en local: con cuantizaciones Q4_K_M o Q5_K_M y llama.cpp se puede montar un servicio de generación de texto en una estación de trabajo sin depender de la nube.
- Evaluación comparativa de MoE: útil para comparar el rendimiento de un MoE disperso frente a modelos densos de tamaño similar en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Las variantes IQ1/IQ2 podrían situarse en torno a 10-15 GB; Q4_K_M en torno a 20-25 GB; Q6_K por encima de 30 GB. Estas cifras son estimaciones a partir del tamaño del repo (89,3 GB para todas las cuantizaciones) y del recuento de parámetros, no datos confirmados.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K), A100 40/80 GB, H100 o RTX 4090 (24 GB) con offloading parcial. Para cuantizaciones bajas (IQ2, IQ3), RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- ¿Cabe en GPU de consumo? Sí, en las cuantizaciones IQ1 a Q4 con GPUs de 12-24 GB, posiblemente con offloading parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de llama.cpp. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput debería ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3 (este) | 56,4B reales / 35B-A3B nominal | no disponible | no disponible | GGUF |
| Modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3 | 35B-A3B nominal | no disponible | no disponible | safetensors |
| Otros MoE de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido. Verificar antes de cualquier despliegue en producción.
- El modelo es una variante "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o potencialmente dañino. Requiere moderación externa en cualquier aplicación orientada al público.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Discrepancia entre el nombre (35B) y el recuento real de parámetros (56,4B): planificar el hardware según el recuento real, no según el nombre.
- No se especifican idiomas soportados; el rendimiento en castellano es desconocido.
- Longitud de contexto no documentada; asumir valores conservadores hasta verificarla.
- Repositorio sin descargas ni interacciones: no hay evidencia comunitaria de calidad o estabilidad.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; usar solo si el hardware es muy limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
