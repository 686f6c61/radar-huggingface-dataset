# lika11999977/between-us-qwen-1.7b-lora-v1

## Resumen

Between Us Qwen3-1.7B QLoRA V1 es un adaptador PEFT (QLoRA) entrenado sobre Qwen/Qwen3-1.7B por el usuario lika11999977 como prototipo de investigación en interacción humano-IA. El objetivo declarado es explorar si un ajuste fino ligero puede mejorar la calidad de respuestas reflexivas y emocionalmente apropiadas ante recuerdos personales ficticios, evitando introducir interpretaciones emocionales no respaldadas por el contexto. No es un modelo completo, sino un adaptador que requiere cargar el modelo base por separado.

El proyecto se enmarca en la categoría de "IA reflexiva" o companion conversacional, con preguntas de investigación centradas en el anclaje factual, la incorporación de correcciones y el manejo de contexto multi-turno. El entrenamiento es deliberadamente pequeño: 120 objetivos sobre 40 hilos sintéticos de tres turnos, dos épocas y rango LoRA 16, lo que lo sitúa como un experimento controlado más que como un sistema listo para producción.

La relevancia actual es limitada y de nicho: sirve como ejemplo reproducible de cómo un adaptador de bajo coste modifica el comportamiento conversacional de un modelo pequeño, y como base para futuras iteraciones del proyecto (RAG, historiales persistentes, evaluación multi-turno). La model card es explícita al señalar que los resultados preliminares son mixtos y que no se ha validado ningún beneficio clínico ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit NF4) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (bitsandbytes); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA en 4 bits (NF4) sobre el modelo base Qwen3-1.7B, usando las librerías Transformers, PEFT, TRL y bitsandbytes. La configuración LoRA es rango 16 y alpha 16, con 2 épocas, tasa de aprendizaje 0,0001 y acumulación de gradiente de 4 pasos. El conjunto de entrenamiento consta de 120 objetivos organizados en 40 hilos sintéticos de tres turnos, compuestos por escenarios ficticios y respuestas objetivo diseñadas para fomentar la reflexión sin inventar hechos ni escalar la incertidumbre. La pérdida media de entrenamiento reportada es de aproximadamente 2,4005.

No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la descripción cualitativa. Tampoco se indica si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado. La inferencia para esta versión experimental utiliza el modo de plantilla de chat sin "thinking" de Qwen3 (es decir, sin las etiquetas think). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a respuestas reflexivas sobre recuerdos personales ficticios.
- Modo de chat sin razonamiento explícito (sin etiquetas think) para esta versión experimental.
- Incorporación de correcciones y contexto de seguimiento en conversaciones de varios turnos, aunque la evaluación reporta fallos en este aspecto.
- Intento de anclaje factual: evitar interpretaciones emocionales no respaldadas por la información proporcionada.
- Manejo de escenarios sintéticos de interacción humano-IA con fines de investigación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en interacción humano-IA: el adaptador sirve como banco de pruebas controlado para estudiar cómo el ajuste fino ligero altera el comportamiento reflexivo de un modelo pequeño, comparándolo con el base Qwen3-1.7B bajo el mismo prompt de sistema y decodificación determinista.
- Experimentos de anclaje factual: permite evaluar si un adaptador pequeño reduce la tendencia a inventar interpretaciones emocionales en respuestas a recuerdos ficticios, con 20 escenarios retenidos como conjunto de evaluación exploratoria.
- Docencia y demostraciones: útil para mostrar el flujo completo de QLoRA (Transformers, PEFT, TRL, bitsandbytes) con un coste de cómputo bajo y un dataset de 120 objetivos.
- Prototipado de companions conversacionales: sirve como punto de partida para iterar sobre prompts de sistema y datos sintéticos antes de escalar a modelos mayores o a pipelines con RAG.
- Estudio de fallos multi-turno: los fallos documentados (repetición, contradicciones, incertidumbre innecesaria) lo convierten en un caso de estudio para diseñar mejores evaluaciones de conversaciones de tres turnos.
- Base para investigación futura con RAG: el proyecto planea añadir recuperación de memoria e historiales persistentes, por lo que el adaptador puede usarse como componente inicial en esos experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una evaluación cualitativa exploratoria sobre 20 escenarios sintéticos retenidos, con resultados mixtos: algunas mejoras en anclaje factual y evitación de interpretaciones negativas no respaldadas, pero persistencia de incertidumbre innecesaria, fallos al incorporar información explícita, repeticiones, respuestas contradictorias y manejo inconsistente del maltrato interpersonal. No se proporcionan métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre Qwen3-1.7B, los requisitos dependen de la cuantización del modelo base. En 4 bits, el base de 1.700 millones ocupa del orden de 1-2 GB, más overhead del adaptador y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del base (1.700 millones) y el adaptador de 0,1 GB, pero no se confirma en la información disponible.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre Qwen/Qwen3-1.7B. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA, requeriría conversión o soporte específico en cada runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de la misma categoría (companion reflexivo, QLoRA sobre modelos pequeños). El único punto de comparación mencionado es el propio modelo base Qwen/Qwen3-1.7B, usado como referencia en la evaluación exploratoria, y un futuro contraste con un companion basado en Llama que aún no se ha realizado.

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar Qwen/Qwen3-1.7B y adjuntar el adaptador mediante PEFT.
- Resultados de evaluación mixtos y exploratorios: no se establece mejora general, beneficio clínico ni seguridad.
- Fallos documentados: incertidumbre innecesaria persistente, fallos al incorporar información explícita, repeticiones, respuestas contradictorias y manejo inconsistente del maltrato interpersonal.
- Riesgo de alucinación: la propia model card advierte de que las respuestas pueden ser inexactas, repetitivas, inapropiadas o engañosas.
- Uso previsto restringido a investigación, experimentación y demostraciones con datos ficticios.
- No debe usarse para asesoramiento clínico, psicológico, de crisis, legal ni profesional, ni para apoyo emocional no supervisado con poblaciones vulnerables o decisiones personales consecuentes.
- Idiomas: solo inglés según la model card, lo que limita su uso en castellano u otros idiomas.
- Contexto: la longitud de contexto no se documenta en la información disponible; depende del modelo base.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el autor restringe explícitamente el uso previsto a investigación y demostración, lo que debe tenerse en cuenta en producción.
- Dataset de entrenamiento muy pequeño (120 objetivos, 40 hilos sintéticos) y sin datos de tokens: alto riesgo de sobreajuste y de comportamiento frágil fuera de los escenarios sintéticos.

## Enlaces

- Hugging Face: https://huggingface.co/lika11999977/between-us-qwen-1.7b-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos del proyecto.
