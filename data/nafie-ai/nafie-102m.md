# nafie-ai/Nafie-102M

## Resumen

Nafie-102M es un modelo de lenguaje turco de 102,3 millones de parámetros desarrollado por Bedirhan Gençaslan (nafie-ai) y entrenado desde cero. Se trata del hermano pequeño de Nafie-473M y está diseñado específicamente para una tarea concreta: aplicar reglas, condiciones y excepciones sobre un texto dado y responder de forma directa o con un paso de razonamiento explícito mediante etiquetas think.

El modelo emplea una arquitectura transformer decoder-only de 16 capas con hidden size de 640, atención con grouped-query attention (10 cabezas de consulta y 2 de clave/valor), QK-norm y RoPE parcial. Su ventana de contexto es de 2048 tokens y utiliza un tokenizador BPE turco de 32.768 tokens. Se distribuye bajo licencia Apache 2.0 en formato safetensors con código personalizado que requiere `trust_remote_code=True`.

Su relevancia radica en ser un modelo pequeño y especializado en razonamiento condicional en turco, un idioma con menos recursos que el inglés, lo que lo hace útil para despliegues con recursos limitados donde se necesite aplicar normativa o reglas sobre texto en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK-norm, RoPE parcial y β-SwiGLU |
| Parametros totales | 102.269.568 (embeddings de entrada/salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 16 capas, hidden size 640, 10 cabezas de consulta de 64 dimensiones con 2 cabezas KV, RoPE parcial (16 de 64 dimensiones, θ = 500, longitudes de onda estiradas ×4 para el contexto de 2048), feed-forward β-SwiGLU con hidden 1920 y β por token en [1/4, 4], normalización RMSNorm centrada en cero sin sesgos ni dropout, tokenizador BPE turco de 32.768 tokens.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con innovaciones técnicas concretas: grouped-query attention para reducir el coste de memoria de la caché KV (aunque el código no implementa caché KV y re-codifica la secuencia en cada paso), QK-norm para estabilizar el entrenamiento, RoPE parcial con escalado de longitudes de onda para extender el contexto, y β-SwiGLU con un parámetro β variable por token que modula la activación.

El pre-entrenamiento consumió aproximadamente 48.000 millones de tokens (6 épocas sobre un corpus turco de 7.900 millones de tokens) compuesto por texto web (FineWeb), subtítulos, texto curado, texto académico, Wikipedia, matemáticas, el diccionario TDK y datos sintéticos. Se optimizó con Muon + AdamW, LR pico de 6e-3 con decaimiento lineal; la última época se re-ejecutó con decaimiento 1-sqrt y un 50% de fuentes de alta calidad. El contexto se entrenó inicialmente a 512 tokens y se extendió directamente a 2048 con unos 2.000 millones de tokens adicionales mediante escalado de RoPE parcial.

El ajuste de instrucciones se realizó durante 3 épocas sobre unos 87 millones de tokens de datos de instrucción en turco: un conjunto sintético de aplicación de reglas con trazas de razonamiento (aproximadamente 84%), Turkish OpenOrca (aproximadamente 7%) y unos 70.000 ejemplos generados con Gemma y posteriormente limpiados (aproximadamente 8%). Se reprodujo texto de pre-entrenamiento durante el ajuste fino para limitar el olvido catastrófico.

## Capacidades

- Generación de texto en turco con formato conversacional de un solo turno.
- Aplicación de reglas, condiciones y excepciones sobre un texto proporcionado en el prompt.
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable con `enable_thinking` en `apply_chat_template`.
- Respuesta directa sin paso de razonamiento cuando el modo thinking está desactivado (opción por defecto).
- Razonamiento de un solo paso orientado a preguntas autocontenidas.
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso conversacional.
- Capacidades multilingües limitadas al turco.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Validación de normativa de devoluciones y políticas comerciales: el modelo está ajustado específicamente para aplicar reglas con condiciones y excepciones sobre un texto, por lo que puede evaluar casos como el del ejemplo de la model card (si un cliente puede devolver un producto según las condiciones de la tienda) en un solo turno.
- Clasificación de solicitudes según criterios textuales: dado un conjunto de reglas y un caso, el modelo determina la categoría o decisión aplicable, útil para triaje de tickets o solicitudes administrativas en turco.
- Extracción de decisiones condicionales en documentos: aplicar reglamentos o cláusulas contractuales a situaciones descritas, generando una respuesta justificada sin necesidad de un modelo grande.
- Despliegue en entornos con recursos muy limitados: con 102 millones de parámetros y pesos en fp32 de aproximadamente 0,4 GB, puede ejecutarse en CPU para respuestas cortas o en GPUs de gama baja, lo que lo hace adecuado para servicios edge o prototipos.
- Evaluación de sistemas de razonamiento condicional en turco: sirve como modelo de referencia pequeño para investigar cómo el modo thinking afecta a la precisión en tareas de aplicación de reglas, dado que la model card reporta que el modo sin thinking fue más preciso en sus pruebas.
- Generación de respuestas educativas sobre reglas y excepciones: en contextos de formación o tutoriales en turco donde se explica una normativa y se plantean casos prácticos, el modelo puede responder aplicando las reglas del enunciado.
- Prototipado rápido de asistentes de un solo turno: para flujos donde cada consulta es autocontenida (sin historial), el modelo ofrece una alternativa ligera y de licencia permisiva.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark turco CETVEL (zero-shot, prompts en formato chat del modelo, máximo 2000 ejemplos muestreados aleatoriamente por tarea, decodificación greedy para QA). La columna de Nafie-473M está copiada de su model card con conjuntos completos y prompts crudos, por lo que las metodologías no son idénticas.

| Familia | Nafie-102M | Nafie-473M |
|---|---|---|
| Multiple-choice QA | 39,90 | 44,22 |
| Natural language inference | 36,00 | 36,34 |
| Extractive QA (exact match) | 0,22 | 0,42 |
| Text classification | 54,04 | 38,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (tamaño del repo), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo está pensado para ejecutarse incluso en CPU para respuestas cortas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que el código no implementa caché KV y re-codifica la secuencia en cada paso, lo que es rápido en GPU y aceptable en CPU para respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nafie-102M | 102,3M | 2048 | Turco | Apache 2.0 | Hugging Face |
| Nafie-473M | 473M (no confirmado en detalle) | No disponible | Turco | No disponible | Hugging Face |
| Otros modelos pequeños turcos | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado en la información proporcionada es Nafie-473M, su hermano mayor del mismo autor, que obtiene puntuaciones superiores en multiple-choice QA (44,22 frente a 39,90) y extractive QA (0,42 frente a 0,22), pero inferior en text classification (38,3 frente a 54,04). No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo es de un solo turno y no es un modelo conversacional: el ajuste de instrucciones no incluyó conversaciones multi-turno, por lo que no mantiene el contexto de turnos anteriores de forma fiable. Cada prompt debe ser una pregunta autocontenida.
- El modo thinking puede inventar hechos: la model card reporta que en sus pruebas el modo sin thinking fue más preciso porque el paso de razonamiento a veces alucina datos.
- Riesgo de alucinación inherente a un modelo de 102 millones de parámetros entrenado con datos sintéticos en gran proporción (aproximadamente 84% de los datos de ajuste fino son un conjunto sintético de aplicación de reglas).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento con datos web y sintéticos puede introducir sesgos no evaluados.
- Limitación de idioma: solo turco; no se garantiza un rendimiento aceptable en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Requiere `trust_remote_code=True` por incluir código personalizado, lo que implica ejecutar código del autor del modelo.
- Sin caché KV: la generación re-codifica la secuencia completa en cada paso, lo que penaliza la latencia en secuencias largas.
- Decodificación recomendada: greedy con `repetition_penalty=1.1`; no se documentan resultados con muestreo.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Hugging Face: https://huggingface.co/nafie-ai/Nafie-102M
- Modelo hermano Nafie-473M: https://huggingface.co/nafie-ai/nafie-473M
