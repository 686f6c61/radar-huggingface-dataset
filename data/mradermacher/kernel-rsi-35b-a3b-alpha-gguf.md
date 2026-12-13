# mradermacher/Kernel-RSI-35B-A3B-Alpha-GGUF

## Resumen

Kernel-RSI-35B-A3B-Alpha es un modelo de lenguaje orientado a la optimización de kernels y a tareas de agente, publicado por el colectivo Multilingual-Multimodal-NLP y cuantizado a GGUF por mradermacher. Se trata de un modelo de tipo Mixture of Experts (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos sobre un total de 34.660.610.688 parámetros reales según los pesos en safetensors), lo que permite un coste de inferencia por token muy inferior al de un modelo denso del mismo tamaño. La etiqueta "test-set-trained" y el estado "alpha" advierten de que el modelo se ha entrenado sobre conjuntos de test de benchmarks de optimización de kernels, por lo que sus resultados en dichos benchmarks pueden estar inflados.

El modelo está especializado en generación de código y, más concretamente, en optimización de kernels (GPU/CPU), además de funcionar como agente conversacional con soporte multimodal, ya que el repositorio incluye ficheros mmproj para proyección de visión. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. Esta ficha describe la versión cuantizada en GGUF, que ofrece desde Q2_K (13,0 GB) hasta Q8_0 (37,0 GB), además de los suplementos multimodales mmproj en Q8_0 y f16.

La relevancia actual del modelo radica en su enfoque: un experto disperso de ~35B totales y ~3B activos, empaquetado en GGUF para inferencia local, pensado para tareas de agente sobre código de bajo nivel. No obstante, la combinación de estado alpha, entrenamiento sobre test sets y ausencia de benchmarks independientes obliga a tratarlo con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 34.660.610.688 (~34,7B) según safetensors |
| Parámetros activos | ~3B (deducido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo Mixture of Experts con aproximadamente 34,7B parámetros totales y unos 3B activos, lo que sitúa su coste computacional por token en el rango de un modelo denso de ~3B pese a tener una capacidad de representación mucho mayor. No se dispone de datos sobre número de capas, número de expertos, dimensión oculta, mecanismo de atención ni longitud de contexto en la información proporcionada. El repositorio incluye ficheros de proyección multimodal (mmproj), lo que indica que el modelo base incorpora un codificador visual y puede procesar imágenes además de texto.

Respecto al entrenamiento, la model card solo aporta las etiquetas "code", "kernel-optimization", "agent", "alpha" y "test-set-trained". Esta última es especialmente relevante: indica que el modelo se ha entrenado sobre los conjuntos de test de los benchmarks de optimización de kernels, una práctica que invalida la comparación justa con otros modelos en esas mismas pruebas. No hay información sobre volumen de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas de decodificación.

## Capacidades

- Generación de código especializada en optimización de kernels (CUDA, y presumiblemente otras plataformas de cómputo paralelo), dado el tag "kernel-optimization".
- Razonamiento de agente y multi-step: el tag "agent" sugiere soporte para flujos de trabajo iterativos con herramientas.
- Capacidad conversacional (tag "conversational").
- Procesamiento multimodal: los ficheros mmproj del repositorio habilitan entrada de imágenes en la versión GGUF.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Optimización de kernels CUDA en pipelines de investigación: el modelo puede recibir un kernel de referencia y proponer versiones optimizadas (vectorización, uso de memoria compartida, tiling), aprovechando su entrenamiento específico en esta tarea. Adecuado por su especialización declarada, aunque requiere validación humana por el estado alpha.
- Agente de refactorización de código de bajo nivel: integrado en un bucle de agente que compila, ejecuta tests y corrige, el modelo puede iterar sobre propuestas de kernel gracias a su orientación a agentes.
- Asistente local de desarrollo en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (21,3 GB) y Q5_K_M (24,8 GB) permiten ejecución en GPUs de 24 GB con desbordamiento parcial a RAM, o en configuraciones de 32 GB.
- Exploración de alternativas de optimización: dado un problema de rendimiento, generar varias variantes de kernel para que el ingeniero las evalúe empíricamente, reduciendo el tiempo de exploración manual.
- Prototipado de código asistido por imagen: con el proyector multimodal, el modelo puede recibir capturas de perfiles de rendimiento (Nsight, perf) y proponer cambios a partir de la información visual.
- Investigación sobre MoE de bajo coste: con ~3B activos, sirve como banco de pruebas para estudiar el equilibrio entre capacidad total y coste de inferencia en tareas de código.
- Evaluación de robustez de benchmarks: al estar entrenado sobre test sets, es útil como caso de estudio sobre contaminación de benchmarks y sobre cómo detectarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de optimización de kernels, y la etiqueta "test-set-trained" desaconseja cualquier comparación directa con otros modelos en los benchmarks sobre los que se entrenó.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV):
  - Q2_K: ~13,0 GB
  - Q3_K_M: ~16,9 GB
  - IQ4_XS: ~19,0 GB
  - Q4_K_M: ~21,3 GB
  - Q5_K_M: ~24,8 GB
  - Q6_K: ~28,6 GB
  - Q8_0: ~37,0 GB
  - Suplemento multimodal mmproj: +0,7 GB (Q8_0) o +1,0 GB (f16)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB, L40S 48 GB o H100 para Q6_K/Q8_0 con contexto amplio.
- ¿Cabe en GPU de consumo? Sí: Q2_K a Q4_K_M caben en GPUs de 16-24 GB; Q5_K_M y superiores requieren 24 GB o más, o descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles. Al tener ~3B parámetros activos, el throughput por token debería aproximarse al de un modelo denso de ese tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kernel-RSI-35B-A3B-Alpha (este) | ~34,7B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en kernels; alpha; entrenado sobre test sets |
| Qwen2.5-Coder-32B | 32,5B | denso | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Referencia generalista en código; sin especialización en kernels |
| DeepSeek-Coder-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | safetensors, GGUF | MoE de código con contexto largo; licencia no comercial parcial |
| CodeLlama-34B | 33,7B | denso | 16K | Llama 2 License | safetensors, GGUF | Base de código clásica; licencia restrictiva |

La comparación es orientativa: no hay datos de rendimiento del modelo evaluado que permitan un contraste cuantitativo con las alternativas.

## Limitaciones y advertencias

- Estado alpha: el propio autor lo etiqueta como versión preliminar; no debe asumirse estabilidad ni calidad de producción.
- Entrenado sobre test sets ("test-set-trained"): sus resultados en benchmarks de optimización de kernels están contaminados y no son comparables con los de otros modelos.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas, lo que limita su uso en entornos hispanohablantes.
- Riesgo de alucinación en código: como todo modelo generativo, puede producir kernels sintácticamente válidos pero incorrectos o con condiciones de carrera; requiere compilación y tests.
- Sesgos: no hay información sobre evaluación de sesgos; al ser un modelo de código, el riesgo principal es la reproducción de patrones inseguros o ineficientes.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y sus datos de entrenamiento podrían arrastrar obligaciones adicionales no documentadas; conviene revisar el repositorio original.
- Cuantizaciones estáticas únicamente: no hay quants con imatrix disponibles según la model card, lo que puede reducir la calidad en Q2_K y Q3_K frente a alternativas ponderadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kernel-RSI-35B-A3B-Alpha-GGUF
- Modelo base: https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Página de descargas del cuantizador: https://hf.tst.eu/model#Kernel-RSI-35B-A3B-Alpha-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
