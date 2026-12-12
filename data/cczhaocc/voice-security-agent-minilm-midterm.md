# cczhaocc/voice-security-agent-minilm-midterm

## Resumen

Voice Security Agent MiniLM v1 es un clasificador de texto binario derivado de `microsoft/MiniLM-L12-H384-uncased`, afinado por el autor `cczhaocc` en el contexto del proyecto academico CS329Z. Su tarea concreta es puntuar el riesgo de que un usuario este revelando una contrasena durante una llamada telefonica. Para ello, la entrada combina el historial de conversacion etiquetado por hablante con la intervencion parcial actual del usuario, de modo que el modelo emite una probabilidad de riesgo que un agente de seguridad puede usar para lanzar una advertencia.

Se trata de un checkpoint intermedio (midterm) de un proyecto de investigacion, no de un modelo de proposito general. Con 33,36 millones de parametros y una arquitectura BERT encoder-only, esta disenado exclusivamente para clasificacion de secuencias cortas en ingles, con una longitud maxima de entrada de 192 tokens en la evaluacion reportada. Su relevancia es limitada fuera del ambito del proyecto: sirve como referencia para quien quiera reproducir o comparar el pipeline de deteccion de fuga de credenciales por voz.

El modelo base MiniLM-L12-H384-uncased aporta una arquitectura transformer compacta de 12 capas y 384 dimensiones ocultas, lo que permite inferencia en CPU y en GPUs de consumo. El autor indica que el modelo final y su model card estan disponibles en un repositorio separado, y que el codigo y los materiales de evaluacion se publican en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT, MiniLM-L12-H384-uncased) |
| Parametros totales | 33.360.770 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens en la evaluacion reportada (limite del modelo base: 512) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/MiniLM-L12-H384-uncased`, un transformer encoder-only de 12 capas, 384 dimensiones ocultas y 12 cabezas de atencion, con una cabeza de clasificacion binaria anadida para la tarea de seguridad. La entrada no es una frase aislada: el autor describe que se concatenan el historial de conversacion con etiquetas de hablante y la intervencion parcial actual del usuario, y que cuando la secuencia excede la longitud maxima se trunca el historial, manteniendo el comportamiento de truncado del tokenizer original.

No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a un clasificador encoder-only). El autor indica que la evaluacion se realizo sobre llamadas sinteticas y que el modelo es un prototipo de investigacion. El umbral de advertencia reportado en la evaluacion midterm es 0,9498332142829895, un valor muy alto que sugiere una calibracion orientada a minimizar falsos positivos en ese conjunto sintetico.

## Capacidades

- Clasificacion binaria de riesgo de divulgacion de contrasena en texto de conversacion.
- Procesamiento de contexto conversacional multi-turno mediante concatenacion de historial etiquetado por hablante.
- Puntuacion de probabilidad calibrada contra un umbral de advertencia definido (0,9498...).
- Manejo de truncado de historial cuando la entrada supera la longitud maxima.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio; el procesamiento de audio corresponde a etapas externas del pipeline.

## Casos de uso

- Deteccion de fuga de credenciales en llamadas: el modelo recibe el historial de la conversacion y la intervencion parcial del usuario y emite una probabilidad de riesgo; si supera el umbral, el sistema lanza una advertencia al usuario. Es su caso de uso principal y el unico documentado por el autor.
- Filtro previo en sistemas de atencion telefonica: integrado como clasificador de bajo coste en un pipeline de ASR mas LLM, permite marcar turnos sospechosos antes de invocar modelos mas caros.
- Evaluacion de agentes de voz en entornos de prueba: sirve como componente de referencia para medir la tasa de deteccion de fuga de secretos en conversaciones sinteticas.
- Investigacion academica sobre seguridad conversacional: proporciona un checkpoint reproducible para comparar estrategias de etiquetado por hablante y truncado de historial.
- Prototipado rapido en CPU: con 33 millones de parametros, puede ejecutarse en entornos sin GPU para validar ideas antes de escalar a modelos mayores.
- Moderacion de contenido sensible en transcripciones: puede adaptarse, mediante reentrenamiento, a otras categorias de fuga de informacion confidencial en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta el umbral de advertencia empleado en la evaluacion midterm (0,9498332142829895) y que la evaluacion se realizo sobre llamadas sinteticas, sin cifras de precision, recall, F1 ni AUC.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,36 M de parametros, ~134 MB de pesos) y aproximadamente 0,5 GB con overhead de activaciones y tokenizer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y en entornos integrados.
- Opciones de despliegue: Hugging Face Transformers, TorchServe, ONNX Runtime, FastAPI con pipeline de clasificacion; llama.cpp y Ollama no son aplicables de forma nativa a un encoder BERT de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-security-agent-minilm-midterm | 33,36 M | 192 tokens (evaluacion) | Clasificacion binaria de riesgo de fuga de contrasena | no disponible | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | 33,36 M | 512 tokens | Modelo base encoder-only para fine-tuning | MIT (segun el modelo base) | Hugging Face |
| Modelos de clasificacion de seguridad genericos (p. ej. clasificadores de toxicidad BERT) | variable | 512 tokens | Clasificacion de contenido | variable | Hugging Face |

La comparativa directa con otros clasificadores de seguridad de voz no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo describe explicitamente como prototipo y checkpoint intermedio, no como producto listo para produccion.
- Evaluado solo sobre llamadas sinteticas: el rendimiento en conversaciones reales no esta validado.
- Idiomas: unicamente ingles; no soporta castellano ni otros idiomas.
- Longitud de contexto limitada: 192 tokens en la evaluacion, con truncado del historial, lo que puede perder informacion relevante en conversaciones largas.
- Umbral de advertencia muy alto (0,9498...): puede producir falsos negativos si el modelo no esta bien calibrado fuera del conjunto sintetico.
- Licencia no disponible: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas por sesgos del dataset sintetico.
- Sesgos conocidos: no documentados en la informacion disponible.
- Dependencia de un pipeline externo de ASR y de etiquetado por hablante, cuyos errores se propagan al clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cczhaocc/voice-security-agent-minilm-midterm
- Modelo final: https://huggingface.co/cczhaocc/voice-security-agent-minilm-final
- Codigo y materiales de evaluacion: https://github.com/cchenzhao/voice-security-agent
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
