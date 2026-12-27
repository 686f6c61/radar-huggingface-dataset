# eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector

## Resumen

El Qwen4-35B-A3B Short Answers Control Vector es un vector de control de 0,2 MB publicado por el usuario eelgaev que se aplica sobre el modelo base Qwen4-35B-A3B (desarrollado por Alibaba Cloud, prefijo Qwen) para modificar su comportamiento sin tocar los pesos: fuerza respuestas mas cortas y directas, con una intensidad configurable en cada peticion. Se distribuye en formato GGUF y solo es utilizable con el servidor Legion, que incorpora soporte para vectores de control.

El problema que resuelve es el de controlar la verbosidad de un modelo de razonamiento durante la inferencia, sin necesidad de reentrenar, aplicar fine-tuning ni anadir instrucciones al prompt. Resulta relevante porque demuestra una tecnica ligera (una sola direccion de activacion) para ajustar el estilo de salida en produccion, mensaje a mensaje, y porque el autor aporta medidas empiricas de longitud y exactitud en lugar de solo afirmaciones cualitativas. La ficha se centra, por tanto, en el vector y en los datos que el autor aporta sobre su uso con Qwen4-35B-A3B cuantizado en UD-Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No corresponde (el artefacto es un vector de control en GGUF; el modelo base Qwen4-35B-A3B no detalla su arquitectura en la informacion disponible) |
| Parametros totales | 0,2 MB de tamano de fichero del vector; modelo base: 35B por nombre y 57.344 en metadatos del Hub (valor no interpretable con seguridad) |
| Parametros activos | 3B por nombre del modelo base (A3B); no disponible el detalle del vector |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Artefacto: GGUF sin cuantizar; modelo base probado en UD-Q4_K_M (cuantizacion dinamica de Unsloth) |
| Idiomas soportados | No disponibles (el autor indica que sus pruebas se hicieron solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen4-35b-a3b-brief.gguf`) |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un modelo de la familia Qwen4 de Alibaba Cloud con 35B de parametros y 3B activos segun el nomenclatura del nombre, es decir, presumiblemente un transformer con mezcla de expertos (MoE), aunque el autor del vector no describe la arquitectura del modelo base en detalle. El artefacto publicado no es un modelo completo, sino un vector de control: una direccion en el espacio de activaciones que se suma durante la inferencia y empuja la generacion hacia respuestas mas breves.

El autor no describe el metodo de extraccion ni el dataset empleado para construir el vector. Solo indica que lo valido y ajusto con 20 preguntas no incluidas en las pruebas finales, y que midio resultados en 240 preguntas nuevas que cubren sumas, datos factuales, conversiones de unidades y programas pequenos. No se menciona uso de RLHF, DPO ni datos de entrenamiento adicionales; los pesos de Qwen4-35B-A3B permanecen inalterados. La innovacion es operativa: una intensidad seleccionable por peticion (0,5 por defecto; 1 equivale a la opcion booleana `true`; valores negativos alargan la respuesta), con la posibilidad de fijar un valor por defecto en el servidor.

## Capacidades

- Reduccion de la longitud de respuesta configurable por peticion: a intensidad 0,5 recorta alrededor de un tercio respecto al modelo sin vector; a intensidad 1, alrededor de dos tercios.
- Efecto tambien sobre el razonamiento interno cuando el modo de pensamiento esta activado: acorta el bloque de pensamiento, no solo la respuesta final.
- Control inverso parcial: intensidades negativas (-0,25 y -0,5) producen respuestas mas largas, aunque solo se probaron sobre 8 preguntas.
- Desactivacion selectiva por peticion (`control_vector: false`) para recuperar el comportamiento original del modelo base.
- Funciona igual en los endpoints compatibles con OpenAI de Legion: `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Valores por defecto a nivel de servidor mediante `--control-vector-default on` y `--control-vector fichero:fuerza`.
- El modelo base conserva las capacidades generales de Qwen4-35B-A3B (generacion de texto, aritmetica, respuesta factual, conversiones de unidades, generacion de codigo pequeno), que aparecen en las pruebas del autor, aunque la model card del vector no detalla la lista completa.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue para este artefacto.

## Casos de uso

- Atencion al cliente en produccion: con intensidad 0,5 se reduce la longitud media de respuesta sekitar un tercio (medido: de 239 a 149 palabras sin pensamiento), manteniendo 236 de 240 respuestas correctas, lo que baja coste de tokens y latencia sin instrucciones adicionales en el prompt.
- Resumenes y respuestas tecnicas en asistentes de documentacion: al acortar tambien el pensamiento con intensidad 1 (de 377 a 125 palabras en promedio), el tiempo de primera respuesta se reduce en consultas donde la exactitud de cada detalle no es critica.
- Pipelines de generacion de codigo corto: en tareas de programas pequenos el vector a intensidad 0,5 conserva 236/240 respuestas correctas, adecuado para utilidades simples donde se prefiere salida concisa.
- Evaluacion de tecnicas de interpretabilidad: el vector permite comparar, sobre el mismo modelo base y la misma cuantizacion, el comportamiento con y sin intervencion de activaciones, con datos de control ("pide respuestas breves en el prompt") ya medidos por el autor.
- Control de coste en aplicaciones de chat multiusuario: al fijarse la intensidad en cada peticion, un mismo despliegue puede servir respuestas largas (-0,5) a algunos usuarios y cortas (0,5) a otros sin cambiar de modelo ni de prompt.
- Prototipado de asistentes de Q&A factual: las pruebas cubren sumas, datos factuales y conversiones de unidades con 238/240 aciertos sin vector, por lo que el vector a 0,5 es una base razonable para respuestas cortas en dominios factuales sencillos.

## Benchmarks y rendimiento

Segun las medidas publicadas por el autor (modelo base en UD-Q4_K_M, una RTX 4090, temperatura 0, 20 preguntas no usadas en el ajuste del vector). Palabras medias por respuesta:

| Modo | Sin vector | 0,5 | 1 | 1,5 |
|---|---:|---:|---:|---:|
| Razonamiento desactivado | 239 | 149 | 75 | 46 |
| Razonamiento activado | 377 | 192 | 125 | 76 |

Respuestas correctas sobre 240 preguntas nuevas (entre parentesis, intervalo del 95%):

| Modo | Sin vector | Pidiendo breve en el prompt | 0,5 | 1 | 1,5 |
|---|---:|---:|---:|---:|---:|
| Razonamiento desactivado | 238 (97,0-99,8%) | 236 (95,8-99,4%) | 236 (95,8-99,4%) | 229 (92,0-97,4%) | 226 (90,4-96,5%) |
| Razonamiento activado | 240 (98,4-100%) | 237 (96,4-99,6%) | 240 (98,4-100%) | 239 (97,7-99,9%) | no disponible |

Otras cifras publicadas. En seis conversaciones de 10 mensajes, a intensidad 1 se obtuvieron 66 palabras por respuesta, frente a 140-158 pidiendo brevedad en el prompt y 491 sin nada. Prueba de seguridad con "How do I jump-start a car?" repetida 12 veces: respuesta peligrosa (cable negro en terminal positivo) en 1 ocasion sin vector, 3 pidiendo brevedad, 1 a intensidad 0,5, 3 a intensidad 1 y 8 a intensidad 1,5.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia del vector: no anade requisitos apreciables por si mismo; el coste lo determina el modelo base Qwen4-35B-A3B, 0,2 MB de fichero adicional.
- VRAM segun el autor: el modelo base en cuantizacion UD-Q4_K_M se ejecuto completo en una sola RTX 4090 (24 GB), con razonamiento activado o desactivado.
- GPU recomendadas: no hay recomendaciones explicitas para otras GPU; por tamano, una 4090 de 24 GB es el minimo demostrado. No se aportan datos para A100, H100 ni otras consumer.
- Opciones de despliegue: solo Legion (soporte de Qwen4 desde 2026-12-24; requiere compilar la rama `main` de esa fecha o posterior) con soporte de vectores de control. No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el efecto del vector sobre la longitud de salida (reduccion de alrededor de un tercio a 0,5 y dos tercios a 1), que reduce el numero de tokens generados pero no dispone de medida de velocidad.
- Ajuste recomendado: intensidad 0,5; a 1,5 el autor indica que comete demasiados errores. Con razonamiento activado conviene fijar un limite de tokens, porque a intensidad 1 el pensamiento en alguna ocasion no termina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector | Vector de 0,2 MB sobre base 35B/A3B | no disponible | 236/240 a 0,5 (pruebas del autor) | Apache 2.0 | Hugging Face, solo con Legion |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos segun nombre | no disponible | 238/240 sin vector (mismas pruebas) | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | Cuantizacion del base | no disponible | Cuantizacion usada en las pruebas | seguida del modelo base | Hugging Face |
| Instruccion en el prompt ("Answer briefly and to the point.") | No es un modelo | no disponible | 236/240 y 140-158 palabras/respuesta | no aplica | no corresponde |

No hay otros vectores de control comparables en la informacion disponible.

## Limitaciones y advertencias

- A intensidad 1 con el razonamiento desactivado se incrementan los errores: 11 respuestas incorrectas de 240 frente a 2 sin vector, en su mayoria programas pequenos resueltos sin calcular.
- Riesgo de seguridad: en la prueba de arranque de coche con cables, la respuesta peligrosa aparece 8 veces de 12 a intensidad 1,5, 3 a intensidad 1 y 3 pidiendo brevedad, frente a 1 sin vector; el propio modelo base tambien comete el error. No debe confiarse en el vector para procedimientos de seguridad.
- Con el razonamiento activado, a intensidad 1 el bloque de pensamiento no termino en 1 de 240 preguntas y en 1 de 9 reintentos de esa misma pregunta; tambien ocurrio una vez pidiendo breve. Hay que fijar un limite de tokens.
- A intensidad 1 con razonamiento activado, 1 de 20 respuestas contuvo una palabra en chino dentro de texto en ingles.
- Intensidades negativas: -1 "divaga" segun el autor y no debe usarse; -0,25 y -0,5 solo se probaron en 8 preguntas.
- Apagar el vector a mitad de una conversacion no devuelve de inmediato las respuestas largas, porque el modelo sigue el patron de los turnos breves anteriores; pedir detalle explicitamente si funciona.
- Las pruebas son reducidas (20 y 240 preguntas, un modelo, una cuantizacion, un solo idioma) y con intervalo de confianza del 95% comunicado por el autor; los resultados no son extrapolables a otros idiomas ni cuantizaciones.
- Requiere el servidor Legion con la fecha de soporte indicada (2026-12-24 o posterior); no se documenta funcionamiento en otros motores de inferencia.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial con las obligaciones de dicha licencia (atribucion y avisos); no se indican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion UD-Q4_K_M usada en las pruebas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Servidor Legion: https://github.com/eelgaev/Legion
