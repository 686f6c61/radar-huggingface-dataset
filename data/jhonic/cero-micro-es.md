# Jhonic/cero-micro-es

## Resumen

cero-micro-es es un modelo de lenguaje de 5,8 millones de parámetros entrenado desde cero en español por Jhonic, concebido como herramienta docente para aprender y enseñar el funcionamiento interno de un LLM. Forma parte del proyecto "Crear un LLM desde cero", que incluye un motor propio en PyTorch, un curso de 13 clases y un laboratorio para inspeccionar el modelo. No está pensado para usarse como asistente en producción, sino como material educativo reproducible.

El modelo emplea una arquitectura transformer decodificador moderna con RoPE, RMSNorm pre-norm, SwiGLU y pesos de entrada y salida compartidos, sin sesgos. Se distribuye en dos variantes: un modelo base (`base/`) que continúa texto y un chatbot (`chat/`) obtenido tras ajuste fino supervisado (SFT). Su contexto es de 256 tokens y su tokenizador BPE a nivel de bytes (4.096 tokens) fue entrenado específicamente sobre el corpus.

Es relevante ahora porque demuestra que es posible entrenar un LLM funcional en español con recursos mínimos (una GPU de portátil de 8 GB en 3 minutos) y porque publica pesos, tokenizador, configuración y receta de entrenamiento de forma abierta bajo licencia MIT, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con RoPE, RMSNorm pre-norm, SwiGLU, pesos de entrada/salida compartidos, sin sesgos |
| Parametros totales | 5.758.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, precisión mixta bfloat16 durante el entrenamiento) |
| Idiomas soportados | Español (es) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer decodificador "moderno" de 6 bloques, 4 cabezas de atención y ancho 256. Incorpora codificación posicional rotatoria (RoPE), normalización RMSNorm antes de cada subcapa, activación SwiGLU y pesos compartidos entre entrada y salida, eliminando los sesgos lineales. El tokenizador es un BPE a nivel de bytes entrenado desde cero con el corpus, con 4.096 tokens (incluidos cuatro especiales: `<|inicio|>`, `<|usuario|>`, `<|asistente|>` y `<|fin|>`) y una ratio de 3,89 caracteres por token.

El preentrenamiento utilizó el dataset TinyStories en español (traducción automática de TinyStories, licencia CDLA-Sharing-1.0): 42.374 cuentos, 10,1 millones de tokens, con 829 cuentos apartados para validación. Se realizaron 3.000 pasos de 32 secuencias de 256 tokens (24,6 millones de tokens) con AdamW, tasa de aprendizaje 0,002 con calentamiento y decaimiento coseno. El ajuste para chat (SFT) empleó 40.000 conversaciones fabricadas mediante reglas a partir de los cuentos (pedir cuentos, continuar cuentos, sumas pequeñas, charla y respuestas "no lo sé"), con pérdida calculada solo en las respuestas del asistente, 1.000 pasos de 32 y tasa 0,0005. Todo el entrenamiento se ejecutó en una GPU NVIDIA RTX 4070 de portátil (8 GB) en precisión mixta bfloat16, con un tiempo total de 3 minutos.

## Capacidades

- Generación de texto en español: continuación de cuentos y textos breves con el modelo base.
- Conversación multi-turno básica mediante el modelo ajustado (`chat/`): responde a saludos, pide cuentos y mantiene intercambios cortos.
- Generación de cuentos infantiles: capacidad principal, heredada del corpus TinyStories.
- Aritmética elemental: resuelve sumas pequeñas aprendidas durante el SFT.
- Reconocimiento de límites: responde "no lo sé" cuando se le pregunta por conocimiento fuera de su dominio (por ejemplo, capitales de países).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento, visión ni audio.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Docencia y formación en LLMs: el modelo permite inspeccionar pesos, activaciones y flujo de atención en un transformer real y funcional, con un curso de 13 clases asociado y un laboratorio para ver el modelo por dentro.
- Reproducción de experimentos de entrenamiento: con `cero todo --receta micro` se puede reproducir el pipeline completo (tokenización, preentrenamiento y SFT) en pocos minutos en una GPU de consumo, lo que facilita experimentar con hiperparámetros.
- Generación de cuentos infantiles breves en español: el modelo base produce continuaciones coherentes de hasta 256 tokens sobre historias infantiles, útil para prototipos de contenido educativo.
- Estudio de tokenización BPE: al incluir su propio tokenizador entrenado desde cero, sirve para analizar cómo se segmenta texto español y cómo afecta la ratio de caracteres por token a la perplejidad.
- Evaluación comparativa de modelos pequeños: su métrica de 0,748 bits por carácter permite comparar tokenizadores y arquitecturas distintas en igualdad de condiciones.
- Prototipado de chatbots mínimos: el modelo `chat/` sirve como base para entender el efecto del SFT sobre un modelo preentrenado, antes de escalar a modelos mayores.
- Demostración de inferencia en CPU: al ser un modelo de 5,8 M de parámetros, puede ejecutarse en CPU sin GPU, lo que permite usarlo en entornos educativos sin hardware especializado.

## Benchmarks y rendimiento

El modelo publica métricas de evaluación en cuentos de validación no vistos durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida (modelo base, validación) | 2,018 |
| Perplejidad (modelo base, validación) | 7,52 |
| Bits por carácter (modelo base, validación) | 0,748 |
| Pérdida de referencia (modelo sin entrenar) | ln 4.096 = 8,32 |

Para el chatbot, la model card menciona una evaluación con preguntas nuevas de respuesta comprobable generando sin azar (`cero evaluar`), incluyendo sumas nunca vistas en entrenamiento, pero la tabla de resultados aparece truncada en la información disponible, por lo que no se pueden reportar los aciertos concretos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en bfloat16 (5,8 M de parámetros); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de bfloat16 (RTX 4070 o superior para entrenamiento); para inferencia basta con una GPU de gama baja o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas tarjetas integradas y portátiles.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; se usa con el paquete `cero` del proyecto (motor propio en PyTorch) cargando `model.safetensors` con `safetensors.torch.load_model`.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 5,8 M de parámetros, la inferencia en CPU es viable, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cero-micro-es | 5,8 M | 256 | MIT | Hugging Face (Jhonic) | Modelo docente con motor propio, no compatible con transformers |
| cero-nano-es | 0,9 M | No disponible | No disponible | Hugging Face (Jhonic) | Misma familia, entrenado con cuentos sintéticos |
| cero-mini-es | 15,7 M | No disponible | No disponible | Hugging Face (Jhonic) | Misma familia, mayor tamaño |
| cero-base-es | 35,7 M | No disponible | No disponible | Hugging Face (Jhonic) | Misma familia, mayor tamaño |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para fines educativos, no como asistente en producción; su conocimiento se limita a cuentos infantiles y conversaciones sintéticas.
- Riesgo elevado de alucinación fuera de su dominio: la model card muestra que responde "no lo sé" a preguntas de cultura general, pero puede generar contenido inventado en otros contextos.
- Contexto muy limitado (256 tokens), insuficiente para conversaciones largas o documentos extensos.
- Con decodificación voraz (temperatura 0) entra en bucles repetitivos; se recomienda temperatura 0,7.
- El corpus de entrenamiento procede de una traducción automática de TinyStories, lo que puede introducir artefactos de traducción y sesgos del dataset original.
- El tokenizador es propio y no está integrado en `transformers`, lo que complica su uso con herramientas estándar del ecosistema.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para aplicaciones comerciales reales.
- No soporta tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Jhonic/cero-micro-es
- Repositorio del proyecto: https://github.com/jceronch1/Crear-LLM-desde-cero
- Dataset TinyStories en español: https://huggingface.co/datasets/ffuuugor/tinystories_spanish
- Modelo hermano cero-nano-es: https://huggingface.co/Jhonic/cero-nano-es
- Modelo hermano cero-mini-es: https://huggingface.co/Jhonic/cero-mini-es
- Modelo hermano cero-base-es: https://huggingface.co/Jhonic/cero-base-es
