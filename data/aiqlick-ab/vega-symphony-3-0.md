# aiqlick-ab/vega-symphony-3.0

## Resumen

Vega Symphony 3.0 es un paquete multimodal de tipo asistente desarrollado por AIQLick que combina un modelo de lenguaje, un codificador de audio y un sintetizador de voz en un unico checkpoint cuantizado a 4 bits. Se construye sobre el modelo de lenguaje Sonata 2.6 (basado en Qwen3.5-9B), el encoder de Whisper large-v3 para comprension de voz y Qwen3-TTS-12Hz-0.6B-Base para la sintesis de voz. El objetivo es ofrecer un asistente capaz de leer, escribir, razonar, ver imagenes, escuchar ingles y sueco, y hablar en ingles, todo ejecutandose en una unica GPU de 16 GB.

La propuesta resulta relevante porque integra en un solo paquete capacidades que normalmente requieren varios modelos y pipelines separados (LLM, ASR y TTS), con cuantizacion AWQ INT4 y compresion mediante compressed-tensors, y soporte de decodificacion especulativa mediante una cabeza MTP. La licencia es Apache 2.0, lo que facilita su adopcion comercial, aunque el paquete no funciona sobre vLLM estandar sin un plugin propietario no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM Qwen3.5-9B (Sonata 2.6) + encoder Whisper large-v3 + Qwen3-TTS-12Hz-0.6B-Base |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; tamano del repo: 9.8 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ INT4, compressed-tensors (4 bits en LLM, lm_head, cabeza MTP, parte de la torre de vision y cuerpo del sintetizador de voz) |
| Idiomas soportados | Ingles (en) y sueco (sv); habla solo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El paquete se compone de tres bloques. El bloque de lenguaje es Sonata 2.6, derivado de Qwen3.5-9B y cuantizado a AWQ INT4, con una cabeza MTP (multi-token prediction) para decodificacion especulativa; el lm_head, la cabeza MTP y parte de la torre de vision tambien estan en 4 bits. El bloque de "oido" usa el encoder de Whisper large-v3 empaquetado a 4 bits al cargar, junto con un proyector entrenado por el autor que inyecta las representaciones de audio en el modelo de lenguaje de forma analoga a como se inyectan imagenes. El bloque de voz (`talker/`) es Qwen3-TTS-12Hz-0.6B-Base con el cuerpo en 4 bits y una voz fija; el modelo de lenguaje no genera audio directamente, sino que entrega cada frase terminada al sintetizador.

El proyector de audio se entreno con el dataset FLEURS (Google, CC-BY 4.0) y con voz sintetica generada por VoxCPM2 leyendo texto producido por Sonata; no se usaron grabaciones de clientes. La parte de lenguaje no recibio entrenamiento nuevo respecto a Sonata 2.6. La voz es sintetica, generada a partir de una descripcion escrita y no clonada de una persona real. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y sueco.
- Comprension de imagenes mediante la torre de vision del modelo base.
- Reconocimiento automatico de voz (ASR) para ingles y sueco mediante el encoder de Whisper large-v3 y el proyector de audio.
- Sintesis de voz (TTS) en ingles mediante Qwen3-TTS con una voz fija.
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion.
- Capacidad de "escuchar" audio y responder en texto; el habla se sintetiza a partir de las frases completadas de la respuesta.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz en tiempo real: el modelo puede recibir una pregunta hablada y empezar a responder con voz en 0,5-0,7 s en una RTX 5080, lo que lo hace adecuado para interfaces conversacionales de baja latencia en ingles.
- Atencion al cliente automatizada en ingles y sueco: puede transcribir la consulta del usuario, responder en texto y sintetizar la respuesta en ingles, gestionando conversaciones multi-turno siempre que el ASR se ejecute en un primer paso.
- Accesibilidad para personas con discapacidad visual: el modelo combina vision, comprension de voz y sintesis para describir imagenes y leer respuestas en voz alta en una unica GPU de 16 GB.
- Procesamiento de audio en entornos con recursos limitados: al caber en 16 GB de VRAM, puede desplegarse en estaciones de trabajo con una sola GPU consumer de gama alta.
- Transcripcion y respuesta de contenido en sueco: el modelo reconoce voz en sueco (WER del 22 % en FLEURS) y responde en texto, util para herramientas de soporte en ese idioma.
- Prototipado de asistentes multimodales: al integrar LLM, ASR y TTS en un solo paquete con licencia Apache 2.0, sirve para experimentar con pipelines de asistente conversacional sin ensamblar tres modelos por separado.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| WER ingles (FLEURS test) | 11 % | 100 clips por idioma, antes de cuantizar el "oido" a 4 bits |
| WER sueco (FLEURS test) | 22 % | 100 clips por idioma, antes de cuantizar el "oido" a 4 bits |
| WER ingles con acento indio | ~44 % | Conjunto pequeno de habla con acento fuerte |
| Latencia hasta primer sonido | 0,5-0,7 s | Una RTX 5080, tras recibir la pregunta hablada |

No se han publicado resultados de benchmarks de razonamiento o generacion de texto (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que todas las partes corren juntas en una unica GPU de 16 GB gracias a la cuantizacion AWQ INT4; el tamano del repositorio es de 9,8 GB.
- GPU recomendadas: RTX 5080 (medida por el autor para la latencia de 0,5-0,7 s); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, en GPU de 16 GB o mas segun el autor.
- Opciones de despliegue: vLLM 0.34 con vLLM-Omni y un plugin propietario (`SonataOmniForConditionalGeneration`) no publicado. No funciona sobre vLLM estandar sin ese plugin. Para texto e imagenes sin el plugin, el autor recomienda usar vega-sonata-2.6-awq.
- Latencia y throughput: primer sonido en 0,5-0,7 s en RTX 5080; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega Symphony 3.0 | No disponible (repo 9,8 GB, INT4) | No disponible | Texto, vision, audio (ASR en/sv), TTS en | Apache 2.0 | Hugging Face, requiere plugin vLLM no publicado |
| vega-sonata-2.6-awq | No disponible | No disponible | Texto y vision | Apache 2.0 | Hugging Face, ejecutable en vLLM estandar |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | No disponible | TTS | Apache 2.0 | Hugging Face |
| Whisper large-v3 | No disponible | No disponible | ASR | Apache 2.0 | Hugging Face / OpenAI |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo debe transcribir el audio antes de responder: preguntado solo con sonido, repite la pregunta en lugar de contestarla (0 de 30 grabaciones de personas reales respondidas). Es necesario convertir la voz en texto en una primera peticion y formular la pregunta con ese texto en una segunda.
- Las respuestas habladas y escritas pueden ser erroneas con seguridad; se recomienda proporcionar el documento sobre el que se pregunta y verificar los hechos.
- Solo habla en ingles; el sueco se comprende y se responde en texto.
- Puede leer mal voces sinteticas y responderlas en lugar de transcribirlas.
- El paquete de 4 bits no ha pasado el examen de regresion completo del autor.
- No ha sido auditado para extraccion de datos de entrenamiento.
- No funciona en vLLM estandar: requiere un plugin no publicado, lo que limita su despliegue en produccion.
- Parte de las respuestas de entrenamiento del modelo de lenguaje fueron escritas por otros modelos bajo sus propios terminos; el autor advierte de que esto no constituye asesoramiento legal.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el autor advierte explicitamente de respuestas confiadamente erroneas.
- Uso de la voz: no debe emplearse para enganar a las personas sobre si estan escuchando a una maquina.

## Enlaces

- Hugging Face: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Modelo base de lenguaje: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Modelo base de voz: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base de ASR: https://huggingface.co/openai/whisper-large-v3
- Dataset de entrenamiento del proyector: https://huggingface.co/datasets/google/fleurs
