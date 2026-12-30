# jejeso/Tiny-FI-1.5M

## Resumen

Tiny-FI-1.5M es un modelo de lenguaje finlandés de 1.460.160 parámetros desarrollado por el usuario jejeso y entrenado desde cero (inicialización aleatoria, semilla 42) íntegramente en NumPy puro, sin PyTorch ni modelo base preentrenado. Emplea una arquitectura decoder de estilo Llama con RMSNorm, RoPE, SwiGLU y embeddings compartidos, repartida en 4 capas, dimensión oculta 160, 4 cabezas de atención y FFN de 448. El vocabulario es un tokenizador propio de palabras y caracteres de 1.181 tokens y la ventana de contexto es de 256 tokens, con formato de prompt ChatML.

El modelo resuelve un problema puramente experimental y didáctico: demostrar que es viable entrenar de principio a fin un modelo conversacional pequeño sin frameworks de deep learning, incluyendo forward, backward y AdamW en NumPy. Se ajustó sobre el dataset jejeso/suomi-instruct-2747 (2.591 ejemplos de entrenamiento y 156 de evaluación) durante 20 épocas y 12.960 pasos de optimizador, con una pérdida de evaluación sobre tokens del asistente de 1,7676 en la época 13 (checkpoint publicado).

Su relevancia actual es acotada y de carácter educativo: sirve como referencia reproducible para entender el ciclo completo de entrenamiento de un LLM (tokenización, formateo de conversación, bucle de entrenamiento y selección de checkpoint), no como modelo de producción. Las muestras publicadas por el autor muestran respuestas gramaticalmente rotas y errores factuales, coherentes con su tamaño y volumen de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings compartidos) |
| Parámetros totales | 1.460.160 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión de entrenamiento) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nombres compatibles con Llama), config.json, tokenizer.json propio, scripts tiny_lm.py y np_llama.py |

Otras especificaciones: 4 capas, hidden size 160, 4 cabezas de atención, tamaño de FFN 448, vocabulario de 1.181 tokens, formato ChatML con etiquetas especiales de inicio y fin de turno, tamaño del repositorio 0,0 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 4 capas con normalización RMSNorm, codificación posicional rotatoria (RoPE, variante "half"), activación SwiGLU en la FFN y embeddings de entrada y salida compartidos (tied embeddings). Todos los tensores están salvados con nombres compatibles con Llama, de modo que Transformers puede cargar pesos y configuración si se le proporcionan los input_ids generados por el tokenizador propio.

El entrenamiento se realizó desde inicialización aleatoria en NumPy puro: forward, backward y optimizador AdamW implementados a mano, pérdida de entropía cruzada de siguiente token sobre la conversación completa (todos los tokens). Hiperparámetros: learning rate 0,003 con warmup lineal y decaimiento coseno, weight decay 0,05, recorte global de gradiente 1,0, batch de 4 conversaciones por paso, 20 épocas, 12.960 pasos y aproximadamente 154,5 minutos de entrenamiento activo en un solo hilo a baja prioridad. La pérdida de entrenamiento final fue 0,5962 y la de evaluación sobre secuencia completa 1,8263; el mejor checkpoint por pérdida sobre tokens del asistente (1,7676, época 13) es el publicado, mientras que la mejor pérdida de secuencia completa fue 1,4740 en la época 12. El tokenizador es de palabras y caracteres: las palabras frecuentes tienen token propio y las raras caen a caracteres; las etiquetas especiales de ChatML son atómicas.

## Capacidades

- Generación de texto en finlandés con formato conversacional ChatML (system, user, assistant).
- Respuestas cortas a preguntas sencillas de saludo, cultura general básica y traducción de frases muy comunes.
- Aritmética trivial en casos vistos en los datos (la muestras del autor aciertan 17 + 25 = 42).
- Seguimiento de plantillas de chat aprendidas (instrucción en un turno, respuesta en el siguiente).
- Inferencia y entrenamiento ejecutables sin dependencias de deep learning, solo Python y NumPy.
- No dispone de tool calling, function calling, capacidad de agentes ni razonamiento de múltiples pasos.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al finlandés, con algún caso aislado de traducción desde inglés aprendido de memoria.

## Casos de uso

- Docencia y estudio de LLM desde cero: el repositorio permite ejecutar el entrenamiento completo de forma reproducible (semilla 42) para ilustrar tokenización, formateo ChatML, bucle de entrenamiento y criterios de selección de checkpoint.
- Experimentos de implementación en NumPy: sirve como base para probar técnica de inferencia (decodificación greedy, temperatura, parada por identificadores especiales) sin instalar PyTorch ni CUDA.
- Pruebas de tokenizadores personalizados: permite validar el diseño de un tokenizador de palabras y caracteres de vocabulario reducido (1.181 tokens) y su integración con un pipeline de chat.
- Prototipado de despliegue ultraligero: con 1,46 M de parámetros el modelo cabe en memoria y en CPU, por lo que puede usarse para validar formatos de servicio (Hugging Face Spaces, scripts CLI) antes de pasar a modelos mayores.
- Investigación sobre curvas de aprendizaje con datos diminutos: el conjunto de 2.591 conversaciones y sus métricas por época (pérdida completa y sobre tokens del asistente) ofrecen una plataforma para estudiar sobreajuste y selección de checkpoints.
- Generación de ejemplos y demos didácticas: da respuestas coherentes con el estilo del preentrenamiento para ilustrar en clase cómo degrada la calidad al reducir drásticamente el tamaño del modelo; no es adecuado para atención al cliente, producción ni tareas factuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada por el autor es la pérdida de evaluación sobre el conjunto jejeso/suomi-instruct-2747: 1,7676 sobre tokens del asistente (época 13) y 1,4937 sobre secuencia completa en ese mismo checkpoint, frente a 1,8263 de pérdida final de evaluación y 0,5962 de pérdida final de entrenamiento.

## Requisitos de hardware

- VRAM: inferior a 100 MB en precisión de entrenamiento para 1,46 M de parámetros; cabe holgadamente en cualquier GPU, iGPU o en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU convencional y en cualquier RTX, A100 o H100 sin aprovechar sus capacidades matriciales (la implementación es NumPy puro).
- Despliegue: el repositorio solo incluye los scripts NumPy (tiny_lm.py y np_llama.py); no se proporciona integración lista con vLLM, llama.cpp, Ollama ni TGI, aunque Transformers puede cargar pesos y configuración si se inyectan los input_ids del tokenizador propio.
- Latencia y throughput: no disponibles de forma cuantificada; el autor informa de 154,5 minutos de entrenamiento en un solo hilo a baja prioridad, lo que indica una inferencia por token de escala milisegundos en CPU.
- No existe versión GGUF ni cuantización publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Entrenamiento |
|---|---|---|---|---|---|
| Tiny-FI-1.5M (jejeso) | 1.460.160 | 256 tokens | finlandés | Apache 2.0 | Desde cero en NumPy puro, 2.591 conversaciones |
| TinyStories (Microsoft) | 1 M a 33 M | 512 tokens (variantes) | inglés | MIT (repositorio) | Desde cero en PyTorch, corpus sintético de cuentos |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens | inglés | Apache 2.0 | Desde cero en PyTorch, ~600 000 millones de tokens |
| PicoGPT / nGPT educativos | < 1 M | variable | inglés | MIT | Desde cero, fines didácticos |

Los tres modelos alternativos son de referencia general para iniciación; no hay modelos comparables publicados en finlandés con este tamaño y esta metodología ("no disponible" para comparativas específicas de tarea en finlandés).

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es una demo experimental, no un modelo de producción; con 1,46 M de parámetros y ~2.591 ejemplos no compite con modelos grandes.
- Riesgo alto de alucinación y errores factuales; las respuestas pueden ser gramaticalmente incorrectas, repetitivas o sin sentido (las muestras publicadas incluyen haikus y recetas incoherentes).
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones largas o documentos.
- Vocabulario reducido (1.181 tokens) basado en palabras y caracteres de los datos de entrenamiento, lo que limita la cobertura léxica fuera del dominio.
- Conocimiento limitado a lo que aparece en el dataset; no conoce hechos recientes y no puede calcular ni programar de forma fiable.
- El tokenizador no es estándar de Hugging Face: AutoTokenizer no puede cargarlo, lo que dificulta su integración en pipelines habituales.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero el estado experimental lo hace desaconsejable en entornos de producción o servicios expuestos a usuarios finales.
- Sin versión cuantizada ni integraciones con motores de serving estándar; no se ha publicado documentación sobre sesgos más allá de las limitaciones de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/Tiny-FI-1.5M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset de evaluación: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Demo Space: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
