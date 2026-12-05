# i-good-ai/I.Good-1.2

## Resumen

I.Good-1.2 es un modelo de lenguaje de generación de texto desarrollado por i-good-ai, entrenado desde cero sobre diálogos en ruso. Se trata de una segunda iteración de una serie personal de modelos diminutos, con arquitectura tipo Llama y un total de 12.865.600 parámetros según los pesos en safetensors (la model card del autor indica 10.244.160 parámetros en su descripción arquitectónica, discrepancia que se detalla más abajo). El modelo está pensado como experimento educativo y de aprendizaje, no como herramienta de producción.

Su relevancia es fundamentalmente didáctica: demuestra un pipeline completo de entrenamiento (recolección de datos en formato jsonl, entrenamiento de tokenizador BPE, entrenamiento del transformer y conversión a GGUF) ejecutado íntegramente en CPU, concretamente en un Intel Xeon E5-2690 v4 sin GPU, en unas tres horas. La ventana de contexto es de solo 384 tokens y el vocabulario BPE de 8192 tokens, lo que sitúa al modelo en la categoría de juguete experimental.

El modelo se distribuye bajo licencia Apache 2.0, soporta únicamente ruso y se ofrece en formato GGUF para su uso en herramientas de inferencia locales como KoboldCPP. No debe confundirse con un modelo de propósito general: sus capacidades conversacionales son muy limitadas y el propio autor documenta fallos sistemáticos de coherencia, memoria y rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), 6 capas, 8 cabezas de atención, hidden 320, MLP 896 |
| Parametros totales | 12.865.600 (según safetensors); la model card indica 10.244.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (se distribuye GGUF; el nivel de cuantización no se especifica) |
| Idiomas soportados | ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con pesos; tamano del repo 0,1 GB) |
| Tokenizador | BPE, 8192 tokens |
| Embeddings | 25,6 % del total de pesos según el autor |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con estructura compatible con Llama: 6 capas, 8 cabezas de atención, dimensión oculta de 320 y dimensión de MLP de 896. El tokenizador es un BPE entrenado específicamente para el proyecto con un vocabulario de 8192 tokens; el autor señala que reducir el vocabulario desde 32k hasta 8k y aumentar la dimensión oculta permitió que los embeddings dejaran de consumir el 91 % de los parámetros y pasaran a representar el 25,6 %, dejando más capacidad efectiva a las capas transformer.

El entrenamiento se realizó desde cero (no es un fine-tuning de Qwen ni un LoRA sobre Llama) sobre 918 MB de diálogos en ruso, equivalentes a 163.786.032 tokens, con el formato de plantilla `<|user|>...<|assistant|>...<|endoftext|>`. El cómputo se ejecutó en un Intel Xeon E5-2690 v4 de 28 hilos a 3,10 GHz, sin GPU, durante aproximadamente 3 horas. La pérdida final reportada es de ~3,74 en entrenamiento y 3,7029 en validación. No se documenta uso de RLHF, DPO ni técnicas de alineación adicionales, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso, limitada a respuestas cortas y formularias.
- Continuación de diálogos con la plantilla `<|user|>` / `<|assistant|>`.
- Capacidad emergente de construir frases rusas coherentes en contextos simples (el autor cita como ejemplo una respuesta de felicitación tras un saludo).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Multilingüismo: únicamente ruso; el autor documenta emisión de bytes aleatorios (incluido hebreo e ideogramas) cuando el modelo no encuentra una respuesta aprendida.

## Casos de uso

- Demostración educativa de pipeline completo: sirve para ilustrar en un curso o taller cómo se pasa de la recolección de datos jsonl a un modelo GGUF ejecutable, incluyendo el entrenamiento de un tokenizador BPE propio.
- Prueba de concepto de entrenamiento en CPU: permite reproducir el flujo completo en hardware sin GPU (un Xeon de 28 hilos) en unas pocas horas, útil para validar infraestructura antes de escalar.
- Experimentos de tokenización: al usar un vocabulario BPE reducido de 8192 tokens, es un banco de pruebas para estudiar el efecto del tamaño de vocabulario en la proporción de parámetros dedicados a embeddings.
- Docencia sobre limitaciones de modelos pequeños: sus fallos documentados (pérdida de contexto, confusión de roles, alucinación de bytes) son ejemplos concretos de los modos de fallo de modelos de escala juguete.
- Evaluación de herramientas de inferencia local: al distribuirse en GGUF, sirve para probar la integración de KoboldCPP u otros runners con plantillas de chat y stop sequences personalizadas.
- Referencia comparativa en investigación sobre escalado: un punto de datos extremo (12,8 M de parámetros, 384 tokens de contexto) para estudios sobre la relación entre tamaño, datos y coherencia lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train loss (final) | ~3,74 |
| Val loss (final) | 3,7029 |
| Tokens de entrenamiento | 163.786.032 |
| Tiempo de entrenamiento | ~3 horas en Intel Xeon E5-2690 v4 (28 hilos, sin GPU) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización razonable; el repo completo ocupa 0,1 GB, por lo que cabe holgadamente en memoria de sistema o en VRAM de cualquier GPU integrada o dedicada.
- GPU recomendadas: no requiere GPU; el autor lo entrenó y lo orienta a ejecución en CPU.
- Cabe en cualquier GPU de consumo, incluidas soluciones integradas y placas con poca memoria; también funciona exclusivamente en CPU.
- Opciones de despliegue: KoboldCPP es el runner indicado por el autor (contexto 512, temperatura 0,1–0,3, repetition penalty 1,2, `<|user|>` como stop sequence). Al ser GGUF, es compatible con llama.cpp y con otros runners que acepten este formato; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. Dado el tamaño (12,8 M de parámetros), la inferencia en CPU es prácticamente instantánea por token, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| I.Good-1.2 | 12,8 M (safetensors) | 384 | Ruso | Apache 2.0 | Entrenado desde cero en CPU; GGUF; experimental |
| I.Good-1.1 (misma serie) | 4,5 M | no disponible | Ruso | no disponible | Iteración previa; el autor la describe como incapaz de formar frases coherentes |
| TinyLlama-1.1B | 1,1 B | 2048 | Inglés (principalmente) | Apache 2.0 | Modelo diminuto de referencia, dos órdenes de magnitud mayor |
| Qwen2.5-0.5B | 0,5 B | 32 768 | Multilingüe | Apache 2.0 | Alternativa pequeña con contexto y capacidades muy superiores |

No se dispone de benchmarks comparativos publicados para I.Good-1.2; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Memoria de contexto muy corta: 384 tokens, lo que provoca que el modelo olvide la pregunta en dos frases, según el propio autor.
- Alucinación de bytes: ante preguntas fuera de la distribución del dataset, la probabilidad de tokens rusos cae y el modelo emite bytes aleatorios, incluidos caracteres hebreos e ideogramas.
- Confusión de roles: tiende a escribir la etiqueta `<|user|>` en sus propias respuestas y a continuar el diálogo en lugar de responder como asistente.
- Sesgos: no documentados; al entrenarse sobre 918 MB de diálogos rusos sin filtrado descrito, puede reproducir sesgos presentes en esos datos.
- Idioma: solo ruso; no hay soporte fiable de castellano ni de otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades del modelo hacen inviable cualquier aplicación en producción.
- Discrepancia de parámetros: los safetensors reportan 12.865.600 parámetros frente a los 10.244.160 de la model card; conviene verificar los pesos antes de integrarlos.
- No apto para producción: sin alineación (RLHF/DPO), sin evaluación de seguridad y con modos de fallo conocidos y frecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.2
- Modelo base declarado: https://huggingface.co/MatUserMTV/I.Good-1.2
- Repositorio de pesos GGUF: incluido en el propio repo de Hugging Face (model.gguf)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
