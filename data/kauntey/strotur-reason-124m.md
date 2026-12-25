# kauntey/strotur-reason-124m

## Resumen

Strotur Reason 124M es un modelo de razonamiento matematico de 123,6 millones de parametros desarrollado por el usuario kauntey, entrenado desde cero (no es un fine-tuning de un modelo base existente) para resolver problemas de matematicas escolares expresados en lenguaje natural. El modelo pertenece a la familia de pequeños modelos de razonamiento tipo Llama: 12 capas, 12 cabezas de atencion, dimension oculta de 768 y una ventana de contexto de 1024 tokens.

Su relevancia radica en que combina un preentrenamiento de ~1,57 mil millones de tokens con un posterior ajuste mediante GRPO (optimizacion de politica por refuerzo) de 600 rondas sobre problemas verificados, lo que le permite escribir el desarrollo paso a paso y terminar con el formato `Answer: N`. Esta pensado para ejecutarse completamente en el navegador dentro de Strotur, y se distribuye como GGUF de 8 bits de 133 MB compatible con llama.cpp.

En GSM8K test (1319 problemas) obtiene un 37,45% con decodificacion greedy y un 44,05% con votacion de 8 intentos (temperatura 0,7). Es un modelo especializado y limitado: no es un modelo conversacional general, solo responde problemas matematicos y trabaja exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (12 capas, 12 cabezas, dimension 768) |
| Parametros totales | 123.587.328 (123,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | 8 bits GGUF (distribucion unica en el repo; otros tipos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (strotur-reason-124m-q8.gguf, 133 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional estilo Llama, con 12 capas, 12 cabezas de atencion y dimension de modelo de 768, compartiendo una unica tabla de embeddings para entrada y salida (weight tying). La longitud de contexto maxima es de 1024 tokens, suficiente para problemas aritmeticos escolares.

El entrenamiento se realizo en dos fases. Primero, un preentrenamiento desde pesos aleatorios sobre aproximadamente 1,57 mil millones de tokens compuestos por FineWeb-Edu, Cosmopedia, problemas de matematicas en palabras y acertijos. Despues, un ajuste con GRPO (optimizacion de politica relativa a grupo, una tecnica de RL) durante 600 rondas sobre problemas con respuesta verificada automaticamente; se conserva el checkpoint de la ronda 350. El modelo tambien lleva su plantilla de chat incrustada en el propio archivo GGUF.

## Capacidades

- Razonamiento matematico de nivel escolar con desarrollo paso a paso.
- Resolucion de problemas aritmeticos en lenguaje natural (formato de respuesta `Answer: N`).
- Mejora mediante voto mayoritario: 8 muestras con temperatura 0,7 elevan la precision de 37,45% a 44,05%, y la probabilidad de acertar al menos una vez sube a 61,9%.
- Plantilla de chat de un solo turno (conversational), aunque no es un asistente general.
- Compatibilidad con endpoints de tipo OpenAI (etiqueta endpoints_compatible).
- No soporta capacidad multilingue distinta del ingles, ni vision, audio, tool calling ni agentes de multiples pasos.

## Casos de uso

- Correccion de deberes escolares: se le envia un problema aritmetico en ingles y devuelve el desarrollo y la respuesta final, permitiendo a un docente o app educativa verificar rapidamente la solucion y el razonamiento.
- Ejecucion en navegador mediante WebAssembly/llama.cpp: al ser un GGUF de 133 MB y 123,6M de parametros, encaja en un cliente web (como Strotur) sin backend de inferencia, ofreciendo privacidad total al procesar ejercicios en local.
- Motor de refuerzo educativo para apps de lecciones: integrarlo como componente de generacion de soluciones en una plataforma de ejercicios aritmeticos en ingles, donde el bajo coste y latencia son prioritarios frente a la maxima precision.
- Generacion de datos sinteticos de problemas matematicos: usando el formato de respuesta estructurado, puede servir para crear conjuntos de ejemplo en pipelines de entrenamiento de modelos mayores (aunque con supervision humana por su tasa de error).
- Benchmarking y estudio de GRPO en modelos pequeños: por su entrenamiento desde cero y checkpoint documentado, es util como referencia academica para investigar RL de bajo coste en modelos de 100M.
- Filtro o clasificador de razonamiento en entornos embebidos: ejecutable en dispositivos sin GPU con llama.cpp (CPU/ARM), idoneo para comprobar rapidamente problemas aritmeticos en aplicaciones offline o sin conectividad.
- Voto de N muestras en produccion: con un modelo aun menor que otros de la misma categoria, permite implementar votacion (best-of-8) para incrementar la fiabilidad en tareas de comprobacion aritmetica automatizada.

## Benchmarks y rendimiento

| Benchmarked (GSM8K test, 1.319 problemas) | Valor |
|---|---|
| Acierto en un intento (greedy) | 37,45% |
| Voto de 8 intentos (temperatura 0,7) | 44,05% |
| Al menos un acierto en 8 intentos | 61,9% |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K con otras configuraciones) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,15 GB en el reparto GGUF de 8 bits (133 MB de archivo); en FP16 serian ~0,25 GB.
- GPUs recomendadas: cualquier GPU moderna; se ejecuta sin problemas en CPU y GPUs de consumer (RTX 3060, RTX 4060, RTX 4090, etc.).
- Cabe en toda GPU consumer actual por su tamano minimo; tambien en dispositivos ARM via llama.cpp/WebAssembly.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), interfaces derivadas de llama.cpp, y cualquier runtime que cargue GGUF como Ollama o LM Studio (no se detalla soporte oficial mas alla de "anything built on it").
- Latencia y throughput estimados: no disponible; a 123,6M parametros y 1024 tokens de contexto, la latencia es muy baja pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSMM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strotur Reason 124M | 123,6M | 1024 | 37,45% greedy / 44,05% voto-8 | Apache 2.0 | GGUF en HF |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han incluido modelos comparables en la informacion proporcionada; se indica explicitamente "no disponible" al no disponer de datos verificados de otros modelos de tamaño equivalente (por ejemplo, de la familia SmolLM o Qwen 0.5B) en la fuente consultada.

## Limitaciones y advertencias

- Solo matematicas: responde cualquier pregunta como si fuera un problema aritmetico; no es un modelo de chat general ni de conversacion abierta.
- Tasa de error alta: aproximadamente 1 de cada 3 respuestas incorrectas contiene un fallo aritmetico (sobre todo division y multiplicacion larga); el resto falla en el planteamiento.
- Ingles unicamente; no cubre otros idiomas.
- Contexto limitado a 1024 tokens: no admite problemas muy largos ni contextos extensos.
- Recomendacion explicita del autor: comprobar sus respuestas antes de usarlas en produccion.
- Riesgo de alucinacion en pasos de calculo y en problemas no aritmeticos; el voto de 8 muestras mitiga parcialmente pero no elimina el fallo.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/kauntey/strotur-reason-124m
- Model card original: https://huggingface.co/kauntey/strotur-reason-124m#strotur-reason-124m
- Paper, blog, repositorio y demos: no disponible
