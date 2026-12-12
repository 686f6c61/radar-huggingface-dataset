# mradermacher/IteraCoder-9B-Adaptive-i1-GGUF

## Resumen

IteraCoder-9B-Adaptive-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo IteraCoder-9B-Adaptive, publicada por mradermacher, un perfil conocido en Hugging Face por producir versiones cuantizadas de modelos abiertos con metodología imatrix. El modelo base lo desarrolla IteraCompute y está orientado a tareas conversacionales y de generación de código, con aproximadamente 9.200 millones de parámetros según los pesos safetensors del repositorio.

La relevancia de esta ficha es práctica: permite ejecutar en local un modelo de 9B en formatos GGUF con distintos niveles de compresión, desde Q2_K hasta Q6_K, pasando por variantes IQ (IQ1_S, IQ2_XXS, IQ3_M, IQ4_XS, entre otras). El repositorio ocupa 84,6 GB e incluye pesos cuantizados con calibración imatrix, lo que suele mejorar la calidad en cuantizaciones agresivas respecto a las cuantizaciones estándar.

No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, arquitectura detallada, datos de entrenamiento ni benchmarks. Esta ficha refleja únicamente lo verificable a partir de los metadatos y la model card del repositorio, marcando como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IteraCoder-9B-Adaptive; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base IteraCoder-9B-Adaptive. Por el nombre y el tamaño (9,2B parámetros), se trata presumiblemente de un transformer decoder-only, pero no hay confirmación en la información proporcionada. Tampoco se detallan datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado las cuantizaciones GGUF con calibración imatrix y pesos ponderados (weighted/imatrix), usando la herramienta de conversión de llama.cpp (convert_type: hf, quantize_version: 2). Esto implica que los tensores se han cuantizado con una matriz de importancia derivada de datos de calibración, lo que habitualmente reduce la pérdida de calidad en niveles bajos de bits frente a la cuantización uniforme.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno.
- Generación de código: el nombre IteraCoder sugiere especialización en programación, aunque no se detalla el alcance ni los lenguajes cubiertos.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el repositorio puede servirse a través de la infraestructura de endpoints de Hugging Face.
- Ejecución local mediante GGUF: compatible con llama.cpp, Ollama y otras herramientas que consumen el formato GGUF.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo para autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, usando las cuantizaciones Q4_K_M o Q5_K_M como equilibrio entre calidad y tamaño.
- Chat conversacional autoalojado: gracias a la etiqueta conversacional y a su tamaño de 9B, puede servir como backend de un chatbot interno en una pyme, ejecutado en una GPU de consumo con la cuantización Q4_K_S.
- Prototipado en portátiles con poca VRAM: las variantes IQ2_XXS, IQ2_XS o Q2_K permiten probar el modelo en equipos con 8-12 GB de memoria, aunque con degradación de calidad esperable.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte niveles de cuantización, lo que permite medir empíricamente la relación calidad/tamaño para el modelo base en un pipeline concreto.
- Generación de documentación técnica: con contexto suficiente (no confirmado), podría redactar docstrings y guías a partir de fragmentos de código, integrándose en un flujo de CI que genere artefactos documentales.
- Filtrado y clasificación de texto en lote: al ser un modelo de 9B ejecutable en local, es viable procesar grandes volúmenes de texto con las cuantizaciones pequeñas para tareas de etiquetado o resumen, priorizando coste sobre precisión máxima.
- Base para fine-tuning ligero: las cuantizaciones no son adecuadas para entrenamiento, pero el modelo base en safetensors (referenciado en la model card) podría servir de punto de partida para ajustes con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - Q2_K / IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 3-4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: en torno a 4-5,5 GB.
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / small-IQ4_NL: en torno a 5,5-6,5 GB.
  - Q5_K_S / Q5_K_M: en torno a 6,5-7,5 GB.
  - Q6_K: en torno a 7,5-8,5 GB.
  - Las cifras son estimaciones a partir de 9,2B parámetros y no sustituyen una medición real; añadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones medias y altas; A100 o H100 para servir el modelo base sin cuantizar o con alta concurrencia.
- Cabida en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o inferiores; las cuantizaciones Q2/IQ2 permiten incluso 6-8 GB con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF; los endpoints de Hugging Face aparecen como compatibles según las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de especificaciones de contexto y licencia que permitan una comparación rigurosa. Se indican alternativas de tamaño comparable, sin cifras comparativas verificadas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IteraCoder-9B-Adaptive (este, GGUF) | 9,2B | no disponible | no disponible | GGUF en HF |
| Qwen2.5-Coder-7B | 7,6B | 32K (ampliable) | Apache 2.0 | safetensors y GGUF |
| CodeLlama-7B | 6,7B | 16K | Llama 2 Community | safetensors y GGUF |
| DeepSeek-Coder-6.7B | 6,7B | 16K | DeepSeek License | safetensors y GGUF |

La comparación de rendimiento entre estos modelos y IteraCoder-9B-Adaptive no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base (IteraCompute/IteraCoder-9B-Adaptive) antes de desplegarlo en producción.
- Idiomas no confirmados: no hay información sobre cobertura multilingüe; asumir un rendimiento inferior en castellano si el entrenamiento fue mayoritariamente en inglés.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no hay evaluaciones publicadas que cuantifiquen la tasa de error.
- Degradación por cuantización: las variantes IQ1/IQ2 y Q2_K pueden producir respuestas incoherentes o pérdida de formato, especialmente en código; se recomienda Q4_K_M o superior para uso serio.
- Contexto desconocido: sin datos de ventana de contexto, no se debe asumir soporte para documentos largos.
- Sin benchmarks: no hay evidencia pública de calidad frente a alternativas consolidadas como Qwen2.5-Coder o DeepSeek-Coder.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validación mínimo; conviene probar el modelo en el caso de uso concreto antes de adoptarlo.
- Fecha de creación futura en los metadatos (2026-12-12): conviene verificar la vigencia y procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Perfil del autor en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
