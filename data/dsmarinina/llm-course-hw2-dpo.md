# dsmarinina/llm-course-hw2-dpo

## Resumen

`dsmarinina/llm-course-hw2-dpo` es un ajuste fino por DPO (Direct Preference Optimization) del modelo `HuggingFaceTB/SmolLM-135M-Instruct`, publicado por el usuario dsmarinina como parte de un trabajo de curso (HW2) de un programa sobre RLHF y optimizacion de preferencias. No se trata de un modelo de proposito general ni de un lanzamiento de una organizacion de investigacion, sino de una demostracion educativa: se aplica el objetivo DPO sobre pares de respuestas preferidas y rechazadas del dataset `HumanLLMs/Human-Like-DPO-Dataset` para desplazar el estilo de respuesta del modelo base hacia respuestas mas naturales y conversacionales.

El modelo conserva la arquitectura del SmolLM-135M original: un transformer causal decoder-only de 134.515.008 parametros (unos 135 millones), con licencia no disponible en el repositorio y entrenado exclusivamente para ingles. El contexto efectivo utilizado durante el ajuste fue de 512 tokens (con prompts truncados a 256), aunque la ventana de contexto nativa del modelo base es mayor; el autor no documenta el limite final del checkpoint publicado.

Su relevancia es acotada y de caracter didactico: sirve para ilustrar como se implementa DPO desde cero en PyTorch (calculo manual de log-probabilidades, modelo de referencia congelado, perdida DPO con beta, mascaras de atencion personalizadas) sobre hardware modesto. No hay evaluacion cuantitativa publicada, ni win rate, ni benchmarks, ni estudio de ablacion, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (derivado de SmolLM-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (prompts truncados a 256); contexto nativo del base no documentado en esta ficha |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; sin GGUF publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers, PyTorch) |
| Modelo base | HuggingFaceTB/SmolLM-135M-Instruct |
| Dataset de preferencias | HumanLLMs/Human-Like-DPO-Dataset (10.884 pares cargados) |
| Objetivo de entrenamiento | DPO con modelo de referencia congelado, beta = 1.0 |
| Tamano del repositorio | 0,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de `SmolLM-135M-Instruct`, un transformer causal decoder-only de aproximadamente 135 millones de parametros. Sobre el se aplica DPO puro: se mantiene una politica entrenable y una copia congelada del mismo checkpoint como referencia, y se optimiza la perdida DPO comparando las log-probabilidades de las respuestas `chosen` y `rejected` bajo ambos modelos. La implementacion del curso es manual en PyTorch: aplica la plantilla de chat del tokenizer base al prompt, tokeniza prompt y completions de forma independiente, construye padding y mascaras de atencion personalizadas, y excluye los tokens del prompt del calculo de log-probabilidades agregadas.

La configuracion documentada en el notebook es: 1 epoca configurada, batch size 4, learning rate 5e-5, beta DPO 1.0, longitud maxima de secuencia 512 tokens, longitud maxima de prompt 256 tokens, semilla 42, optimizador AdamW, precision mixta con autocast `float16` y gradient scaler en CUDA, y 2.721 batches esperados por epoca. No se documenta un registro agregado completo de entrenamiento ni una evaluacion cuantitativa sobre conjunto de validacion o test. El autor advierte explicitamente que el checkpoint no reclama win rate, reward accuracy ni mejora agregada antes/despues. No hay innovaciones tecnicas destacables mas alla de la implementacion didactica del objetivo DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Respuestas de estilo mas informal y natural tras el ajuste DPO (segun el ejemplo cualitativo del autor).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones de un solo turno o multi-turno.
- Generacion con muestreo (temperatura, `do_sample`) y decodificacion estandar de transformers.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No documenta tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de etiquetas think ni modo de pensamiento.

## Casos de uso

- Docencia y practicas de RLHF/DPO: el modelo sirve como referencia ejecutable para comparar una politica ajustada con su referencia congelada en ejercicios de optimizacion de preferencias, dado que el notebook documenta la implementacion completa del objetivo.
- Experimentos de alineacion a bajo coste: con 135 millones de parametros y 1 epoca sobre 10.884 pares, se puede reproducir el pipeline en una unica GPU consumer para estudiar el efecto de beta, learning rate o numero de epocas sobre el estilo de respuesta.
- Generacion de texto ligera en prototipos: util para maquetar interfaces conversacionales o demos de chatbot en ingles donde la latencia y el coste importan mas que la calidad factual.
- Pruebas de infraestructura de inferencia: por su tamano reducido, es adecuado para validar despliegues con transformers, text-generation-inference o endpoints compatibles antes de migrar a modelos mayores.
- Analisis cualitativo de deriva de estilo: permite estudiar como DPO modifica el tono (el autor observa respuestas mas informales y con emojis) sin cambiar el tamano del modelo.
- Baseline en investigacion comparativa: sirve como punto de partida de 135M parametros frente a modelos ajustados con DPO de mayor escala, siempre que se documente la ausencia de evaluacion cuantitativa.
- No se recomienda para atencion al cliente en produccion, generacion de codigo, matematicas, asesoramiento de alto riesgo ni tareas que requieran fidelidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe win rate, reward accuracy, puntuacion de benchmark ni mejora agregada antes/despues documentada para este checkpoint, y que el unico ejemplo mostrado ("What's your morning routine like?") es una generacion estocastica unica, no una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en `float16`: aproximadamente 0,3 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en `float32`: alrededor de 0,55 GB de pesos; tambien trivial para GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para generacion de baja concurrencia; A100/H100 no son necesarias.
- Cabe en GPU consumer y en GPUs integradas con suficiente memoria compartida; tambien es viable en CPU con latencia mayor.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag presente), endpoints compatibles; no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsmarinina/llm-course-hw2-dpo | 134,5 M | 512 en entrenamiento | DPO sobre SmolLM-135M-Instruct | No disponible | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM-135M-Instruct | ~135 M | No disponible en esta ficha | SFT/Instruct | No disponible en esta ficha | Hugging Face, ampliamente usado |
| SmolLM2-135M-Instruct | ~135 M | No disponible en esta ficha | Instruct | No disponible en esta ficha | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~500 M | No disponible en esta ficha | Instruct | No disponible en esta ficha | Hugging Face |

La comparativa es orientativa: el checkpoint de dsmarinina es un experimento de curso sin evaluacion, mientras que los modelos base y alternativos cuentan con documentacion y uso comunitario mucho mayores. No se dispone de datos de rendimiento comparables para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Ausencia total de evaluacion cuantitativa: no hay win rate, reward accuracy, benchmarks ni prueba de preferencia humana documentada.
- Riesgo alto de respuestas incoherentes, inventadas o inapropiadas; el autor desaconseja su uso para consejos de alto riesgo.
- Sesgos desconocidos: el dataset de preferencias refleja un estilo conversacional concreto y no mide veracidad, utilidad ni seguridad de forma universal.
- Limitacion idiomatica: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Contexto efectivo corto en entrenamiento (512 tokens, prompts de 256), lo que puede degradar el comportamiento en conversaciones largas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue.
- El ajuste se realizo con 1 epoca configurada y sin registro agregado completo; el autor advierte que el progreso mostrado en el notebook no constituye un informe de entrenamiento completo.
- El ejemplo cualitativo incluido contiene debilidades en ambas versiones (antes y despues), por lo que no demuestra mejora factual ni de calidad general.
- Sin pesos GGUF publicados, el despliegue en llama.cpp u Ollama requiere conversion y validacion propias.
- No apto para produccion sin una evaluacion independiente previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw2-dpo
- Commit de publicacion: https://huggingface.co/dsmarinina/llm-course-hw2-dpo/commit/8fe091c248b76257d9a474abf920a193b4ea37c5
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Modelo de recompensa del mismo curso (HW2): https://huggingface.co/dsmarinina/llm-course-hw2-reward-model
