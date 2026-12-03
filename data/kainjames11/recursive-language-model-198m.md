# kainjames11/recursive-language-model-198m

## Resumen

El Mixture of Recursion Language Model (MoR) de 198M es un modelo de lenguaje causal entrenado desde cero por el autor independiente kainjames11 (publicado bajo el identificador Girinath11 en el código de ejemplo). Su propuesta central es una arquitectura de computación adaptativa denominada Mixture of Recursion, en la que un router basado en perplejidad decide cuántas veces reutilizar un bloque transformer compartido: una pasada para entradas fáciles, tres para inciertas y cinco para difíciles. Esto reduce el coste computacional en casos sencillos sin necesidad de etiquetas manuales de dificultad.

El modelo cuenta con 198.464.806 parámetros reales (verificados en safetensors), una base transformer de 16 capas con RoPE y pre-norm, y un vocabulario GPT-2 BPE de 50.260 tokens. Se entrenó íntegramente en una única GPU Tesla T4 durante aproximadamente 9 horas sobre 150.000 muestras conversacionales (HH-RLHF, UltraChat y Alpaca-GPT4), con una longitud máxima de secuencia de 512 tokens.

Su relevancia es fundamentalmente experimental: demuestra que el enrutamiento autosupervisado por perplejidad es viable en hardware de consumo y que el entrenamiento en FP16 puede ser estable con enmascaramiento numérico seguro. No obstante, el propio autor reconoce una brecha de generalización significativa (perplejidad de validación 15,37 frente a 43,21 en test fuera de distribución), por lo que debe considerarse una prueba de concepto arquitectónica más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con Mixture of Recursion (MoR), computación adaptativa y router de perplejidad |
| Parametros totales | 198.464.806 |
| Parametros activos | No aplica (no es MoE; el bloque recursivo compartido de ~7M se reutiliza 1, 3 o 5 veces según el router) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se documenta FP16 en entrenamiento; no se publican pesos GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con código personalizado (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura combina una base transformer estándar de 16 capas con RoPE y normalización previa (~149M parámetros) con un router de perplejidad de dos capas MLP (768→384→3, ~1,2M parámetros) y un bloque transformer compartido (~7M) que se aplica de forma recursiva. El router predice la dificultad de cada entrada a partir de la perplejidad propia del modelo: por encima de 50 aplica 5 pasos recursivos, entre 20 y 50 aplica 3, y por debajo de 20 aplica 1. El entrenamiento combina la pérdida de lenguaje con 0,1 veces la pérdida del router, de modo que el enrutamiento se aprende de forma autosupervisada sin etiquetas de dificultad.

El entrenamiento se realizó en una Tesla T4 (15,6 GB) en Kaggle, durante 2 épocas y 150.000 pasos, con batch efectivo de 64 (batch 2 × acumulación 32), learning rate 1e-4 con warmup lineal y decaimiento coseno, AdamW y precisión mixta FP16. Una innovación técnica destacable es el enmascaramiento numérico seguro para FP16: en lugar de usar `-inf` en la máscara de atención, emplea `-1e4` con recorte pre-softmax y `nan_to_num`, lo que según el autor produjo cero batches con NaN en los 150.000 pasos. Los datos de entrenamiento son 80.000 muestras de HH-RLHF (53%), 50.000 de UltraChat (33%) y 20.000 de Alpaca-GPT4 (14%), con 2.000 muestras de validación de la misma distribución.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat específico (etiquetas de usuario y asistente).
- Razonamiento básico e instrucciones sencillas, derivado del entrenamiento sobre Alpaca-GPT4 y UltraChat.
- Computación adaptativa: ajusta el número de pasos recursivos según la dificultad estimada de la entrada.
- Enrutamiento autosupervisado por perplejidad, sin necesidad de clasificadores externos de dificultad.
- Entrenamiento estable en FP16 con enmascaramiento numérico seguro.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la recursión interna.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en computación adaptativa: sirve como banco de pruebas reproducible para estudiar el enrutamiento por perplejidad en hardware de consumo, comparando el coste de 1, 3 y 5 pasos recursivos sobre distintas entradas.
- Prototipado de chatbots de dominio cerrado: con contexto de 512 tokens y formato de chat definido, puede emplearse en asistentes de preguntas frecuentes o soporte básico donde las respuestas sean cortas y el dominio esté acotado.
- Experimentación académica con arquitecturas recursivas: permite reproducir el entrenamiento completo en una sola T4 en menos de 10 horas, lo que facilita ablaciones sobre el router y la pérdida auxiliar.
- Generación de texto en entornos con recursos muy limitados: sus 198M parámetros permiten inferencia en CPU o en GPU de gama baja, útil para demos educativas o entornos embebidos.
- Estudio de estabilidad numérica en FP16: el esquema de enmascaramiento con `-1e4` y `nan_to_num` es un caso práctico para investigar técnicas de entrenamiento mixto sin NaN.
- Base para fine-tuning ligero: al ser un modelo pequeño con licencia MIT, puede adaptarse con LoRA a tareas concretas de clasificación o generación de texto en inglés.
- Evaluación de brechas de generalización: útil como ejemplo documentado de sobreajuste a la distribución de entrenamiento para investigar técnicas de regularización y diversificación de datos.

## Benchmarks y rendimiento

| Modelo | Parametros | PPL (test fresco HH-RLHF) | Notas |
|---|---|---|---|
| GPT-2 Medium | 345M | 26,89 | Baseline de OpenAI |
| MoR 198M | 198M | 43,21 | Este modelo |

| Epoca | Train loss | Val loss | Val PPL (in-distribution) |
|---|---|---|---|
| 1 | 4,5081 | 3,0798 | 21,75 |
| 2 | 3,3068 | 2,7326 | 15,37 |

El autor advierte explícitamente que la perplejidad de validación (15,37) se midió sobre la misma distribución que el entrenamiento y no debe compararse con benchmarks estándar de GPT-2. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP16 para los pesos (198M × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: funciona en Tesla T4 (la usada para entrenar), RTX 3060, RTX 4060, RTX 4090, A100 y H100; también es viable en CPU para inferencia lenta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 150.000 pasos con batch efectivo 64 en una T4 tomó aproximadamente 9 horas y 12 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL test fresco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoR 198M | 198M | 512 | 43,21 | MIT | Hugging Face, requiere trust_remote_code |
| GPT-2 Medium | 345M | 1.024 | 26,89 | MIT | Hugging Face, transformers estándar |
| GPT-2 Small | 124M | 1.024 | No disponible | MIT | Hugging Face, transformers estándar |

La comparación directa con GPT-2 Medium es la única documentada por el autor. Frente a GPT-2 Small no se han publicado cifras comparables en la información disponible. La principal diferencia frente a los GPT-2 es arquitectónica (computación adaptativa por recursión) y de eficiencia de entrenamiento (desde cero en una T4), pero no de calidad de modelado del lenguaje, donde el modelo queda por detrás del baseline de OpenAI en el test fuera de distribución.

## Limitaciones y advertencias

- Brecha de generalización documentada por el propio autor: perplejidad de validación 15,37 frente a 43,21 en test fuera de distribución, indicio claro de sobreajuste a la distribución de entrenamiento.
- Corpus de entrenamiento pequeño (150.000 muestras) para el tamaño del modelo, lo que limita la cobertura de temas y estilos.
- Contexto máximo de 512 tokens, insuficiente para conversaciones largas, documentos o código extenso.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de los dominios de HH-RLHF, UltraChat y Alpaca-GPT4.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- El formato de chat es obligatorio (etiquetas de usuario y asistente); usarlo con otros formatos degrada la calidad.
- No se publican pesos cuantizados ni integración con runtimes de inferencia optimizados, lo que dificulta el despliegue a escala.
- Licencia MIT permite uso comercial, pero la calidad y la fiabilidad del modelo no están validadas para entornos productivos.
- El identificador del repositorio en el código de ejemplo (Girinath11) difiere del ID de Hugging Face (kainjames11), lo que puede causar confusión al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kainjames11/recursive-language-model-198m
- Dataset Anthropic HH-RLHF: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset UltraChat: https://huggingface.co/datasets/stingning/ultrachat
- Dataset Alpaca-GPT4: https://huggingface.co/datasets/vicgalle/alpaca-gpt4
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
