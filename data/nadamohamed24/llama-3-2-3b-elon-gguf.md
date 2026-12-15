# NadaMohamed24/Llama-3.2-3B-Elon-GGUF

## Resumen

Llama-3.2-3B-Elon-GGUF es un ajuste fino (fine-tuning) con LoRA del modelo Llama-3.2-3B-Instruct de Meta, entrenado con la librería Unsloth para responder imitando el estilo de Elon Musk, y posteriormente cuantizado a Q4_K_M en formato GGUF. Lo publica el usuario NadaMohamed24 en Hugging Face como proyecto de curso de la Universidad de Alejandría (asignatura AI Platforms).

El modelo parte de la arquitectura Llama 3.2 de 3.212.749.888 parámetros (aproximadamente 3,2 mil millones), una familia de transformers densos con ventana de contexto de 128.000 tokens en su versión original. El repositorio ocupa 2,0 GB y está pensado para inferencia local mediante motores compatibles con GGUF (llama.cpp, Ollama, LM Studio).

Su relevancia es limitada y de carácter experimental: no es un modelo de propósito general ni un lanzamiento oficial, sino una demostración académica de ajuste de estilo sobre un modelo base pequeño. No hay métricas publicadas, ni datos de entrenamiento detallados, ni descargas o valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino con LoRA sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.888 (aproximadamente 3,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 soporta 128.000 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,0 GB |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Libreria | gguf |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer denso con atención por grupos (GQA) y 3,2 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA mediante Unsloth, una librería que acelera y reduce el consumo de memoria del entrenamiento de modelos Llama. El objetivo del ajuste es que el modelo responda con el estilo discursivo de Elon Musk.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni hiperparámetros del LoRA. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización a Q4_K_M realizada tras el ajuste. La model card indica explícitamente que es un proyecto de curso y que el modelo imita un estilo y puede afirmar cosas que la persona real nunca dijo.

## Capacidades

- Generación de texto conversacional en el estilo imitado de Elon Musk.
- Hereda las capacidades del modelo base Llama-3.2-3B-Instruct: razonamiento básico, generación de código y matemáticas elementales, aunque el ajuste de estilo puede degradar estas capacidades.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y comportamiento agéntico: no documentados para este ajuste; el modelo base Llama 3.2 los soporta parcialmente, pero no hay confirmación de que se conserven tras el fine-tuning.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Demostración académica de ajuste de estilo: el modelo sirve como ejemplo práctico en cursos de IA para ilustrar el flujo completo de fine-tuning con LoRA, cuantización a GGUF y publicación en Hugging Face.
- Prototipos de chatbots con personalidad: permite experimentar con respuestas que imitan un estilo concreto en entornos de prueba y validación de ideas, sin fines de producción.
- Pruebas de inferencia local en equipos modestos: al estar cuantizado a Q4_K_M y ocupar 2,0 GB, puede ejecutarse en portátiles con GPU de gama media o incluso en CPU para validar pipelines con llama.cpp u Ollama.
- Evaluación de sesgos y seguridad en modelos ajustados: útil como caso de estudio sobre cómo el fine-tuning de estilo puede introducir afirmaciones inventadas atribuidas a una persona real.
- Generación de texto creativo de tono informal: para experimentos de escritura con voz marcada en entornos controlados.
- Benchmarking educativo de cuantización: comparar la calidad de Q4_K_M frente al modelo base en tareas de conversación, como ejercicio de evaluación de compromisos precisión/memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con la cuantización Q4_K_M publicada (el archivo pesa unos 2,0 GB y hay que sumar la caché KV y el overhead del runtime).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; funcionan RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque las GPU de gama alta están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el Hub marca el modelo como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Elon-GGUF | 3,2 B | No disponible (base: 128k) | Sin benchmarks publicados | llama3.2 | Hugging Face, 0 descargas |
| Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 tokens | Benchmarks oficiales publicados por Meta | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Benchmarks públicos disponibles | Apache 2.0 / Qwen | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | Benchmarks públicos disponibles | MIT | Hugging Face |

La comparativa se basa en el modelo base y en alternativas de tamaño similar; no existen datos de rendimiento específicos de este ajuste de estilo.

## Limitaciones y advertencias

- El modelo imita el estilo de una persona real y puede atribuirle afirmaciones que nunca hizo; la propia model card lo advierte.
- Riesgo elevado de alucinación en contenido factual, agravado por el ajuste de estilo sobre un modelo de 3,2 B.
- No hay benchmarks ni evaluación de calidad publicados; su rendimiento real es desconocido.
- El ajuste de estilo puede degradar capacidades del modelo base (razonamiento, código, matemáticas).
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); conviene revisar los términos antes de cualquier despliegue.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por la comunidad.
- Proyecto de curso sin mantenimiento declarado; no es adecuado para producción sin una evaluación propia exhaustiva.
- La única cuantización disponible es Q4_K_M; no hay versiones en otros formatos ni precisiones.

## Enlaces

- Hugging Face: https://huggingface.co/NadaMohamed24/Llama-3.2-3B-Elon-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
