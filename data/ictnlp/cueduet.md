# ICTNLP/CueDuet

## Resumen

CueDuet es un adaptador de LoRA y un proyector semantico entrenado sobre el modelo multimodal openbmb/MiniCPM-o-4_5, desarrollado por ICTNLP (Instituto de Tecnologia de la Computacion y NLP) para el articulo "CueDuet: Distilling What to Say and How to Speak for Paralinguistic-Aware Spoken Dialogue", aceptado en ICLR 2027. Su objetivo es el dialogo hablado de extremo a extremo (audio a audio) con conciencia paralinguistica: el modelo escucha una pregunta hablada y adapta tanto la redaccion como el tono de su respuesta a las senales vocales del interlocutor.

El modelo resuelve el problema de que los sistemas de dialogo hablado convencionales generan respuestas semanticamente correctas pero con prosodia neutra, ignorando cues vocales como el tono, el ritmo o la intensidad de la voz del usuario. CueDuet se entrena con destilacion on-policy sobre el dataset ICTNLP/CueDuet-Dataset y requiere unicamente el audio de entrada en inferencia, sin etiquetas adicionales ni texto intermedio.

Es relevante ahora porque publica los pesos entrenables (LoRA de texto y voz, mas el proyector semantico) de forma abierta bajo licencia Apache 2.0 sobre un modelo base reciente, permitiendo reproducir y extender la investigacion en dialogo hablado con matices paralinguisticos sin reentrenar el modelo multimodal completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (texto y voz) + proyector semantico entrenado sobre MiniCPM-o-4_5 (modelo multimodal de audio a audio) |
| Parametros totales | No disponible (el repo ocupa 0,2 GB; los pesos entrenables estan en trainable.safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (trainable.safetensors) |

## Arquitectura y entrenamiento

CueDuet no es un modelo independiente, sino un conjunto de pesos entrenables que se cargan sobre MiniCPM-o 4.5: contiene los LoRA de texto y de voz junto con el proyector semantico. La inferencia se realiza a traves del codigo proporcionado en el repositorio GitHub del proyecto (infer.py), que carga MiniCPM-o 4.5 y aplica estos adaptadores.

El entrenamiento se basa en destilacion on-policy ("Distilling What to Say and How to Speak"), orientada a trasladar al modelo tanto el contenido ("que decir") como la forma vocal ("como decirlo") de respuestas paralinguisticamente coherentes. Se utiliza como dataset de entrenamiento ICTNLP/CueDuet-Dataset. No se dispone del numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. En inferencia solo se necesita el audio de entrada.

## Capacidades

- Dialogo hablado de extremo a extremo (audio a audio): genera respuesta de voz directamente a partir del audio del usuario.
- Adaptacion paralinguistica: ajusta el tono, la prosodia y la redaccion de la respuesta a las senales vocales del hablante.
- Destilacion on-policy de "que decir" y "como decirlo" entrenada sobre MiniCPM-o-4_5.
- Uso en investigacion de dialogo hablado con conciencia paralinguistica.
- No se documentan capacidades de tool calling, agentes, vision ni otros idiomas.

## Casos de uso

- Investigacion en dialogo hablado: CueDuet permite reproducir y extender los experimentos del articulo ICLR 2027 sobre conciencia paralinguistica con pesos abiertos sobre MiniCPM-o 4.5.
- Sistemas de asistencia por voz empatica: el modelo adapta el tono de respuesta a las senales vocales del usuario, lo que permite construir respuestas mas naturales en interacciones conversacionales.
- Evaluacion de destilacion on-policy: los adaptadores LoRA y el proyector semantico pueden estudiarse como bloque de destilacion sobre un modelo base multimodal para comparar estrategias.
- Generacion de datos sinteticos de dialogo paralinguistico: al ser un modelo audio a audio abierto, puede usarse para generar respuestas habladas con variacion de prosodia.
- Prototipos de interfaces conversacionales: integracion via el codigo de inferencia del repositorio GitHub para experimentar con respuestas de voz de extremo a extremo.
- Estudio de transferencia sobre MiniCPM-o 4.5: analizar como un adaptador de tamano pequeno (repo de 0,2 GB) modifica el comportamiento paralinguistico del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos entrenables ocupan 0,2 GB en el repositorio (trainable.safetensors mas ficheros auxiliares).
- Requiere cargar el modelo base openbmb/MiniCPM-o-4_5 junto con CueDuet, por lo que la VRAM necesaria es la del modelo base (no disponible en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: inferencia mediante el codigo del repositorio github.com/ictnlp/CueDuet (infer.py); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto | Benchmarks |
|---|---|---|---|---|---|
| CueDuet (ICTLNP) | Adaptador LoRA + proyector semantico | openbmb/MiniCPM-o-4_5 | Apache 2.0 | No disponible | No publicados |
| MiniCPM-o 4.5 (openbmb) | Modelo multimodal audio a audio | Propio | No disponible en la fuente | No disponible en la fuente | No disponible en la fuente |
| Alternativas homogeneas | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las senales vocales pueden ser ambiguas; el modelo esta destinado a investigacion en dialogo hablado y no puede determinar de forma fiable la edad ni el estado emocional del hablante.
- No se documentan tipos de cuantizacion, longitud de contexto ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan condiciones adicionales.
- Los pesos entrenables dependen de cargar MiniCPM-o 4.5 y del codigo de inferencia del repositorio; cualquier cambio en el modelo base puede afectar su funcionamiento.
- No hay datos publicados de benchmarks, por lo que el rendimiento cuantitativo no esta verificado.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; al ser un modelo de dialogo generativo, aplican las precauciones habituales en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ICTNLP/CueDuet
- Repositorio de codigo e inferencia: https://github.com/ictnlp/CueDuet
- Dataset de entrenamiento: https://huggingface.co/datasets/ICTNLP/CueDuet-Dataset
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Pesos entrenables: https://huggingface.co/ICTNLP/CueDuet/blob/main/trainable.safetensors
