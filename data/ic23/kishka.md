# ic23/Kishka

## Resumen

Kishka es un modelo de generación de texto en ruso publicado por el usuario ic23 en Hugging Face, obtenido mediante ajuste fino (fine-tuning) del modelo base ai-forever/rugpt3medium_based_on_gpt2. Se distribuye en formato safetensors y es compatible con la librería transformers, con pipeline de text-generation. El autor lo etiqueta como conversacional, con las etiquetas adicionales "kashka" y "silly", lo que sugiere un ajuste orientado a diálogo informal o con un tono desenfadado.

El modelo hereda la arquitectura GPT-2 del checkpoint base de ai-forever, que fue entrenado específicamente para ruso. El repositorio ocupa 2,9 GB, coherente con el tamaño medium de la familia ruGPT-3 (aproximadamente 355 millones de parámetros en precisión completa). No se dispone de información sobre licencia, benchmarks ni detalles del proceso de ajuste en la model card.

Su relevancia es limitada: se trata de un experimento personal sin descargas ni likes en el momento de la consulta, sin documentación técnica sobre datos de entrenamiento ni evaluación. Resulta útil únicamente como ejemplo de fine-tuning ligero sobre ruGPT-3 medium para experimentos conversacionales en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), heredada de ai-forever/rugpt3medium_based_on_gpt2 |
| Parametros totales | no disponible (repo de 2,9 GB; el base medium de ruGPT-3 ronda los 355 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los modelos GPT-2 base suelen usar 1024 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-2, un transformer decoder-only con atención causal, heredada del checkpoint base ai-forever/rugpt3medium_based_on_gpt2. Este checkpoint base fue entrenado por el proyecto ruGPT-3 de ai-forever (SberDevices) sobre corpus en ruso. Kishka añade un ajuste fino adicional por parte del autor ic23, pero la model card no documenta el volumen de datos, la composición del dataset, la duración del entrenamiento ni el uso de técnicas como RLHF o DPO.

No se han publicado innovaciones técnicas ni detalles sobre el procedimiento de ajuste. Las únicas pistas son las etiquetas "conversational", "kashka" y "silly", que apuntan a un fine-tuning orientado a generar respuestas conversacionales en ruso, posiblemente con un estilo informal o humorístico. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto en ruso con el pipeline estándar de transformers.
- Conversación multi-turno básica, según la etiqueta "conversational" del autor.
- Estilo informal o "silly" (desenfadado), según las etiquetas declaradas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ruso.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Experimentos de fine-tuning conversacional en ruso: útil como plantilla de partida para desarrolladores que quieran replicar un ajuste ligero sobre ruGPT-3 medium y comparar hiperparámetros.
- Chatbots informales de demostración: el etiquetado "conversational" y "silly" permite usarlo en prototipos de diálogo desenfadado en ruso, siempre que se valide la calidad de las respuestas.
- Generación de texto creativo en ruso: puede emplearse para completar textos, diálogos ficticios o guiones breves en contextos no críticos.
- Evaluación académica de checkpoints derivados: sirve como ejemplo de modelo comunitario sin documentación para estudiar la reproducibilidad en el ecosistema Hugging Face.
- Pruebas de despliegue con transformers y endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante la infraestructura de endpoints de Hugging Face para validar pipelines de inferencia.
- Base para ajustes posteriores más documentados: al partir de un modelo en ruso, puede reutilizarse como punto de partida para fine-tunings con datasets propios, aunque se recomienda usar directamente el checkpoint original ai-forever/rugpt3medium_based_on_gpt2 por su mayor trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; por el tamaño del repo (2,9 GB en safetensors) y el tamaño medium de ruGPT-3, la inferencia en fp32 requeriría aproximadamente 1,4-2 GB de VRAM, y en fp16 alrededor de 0,8-1 GB.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente en teoría.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1060 6 GB o superior), aunque no está verificado por el autor.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ic23/Kishka | no disponible (base medium ~355 M) | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| ai-forever/rugpt3medium_based_on_gpt2 | ~355 M | no disponible en esta ficha | sin datos aqui | no disponible en esta ficha | Hugging Face (modelo base) |
| ai-forever/rugpt3small_based_on_gpt2 | ~125 M | no disponible en esta ficha | sin datos aqui | no disponible en esta ficha | Hugging Face |
| ai-forever/rugpt3large_based_on_gpt2 | ~760 M | no disponible en esta ficha | sin datos aqui | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la familia ruGPT-3 por ser el linaje directo del modelo; no se dispone de datos de rendimiento ni de licencia para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Sin benchmarks ni evaluación: no hay evidencia de calidad de generación ni de comportamiento conversacional.
- Riesgo de alucinación alto y no medido, propio de un GPT-2 medium sin ajuste documentado con RLHF.
- Contexto limitado previsiblemente a 1024 tokens (valor típico de GPT-2), aunque no está confirmado en la ficha.
- Solo soporta ruso; no hay evidencia de capacidades multilingües.
- El etiquetado "silly" sugiere un estilo informal que puede ser inadecuado para aplicaciones serias o de atención al cliente.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- No se documenta el dataset de ajuste, por lo que no se pueden evaluar sesgos ni contaminación de datos.
- Para producción se recomienda usar el checkpoint base ai-forever/rugpt3medium_based_on_gpt2 o modelos rusos más documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ic23/Kishka
- Modelo base: https://huggingface.co/ai-forever/rugpt3medium_based_on_gpt2
