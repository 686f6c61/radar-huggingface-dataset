# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-lora

## Resumen

Sundance-26B-A4B-it-qat-DPO-lora es un adaptador LoRA (PEFT) publicado por el usuario alphawolfdev sobre el modelo base alphawolfdev/Sundance-26B-A4B-it-qat, una variante de la arquitectura Gemma4ForConditionalGeneration con 26B de parámetros totales y 4B activos (MoE). El adaptador se entrenó con QLoRA de 4 bits (NF4 con cómputo en bfloat16) y está orientado a conversación y generación de texto, con las etiquetas "heretic", "uncensored" y "DPO" que sugieren un ajuste orientado a reducir restricciones de contenido y alinear respuestas mediante preferencias.

El repositorio contiene únicamente los pesos del adaptador (adapter_model.safetensors y adapter_config.json, unos 0,1 GB), no el modelo completo. Se puede aplicar dinámicamente sobre el modelo base en formato PEFT/Safetensors con transformers y peft, o como adaptador LoRA GGUF sobre cuantizaciones GGUF del modelo base mediante llama.cpp. Es relevante porque demuestra el flujo de trabajo de ajuste fino eficiente en parámetros (QLoRA) sobre un modelo MoE grande, permitiendo personalizar el comportamiento sin reentrenar los 26B de parámetros.

No se dispone de información sobre licencia, idiomas soportados ni resultados de evaluación en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Gemma4ForConditionalGeneration) |
| Parametros totales | 26B en el modelo base; adaptador LoRA con rango r=16 (tamaño de repo 0,1 GB) |
| Parametros activos | 4B (A4B, modelo base MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (entrenamiento, incluidos expertos MoE 3D); el adaptador se distribuye en safetensors y GGUF LoRA |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PEFT/Safetensors (adapter_model.safetensors, adapter_config.json) y adaptador LoRA GGUF |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base de arquitectura Gemma4ForConditionalGeneration con diseño MoE de 26B parámetros totales y 4B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El ajuste se realizó con QLoRA: cuantización 4-bit NF4 con cómputo en bfloat16, aplicada también a los expertos MoE (tensores 3D), con rango LoRA r=16 y lora_alpha=16.

Los hiperparámetros documentados indican una longitud máxima de secuencia de 2048 tokens y 2 épocas de entrenamiento. El número de conversaciones de entrenamiento y la pérdida final figuran como "N/A". La etiqueta "DPO" sugiere una fase de optimización por preferencias directas, aunque la model card no detalla el dataset, el proceso de alineación ni si hubo RLHF adicional. El modelo base lleva las etiquetas "qat" (quantization-aware training) y "heretic/uncensored", indicando que el ajuste persigue reducir los filtros de contenido del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Ajuste de estilo y comportamiento mediante adaptador LoRA aplicable en tiempo de inferencia.
- Reducción de restricciones de contenido ("uncensored", "heretic"), orientada a respuestas menos filtradas.
- Aplicación dinámica sobre cuantizaciones GGUF mediante --lora en llama.cpp.
- Integración con el ecosistema transformers y peft mediante PeftModel.
- Capacidades multimodales potenciales heredadas de Gemma4ForConditionalGeneration (no confirmadas en la documentación).
- Soporte de tool calling, agentes, razonamiento extendido o visión: no disponible en la información proporcionada.

## Casos de uso

- Personalización de un modelo base MoE sin reentrenarlo: aplicar el adaptador sobre Sundance-26B-A4B-it-qat permite modificar el estilo conversacional con solo 0,1 GB adicionales, útil cuando no se dispone de recursos para un fine-tuning completo de 26B.
- Despliegue en local con llama.cpp: cargar una cuantización GGUF Q4_K_M del modelo base y aplicar el LoRA con --lora en tiempo de ejecución, adecuado para entornos con GPU de consumo y flujos de generación de historias o texto creativo.
- Investigación sobre alineación y desbloqueo de contenido: comparar el comportamiento del modelo base frente al adaptador permite estudiar el efecto de QLoRA y DPO sobre los filtros de seguridad.
- Generación creativa y narrativa: el ejemplo de la model card ("Write an evocative story...") apunta a un uso de escritura creativa con menos restricciones temáticas.
- Prototipado rápido de asistentes conversacionales: el adaptador se integra en pocas líneas con transformers y peft, lo que facilita experimentar con variantes de comportamiento antes de fijar una versión.
- Evaluación de técnicas QLoRA en arquitecturas MoE: el entrenamiento con expertos 3D cuantizados a NF4 sirve como referencia práctica para reproducir el pipeline en otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización del modelo base. En bfloat16, un modelo de 26B requiere aproximadamente 52 GB de VRAM; en cuantización 4-bit (Q4_K_M) se reduce a unos 14-16 GB, más el pequeño overhead del adaptador LoRA (0,1 GB).
- GPU recomendadas: A100 80 GB o H100 para bfloat16 completo; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones 4-bit u 8-bit.
- Cabe en GPU de consumo: sí, en cuantización 4-bit cabe en RTX 4090, RTX 3090 y potencialmente en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (con --lora para el adaptador GGUF), transformers + peft (PEFT/Safetensors), vLLM y TGI si se fusiona el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 4B parámetros activos, el coste por token es inferior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible; la comparación con alternativas de la misma categoría (adaptadores LoRA sobre modelos MoE de ~26B) requeriría benchmarks que no constan.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste "uncensored" puede aumentar la probabilidad de respuestas no verificadas o inapropiadas.
- Las etiquetas "heretic" y "uncensored" implican una reducción deliberada de filtros de seguridad, lo que puede producir contenido sensible o inadecuado en entornos productivos.
- Longitud de contexto de entrenamiento limitada a 2048 tokens; el adaptador puede degradarse en secuencias más largas aunque el modelo base soporte más contexto.
- No se documentan el dataset de entrenamiento, el número de conversaciones ni la pérdida final, lo que dificulta evaluar la calidad y reproducibilidad del ajuste.
- El repositorio contiene solo el adaptador; es imprescindible descargar el modelo base alphawolfdev/Sundance-26B-A4B-it-qat para su uso.
- El adaptador requiere trust_remote_code=True en transformers, lo que implica ejecutar código del repositorio.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-lora
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
