# dakshpanchal22/arrax-chat

## Resumen

Arrax Chat es un modelo de lenguaje de caracteres (character-level) escrito desde cero por dakshpanchal22 y entrenado sobre pares de pregunta y respuesta del dataset databricks-dolly-15k. Con 2.714.112 parametros, 6 capas, 6 cabezas de atencion, dimension de modelo 192 y una ventana de contexto de 256 caracteres, es un experimento educativo de escala minima, no un asistente conversacional funcional. El propio autor lo declara explicitamente: "no es un asistente", continua texto con forma de conversacion y no conoce hechos.

Su relevancia es pedagogica: documenta de forma transparente el proceso completo de entrenamiento (arquitectura, hiperparametros, curva de perdida, ejemplos de salida reales incluyendo fallos) en un entorno sin GPU (1 vCPU, 1,9 GB de RAM, 75 minutos de entrenamiento). Sirve como referencia para entender el comportamiento de un transformer a escala de juguete y para calibrar expectativas sobre modelos character-level entrenados con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only character-level (6 capas, 6 cabezas, d_model 192) |
| Parametros totales | 2.714.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en precision completa, fichero .pt) |
| Idiomas soportados | en |
| Licencia | MIT para el codigo; CC BY-SA 3.0 para los datos de entrenamiento |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Transformer decoder-only de tipo GPT con tokenizacion a nivel de caracter: vocabulario de 96 simbolos, 6 capas, 6 cabezas de atencion, d_model 192 y block_size (contexto) de 256. El corpus de entrenamiento consta de 14.711 pares del dataset databricks-dolly-15k (CC BY-SA 3.0), equivalentes a 5.122.966 caracteres formateados como turnos `User: <pregunta>` seguidos de `Arrax: <respuesta>`.

El entrenamiento se ejecuto en CPU (1 vCPU, 1,9 GB de RAM, sin GPU) durante 4.495 segundos (74 minutos y 55 segundos) a 2.770 tokens/s, completando 6.080 pasos de los 8.800 planificados y viendo 12.451.840 tokens (2,43 pasadas sobre el corpus). La perdida de validacion final fue 1,4727 en el paso 6.000, equivalente a 2,12 bits por caracter. No se aplico instruction tuning, RLHF ni DPO; el autor indica explicitamente que el modelo no fue entrenado para seguir instrucciones.

## Capacidades

- Generacion de texto a nivel de caracter en formato de conversacion (turnos `User:` / `Arrax:`).
- Continuacion de texto con apariencia conversacional; no responde preguntas ni recupera hechos.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- No dispone de instruction tuning; el autor advierte que no sigue instrucciones.

## Casos de uso

- Docencia sobre transformers a escala minima: el modelo permite inspeccionar pesos, activaciones y curva de perdida en un portatil sin GPU, y reproducir el entrenamiento completo en menos de dos horas.
- Estudio empirico de tokenizacion character-level: sirve para medir como un vocabulario de 96 simbolos afecta a la perdida por caracter (2,12 bpc) y a la calidad de las cadenas generadas.
- Analisis de deriva conversacional: el comportamiento documentado (el modelo genera turnos `User:` por su cuenta tras responder) es un caso de estudio util para investigar fallos de modelos pequenos.
- Prototipado de pipelines de entrenamiento: el codigo de carga y generacion (CharTransformer, checkpoint con config, stoi/itos) sirve como plantilla didactica para experimentos propios.
- Evaluacion de expectativas en proyectos de IA: los ejemplos verbatim del model card (respuestas inventadas sobre la capital de Francia o como hacer te) son material de referencia para explicar la diferencia entre fluidez superficial y conocimiento.
- Pruebas de infraestructura de inferencia en CPU: con 2,7 millones de parametros, el modelo permite validar scripts de carga, generacion y semillas en entornos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la perdida de validacion final (1,4727 en el paso 6.000, 2,12 bits por caracter).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.714.112 parametros en precision completa (float32) el peso ronda los 10,9 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizo en 1 vCPU y 1,9 GB de RAM.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en equipos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` del fichero `arrax-chat.pt` y la clase `CharTransformer` del repositorio ai-lab); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 2.770 tokens/s en 1 vCPU; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Por escala y naturaleza (character-level, educativo, entrenado desde cero), no hay alternativas equivalentes documentadas en el material proporcionado.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no es un asistente: produce texto con forma de conversacion, no respuestas.
- No tiene conocimiento: nombres, fechas y numeros en su salida son inventados (por ejemplo, responde con texto sin sentido a "What is the capital of France?").
- Deriva conversacional: tras responder, a menudo inicia un nuevo turno `User:` por su cuenta.
- No fue entrenado para seguir instrucciones ni recibio instruction tuning.
- Al ser character-level, comete errores ortograficos de forma habitual.
- Ventana de contexto muy reducida (256 caracteres), lo que impide mantener conversaciones multi-turno largas.
- Solo ingles; no hay soporte multilingue.
- Licencia: MIT para el codigo, pero los datos de entrenamiento son CC BY-SA 3.0 (atribucion a databricks-dolly-15k), lo que condiciona la redistribucion de derivados.
- Para produccion: no es apto como asistente ni para tareas que requieran precision factual; su uso razonable es educativo o de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/dakshpanchal22/arrax-chat
- Demo (Space): https://huggingface.co/spaces/dakshpanchal22/arrax-chat
- Codigo y writeup: https://github.com/dakshpanchal22/ai-lab/tree/main/experiments/003-arrax-chat
- Resto del laboratorio: https://dakshpanchal22.github.io/ai-lab/
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
