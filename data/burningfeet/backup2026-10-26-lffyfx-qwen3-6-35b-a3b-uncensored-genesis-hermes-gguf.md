# burningfeet/backup2026-10-26-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF

## Resumen

El modelo identificado como `burningfeet/backup2026-10-26-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF` es una cuantización en formato GGUF publicada por el usuario burningfeet sobre el modelo base `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, a su vez derivado de la familia Qwen3.6 con arquitectura Mixture-of-Experts (MoE). Con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B), está diseñado para ofrecer un equilibrio entre capacidad de razonamiento y coste de inferencia, permitiendo su despliegue en hardware más modesto que un modelo denso equivalente.

La ficha se centra en un modelo con capacidades multimodales (pipeline image-text-to-text), orientado a conversación, agentes y function calling, con un ajuste "uncensored" que reduce las restricciones de rechazo de contenido del modelo original. El repositorio incluye cuantizaciones GGUF generadas con imatrix, pensadas para su uso en llama.cpp y entornos compatibles con endpoints, y está etiquetado como compatible con Hermes y con el dataset `NousResearch/hermes-function-calling-v1`.

Es relevante ahora porque combina tres tendencias actuales: arquitecturas MoE eficientes, ajustes orientados a agentes con tool calling y distribuciones cuantizadas para ejecución local. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (generado con imatrix); niveles concretos no disponibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El pipeline image-text-to-text indica que el modelo incorpora capacidad de visión, por lo que acepta entradas de imagen y texto. El modelo base es `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, un ajuste "uncensored" sobre la familia Qwen3.6.

El repositorio se distribuye como cuantización GGUF con imatrix, una técnica que usa una matriz de importancia para preservar mejor la calidad en cuantizaciones de baja precisión. Las etiquetas mencionan el dataset `NousResearch/hermes-function-calling-v1`, lo que sugiere un ajuste orientado a function calling y uso conversacional y agéntico. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite describir imágenes, responder preguntas sobre ellas y tareas de comprensión visual.
- Soporte de tool calling y function calling, reforzado por el ajuste con el dataset de Hermes.
- Capacidades agénticas y razonamiento multi-paso, indicadas por las etiquetas "agentic" y "hermes".
- Multilingüe, con soporte declarado de inglés, chino y otros idiomas.
- Ajuste "uncensored", que reduce los rechazos de contenido del modelo original.
- Compatibilidad con endpoints y despliegue en entornos GGUF.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno y usar function calling para consultar sistemas de ticketing o bases de conocimiento, con la ventaja de su bajo número de parámetros activos para reducir latencia.
- Asistente multimodal en aplicaciones de soporte: al aceptar imágenes, puede procesar capturas de pantalla o fotos enviadas por el usuario y responder con instrucciones contextualizadas.
- Agentes autónomos con herramientas: su ajuste en function calling permite integrarlo en pipelines donde el modelo decide qué herramienta invocar, encadenar pasos y sintetizar resultados.
- Generación de código asistida en entornos locales: la cuantización GGUF permite ejecutarlo en estaciones de trabajo con llama.cpp, integrándolo en editores o scripts de CI/CD para tareas de revisión y generación.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o capturas, combinando comprensión visual y generación de texto estructurado.
- Prototipado rápido de chatbots sin restricciones de contenido: útil en investigación sobre seguridad y alineación, donde se necesita un modelo que no rechace sistemáticamente ciertos temas para estudiar comportamiento.
- Despliegue en hardware de consumo: al ser MoE con pocos parámetros activos y estar cuantizado, puede ejecutarse en GPUs de gama alta para consumidores, facilitando demos y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 34.660 millones de parámetros totales, una cuantización de 4 bits requeriría del orden de 18-20 GB solo para los pesos, más overhead de contexto y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 4090 (24 GB) podría alojar cuantizaciones de 4 bits, y GPUs de 48 GB o más (A6000, A100 80 GB, H100) permitirían cuantizaciones mayores o mayor contexto.
- Cabe en GPU de consumo: probablemente en RTX 4090 o GPUs con 24 GB o más usando cuantizaciones de 4 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis Hermes GGUF) | 34.660.610.688 | ~3.000 millones | no disponible | apache-2.0 | GGUF, acceso restringido |
| Modelo base HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la familia Qwen3.6 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los filtros de seguridad, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino; requiere moderación adicional en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento factual y multimodal.
- No se dispone de información sobre la longitud de contexto, lo que impide garantizar conversaciones o documentos largos.
- El soporte multilingüe declarado se centra en inglés y chino; el rendimiento en castellano no está verificado.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del ajuste "uncensored" por posibles restricciones adicionales.
- Al ser una cuantización GGUF, puede haber degradación de calidad respecto al modelo original en precisión completa.
- El repositorio tiene muy pocas descargas (16) y ningún "like", lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/burningfeet/backup2026-10-26-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
