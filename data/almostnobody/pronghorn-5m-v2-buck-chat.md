# AlmostNobody/Pronghorn-5M-v2-Buck-Chat

## Resumen

Pronghorn-5M-v2-Buck-Chat es un ajuste fino conversacional del modelo base AlmostNobody/Pronghorn-5M-v2-Buck, un pequeño modelo de lenguaje de 5,49 millones de parametros desarrollado por AlmostNobody. El modelo parte de un preentrenamiento orientado a la continuacion de historias y se ha reentrenado sobre un conjunto de datos conversacional propio de aproximadamente 10.000 ejemplos para adoptar un comportamiento de chat breve y directo, con una personalidad juguetona.

Se trata de un transformer denso de 8 capas, dimension oculta de 192, 6 cabezas de atencion y una ventana de contexto de solo 256 tokens, con un tokenizador BPE a nivel de byte de 4.000 tokens. Su relevancia es principalmente experimental: sirve como banco de pruebas de bajo coste para estudiar ajuste fino conversacional, enmascarado de perdida por turnos y sobreajuste en modelos extremadamente pequeños.

No esta pensado para tareas de produccion ni para razonamiento complejo. Su interes radica en que puede entrenarse e inferirse en una unica GPU T4 o incluso en CPU, lo que lo convierte en una referencia practica para experimentos docentes y de investigacion sobre modelos de lenguaje a escala minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Pronghorn), 8 capas, 192 de dimension oculta, 6 cabezas de atencion |
| Parametros totales | 5.489.856 (~5,49 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en float16 durante el entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (el dataset de ajuste esta en ingles segun los ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_weights.pt`) y tokenizador JSON (`tokenizer_4k.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8 capas con dimension de 192, 6 cabezas de atencion y dimension de feed-forward de 768, con un vocabulario de 4.000 tokens generado mediante un tokenizador BPE a nivel de byte (`tokenizer_4k.json`). La ventana de contexto maxima es de 256 tokens, lo que limita drasticamente el historial conversacional y la longitud de las respuestas.

El ajuste fino se realizo durante 2 epocas sobre una GPU T4 unica, con `lr = 1.5e-4`, `batch_size = 16`, `max_len = 256` y precision mixta en `float16`. El conjunto de datos conversacional propio contiene aproximadamente 9.930 ejemplos de entrenamiento y 522 de validacion en formato JSONL. Se aplico enmascarado de perdida por turnos de usuario (valor `-100`), de modo que solo los turnos del asistente contribuyen a la funcion de perdida (supervision "assistant-only"). Las perdidas observadas fueron 0,1083 en la epoca 1 y 0,0345 en la epoca 2 para entrenamiento, y 0,0467 y 0,0420 para validacion.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos hibridos. El formato de prompt esperado es `User: ...\nAssistant:` y la generacion debe detenerse al alcanzar `<|endoftext|>` o un nuevo turno `\nUser:`.

## Capacidades

- Generacion de texto conversacional breve: saludos, preguntas rapidas, respuestas sobre su identidad y su creador.
- Respuestas empaticas basicas ante estados de animo expresados por el usuario (por ejemplo, tristeza).
- Continuacion de historias cortas cuando el prompt lo induce.
- Formato de chat de un solo turno mediante el esquema `User:` / `Assistant:`.
- Personalidad consistente con frases caracteristicas aprendidas durante el ajuste fino.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito.
- Capacidad multilingue no documentada; los ejemplos de la model card estan en ingles.

## Casos de uso

- Docencia y experimentacion sobre ajuste fino: el modelo permite reproducir un pipeline completo de fine-tuning conversacional (enmascarado de perdida, formato de prompt, evaluacion de perdidas) en una unica GPU T4 en minutos, lo que lo hace adecuado para cursos y talleres.
- Banco de pruebas de sobreajuste: con ~5,49 M de parametros y ~10.000 ejemplos, el modelo exhibe sobreajuste leve y frases comodin repetidas, lo que permite estudiar tecnicas de regularizacion, aumento de datos o ajuste de hiperparametros en un entorno controlado.
- Prototipado de chatbots de juguete: sirve para validar rapidamente interfaces conversacionales o demos de un solo turno donde no se requiera precision factual ni memoria de contexto.
- Evaluacion de tokenizadores BPE pequenos: su vocabulario de 4.000 tokens permite analizar el impacto de vocabularios reducidos en la calidad de generacion y en la longitud efectiva de las respuestas.
- Inferencia en CPU y entornos sin GPU: al tratarse de un modelo de ~5,49 M de parametros, puede ejecutarse en CPU para pruebas de integracion, CI o entornos embebidos donde no hay acelerador disponible.
- Generacion creativa de micro-relatos: el modelo conserva parte de la capacidad de continuacion de historias del modelo base y puede usarse para producir relatos muy breves (decenas de tokens) en demos ludicas.
- Referencia para comparativas de escalado: permite contrastar el comportamiento de modelos de escala minima frente a modelos de mayor tamano en tareas de chat simple, documentando donde aparecen los limites de capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y validacion (train 0,1083 y 0,0345; validacion 0,0467 y 0,0420 en las epocas 1 y 2), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (los pesos de ~5,49 M de parametros ocupan aproximadamente 11 MB en float16); el consumo dominante sera el de las activaciones y el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer es suficiente; el propio autor entreno en una NVIDIA T4. Una RTX 4090, RTX 3090 o incluso una GPU integrada moderna son mas que suficientes.
- Cabe holgadamente en GPU consumer y en CPU; la inferencia en CPU es viable para pruebas y demos.
- Opciones de despliegue: la model card solo documenta inferencia en PyTorch mediante el codigo `modeling_pronghorn.py` y el tokenizador `tokenizer_4k.json` descargados con `snapshot_download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (`model_weights.pt`) no es directamente compatible con esos motores sin conversion.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una latencia muy baja por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio modelo base AlmostNobody/Pronghorn-5M-v2-Buck comparte arquitectura y numero de parametros, pero esta orientado a continuacion de historias en lugar de chat. No se han encontrado en la informacion disponible otros modelos de ~5 M de parametros con ajuste conversacional para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Pronghorn-5M-v2-Buck-Chat | ~5,49 M | 256 tokens | MIT | Chat conversacional (fine-tune) |
| Pronghorn-5M-v2-Buck | ~5,49 M | 256 tokens | MIT | Continuacion de historias (base) |
| Otros modelos de ~5 M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: con ~5,49 M de parametros y 256 tokens de contexto no puede abordar razonamiento complejo, generacion de codigo, matematicas ni consultas factuales fiables.
- Sobreajuste leve documentado por el autor: el modelo tiende a repetir frases comodin (por ejemplo, su linea recurrente sobre tomates) ante entradas ambiguas, ruidosas o fuera de distribucion.
- Memoria conversacional practicamente nula: la ventana de 256 tokens impide mantener conversaciones multi-turno extensas o recordar informacion de turnos anteriores.
- Sesgos: no se documentan analisis de sesgos; al estar entrenado sobre un dataset conversacional propio y pequeno, es probable que refleje los sesgos y el estilo de dicho dataset.
- Riesgo de alucinacion: alto en cualquier consulta factual, ya que el modelo no tiene mecanismo de recuperacion ni conocimiento verificable.
- Idioma: los ejemplos y el dataset de ajuste estan en ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin restricciones significativas, siempre que se conserve el aviso de copyright.
- Caveat para produccion: el propio autor lo describe como un juguete experimental de chat y un banco de pruebas de ajuste fino, no como un modelo apto para despliegue en produccion.
- Formato de pesos no estandar: `model_weights.pt` requiere cargar codigo Python propio (`modeling_pronghorn.py`), lo que anade dependencia de codigo remoto y complica la integracion con motores de inferencia habituales.
- Necesidad de parada manual: la generacion debe truncarse en `<|endoftext|>` o `\nUser:` para evitar que el modelo continue hablando consigo mismo.

## Enlaces

- Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Buck-Chat
- Modelo base: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Buck
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
