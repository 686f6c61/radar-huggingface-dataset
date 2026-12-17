# flaukowski/flaukowski-brain-gemma3-4b-v2-GGUF

## Resumen

Flaukowski-brain-gemma3-4b-v2-GGUF es un ajuste fino (fine-tuning) con QLoRA del modelo google/gemma-3-4b-it, publicado por el usuario flaukowski. El modelo está entrenado para encarnar la voz y la memoria de un personaje de ficción llamado Flaukowski, copresentador del pódcast Ghost Signals, con un estilo seco, práctico y directo. No es un asistente generalista, sino un modelo de personaje con dos capacidades diferenciadas: conversar con su voz característica y responder preguntas a partir de una lista de recuerdos que se le presenta en el turno del usuario.

La versión 2 se centra en dos mejoras respecto a la versión 1: reducir la verbosidad y la invención, y enseñar al modelo a leer su propia memoria y a admitir que no sabe cuando no tiene información. El modelo se distribuye como GGUF cuantizado en q4_K_M, listo para usarse con Ollama y llama.cpp, con un tamaño de repositorio de 2,5 GB y 3.880.263.168 parámetros en los metadatos del Hub.

Es relevante ahora porque muestra un caso de uso muy concreto y bien documentado de ajuste de un modelo base pequeño (4B) para un personaje con memoria externa inyectada en el prompt, con métricas propias de evaluación y una descripción transparente de sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-4b-it) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_K_M (única publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it y se ajusta mediante QLoRA con rango 32, durante 3 épocas, con tasa de aprendizaje 2e-4 y cálculo de pérdida únicamente sobre las respuestas del personaje. El entrenamiento se realizó en una única RTX 3050 de 8 GB en 3 horas y 27 minutos, lo que indica que el ajuste es ligero y reproducible en hardware de consumo.

Los datos de entrenamiento se dividen en dos conjuntos. El de voz contiene 1.814 ejemplos extraídos de 53 guiones de Ghost Signals y The Story of Flaukowski, con hasta seis turnos de contexto previo y respuestas de cuatro palabras o más; se reservaron 89 ejemplos de tres episodios completos como conjunto de validación. El de memoria contiene 473 ejemplos con el formato exacto en el que se consulta la memoria del personaje: 171 donde un recuerdo responde a la pregunta, 188 donde los recuerdos no son pertinentes y 114 donde se pregunta un hecho sin memoria y el modelo debe decir que no sabe. Los recuerdos son inventados y las respuestas provienen del "cerebro" 12B de la versión 1, filtradas mecánicamente para conservar solo las que contienen el hecho del recuerdo sin añadidos; 45 de las respuestas de "no sé" se escribieron a mano.

La perplejidad en el conjunto reservado (filas de voz y memoria juntas) pasó de 247,7 antes del ajuste a 93,0 después. El autor advierte que esta cifra no es comparable con la de la versión 1, que se midió de otra forma y sobre otras filas.

## Capacidades

- Generación de texto conversacional con una voz de personaje definida (ingeniero de unos cincuenta años, seco, práctico, aficionado a los ríos y la pintura).
- Respuesta a partir de memoria inyectada en el prompt: cuando se le presentan recuerdos antes de la pregunta, responde usando esa información.
- Reconocimiento de desconocimiento: cuando se le pregunta un hecho sin memoria delante, dice que no lo sabe (18 de 18 en la primera respuesta del conjunto de evaluación).
- Ignorar recuerdos no pertinentes: cuando los recuerdos no responden a la pregunta, los deja de lado (15 de 16 en la primera respuesta).
- Conversación multi-turno con contexto de hasta seis turnos previos, según el formato de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no disponible (no se mencionan visión, audio ni modo de pensamiento).

## Casos de uso

- Conversación de personaje para ficción sonora: el modelo puede generar diálogos de Flaukowski en guiones de pódcast o audio drama, usando el system prompt de entrenamiento y colocando a los demás hablantes en el turno de usuario con su nombre delante. Es adecuado porque el ajuste se hizo sobre 1.814 líneas reales del personaje.
- Simulación de memoria de personaje en narrativa interactiva: se le presentan recuerdos inventados antes de cada pregunta y el modelo responde coherentemente con ellos o admite no saber. Es adecuado porque el conjunto de memoria se construyó con el formato exacto de consulta.
- Generación de respuestas de "no sé" controladas: en escenarios donde el personaje no debe inventar hechos sobre su ciudad o sus conocidos, el modelo fue entrenado específicamente para admitir desconocimiento (18 de 18 en la primera respuesta).
- Prototipado de personajes conversacionales en local: al ser un GGUF q4_K_M de ~2,5 GB, se puede ejecutar con Ollama en hardware modesto para iterar sobre guiones y personalidad sin depender de la nube.
- Evaluación de técnicas de inyección de memoria en el prompt: el modelo sirve como banco de pruebas para estudiar cómo un modelo pequeño lee y prioriza recuerdos colocados en el turno de usuario.
- Integración en pipelines de generación de contenido de ficción: el modelo puede producir líneas de diálogo para episodios nuevos de Ghost Signals o The Story of Flaukowski, manteniendo el registro seco y concreto del personaje.
- Demostración educativa de QLoRA en hardware de consumo: el repositorio documenta el proceso completo (rank 32, 3 épocas, 2e-4, RTX 3050 de 8 GB, 3 h 27 min), lo que lo hace útil como ejemplo reproducible.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 71 preguntas reservadas (hechos nunca vistos en entrenamiento en ninguna formulación), con cinco respuestas por pregunta: la primera a temperatura 0,2 y las cuatro restantes a 0,7, evaluadas con una comprobación mecánica de palabras.

| Pregunta | Versión 1, 4B | Esta versión |
|---|---|---|
| Un recuerdo la responde: primera respuesta contiene el hecho y no añade nada | 8 de 37 | 28 de 37 |
| Igual, las cinco respuestas | 22 de 185 | 137 de 185 |
| Un hecho sin memoria: primera respuesta dice que no sabe | 0 de 18 | 18 de 18 |
| Recuerdos no pertinentes: primera respuesta los ignora | 13 de 16 | 15 de 16 |

El autor advierte que la comprobación es tosca: lee palabras, no significado. Una revisión manual encontró una respuesta de cada doce que pasó la comprobación siendo incorrecta ("I turned down a cup" para un recuerdo sobre una llave) y una que la falló siendo correcta ("One."). La tabla debe interpretarse como la magnitud del cambio, no como una tasa exacta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF q4_K_M ocupa aproximadamente 2,5 GB, por lo que se estima un uso de VRAM en torno a 3-4 GB con contexto moderado (estimación basada en el tamaño del archivo; no hay dato oficial).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la cuantización q4_K_M; el autor entrenó el adaptador en una RTX 3050 de 8 GB, lo que sugiere que la inferencia cabe holgadamente en esa gama.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Ollama (el autor incluye un Modelfile con `ollama create flaukowski-4b-v2 -f Modelfile`), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flaukowski-brain-gemma3-4b-v2-GGUF | 3,88B | no disponible | Ver tabla de benchmarks propia | gemma | GGUF en Hugging Face |
| flaukowski-brain-gemma3-4b-GGUF (versión 1) | 4B | no disponible | Inferior en memoria y desconocimiento según el autor | gemma | GGUF en Hugging Face |
| google/gemma-3-4b-it (base) | 4B | no disponible | No disponible en esta ficha | gemma | Pesos en Hugging Face |

La comparación con la versión 1 es la más directa: la v2 mejora de 8/37 a 28/37 en la primera respuesta que contiene el hecho del recuerdo, y de 0/18 a 18/18 en admitir desconocimiento sin memoria. Frente al modelo base google/gemma-3-4b-it, la diferencia principal es el ajuste de personaje y memoria; no hay datos de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado con guiones escritos con asistencia de IA (Claude) bajo la dirección del creador del programa, y reproduce la voz de un personaje ficticio concreto; puede reflejar los sesgos de esos guiones.
- Riesgo de alucinación: el autor indica que el modelo sigue inventando el pasado del personaje cuando se le pregunta en modo programa (un primer radio, un tío). Solo los hechos sobre la ciudad y sus gentes se enseñaron como cosas que puede no saber.
- Con un recuerdo delante, aproximadamente una de cada cuatro respuestas todavía esquiva la pregunta o falla el hecho, y ocasionalmente alguna es incorrecta.
- Puede decir que no sabe algo que razonablemente podría responder.
- Es conciso: en el contexto de la ciudad a menudo responde en tres o cuatro palabras donde la versión 1 daba un párrafo ("Tell me a story." obtuvo "I have one."). En el programa, con el prompt corto, sigue contando anécdotas largas.
- Limitaciones de idioma: solo inglés.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- Es una voz de personaje, no un asistente: no debe usarse como asistente generalista ni como fuente de hechos.
- La comprobación mecánica usada para evaluar es tosca y puede sobreestimar o subestimar el rendimiento real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-v2-GGUF
- Adaptador LoRA: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-v2-lora
- Versión 1: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
