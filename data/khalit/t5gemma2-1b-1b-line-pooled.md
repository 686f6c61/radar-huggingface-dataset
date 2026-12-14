# khalit/t5gemma2-1b-1b-line-pooled

## Resumen

T5Gemma 2 1B-1B line-pooled es un ajuste fino del modelo encoder-decoder google/t5gemma-2-1b-1b, desarrollado por el usuario khalit dentro de un proyecto que compara arquitecturas encoder-decoder frente a decoder-only en tareas de entrada larga y salida corta. El modelo resuelve una tarea concreta de analisis de transcripciones: dado un transcript de conversacion con lineas numeradas y una pregunta con opciones de respuesta definidas, devuelve un JSON con los numeros de linea que sirven de evidencia, la opcion elegida y un resumen.

La innovacion principal es el pooling por lineas: en lugar de que el decodificador atienda a un vector por token, las salidas del encoder correspondientes a cada linea se promedian en un unico vector antes de la atencion cruzada. Los numeros de linea, la pregunta y las instrucciones conservan sus propios vectores para que las referencias sigan siendo legibles. Esto reduce drasticamente la longitud de la memoria de atencion a costa de una pequena perdida de puntuacion (0,811 a 0,802 en preguntas de entrenamiento). No se anaden pesos nuevos; el pooling se activa mediante el parametro `pool_lines` de `train_config.json`.

El modelo tiene 1,70B parametros declarados en la model card (2.115.977.456 segun los metadatos del Hub, que incluyen el encoder y el decodificador), se distribuye en safetensors y esta pensado exclusivamente para transcripciones en ingles. Es relevante como pieza de investigacion reproducible: el codigo, los datos publicos y la configuracion de entrenamiento estan disponibles, y el ajuste se hizo con recursos de consumo (dos RTX 5090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5Gemma 2, basado en Gemma 3) con pooling de lineas en la atencion cruzada |
| Parametros totales | 1,70B declarados en la model card; 2.115.977.456 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (tamano de secuencia usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/t5gemma-2-1b-1b, un encoder-decoder que combina un encoder y un decodificador de aproximadamente 1B parametros cada uno, derivado de la familia Gemma 3. Sobre esa base, el ajuste introduce un mecanismo de pooling: las representaciones de salida del encoder para cada linea del transcript se promedian en un solo vector, de modo que la atencion cruzada del decodificador opera sobre una memoria mucho mas corta. Los tokens de numeracion de linea, la pregunta y las instrucciones no se agrupan, lo que preserva la capacidad de citar numeros de linea concretos. La arquitectura modificada no esta en `transformers`; se define en el repositorio del proyecto y se carga con su propio codigo, que construye el modelo desde la configuracion del modelo base y despues inyecta estos pesos.

El entrenamiento fue completo (todos los parametros), durante una sola epoca, sin etapa de adaptacion, con AdamW de 8 bits, tasa de aprendizaje 1e-5, lotes de 32 secuencias de hasta 16.384 tokens y paralelismo de datos sobre dos RTX 5090. Los datos son pares (transcript, pregunta) procedentes de dialogos de call-center de AppTek, Taskmaster, visitas clinicas ACI-Bench y episodios de podcast SPoRC, etiquetados por LLM: un modelo abierto local para las preguntas generales y Claude Sonnet para las preguntas de eventos raros sobre vulnerabilidad, quejas e insatisfaccion. Solo la parte de preguntas generales con licencia permisiva es publica, como el dataset khalit/transcript-qa.

## Capacidades

- Generacion de texto estructurado en formato JSON con tres campos: `evidence` (lista de numeros de linea), `answer` (opcion elegida) y `summary` (resumen).
- Razonamiento extractivo sobre entradas largas: localiza evidencia en transcripciones de hasta 16.384 tokens.
- Seleccion de respuesta entre opciones predefinidas (tarea de eleccion multiple sobre el contenido del transcript).
- Resumen de la evidencia citada.
- Procesamiento de conversaciones multi-turno con lineas numeradas (dialogos de call-center, visitas clinicas, podcasts).
- No soporta tool calling ni function calling.
- No es un modelo de chat ni un agente conversacional; no tiene modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de calidad en call-centers: dado un transcript de una llamada con lineas numeradas y una pregunta sobre insatisfaccion o queja, el modelo devuelve las lineas exactas que evidencian el problema y una respuesta categorizada, lo que permite auditar conversaciones a escala sin revision manual linea a linea.
- Revision de visitas clinicas: sobre transcripciones de consultas (tipo ACI-Bench), localizar en que lineas se mencionan sintomas, diagnosticos o recomendaciones y resumir la evidencia para revision posterior por personal cualificado.
- Busqueda de evidencia en podcasts: con episodios transcritos y numerados, responder preguntas del tipo "en que momento se habla de X" citando las lineas concretas, util para generar indices o capitulos tematicos.
- Etiquetado asistido de datasets: usar el modelo para preanotar pares (transcript, pregunta) con evidencia y respuesta, que luego se revisan o se usan como senal de entrenamiento en un pipeline mayor.
- Evaluacion comparativa de arquitecturas: como referencia reproducible en estudios que comparan encoder-decoder frente a decoder-only en tareas de entrada larga y salida corta, gracias al codigo y la configuracion publicados.
- Extraccion de evidencia para sistemas de cumplimiento: en entornos donde se exige justificar una decision con el fragmento textual exacto del transcript, el campo `evidence` proporciona trazabilidad directa a las lineas citadas.
- Prototipado en hardware de consumo: al caber en dos RTX 5090 para entrenamiento y ser un modelo de 1,7B, sirve para experimentar con pooling de memoria y tareas extractivas sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados sobre el split de test limpio de khalit/transcript-qa, evaluados con su `score.py`, una sola semilla. Las puntuaciones son concordancia con el etiquetador LLM del dataset, no exactitud frente a etiquetas humanas.

| Modelo | Preguntas de entrenamiento | Preguntas retenidas sin gemela | Evidencia |
|---|---|---|---|
| Este modelo (con pooling) | 0,802 | 0,679 | 0,717 |
| Mismo modelo sin pooling | 0,811 | 0,686 | 0,727 |
| Suelo (respuesta mayoritaria, sin evidencia) | 0,553 | 0,582 | 0,204 |

El autor advierte que diferencias de 0,01 a 0,05 entre modelos quedan dentro de lo que podria mover una segunda semilla. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,7B en fp16 se situa en torno a 3,5-4 GB de pesos, y en cuantizaciones de 8 o 4 bits aproximadamente la mitad o un cuarto, pero no se han publicado mediciones para este ajuste.
- GPU recomendadas: el entrenamiento se realizo con dos RTX 5090 (32 GB cada una); para inferencia cabe en GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en fp16, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: no se puede usar `transformers` estandar ni vLLM/llama.cpp/Ollama directamente, porque la arquitectura modificada (pooling de lineas) se define en el repositorio del proyecto y requiere su cargador. El flujo documentado es clonar el repositorio en el commit `25daddb`, sincronizar dependencias con `uv` y ejecutar `src.train.generate` con el backend `hf_encdec`.
- Latencia y throughput: no disponible. La decodificacion es greedy y el prompt debe ser el de entrenamiento (`src/train/data.record_prompt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khalit/t5gemma2-1b-1b-line-pooled | 1,70B | 16.384 tokens | Encoder-decoder con pooling por lineas, tarea extractiva | Gemma Terms of Use | Pesos en HF, codigo en GitHub |
| google/t5gemma-2-1b-1b (base) | ~1B+1B | no disponible en la informacion | Encoder-decoder general | Gemma Terms of Use | Pesos en HF |
| Mismo modelo sin pooling (variante del proyecto) | 1,70B | 16.384 tokens | Encoder-decoder sin pooling | Gemma Terms of Use | Referenciado en la model card, no como repo independiente |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa conversaciones en ingles y unicamente en el formato de tarea entrenado; no es un modelo de chat.
- Entrenado y evaluado contra etiquetas generadas por LLM, por lo que hereda los errores de los etiquetadores (modelo abierto local y Claude Sonnet).
- Resultados de una sola semilla, sin intervalos de confianza; las diferencias pequenas entre variantes no son concluyentes.
- El pooling por lineas reduce la memoria de atencion a costa de una perdida medible de puntuacion (aproximadamente 0,01 en las metricas reportadas).
- La arquitectura no es compatible con `transformers` estandar: requiere el codigo del repositorio en el commit exacto, lo que complica el despliegue en produccion y la integracion con servidores de inferencia convencionales.
- Licencia Gemma Terms of Use: uso sujeto a las restricciones de la seccion 3.2 y a la Gemma Prohibited Use Policy; es un modelo derivado de Gemma y hay que aceptar los terminos del modelo base en Hugging Face.
- Riesgo de alucinacion en las citas de lineas y en los resumenes, especialmente fuera del dominio de entrenamiento (call-center, clinico, podcast).
- Parte del dataset de entrenamiento (preguntas sobre vulnerabilidad, quejas e insatisfaccion, etiquetadas con Claude Sonnet) no es publica, lo que limita la reproducibilidad completa del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-1b-line-pooled
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Dataset publico: https://huggingface.co/datasets/khalit/transcript-qa
- Repositorio del proyecto: https://github.com/khalit7/encoder-decoder-vs-decoder-only (commit `25daddb`)
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
