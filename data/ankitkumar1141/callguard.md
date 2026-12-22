# Ankitkumar1141/CallGuard

## Resumen

CallGuard es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Ankitkumar1141, diseñado para detectar posibles estafas telefónicas en transcripciones de llamadas en inglés. El adaptador puntúa la conversación acumulada después de cada turno del interlocutor y emite una señal de riesgo cuando el comportamiento del hablante sugiere tácticas fraudulentas (por ejemplo, solicitar un código de un solo uso o pedir una acción inmediata).

El modelo aborda un problema concreto de seguridad: la detección temprana de fraude telefónico en tiempo real a partir de texto, sin transcripción de audio. Su relevancia radica en que combina un modelo base pequeño (2B parámetros) con un adaptador ligero (repo de 0,1 GB), lo que permite despliegue en hardware modesto y evaluación mediante un test de "gemelos de estafa" que empareja llamadas con el mismo tema pero distinto comportamiento del interlocutor.

La ficha se basa únicamente en la información publicada en la model card y el repositorio del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (la ventana de puntuación conserva los 2.048 tokens más recientes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

CallGuard es un adaptador LoRA de rango 16 y alpha 32 entrenado durante tres épocas con una tasa de aprendizaje de 1e-4 sobre 13.086 ejemplos de llamadas sintéticas y asistidas por IA. El adaptador se aplica sobre Qwen/Qwen3.5-2B y se seleccionó la segunda de dos ejecuciones de entrenamiento según las puntuaciones de validación. El entrenamiento lo realizó Adaption AutoScientist.

La tarea se formula como una puntuación de preferencia entre dos tokens: el modelo compara su preferencia por el primer token de `SCAM` frente a `SAFE` sobre la conversación acumulada. El umbral operativo publicado es 0,8519538508186341, seleccionado para marcar como máximo el 5 % de las llamadas genuinas de validación. El autor advierte que una puntuación del 90 % no implica que el 90 % de llamadas similares sean estafas, y que las etiquetas de entrenamiento proceden de reglas de palabras clave y pueden ser erróneas.

## Capacidades

- Generación de texto y puntuación de riesgo conversacional en inglés.
- Detección de tácticas de estafa telefónica por turnos (solicitud de códigos de un solo uso, presión para actuar, petición de datos de tarjeta, etc.).
- Evaluación incremental: puntúa tras cada turno del interlocutor y muestra cuándo aparece la primera advertencia.
- Identificación de tácticas concretas y sugerencia de siguiente acción en la demo de Gradio.
- Soporte de conversaciones multi-turno dentro de la ventana de 2.048 tokens.
- No soporta transcripción de audio: trabaja exclusivamente con transcripciones de texto en inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de llamadas entrantes en centralitas VoIP: integrar el adaptador en el pipeline de transcripción para puntuar cada turno y disparar una alerta cuando se cruce el umbral; es adecuado por su tamaño reducido y su enfoque en detección temprana.
- Sistemas de aviso al usuario en tiempo real: mostrar una advertencia en la interfaz de la aplicación de telefonía cuando el interlocutor solicite un código de verificación o una acción inmediata, aprovechando la puntuación por turno.
- Análisis forense de grabaciones transcritas: revisar transcripciones post hoc para clasificar llamadas como sospechosas y priorizar las que requieran revisión humana.
- Formación y concienciación antifraude: usar la demo de Gradio para mostrar a usuarios cómo evoluciona el riesgo en una conversación y qué señales delatan una estafa.
- Investigación en detección de fraude: servir como línea base reproducible con el test de gemelos de estafa y los puntos operativos publicados para comparar nuevos métodos.
- Monitorización de calidad en centros de atención: detectar patrones de comportamiento fraudulento en conversaciones grabadas y transcritas, siempre con revisión humana previa a cualquier acción.
- Evaluación de robustez de filtros de seguridad: emplear el adaptador como componente de un sistema de seguridad conversacional en inglés, teniendo en cuenta su tasa de falsos positivos en fuentes sintéticas nuevas.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes (una llamada se considera marcada si algún turno del interlocutor supera el umbral):

| Conjunto de prueba | Estafas detectadas | Llamadas genuinas marcadas |
|---|---:|---:|
| Llamadas reales de YouTube | 18/20 | Ninguna llamada genuina |
| Llamadas retenidas de las fuentes de entrenamiento | 152/152 | 2/196 |
| Nueva fuente sintética | 62/62 | 95/400 |
| Gemelos de estafa | 10/11 | 7/11 |
| Gemelos de estafa más difíciles | 11/12 | 2/12 |

El modelo base detectó 11 de 20 llamadas reales de estafa, frente a 18 de 20 de CallGuard. En la nueva fuente sintética, CallGuard detectó cuatro estafas más y generó 71 falsas alarmas más que el modelo base. El autor señala que todas las llamadas reales del conjunto de prueba eran estafas, por lo que la tasa real de falsos positivos en el mundo real es desconocida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 2B parámetros, la inferencia requiere cargar el modelo base completo más el adaptador.
- GPU recomendadas: no disponible; el ejemplo de la model card indica ejecución en GPU CUDA cuando está disponible, con respaldo en CPU.
- GPU de consumo: no se especifica compatibilidad concreta; por el tamaño del modelo base (2B) es razonable esperar ejecución en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el ejemplo oficial usa la librería PEFT con el código de `eval_llm.py` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de detección de estafa externos en la información disponible. La única comparación documentada es frente a su modelo base:

| Modelo | Parámetros | Contexto | Estafas reales detectadas | Licencia |
|---|---|---|---|---|
| CallGuard (LoRA sobre Qwen3.5-2B) | 2B base + adaptador LoRA | 2.048 tokens | 18/20 | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible en esta ficha | 11/20 | No disponible en esta ficha |

## Limitaciones y advertencias

- Solo funciona con transcripciones de texto en inglés; no transcribe audio.
- La tasa real de falsos positivos en llamadas genuinas del mundo real es desconocida, porque todas las llamadas reales del conjunto de prueba eran estafas.
- En una nueva fuente sintética, el modelo generó 95 falsas alarmas sobre 400 llamadas genuinas (cerca del 24 %), muy por encima del 5 % objetivo de validación.
- Las etiquetas de entrenamiento proceden de reglas de palabras clave y pueden ser incorrectas; las tácticas sugeridas deben tratarse como explicaciones posibles, no como hechos.
- Una puntuación baja no permite concluir que el interlocutor sea genuino.
- Las alertas deben revisarse antes de actuar; el modelo no sustituye la verificación humana.
- El autor recomienda usar ejemplos ficticios o redactados y no incluir contraseñas, códigos de verificación ni datos de cuenta en las transcripciones.
- En la evaluación de respuestas escritas de AutoScientist, el juez prefirió las respuestas del modelo base con más frecuencia (win rate de 0,18 para el adaptador); la detección de estafa se mide por separado.
- No hay datos publicados sobre sesgos, cuantización, latencia ni despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ankitkumar1141/CallGuard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio y demo: https://github.com/Ankitkumar1141/CallGuard
- Instrucciones de demo: https://github.com/Ankitkumar1141/CallGuard#run-the-demo
- Dataset card: https://github.com/Ankitkumar1141/CallGuard/blob/main/docs/DATASET_CARD.md
- Informe completo de resultados: https://github.com/Ankitkumar1141/CallGuard/blob/main/results/REPORT.md
- Puntos operativos comparados: https://github.com/Ankitkumar1141/CallGuard/blob/main/results/OPERATING_POINTS.md
- Test de gemelos de estafa: https://github.com/Ankitkumar1141/CallGuard/blob/main/data/twins_test.txt
- Selección de ejecución de entrenamiento: https://github.com/Ankitkumar1141/CallGuard/blob/main/results/selection.json
- Instrucciones de entrenamiento y evaluación: https://github.com/Ankitkumar1141/CallGuard#training-and-evaluation
