# c4tdr0ut/Sekhmet-1-SFT

## Resumen

Sekhmet-1-SFT es un ajuste fino supervisado (SFT, *supervised fine-tuning*) del modelo Mistral-Small-3.2-24B-Instruct-2506 en su variante solo texto, publicado por el usuario c4tdr0ut en Hugging Face. Se trata de un modelo de generación de texto de 23.572 millones de parámetros (23,57 B) con licencia Apache 2.0, orientado a conversación y disponible en formato safetensors compatible con transformers y text-generation-inference.

El modelo hereda la arquitectura transformer densa de la familia Mistral Small 3.2, aunque la model card no detalla los hiperparámetros del entrenamiento, el volumen de datos utilizado ni la composición del dataset de ajuste. El autor indica únicamente que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que sugiere un flujo de trabajo de fine-tuning eficiente en memoria.

Su relevancia es limitada por el momento: el repositorio no registra descargas ni interacciones, no incluye resultados de evaluación y la documentación es mínima. Resulta útil como punto de partida para quien quiera reproducir o continuar el ajuste sobre la base Mistral Small 3.2 solo texto, pero no debe considerarse un modelo validado para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Small 3.2) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only, una variante solo texto de Mistral Small 3.2 con 23,57 B de parámetros en un transformer denso. La model card no especifica número de capas, dimensión de atención, tipo de atención (estándar o con ventana deslizante), ni la longitud de contexto efectiva, por lo que estos datos deben consultarse en la ficha del modelo base.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre dicha base, realizado con Unsloth y TRL según el autor. No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni hiperparámetros como tasa de aprendizaje, rango LoRA o número de épocas. Tampoco se indica si el resultado se fusionó en los pesos completos o si se distribuye como adaptador; el tamaño del repositorio (47,2 GB) y los pesos safetensors de 23,57 B apuntan a un modelo completo fusionado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste instructivo del modelo base.
- Razonamiento de propósito general y respuesta a instrucciones, sujeto a la calidad del dataset SFT no documentado.
- Generación de código y matemáticas: capacidad presumible por herencia del modelo base, sin evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no confirmado en la model card; depende de si el ajuste SFT preservó el formato de herramientas del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la base es explícitamente solo texto.

## Casos de uso

- Experimentación con fine-tuning sobre Mistral Small 3.2: sirve como referencia de un pipeline SFT reproducible con Unsloth y TRL para equipos que quieran adaptar la base solo texto a un dominio concreto.
- Generación de texto conversacional en inglés para prototipos: adecuado para validar interfaces de chat antes de invertir en un modelo evaluado, dado su formato instructivo heredado.
- Base para ajustes adicionales con DPO o RLHF: al estar publicado con licencia Apache 2.0 y pesos completos, puede reutilizarse como punto de partida en pipelines de alineamiento.
- Evaluación comparativa de técnicas de fine-tuning: útil en investigación para medir el impacto de un SFT ligero frente al modelo base en tareas controladas.
- Generación de documentación técnica en inglés: el modelo puede redactar textos descriptivos, aunque requiere revisión humana por la ausencia de benchmarks.
- Docencia y formación: ejemplo práctico de publicación de un modelo ajustado en Hugging Face con metadatos, licencia y trazabilidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 47 GB solo para pesos, más caché KV y activaciones; requiere al menos 2 GPU de 48 GB o una de 80 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 24-26 GB, viable en una RTX 4090 (24 GB) con margen ajustado o en A6000.
- VRAM estimada en cuantización de 4 bits: aproximadamente 13-15 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o más.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16; L40S o A6000 para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta oficial del repo), vLLM; llama.cpp y Ollama requerirían convertir los pesos a GGUF, no publicados.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sekhmet-1-SFT | 23,57 B | no disponible | Apache 2.0 | Hugging Face, sin descargas | SFT no evaluado sobre Mistral Small 3.2 solo texto |
| Mistral Small 3.2 24B Instruct (original) | ~24 B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial con evaluación publicada por Mistral |
| Gemma 3 27B Instruct | ~27 B | no disponible en esta ficha | Gemma License | Hugging Face | Alternativa densa de tamaño similar con restricciones de licencia |
| Qwen 2.5 32B Instruct | ~32 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Mayor tamaño y ecosistema amplio de cuantizaciones |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, pruebas de regresión ni comparación con el modelo base, por lo que se desconoce si el SFT mejora o degrada las capacidades originales.
- Riesgo de olvido catastrófico: un SFT no documentado puede haber reducido el rendimiento en código, matemáticas o tool calling respecto a la base.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: la longitud de contexto efectiva no se confirma en la model card; debe verificarse en el modelo base antes de usarlo con documentos largos.
- Alucinación: sin datos de alineamiento posteriores al SFT, el riesgo de respuestas inventadas es el propio de un modelo instructivo sin validación.
- Sesgos: no se documenta ninguna mitigación de sesgos ni composición del dataset de ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que los datos de SFT no introduzcan restricciones adicionales no declaradas.
- Producción: no recomendado como modelo principal sin una batería de evaluaciones propia; el repositorio no tiene descargas ni validación de la comunidad.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene comprobar la integridad de los pesos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1-SFT
- Modelo base: https://huggingface.co/anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Documentación de text-generation-inference: https://github.com/huggingface/text-generation-inference
