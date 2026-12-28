# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-015

## Resumen

`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-015` es un checkpoint de ajuste fino denso de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario hyu-nlp-eva5. Se trata de una ejecución de investigación dentro de la línea "RaR-Medicine" con rúbricas online (*online rubrics*), generada con el framework veRL y correspondiente al paso 15 de entrenamiento del run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El repositorio incluye en la raíz un modelo en BF16 listo para inferencia y una carpeta `original_checkpoint/` con los ficheros originales de veRL (solo parámetros).

El modelo hereda la arquitectura del Qwen3-4B Instruct (familia Qwen3, transformer denso, aproximadamente 4.000 millones de parámetros y 262 144 tokens de contexto en su versión base, según documentación pública de Qwen), pero el repositorio no aporta detalles propios sobre datos de entrenamiento, composición del dataset de rúbricas ni resultados de evaluación. Su relevancia es acotada: se trata de un artefacto de investigación sin descargas ni likes en el momento de la ficha, con valor principalmente para reproducir o auditar experimentos de RL/ajuste con rúbricas en dominio médico.

Al estar construido sobre Qwen3-4B-Instruct, es un modelo de texto conversacional multilingüe con licencia Apache 2.0 y pesos en safetensors, apto para despliegue con transformers, TGI y herramientas compatibles con GGUF tras conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aprox. 4,0 B) |
| Parametros activos | N/A (modelo denso) |
| Longitud de contexto | no disponible en el repo; la base Qwen3-4B-Instruct-2507 soporta 262 144 tokens según documentación de Qwen |
| Tipos de cuantizacion | Pesos publicados en BF16; cuantizaciones GGUF/AWQ/GPTQ no disponibles en el repo |
| Idiomas soportados | no disponibles (Qwen3-Instruct soporta 119 idiomas según documentación de Qwen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en la raíz; `original_checkpoint/` con ficheros de veRL) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros con atención a escala completa, tokenizador BPE de Qwen y ventana de contexto nativa muy amplia. Esta variante concreta no modifica la arquitectura: es un ajuste fino del modelo base (base_model:finetune) realizado dentro de un pipeline veRL, presumiblemente con aprendizaje por refuerzo basado en rúbricas online en el dominio médico ("online rubrics medicine").

La model card indica solo el nombre del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) y que el checkpoint corresponde al paso 15, sin detallar número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros. La carpeta `original_checkpoint/` conserva los ficheros nativos de veRL (solo parámetros), lo que permite reanudar o auditar el entrenamiento. No hay innovaciones técnicas adicionales documentadas.

## Capacidades

- Generación de texto conversacional en formato instruct, heredadas de Qwen3-4B-Instruct-2507.
- Razonamiento de varios pasos y matemáticas, con modo *thinking* opcional del modelo base (si se usan las etiquetas think del formato de chat de Qwen3).
- Generación de código y soporte de tool calling / function calling según el formato Qwen3-Instruct.
- Capacidad multilingüe amplia (119 idiomas en la documentación de Qwen3; no verificada en este checkpoint).
- Orientación específica al dominio médico derivada del ajuste, aunque los datos de evaluación no se publican.
- Sin vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Investigación en RL con rúbricas médicas: reproducir o continuar el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` desde el paso 15 usando los ficheros de `original_checkpoint/`.
- Análisis comparativo de ajustes dense frente a MoE en veRL: usar este checkpoint como referencia de 4B denso con el mismo pipeline.
- Evaluación de calidad de respuestas médicas a corto contexto: generar borradores de resúmenes o explicaciones clínicas con el formato instruct heredado de Qwen3.
- Prototipado de asistentes conversacionales de temática sanitaria en entornos de laboratorio, aprovechando la ventana larga del modelo base.
- Pruebas de tool calling en pipelines de validación clínica (por ejemplo, consulta de diccionarios de fármacos y códigos CIE) sin salir del entorno de investigación.
- Generación de datos sintéticos para iteraciones posteriores de entrenamiento con rúbricas online.
- Auditoría de sesgos y cumplimiento: comprobar cómo un ajuste muy específico (paso 15) puede degradar capacidades generales y compararlo con el Qwen3-4B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: unos 8 a 9 GB de VRAM solo para pesos, más 2 a 4 GB adicionales para el contexto según la longitud (en ventanas largas, la KV cache puede superar 10 GB).
- Cuantización opcional a 8 bits o 4 bits (no publicada en el repo): permitiría bajar a 4-5 GB y 2,5-3 GB de VRAM respectivamente.
- GPUs recomendadas: RTX 3090/4090 (24 GB) cómodas en BF16 para contexto moderado; A10G/L4 (24 GB) válidas; H100/L40S/A100 para contextos muy largos o batching.
- Cabe en GPU de consumo: sí, en RTX 4080/4090 y en RTX 4070 Ti (12 GB) con cuantización.
- Despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (RaR-Medicine step 15) | 4,0 B denso | 262k (base) | Apache 2.0 | Ajuste médico con rúbricas, solo investigación |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0 B denso | 262k | Apache 2.0 | Modelo base generalista, benchmarks públicos |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0 B denso | 262k | Apache 2.0 | Variante con razonamiento explícito |
| Gemma-2-2B-it / Gemma-3-4B-it | 2-4 B denso | 8k / 128k | Gemma terms | Alternativas de tamaño similar, licencia más restrictiva |

## Limitaciones y advertencias

- El autor indica explícitamente "Research use only" en la model card, lo que restringe el uso en producción aunque la licencia de pesos sea Apache 2.0.
- Es un checkpoint intermedio (step 15) de un run de RL con rúbricas; no hay garantía de convergencia ni de calidad clínica.
- Los datos de dominio médico pueden introducir sesgos y errores clínicos: nunca debe usarse como fuente de decisiones sanitarias reales.
- Riesgo de alucinación alto en preguntas médicas específicas, agravado por la falta de benchmarks.
- No se documentan idiomas soportados ni contexto efectivo tras el ajuste.
- El repositorio pesa 25,7 GB (incluye `original_checkpoint/`), por lo que la descarga completa no es triviable.
- No hay descargas ni validaciones externas: el modelo no ha sido evaluado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-015
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de Qwen3 (familia): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: no se incluye enlace en la información proporcionada.
