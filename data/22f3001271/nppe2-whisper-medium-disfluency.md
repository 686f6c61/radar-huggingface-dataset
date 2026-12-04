# 22f3001271/nppe2-whisper-medium-disfluency

## Resumen

Este modelo es un ajuste fino de Whisper medium para hindi, desarrollado por el usuario 22f3001271 en el contexto de la competicion NPPE-2 (DLP 26T3). Su tarea no es la transcripcion automatica convencional, sino la restauracion de disfluencias: a partir de un audio y de una transcripcion parcialmente limpiada, el modelo reconstruye la transcripcion verbatim insertando las pausas llenas y vacilaciones que la limpieza habia eliminado, como हम्म, उम्म, अह o हां.

El modelo parte de vasista22/whisper-hindi-medium y se ha entrenado con 900 clips de audio hindi de aproximadamente 10 segundos, con transcripciones verbatim, aplicando corrupciones sinteticas a los prompts para simular las entradas de test. La arquitectura es la de Whisper medium (transformer encoder-decoder con 763.857.920 parametros) y el contexto de audio queda limitado a los 30 segundos estandar del modelo.

Es relevante porque aborda un problema poco cubierto: la mayoria de sistemas ASR normalizan y eliminan disfluencias, lo que destruye informacion necesaria en tareas de analisis linguistico, evaluacion de fluidez o transcripcion forense. El modelo demuestra que un ajuste fino pequeno y dirigido puede recuperar esa informacion con una tasa de error por palabra de 0,111 en validacion, frente a 0,202 de la linea base que copia el texto dado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (transformer encoder-decoder) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana estandar de Whisper); contexto de texto del decoder no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium, un transformer encoder-decoder con atencion completa, adaptado al reconocimiento de voz. La innovacion del ajuste fino es el uso del decoder prompt: la transcripcion parcialmente limpiada se pasa como prompt_ids y el modelo genera la transcripcion verbatim tras los tokens especiales de inicio, idioma, tarea y ausencia de timestamps. Posteriormente, un paso de alineacion por palabras conserva cada palabra dada (reparando las que la limpieza por subcadenas habia danado, por ejemplo ै a है) e inserta solo los rellenos que faltan, con una estrategia que limita a dos rellenos insertados por hueco y por clip.

El entrenamiento consistio en un ajuste fino completo sobre 900 clips hindi de unos 10 segundos con transcripciones verbatim. Los prompts se corrompieron del mismo modo que las entradas de test (eliminando un tipo de relleno aleatorio mediante reemplazo de subcadenas) y se remuestrearon en cada epoca. Se uso AdamW con learning rate 1e-5, calentamiento lineal del 10 %, fp16 y SpecAugment, durante 6 epocas sobre los 900 clips; el numero de epocas y la estrategia de insercion se eligieron sobre una particion de validacion de 90 clips.

## Capacidades

- Restauracion de disfluencias en hindi: inserta pausas llenas y vacilaciones (हम्म, उम्म, अह, हां) en transcripciones parcialmente limpias.
- Transcripcion verbatim condicionada por prompt: acepta una transcripcion dada como decoder prompt y genera la version completa.
- Reconocimiento automatico de voz en hindi, heredado del modelo base.
- Reparacion de palabras danadas por limpieza por subcadenas durante el paso de alineacion.
- Generacion de texto condicionada a audio (encoder-decoder) con tokens especiales de idioma y tarea.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion verbatim para linguistica de corpus: el modelo permite conservar pausas llenas y vacilaciones en entrevistas o grabaciones de campo en hindi, informacion que los ASR convencionales eliminan y que es necesaria para estudiar fluidez, planificacion del discurso o patrones de duda.
- Evaluacion de fluidez en aprendizaje de idiomas: a partir de una transcripcion limpiada de un estudiante de hindi, el modelo recupera las vacilaciones reales y permite calcular metricas de fluidez con datos fidedignos.
- Analisis de calidad de transcripciones existentes: dado un audio y su transcripcion limpiada, el modelo reconstruye los rellenos omitidos y sirve para auditar la fidelidad de pipelines ASR previos.
- Investigacion en procesamiento de habla: el modelo es un punto de partida reproducible para experimentos de restauracion de disfluencias en hindi, con hiperparametros y estrategia de insercion documentados en training_info.json.
- Generacion de datos de entrenamiento: las transcripciones verbatim producidas pueden usarse para aumentar corpus de ASR verbatim en hindi, un recurso escaso.
- Transcripcion forense o de entrevistas: en contextos donde la literalidad importa, el modelo conserva las hesitaciones del hablante en lugar de normalizarlas, con la limitacion de clips de unos 10 segundos y de la ventana de 30 segundos de Whisper.

## Benchmarks y rendimiento

| Metrica | Este modelo (fusion con limite) | Linea base (copiar el texto dado) |
|---|---|---|
| WER medio por clip en validacion (90 clips, prompts tipo test) | 0,111 | 0,202 |
| WER en leaderboard publico | 0,168 | 0,194 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB solo para los pesos (763.857.920 parametros), mas el coste de activaciones y del encoder de audio; en la practica se recomienda al menos 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: transformers (referencia de la model card), y previsiblemente llama.cpp, Ollama o TGI si se generan conversiones compatibles, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 22f3001271/nppe2-whisper-medium-disfluency | 763.857.920 | 30 s de audio | Restauracion de disfluencias en hindi | Apache 2.0 | Hugging Face |
| vasista22/whisper-hindi-medium | no disponible | 30 s de audio | ASR en hindi | no disponible | Hugging Face |
| openai/whisper-medium | 769 M | 30 s de audio | ASR multilingue | MIT | Hugging Face, OpenAI |

La comparacion con alternativas especificas de restauracion de disfluencias en hindi no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 900 clips de aproximadamente 10 segundos: la generalizacion a dominios, acentos o duraciones distintas es incierta.
- Solo soporta hindi; no se ha validado para otros idiomas ni para code-switching.
- La ventana de audio esta limitada a los 30 segundos de Whisper; clips mas largos requieren segmentacion.
- Depende de una transcripcion dada como prompt: sin ella, el comportamiento verbatim no esta garantizado.
- La estrategia de insercion limita a dos rellenos por hueco y por clip, lo que puede infrarepresentar habla muy disfluente.
- Riesgo de alucinacion inherente a los modelos generativos de Whisper, especialmente en audio ruidoso o con solapamiento de hablantes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de la competicion pueden tener condiciones adicionales no detalladas.
- El paso de alineacion por palabras y la reparacion de palabras danadas forman parte del pipeline de inferencia; usos fuera de ese pipeline pueden degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22f3001271/nppe2-whisper-medium-disfluency
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-medium
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
