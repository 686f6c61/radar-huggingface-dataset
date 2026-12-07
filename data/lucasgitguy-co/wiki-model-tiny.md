# Lucasgitguy-co/wiki-model-tiny

## Resumen

wiki-model-tiny es un modelo de lenguaje de 12,5 millones de parámetros entrenado desde cero en PyTorch por el desarrollador independiente Lucasgitguy-co. Su propósito es muy concreto: enunciar hechos extraídos de Wikipedia en inglés. No es un modelo de propósito general, sino una herramienta especializada que cubre cuatro tareas: dar un hecho sobre un tema, generar un hecho aleatorio, responder preguntas cortas y corregir afirmaciones falsas. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en hardware muy modesto.

La arquitectura es un decoder estilo Llama con 8 capas, dimensión 320, 8 cabezas de atención, SwiGLU de 864, RoPE, RMSNorm y embeddings atados. La longitud de contexto es de solo 384 tokens, suficiente para las tareas de una frase que maneja. El modelo se entrenó en tres etapas sobre texto de Wikipedia y un dataset derivado de FEVEROUS, con un total de unos 98 millones de tokens en la primera fase.

Su relevancia radica en dos aspectos. Por un lado, demuestra que es posible entrenar desde cero un modelo funcional en unas 10 horas con un único Apple M4. Por otro, incorpora un modo "grounded" que responde a partir de un índice BM25 de Wikipedia y muestra el artículo utilizado, lo que mitiga en parte la tendencia del modelo a inventar hechos cuando responde de memoria. Existe un hermano mayor, wiki-model, que es un fine-tune de SmolLM2-135M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 8 capas, d=320, 8 cabezas, SwiGLU 864, RoPE, RMSNorm, embeddings atados |
| Parametros totales | 12.539.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | GGUF disponible (repositorio wiki-model-tiny-GGUF para llama.cpp); no se detallan los niveles concretos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch; GGUF en repositorio aparte |
| Tokenizer | BPE a nivel de byte propio de 8.192 tokens, con las etiquetas de tarea como tokens especiales |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con 8 capas, dimensión oculta de 320, 8 cabezas de atención, capa SwiGLU de 864, codificación posicional rotatoria (RoPE), normalización RMSNorm y embeddings de entrada y salida atados. Usa un tokenizer BPE a nivel de byte propio de 8.192 tokens en el que las etiquetas de tarea (fact, q, fix, ctx) son tokens especiales.

El entrenamiento se realizó en tres etapas sobre un único Apple M4 (MPS y CPU), con unas 10 horas de cómputo total. La etapa 1 usó 98 millones de tokens de texto de artículos de Wikipedia (snapshot 20231101.en, 141.000 artículos). La etapa 2 usó 288.000 ejemplos de tarea (35% con contexto recuperado) procedentes de 948.000 artículos de wikimedia/structured-wikipedia y FactfulDataset. La etapa 3 fue un refuerzo de la tarea de corrección con 48.000 ejemplos de FactfulDataset (la mitad con contexto recuperado) más repetición de las otras tareas. Los hechos se extraen de las frases iniciales del resumen de cada artículo; las preguntas se generan con plantillas sobre unos 60 campos de infobox. No se menciona RLHF ni DPO. La innovación destacable no es arquitectónica sino de despliegue: el modo grounded combina el modelo con un índice BM25 de unos 600 MB que se descarga del repositorio de datos.

## Capacidades

- Generación de hechos sobre un tema concreto a partir de una etiqueta de tema.
- Generación de hechos aleatorios de Wikipedia.
- Respuesta a preguntas cortas, especialmente las derivadas de campos de infobox (nacimiento, fundación, capital, género, director, etc.).
- Corrección de afirmaciones falsas, con salida de la afirmación corregida o de "Can't verify from Wikipedia." cuando no se puede verificar.
- Modo grounded: recuperación de contexto con índice BM25 y respuesta citando el artículo utilizado.
- Verificación de respuestas de memoria contra el índice, marcándolas como "supported" o "unverified".
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: etiquetas de tarea en el prompt, modo grounded, verificación por solapamiento de palabras.

## Casos de uso

- Consulta de hechos enciclopédicos en inglés: el modelo responde a "What is X" o a preguntas de infobox con una frase corta, adecuado para prototipos de asistentes de trivia o widgets de consulta rápida.
- Corrección de afirmaciones en pipelines de verificación: se puede usar la tarea fix para detectar y reescribir afirmaciones erróneas sobre entidades de Wikipedia, con la advertencia de que es la tarea más débil del modelo.
- Generación de datos sintéticos de hechos: sirve para crear pares pregunta-respuesta de bajo coste sobre temas conocidos, útil para aumentar datasets de entrenamiento de modelos mayores.
- Demostración educativa de entrenamiento desde cero: su tamaño y su coste de entrenamiento (10 horas en un M4) lo hacen idóneo para cursos y tutoriales sobre pipelines completos de tokenización, entrenamiento y despliegue.
- Respuesta aumentada por recuperación en entornos con recursos limitados: el modo grounded con índice BM25 permite montar un servicio de QA sobre Wikipedia en una máquina sin GPU, con la ventaja de citar la fuente.
- Filtrado y marcado de contenido factual: la comprobación "supported/unverified" puede integrarse en un pipeline de curación de textos para señalar frases que no coinciden con la Wikipedia de referencia.
- Prototipado de interfaces de línea de comandos: el paquete incluye una CLI (`wiki-model`) que permite probar las cuatro tareas y el modo grounded sin escribir código.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron sobre artículos y afirmaciones reservados (split de test por título de artículo, nunca vistos en entrenamiento). "Grounded" recupera contexto en tiempo de ejecución con el índice BM25. "Fact supported" indica que la frase generada coincide con una frase del artículo del tema con F1 de tokens ≥ 0,5. "Copy the claim" repite la afirmación de entrada como línea base de la tarea fix.

| Modelo | Modo | Q&A infobox EM | 'What is X' F1 | Fix (FEVEROUS) EM | Fix can't-verify acc | Fix (year swap) EM | Fact supported (temas nuevos) | Fact supported (temas conocidos) |
|---|---|---|---|---|---|---|---|---|
| wiki-model | solo modelo | 14,7 | 30,0 | 37,0 | 88,5 | 65,0 | 12,0 | 10,0 |
| wiki-model | grounded | 94,7 | 65,3 | 37,0 | 88,0 | 83,0 | 98,0 | 98,0 |
| wiki-model-tiny | solo modelo | 14,7 | 28,2 | 32,5 | 89,0 | 54,0 | 5,0 | 8,0 |
| wiki-model-tiny | grounded | 90,7 | 58,0 | 33,5 | 89,0 | 55,0 | 92,0 | 94,0 |
| SmolLM2-135M few-shot | solo modelo | 10,0 | 18,9 | 11,0 | 11,0 | 66,0 | 16,0 | 16,0 |
| SmolLM2-135M few-shot | grounded | 26,7 | 25,2 | 6,5 | 36,5 | 47,0 | 65,0 | 71,0 |
| copy the claim | solo modelo | — | — | 47,5 | 89,0 | 71,0 | — | — |

La lectura clave: en modo grounded el modelo alcanza 90,7 de EM en Q&A de infobox y 92-94 de fact supported, muy por encima de SmolLM2-135M con few-shot. Sin embargo, en la tarea fix queda por debajo de la línea base de copiar la afirmación (32,5 frente a 47,5 en FEVEROUS), lo que indica que reescribe afirmaciones que ya eran verdaderas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (12,5 M de parámetros); en la práctica, el cuello de botella es la RAM del índice grounded, de unos 600 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU y en Apple Silicon vía MPS. Cualquier GPU consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer y en la mayoría de equipos de placa única; también en Raspberry Pi y entornos similares.
- Opciones de despliegue: PyTorch nativo, llama.cpp mediante el repositorio GGUF, y la CLI incluida en el paquete (`pip install -e .`). No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias: torch, tokenizers, bm25s, transformers y huggingface_hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| wiki-model-tiny | 12,5 M | 384 | Apache 2.0 | Hechos de Wikipedia, desde cero | Hugging Face, GGUF |
| wiki-model | 135 M (fine-tune de SmolLM2-135M) | no disponible | Apache 2.0 (heredada) | Hechos de Wikipedia, fine-tune | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 (modelo base) | Apache 2.0 | Modelo general pequeño | Hugging Face |

La comparación directa en los benchmarks de la model card muestra que wiki-model-tiny en modo grounded supera ampliamente a SmolLM2-135M con few-shot en Q&A de infobox (90,7 frente a 26,7 de EM) y en fact supported (92 frente a 65), pese a tener diez veces menos parámetros. Frente a su hermano mayor wiki-model, el tiny queda algo por debajo en casi todas las métricas grounded, pero la diferencia es moderada y el coste de despliegue es mucho menor.

## Limitaciones y advertencias

- Las respuestas de memoria son a menudo erróneas o inventadas, especialmente en temas poco conocidos; el propio autor recomienda usar el modo grounded para cualquier uso serio.
- Solo inglés. La instantánea de Wikipedia es de 2024 (structured) y 2023 (texto plano), por lo que no cubre hechos posteriores.
- La comprobación "supported" es una heurística de solapamiento de palabras contra el artículo del tema, no un verificador de hechos real.
- La corrección de afirmaciones falsas es la tarea más débil: en FEVEROUS queda por debajo de simplemente repetir la afirmación (32,5 frente a 47,5 de EM) y prácticamente nunca responde "Can't verify".
- En el conjunto de year swap, la línea base de copiar la afirmación ya puntúa 71, por lo que solo las puntuaciones por encima de ese valor indican correcciones reales; el modelo obtiene 54-55, por debajo de la línea base.
- El contexto de 384 tokens limita las tareas a frases cortas y a un contexto recuperado muy breve.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías sobre la exactitud factual del contenido generado.
- El índice grounded añade una dependencia externa de unos 600 MB y su calidad condiciona por completo la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny-GGUF
- Modelo hermano mayor: https://huggingface.co/Lucasgitguy-co/wiki-model
- Dataset de hechos e índice: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- Dataset FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
- Wikipedia estructurada: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Wikipedia en texto plano: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
