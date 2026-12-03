# KlondikeDev/Boris-Peacebell

## Resumen

Boris-Peacebell es un modelo de lenguaje causal de 141,3 millones de parámetros especializado en conversación sobre la Segunda Guerra Mundial, desarrollado por KlondikeDev (OpenCerebral). Se trata de un experimento cruzado: aplica la arquitectura de Boris-2 sobre los datos, el tokenizador y la receta de entrenamiento de cinco épocas del modelo Peacebell de Wayne Workman, mientras este último entrena la arquitectura de Peacebell sobre los datos de Boris. El resultado es un modelo de dominio estrecho ("small language model") pensado para responder preguntas históricas en inglés con formato de chat.

La arquitectura combina un transformer de 31 capas con hidden size 512, atención multi-cabeza completa con RoPE (theta 1.000.000) y una innovación propia de la familia Boris: una capa Canon (convolución causal depthwise de 3 taps sobre la proyección QKV fusionada) en cada bloque, más una tabla de n-gramas de 15 millones de parámetros que añade vectores aprendidos para bigramas y trigramas frecuentes tras el bloque 2. El contexto es de 32.768 tokens, aunque el código de modelado no implementa KV cache, lo que penaliza la latencia en respuestas largas.

Es relevante como pieza de investigación sobre arquitecturas eficientes de pequeño tamaño y sobre el efecto del dominio en modelos compactos: entrena 34.000 millones de tokens en una sola NVIDIA RTX Pro 6000 a unos 122.000 tokens por segundo, y sirve como banco de pruebas para comparar recetas de entrenamiento entre dos familias de modelos pequeños. No obstante, no publica benchmarks y sus propias limitaciones declaradas son notables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con capas Canon (convolución causal depthwise de 3 taps sobre QKV fusionado) y tabla de n-gramas aprendida |
| Parámetros totales | 141,3 M (126,3 M transformer y embeddings + 15,0 M tabla de n-gramas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible (el autor indica ejecución en float32 o bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Otros datos técnicos: 31 capas, hidden size 512, 8 cabezas de atención de 64 dimensiones, MLP SwiGLU con dimensión interna 1664, vocabulario de 28.000 tokens (tokenizador SentencePiece de Peacebell, sin cambios), RoPE theta 1.000.000.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 31 bloques con atención multi-cabeza completa y RoPE de theta elevado (1.000.000), lo que facilita la extrapolación a contextos largos. Cada bloque incorpora una capa Canon: una convolución causal depthwise de 3 taps aplicada sobre la proyección fusionada de query, key y value, que introduce mezcla local de información entre posiciones adyacentes. Adicionalmente, tras el bloque 2 se consulta una tabla de n-gramas de 15 millones de parámetros que proporciona un vector aprendido para bigramas y trigramas frecuentes; dicha tabla se reconstruyó sobre los datos de Peacebell para el tokenizador concreto de este modelo. Los documentos empaquetados en una misma secuencia no se contaminan entre sí: atención, Canon y búsqueda de n-gramas se reinician en cada token `</s>`.

El entrenamiento consistió en cinco épocas sobre los datos de Peacebell, cada una con un remuestreo nuevo según las proporciones de mezcla de las fichas de los datasets, totalizando 34.000 millones de tokens con batch de 524.288 tokens. La primera época entrena sobre todos los tokens; las cuatro restantes, solo sobre turnos del asistente, con decaimiento progresivo del learning rate (0,0025/0,003 en Muon/AdamW para las épocas 1-2, 0,00125/0,0015 en la 3, 0,000625/0,00075 en la 4 y 5, con decaimiento 1-sqrt hasta cero al final). Se usa Muon para las matrices y AdamW para embeddings, normas, Canon y la tabla de n-gramas. El entrenamiento se ejecutó en una sola NVIDIA RTX Pro 6000 en molab, a unos 122.000 tokens por segundo, reanudando entre sesiones desde checkpoints rotatorios. La pérdida final de entrenamiento fue de 0,331.

## Capacidades

- Generación de texto conversacional en inglés sobre la Segunda Guerra Mundial (eventos, personajes, campañas, cronología).
- Formato de chat ChatML, con construcción de prompt mediante `build_chatml_ids` y limpieza de respuesta con `decode_response`; parada en `<|im_end|>` (id 4) o `</s>` (id 2).
- Manejo de contexto largo de hasta 32.768 tokens, útil para conversaciones multi-turno o documentos extensos.
- Capacidad de mantener conversaciones multi-turno dentro de su dominio histórico.
- Entrenado para tolerar y gestionar prompts absurdos, obscenos u ofensivos presentes deliberadamente en el corpus sintético.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (thinking mode).
- Multilingüismo: únicamente inglés.

## Casos de uso

- Asistente educativo de historia: un chatbot para estudiantes que responda preguntas sobre la Segunda Guerra Mundial en inglés, aprovechando su contexto de 32.768 tokens para mantener sesiones de estudio prolongadas con múltiples preguntas encadenadas.
- Prototipado de interfaces conversacionales: al ser un modelo de 141 M de parámetros y 0,6 GB de repositorio, permite iterar rápidamente en el diseño de prompts y flujos de chat sin coste elevado de infraestructura.
- Generación de borradores de contenido histórico: redacción de resúmenes o descripciones de campañas y figuras históricas para revisión humana posterior, dado su conocimiento concentrado en el dominio.
- Simulación de entrevistas o role-play histórico: mantener diálogos con personajes o contextos de la época dentro de un entorno controlado y acotado.
- Investigación sobre arquitecturas eficientes: servir como referencia reproducible para estudiar el efecto de las capas Canon y la tabla de n-gramas en modelos pequeños, comparándolo con Peacebell en las evaluaciones propias de este.
- Evaluación de robustez frente a prompts adversarios: el corpus de entrenamiento incluye prompts ofensivos deliberados, lo que permite analizar cómo un modelo pequeño sin ajuste de seguridad adicional responde a entradas hostiles.
- Despliegue en entornos con recursos limitados: al ser un modelo de 141 M de parámetros, es viable en CPU o GPU de gama baja para demos y pruebas de concepto, siempre que se acepte la ausencia de KV cache y la consecuente latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que aún no hay resultados y que los benchmarks generales como HellaSwag no son el objetivo de un modelo de dominio tan estrecho; está prevista una comparación con Peacebell en las evaluaciones propias de este.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, unos 0,57 GB solo para pesos (141,3 M × 4 bytes), más activaciones; en bfloat16, unos 0,28 GB para pesos. El repositorio ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entrenó en una NVIDIA RTX Pro 6000, pero la inferencia cabe en GPUs consumer muy modestas (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para demos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `sentencepiece`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la ausencia de KV cache en el código de modelado complica la integración con servidores de inferencia optimizados.
- Latencia y throughput: el autor reporta ~122.000 tokens por segundo durante el entrenamiento en una RTX Pro 6000, pero no se han publicado cifras de latencia de inferencia. El propio autor advierte que, al no haber KV cache, las respuestas largas son lentas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris-Peacebell | 141,3 M | 32.768 | Segunda Guerra Mundial (inglés) | Apache 2.0 | Hugging Face |
| Peacebell (wayneworkman2012/peacebell-v1-148M) | ~148 M | No disponible | Segunda Guerra Mundial (inglés) | No disponible en la información | Hugging Face |
| Boris-2 (opencerebral/Boris-2) | No disponible | No disponible | General (inglés) | No disponible en la información | Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible: el autor planea evaluar Boris-Peacebell frente a Peacebell en las evaluaciones de este último, pero aún no ha publicado resultados.

## Limitaciones y advertencias

- Alucinación factual: el autor advierte que el modelo afirma fechas, cifras y resultados erróneos con confianza; en pruebas dio tanto el 3 como el 4 de junio como inicio de la batalla de Midway en una misma respuesta.
- Simplificación de historia controvertida: tiende a presentar versiones simplificadas de episodios históricos debatidos.
- Dominio muy estrecho: sabe poco fuera de la Segunda Guerra Mundial y redirige las conversaciones hacia ese tema.
- Idioma: solo inglés; no soporta castellano ni otros idiomas.
- Sin ajuste de seguridad: no ha recibido tuning de seguridad más allá de lo que enseña su corpus de entrenamiento, que incluye deliberadamente prompts absurdos, obscenos y ofensivos.
- Licencias del dato: aunque los datasets se publican globalmente bajo Apache 2.0, algunas subsecciones tienen otras licencias (por ejemplo, secciones literales de Wikipedia bajo CC BY-SA 4.0), lo que puede afectar a la reutilización comercial de derivados.
- Rendimiento de inferencia: la ausencia de KV cache en el código de modelado hace que las respuestas largas sean lentas, lo que limita su uso en producción con requisitos de latencia.
- Requiere `trust_remote_code=True` y `sentencepiece`, lo que implica ejecutar código personalizado del repositorio.
- No apto para benchmarks generales: el autor indica que no está pensado para tareas fuera de su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlondikeDev/Boris-Peacebell
- Modelo Boris-2 (arquitectura base): https://huggingface.co/opencerebral/Boris-2
- Modelo Peacebell v1 148M (datos y receta): https://huggingface.co/wayneworkman2012/peacebell-v1-148M
- Dataset ww2-synthetic-corpus: https://huggingface.co/datasets/wayneworkman2012/ww2-synthetic-corpus
- Dataset ww2-temporal-reasoning: https://huggingface.co/datasets/wayneworkman2012/ww2-temporal-reasoning
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
