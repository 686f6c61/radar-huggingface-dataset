# fosters/be-homograph-stress-26

## Resumen

be-homograph-stress-26 es un modelo de clasificacion de tokens especializado en resolver la ambiguedad de acentuacion de 26 homografos frecuentes del bielorruso (52 lecturas posibles). Lo desarrolla el usuario de Hugging Face `fosters` y se publica bajo licencia MIT. El problema que aborda es concreto: en bielorruso la grafia de muchas palabras no determina la posicion del acento, y solo el contexto sintactico y morfologico permite decidir entre lecturas como *душу́* (alma, acusativo) y *ду́шу* (ducha, dativo), o *ба́кі* (depositos) y *бакі́* (lados).

El modelo no pretende acentuar texto completo de forma autonoma, sino actuar como un componente dentro de un sistema mayor de colocacion de acentos para sintesis de voz (TTS), ayudas a la lectura y anotacion de corpus. La estrategia prevista es hibrida: un diccionario resuelve las palabras no ambiguas y este modelo se encarga exclusivamente de los 26 homografos, clasificando cada ocurrencia dentro de su propia oracion.

Tecnicamente se construye sobre `alphaedge-ai/mmBERT-base-bel-32768`, un encoder ModernBERT adaptado al bielorruso, con 135.499.008 parametros y un repositorio de 0,5 GB en formato safetensors. La tarea se formula como token-classification con dos lecturas por homografo y devuelve una probabilidad por lectura, lo que permite umbrales de confianza y revision manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.499.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el wrapper trunca oraciones a 192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bielorruso (be) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/mmBERT-base-bel-32768`, un ModernBERT base adaptado al bielorruso con ventana de contexto de 32.768 tokens. Sobre esa base se realiza un ajuste fino para token-classification orientado a desambiguar la lectura acentuada de cada homografo. La salida del modelo es una distribucion de probabilidad entre las dos lecturas posibles de cada palabra, expuesta en el API como el campo `prob`.

La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO (no disponibles). El diseno del wrapper `stress26.py` revela decisiones practicas de inferencia: las palabras se localizan mediante coincidencia de palabra completa insensible a mayusculas, el texto se segmenta en oraciones cortando por `. ! ? …` y saltos de linea, y las oraciones largas se truncan a 192 tokens. La marca de acento empleada es U+0301 COMBINING ACUTE ACCENT, colocada tras la vocal acentuada segun la convencion de los diccionarios bielorrusos, preservando las mayusculas del texto de entrada.

## Capacidades

- Desambiguacion contextual de 26 homografos bielorrusos con dos lecturas acentuadas cada uno (52 lecturas en total).
- Acentuacion selectiva: inserta la marca U+0301 solo en los homografos detectados, dejando intacto el resto del texto.
- Prediccion con probabilidad por lectura, util para umbrales de confianza y revision humana (por debajo de ~0,75 el modelo tiende a adivinar).
- Deteccion de posiciones de homografos sin ejecutar el modelo (`find`).
- Procesamiento por lineas para integracion en tuberias de texto (entrada estandar, salida estandar, modo `--json`).
- Ejecucion en CPU, CUDA o MPS con deteccion automatica de CUDA por defecto.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Sintesis de voz en bielorruso: el modelo se integra como componente de un sistema de acentuacion que combina diccionario y modelo; el diccionario resuelve palabras no ambiguas y este clasificador resuelve los 26 homografos antes de enviar el texto al motor TTS, evitando pronunciaciones erroneas.
- Ayudas a la lectura y accesibilidad: generacion de texto acentuado para lectores con dificultades o para aprendizaje del bielorruso, ya que la marca de acento se inserta respetando la convencion ortografica de los diccionarios.
- Anotacion de corpus linguisticos: produccion de corpus acentuados a partir de texto plano, con probabilidades por lectura que permiten filtrar casos dudosos para revision manual.
- Preprocesamiento de pipelines TTS en produccion: el modo de linea a linea (`cat book.txt | python stress26.py`) permite procesar libros o articulos completos de forma sencilla, con salida JSON opcional para trazabilidad.
- Control de calidad en edicion: deteccion de lecturas improbables en textos revisados, usando el umbral de 0,75 como senal de alarma para revision humana.
- Investigacion en morfologia y acentuacion bielorrusa: el modelo sirve como referencia para estudiar la resolucion contextual de homografos y comparar heuristicas de desambiguacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 135,5 millones de parametros; en fp32 ocupa aproximadamente 0,54 GB de pesos, y en fp16 alrededor de 0,27 GB. Con activaciones y overhead, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU y en Apple Silicon via MPS.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: transformers con el wrapper `stress26.py` incluido en el repositorio; al ser un encoder de clasificacion de tokens, tambien puede servirse con Text Embeddings Inference o integrarse en pipelines propios; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y el truncado a 192 tokens, se espera baja latencia por oracion en GPU consumer.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de desambiguacion de acentos para homografos bielorrusos. Como referencia estructural, el modelo base `alphaedge-ai/mmBERT-base-bel-32768` es el punto de partida, pero no es un modelo especializado en esta tarea.

## Limitaciones y advertencias

- Cobertura limitada: solo resuelve 26 homografos concretos; cualquier otra palabra ambigua queda sin tratar y debe gestionarse con un diccionario u otro componente.
- Dependencia de la segmentacion: el modelo fue entrenado con oraciones individuales; el wrapper corta por `. ! ? …` y saltos de linea, por lo que una segmentacion incorrecta puede degradar la clasificacion.
- Truncado a 192 tokens: las oraciones mas largas se recortan, lo que puede eliminar contexto necesario para desambiguar.
- Umbral de confianza: por debajo de aproximadamente 0,75 el modelo adivina con frecuencia; en produccion conviene marcar esos casos para revision o aplicar una lectura por defecto.
- Riesgo de alucinacion acentual: al ser un clasificador, puede asignar una lectura gramaticalmente valida pero contextualmente erronea; no hay garantia de correccion en todos los casos.
- Sesgos: no se documentan sesgos especificos, pero el rendimiento dependera de la distribucion del corpus de entrenamiento (no disponible) y del registro textual.
- Idioma unico: solo bielorruso; no soporta otros idiomas ni texto mixto.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base `alphaedge-ai/mmBERT-base-bel-32768` puede tener sus propias condiciones que conviene verificar.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fosters/be-homograph-stress-26
- Modelo base: https://huggingface.co/alphaedge-ai/mmBERT-base-bel-32768
