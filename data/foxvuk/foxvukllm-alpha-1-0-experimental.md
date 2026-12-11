# FoxVuk/FoxVukLLM-Alpha-1.0-Experimental

## Resumen

FoxVukLLM Alpha 1.0 Experimental es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por FoxVuk, un autor individual, y publicado en Hugging Face como un paquete autocontenido que incluye pesos, código de chat y scripts de arranque para Windows y Linux/macOS. Se trata de un experimento de escala reducida: 100,7 millones de parámetros almacenados y aproximadamente 22,1 millones activos por token, con 8 capas, dimensión de modelo 512, 12 expertos con enrutamiento top-2 y un vocabulario de solo 2048 tokens.

El modelo resuelve un problema muy acotado: mantener conversaciones cortas en ruso e inglés sobre temas de programación (ejemplos pequeños en Python, JavaScript y C++) y explicaciones conceptuales como qué es un MoE, con un contexto máximo de 512 tokens. No está pensado como un asistente general, sino como una demostración funcional de arquitectura MoE a pequeña escala, entrenada sobre un corpus sintético de 4472 diálogos y 6257 réplicas (unos 772 000 tokens).

Su relevancia es limitada pero ilustrativa: muestra cómo sustituir únicamente la capa FFN de un transformer GPT por un bloque MoE, manteniendo un coste de cómputo por token equivalente a un modelo de 22M de parámetros mientras se almacenan 100M. La model card es explícita sobre sus limitaciones: no conoce hechos recientes, no tiene acceso a internet y puede fallar fuera de los temas aprendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT con MoE en la capa FFN (12 expertos, top-2) |
| Parametros totales | 100,7 M |
| Parametros activos | ~22,1 M por token |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso e inglés (según la model card) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |
| Capas | 8 |
| Dimensión del modelo (d) | 512 |
| Vocabulario | 2048 tokens |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo GPT en el que el bloque MoE reemplaza exclusivamente la capa feed-forward (FFN). El modelo almacena 12 expertos con enrutamiento top-2, de modo que en cada token solo se activan dos expertos, lo que resulta en unos 22,1M de parámetros computados frente a los 100,7M almacenados. La profundidad es de 8 capas, con dimensión oculta de 512 y un vocabulario de 2048 tokens, lo que sitúa al modelo en la categoría de modelos extremadamente pequeños.

El entrenamiento se realizó sobre un corpus sintético propio compuesto por 4472 diálogos y 6257 réplicas, con un total aproximado de 772 000 tokens. La model card reporta una pérdida de validación (`val loss`) de 0,0123 sobre su propia partición del corpus. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación; el control de comportamiento se implementa mediante un "bloqueo conductual" basado en contraseña (modo creador) y respuestas predefinidas, no mediante un sistema criptográfico ni de moderación entrenado.

## Capacidades

- Generación de texto conversacional en ruso e inglés, limitada a diálogos cortos.
- Respuesta a preguntas generales dentro de los temas vistos durante el entrenamiento.
- Generación de ejemplos pequeños de código en Python, JavaScript y C++.
- Explicación de conceptos técnicos básicos, como qué es un Mixture of Experts.
- Reconocimiento explícito de desconocimiento ("no lo sé") ante preguntas sobre clima, cotizaciones, noticias, el futuro o contraseñas ajenas.
- Memoria del nombre de su creador (FoxVuk) y rechazo de peticiones dañinas según el comportamiento entrenado.
- Modo creador opcional protegido por contraseña mediante los comandos `/unlock` y `/key`, con gestión de estado vía `/creator`, `/reset` y `/stats`.
- Cambio de idioma en tiempo de ejecución con `/lang ru|en`.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración didáctica de arquitecturas MoE: el paquete incluye el código completo y los pesos, por lo que sirve para estudiar cómo se implementa un enrutador top-2 sobre la FFN de un transformer GPT en PyTorch, sin necesidad de infraestructura.
- Prototipado de chatbots de juguete en local: al ejecutarse con Python 3.10+ y PyTorch en CPU, permite montar un chat de terminal funcional en un portátil sin GPU y validar flujos de conversación multi-turno con contexto de 512 tokens.
- Generación de fragmentos de código de ejemplo: útil para producir snippets mínimos en Python, JavaScript o C++ en contextos de enseñanza o documentación, siempre con revisión humana dado el tamaño del modelo.
- Pruebas de sistemas de contraseña conductual: el mecanismo `/unlock` y `/key` sirve como banco de pruebas para experimentar con control de acceso basado en estado de sesión, aunque la propia model card advierte que no es una protección criptográfica.
- Experimentación con corpus sintéticos pequeños: el modelo y su corpus (4472 diálogos, 772k tokens) constituyen un caso de estudio reproducible para analizar cómo escala la pérdida de validación en modelos MoE de menos de 1M de tokens de entrenamiento.
- Evaluación de robustez ante preguntas fuera de dominio: permite comprobar empíricamente cómo un modelo de este tamaño responde con "no lo sé" y hasta qué punto alucina cuando se le consulta sobre temas no vistos.
- Integración en pipelines de CI para pruebas de regresión de código de inferencia: al ser un repo autocontenido de 0,4 GB con scripts de arranque, se puede usar como fixture para validar entornos de ejecución de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la pérdida de validación (`val loss` 0,0123) sobre su propia partición del corpus sintético, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los 100,7M de parámetros almacenados; el repo ocupa 0,4 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU, ya que el modelo se distribuye con PyTorch y no requiere CUDA.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: el paquete oficial usa `python -m foxvukllm` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `model.pt` no es directamente compatible con esos runners sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (22,1M de parámetros activos) se espera una latencia muy baja en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (MoE de ~100M de parámetros con contexto de 512 y vocabulario de 2048) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo extremadamente pequeño (100,7M almacenados, 22,1M activos) entrenado sobre un corpus sintético de solo 772k tokens: la cobertura temática es muy estrecha y fallará fuera de los temas vistos.
- Contexto máximo de 512 tokens, insuficiente para conversaciones largas, documentos o razonamiento multi-paso.
- Vocabulario de 2048 tokens, muy reducido, lo que limita la eficiencia de la tokenización y la calidad en textos con vocabulario variado.
- Idiomas soportados únicamente ruso e inglés según la model card; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No conoce hechos recientes ni tiene acceso a internet; la model card advierte explícitamente de que puede equivocarse y de que no dispone de información actualizada.
- Riesgo de alucinación en preguntas fuera de dominio, aunque el autor afirma que el modelo tiende a responder "no lo sé" en ciertos temas.
- El "bloqueo" por contraseña es conductual, no criptográfico: no debe considerarse un mecanismo de seguridad para producción.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin soporte documentado de tool calling, agentes, visión ni audio; no apto para pipelines que requieran esas capacidades.
- Cero descargas y cero likes en el momento de la consulta, y fecha de creación futura en los metadatos (2026-12-11), lo que sugiere que se trata de un artefacto experimental sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FoxVuk/FoxVukLLM-Alpha-1.0-Experimental
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
