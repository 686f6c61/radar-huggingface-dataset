# MrGaris/TionAI-340M

## Resumen

TionAI-340M es un modelo de lenguaje de 336 millones de parámetros entrenado desde cero por el desarrollador independiente MrGaris sobre textos en ucraniano. Utiliza una arquitectura GPT-2 clásica (transformer decoder-only) y se distribuye a través de Hugging Face con la librería transformers. Su propósito es la continuación de texto en ucraniano, no la conversación ni la respuesta a preguntas: el propio autor lo describe explícitamente como un modelo base "continuador de texto" y advierte que inventa hechos y no sabe responder preguntas.

El modelo se ha entrenado sobre el subconjunto ucraniano (`ukr_Cyrl`) del dataset FineWeb2-HQ-Plus, filtrando el top-10% por calidad. Según la model card, el entrenamiento se encuentra en el paso 56.926 de 100.000, con una pérdida de entrenamiento de aproximadamente 2,82 y una pérdida de validación de aproximadamente 2,68, lo que indica que el modelo no está completamente entrenado.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero en un idioma con relativamente pocos recursos dentro del ecosistema open source, el ucraniano, y en la transparencia del autor al publicar el estado intermedio del entrenamiento y sus limitaciones. No obstante, al tratarse de un modelo base pequeño, parcialmente entrenado y sin ajuste por instrucciones, su utilidad práctica en producción es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parámetros totales | 336.128.000 (aproximadamente 340M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con aproximadamente 336 millones de parámetros. El modelo se ha entrenado desde cero (from-scratch), es decir, sin inicialización a partir de pesos preentrenados de otro modelo, sobre textos en ucraniano extraídos de FineWeb2-HQ-Plus, concretamente del subconjunto `ukr_Cyrl` filtrado al top-10% por calidad. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones; la model card no menciona ninguna de ellas, lo que es coherente con su naturaleza de modelo base.

El entrenamiento está incompleto: según la model card, se encuentra en el paso 56.926 de 100.000, con pérdida de entrenamiento de aproximadamente 2,82 y pérdida de validación de aproximadamente 2,68. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación y continuación de texto en ucraniano.
- Modelado de lenguaje base: predice el siguiente token, sin ajuste por instrucciones.
- No soporta tool calling ni function calling (no documentado).
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al ucraniano; no se documenta soporte de otros idiomas.
- No es un chatbot: no responde a preguntas ni mantiene conversaciones.

## Casos de uso

- Generación de texto creativo en ucraniano: el modelo puede continuar fragmentos de narrativa, poesía o prosa a partir de un prefijo dado, aprovechando su entrenamiento sobre textos ucranianos de calidad filtrada.
- Completado de frases y párrafos en herramientas de escritura: útil como motor de autocompletado para editores de texto en ucraniano, siempre que se acepte su naturaleza de modelo base.
- Experimentación académica en modelado de lenguaje de bajo recursos: sirve como punto de partida para estudiar el comportamiento de modelos GPT-2 pequeños entrenados desde cero en ucraniano.
- Generación de datos sintéticos en ucraniano: puede emplearse para producir texto de relleno o aumentación de corpus, con revisión humana posterior dada su tendencia a inventar hechos.
- Fine-tuning para tareas específicas: al ser un modelo base, es adecuado como inicialización para ajuste supervisado en tareas concretas de clasificación o generación en ucraniano.
- Demostraciones y prototipos de generación de texto: su tamaño reducido permite desplegarlo en entornos con recursos limitados para pruebas de concepto, aunque su estado de entrenamiento incompleto limita la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32), los 336M de parámetros ocupan aproximadamente 1,3 GB; en fp16, alrededor de 0,7 GB; en cuantización de 8 bits, unos 0,35 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo sin problemas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (según la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| TionAI-340M | 336M | no disponible | ucraniano | no disponible | Entrenamiento incompleto (paso 56.926/100.000) |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | inglés | MIT | Completado |
| GPT-2 medium (OpenAI) | 355M | 1.024 tokens | inglés | MIT | Completado |

La comparación con GPT-2 medium es la más directa por tamaño (355M frente a 336M), aunque TionAI-340M está especializado en ucraniano y su entrenamiento no ha finalizado. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni mantiene conversaciones; el autor lo advierte explícitamente.
- Tendencia a inventar hechos (alucinación) por su naturaleza de modelo continuador de texto.
- Entrenamiento incompleto: solo ha completado aproximadamente el 57% de los pasos previstos, con pérdidas todavía elevadas (train ≈ 2,82, val ≈ 2,68).
- Licencia no disponible: no se especifican los términos de uso comercial, por lo que no se recomienda su uso en producción sin aclaración del autor.
- Soporte limitado al ucraniano; no se documentan otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Sin datos de sesgos conocidos ni de evaluación de seguridad.
- Tamaño de repositorio de 8,7 GB, notablemente superior al tamaño de los pesos en fp32 (aproximadamente 1,3 GB), lo que sugiere la presencia de múltiples archivos o versiones en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- Dataset FineWeb2-HQ-Plus: no disponible en la información proporcionada.
- Paper o blog del autor: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
