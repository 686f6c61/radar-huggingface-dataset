# mradermacher/ThoxPhi-3.8B-i1-GGUF

## Resumen

ThoxPhi-3.8B-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo ThoxPhi-3.8B, generado por el usuario mradermacher (conocido en el ecosistema por publicar cuantizaciones listas para llama.cpp de modelos de terceros). El modelo base, ThoxPhi-3.8B, procede del autor Thox-ai y se presenta como un modelo de aproximadamente 3.800 millones de parámetros según su denominación, aunque los metadatos del Hub reportan 1.115.776 parámetros de pesos, dato inconsistente con el nombre.

La relevancia de este repositorio radica en que ofrece versiones cuantizadas de 1 a 6 bits (imatrix y weighted) para ejecución local en hardware de consumo, siguiendo la nomenclatura estándar de cuantizaciones de llama.cpp (Q2_K, IQ2_XXS, Q4_K_M, Q6_K, entre otras). La información disponible es muy limitada: no hay model card descriptiva, ni datos de arquitectura, entrenamiento, licencia o benchmarks publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.800 millones según el nombre del modelo; los metadatos del Hub reportan 1.115.776 (dato inconsistente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base ThoxPhi-3.8B en los datos disponibles. El nombre sugiere una posible relación con la familia Phi de Microsoft (por el sufijo "Phi-3" y el tamaño de 3.8B), pero no hay confirmación en la información proporcionada, por lo que no puede afirmarse.

Respecto al proceso de cuantización, la model card indica que se trata de cuantizaciones "weighted/imatrix" generadas con `convert_type: hf` y `quantize_version: 2`, lo que implica el uso de matrices de importancia (imatrix) para preservar la calidad en cuantizaciones de baja precisión. No hay datos sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO) del modelo original.

## Capacidades

- Generación de texto: capacidad esperable en cualquier modelo de lenguaje, aunque no hay documentación específica.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en equipos de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten desplegar un modelo de ~3.8B en GPUs con 4-8 GB de VRAM o en CPU mediante llama.cpp, útil para prototipado offline sin conexión a APIs.
- Integración en aplicaciones de escritorio: al distribuirse en GGUF, puede embeberse en herramientas como Ollama, LM Studio o KoboldCpp para asistentes locales de texto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de 20 variantes (desde IQ1_S hasta Q6_K), lo que permite medir el impacto de la precisión en la calidad de salida para un mismo modelo base.
- Investigación sobre cuantización con imatrix: útil para estudiar cómo las matrices de importancia afectan a modelos pequeños en rangos de 1-3 bits.
- Pruebas de pipelines de inferencia en CI: al ser un artefacto pequeño en formato GGUF, puede usarse para validar integraciones con llama.cpp o servidores compatibles antes de pasar a modelos mayores.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse localmente, evita el envío de datos a servicios en la nube, aunque la calidad real del modelo base no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~3.8B en GGUF, las cuantizaciones Q4_K_M ocupan aproximadamente 2,2-2,5 GB; Q6_K en torno a 3,2 GB; las variantes IQ2/IQ3 entre 1,2 y 1,8 GB. Estas cifras son estimaciones basadas en el tamaño nominal, no en datos del repositorio.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q6; GPUs de gama alta (A100, H100, RTX 4090) no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, e incluso en GPUs de 4 GB con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui y servidores compatibles con GGUF (llama-cpp-python, llama-server). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ThoxPhi-3.8B, por lo que no es posible una comparativa rigurosa. Como referencia de categoría (modelos de ~3-4B en GGUF):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxPhi-3.8B-i1-GGUF | ~3.8B (según nombre) | no disponible | no disponible | Hugging Face |
| Phi-3-mini-4k-instruct (Microsoft) | 3.8B | 4.096 tokens | MIT | Hugging Face, ampliamente soportado |
| Llama 3.2 3B Instruct (Meta) | 3.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama, llama.cpp |
| Qwen2.5-3B Instruct (Alibaba) | 3.1B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama, llama.cpp |

La comparativa con estos modelos solo es válida a nivel de tamaño y formato de despliegue; no hay datos de calidad para ThoxPhi-3.8B.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card descriptiva, ni datos de arquitectura, entrenamiento, licencia o idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no puede determinarse si el uso comercial está permitido; debe consultarse el repositorio del modelo base (Thox-ai/ThoxPhi-3.8B) antes de cualquier despliegue.
- Inconsistencia en el número de parámetros: el nombre indica 3.8B pero los metadatos del Hub reportan 1.115.776, lo que sugiere un posible error de registro o un modelo mucho más pequeño de lo anunciado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni documentación no puede estimarse.
- Sesgos conocidos: no disponibles.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS): degradan notablemente la calidad en modelos pequeños; se recomienda Q4_K_M o superior para uso real.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de uso o validación.
- El modelo base podría no estar mantenido o ser un experimento personal; verificar el repositorio de origen antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxPhi-3.8B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
