# MelloModels/Mellos_Gopro_Fisheye_Lens_Minimax_H3

## Resumen

Mello's GoPro Style Fisheye LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base MiniMax-AI/MiniMax-H3, desarrollado por MelloModels y publicado en Hugging Face bajo el identificador MelloModels/Mellos_Gopro_Fisheye_Lens_Minimax_H3. Su proposito es transferir un estilo de camara concreto: angulos frontales amplios con efecto ojo de pez, sujetos inclinandose hacia el objetivo, movimiento de camara en mano y estetica de video VHS ruidoso. No es un modelo de personaje ni un modelo independiente, sino un complemento de estilo que se combina con el modelo base de generacion texto-a-video.

El adaptador se ha entrenado con 42 clips de video de entre 3 y 7 segundos, durante 5.000 pasos equivalentes a 58 epocas, con rango 32. La palabra de activacion es `F1ish5y5` y el peso recomendado por el autor es 0,85. Aunque el autor indica que funciona en texto-a-video y en reference-to-video, senala explicitamente que no ha probado el modo imagen-a-video.

Su relevancia practica es limitada pero util: permite a creadores de video generativo obtener una estetica de camara deportiva muy reconocible sin reentrenar el modelo base, y funciona como complemento de otros LoRA de personaje, ya que no se entreno con rostros distintivos. El repositorio ocupa aproximadamente 0,4 GB, consistente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMax-AI/MiniMax-H3; arquitectura subyacente del base: no disponible |
| Parametros totales | no disponible (adaptador LoRA; rango 32; el tamano del repo es de 0,4 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones del adaptador; los pesos se distribuyen en formato safetensors) |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | other |
| Formato de pesos | safetensors (archivo `Mello_GoPro_V1_Public_Release.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango 32 disenado para el modelo de difusion de video MiniMax H3. La model card no detalla la arquitectura completa del modelo base, por lo que se limita la descripcion a los datos del adaptador: 42 clips de video de 3 a 7 segundos de duracion, entrenados durante 5.000 pasos (58 epocas). El conjunto de datos estaba compuesto por tomas con personas muy cercanas a la lente, grupos, fiestas, raves, iluminacion solar intensa o luces de colores en escenarios nocturnos, movimiento de camara en mano y paneos derivados en orientacion POV o selfie.

El adaptador actua como capa de estilo y no codifica identidades faciales, lo que permite combinarlo con otros LoRA de personaje. La model card indica que el entrenamiento se realizo sin audio en los clips y sin clips de deportes de accion (skate, bici, surf o camara de casco), por lo que esas categorias quedan fuera de la distribucion de entrenamiento. No se menciona en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion, ni se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con el modelo base MiniMax H3, aplicando un estilo de camara tipo GoPro con efecto ojo de pez.
- Generacion en modo reference-to-video; el autor no ha probado el modo imagen-a-video.
- Transferencia de estilo de camara: angulos frontales amplios, sujetos acercandose mucho a la lente, grupos y multitudes, movimiento de camara en mano y paneos rapidos.
- Estetica VHS y ruido de video, controlable mediante palabras clave al final del prompt (granulado, bajo contraste, colores vivos, desenfoque de movimiento, etc.).
- Encaje con otros LoRA: al no haberse entrenado con rostros distintivos, se puede combinar con LoRA de personaje; el autor indica que funciona con sus LoRA de Zootopia y Kung Fu Panda.
- No genera audio propio: la model card senala que el audio (voces, musica, ruidos) proviene del modelo base MiniMax y no del LoRA.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling ni agentes; el pipeline es exclusivamente texto-a-video.

## Casos de uso

- Contenido de estilo camara deportiva: generar clips de fiestas, grupos de amigos o reuniones con estetica GoPro y ojo de pez para videos cortos de redes sociales, aprovechando el movimiento en mano y los angulos amplios del LoRA.
- Combinacion con LoRA de personaje: al no codificar identidades, se puede integrar con un LoRA de personaje para darle a las escenas un look de camara POV sin interferir con el diseno del personaje, colocando ambas palabras de activacion al inicio del prompt.
- Produccion de contenido VHS/retro: escenas nocturnas con luces de colores y grano marcado para piezas con estetica de archivo o found footage, ajustando el nivel de ruido con las palabras clave finales.
- Prototipado rapido de tomas: generar variantes de un mismo plano (gran angular frontal, contrapicado, primer plano POV) para explorar encuadres antes de rodar o animar un plano real, usando prompts de 100 a 200 palabras.
- Marketing de eventos y festivales: clips de raves o conciertos con niebla, lasers y luces LED, dado que el dataset de entrenamiento incluye explicitamente ese tipo de escenarios.
- Ilustracion de guiones o storyboards: obtener referencias visuales con angulos ojo de pez y camara en mano para comunicar una intencion de camara a un equipo de rodaje, partiendo de planos unicos antes de intentar cortes.
- Experimentacion en referencia a video: usar el modo reference-to-video del modelo base para trasladar el look de camara a una referencia visual, con la advertencia de que el autor no ha validado el modo imagen-a-video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa aproximadamente 0,4 GB, pero la VRAM depende del modelo base MiniMax H3 y de la precision de ejecucion, datos que no se documentan.
- GPU recomendadas: no disponibles. La model card sugiere que los usuarios sin capacidad de computo local generen en el servicio alojado del autor, lo que implica que la ejecucion local exige mas recursos que una configuracion domestica tipica.
- Compatibilidad con GPU de consumo: no confirmada. La ausencia de especificaciones sobre el modelo base impide afirmar que quepa en una RTX 4090 u otra GPU consumer.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores). El formato safetensors es compatible con ecosistemas de difusion, pero no se aporta configuracion de carga.
- Latencia y throughput: no disponibles.
- Alternativa de despliegue: inferencia alojada en https://app.melloai.art/ y descarga directa del safetensors desde los espejos indicados en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mello's GoPro Style Fisheye LoRA (MiniMax H3) | LoRA text-to-video | no disponible (rango 32) | no disponible | sin benchmarks publicados | other | Hugging Face y espejos del autor |
| MiniMax-AI/MiniMax-H3 | Modelo base text-to-video | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LoRA de estetica GoPro para Wan (portado por el autor) | LoRA text-to-video | no disponible | no disponible | no disponible | no disponible | solo referencia en la model card |
| LoRA de personaje (Zootopia, Kung Fu Panda) del mismo autor | LoRA text-to-video | no disponible | no disponible | no disponible | no disponible | Civitai |

La informacion disponible no permite una comparativa numerica. Los unicos puntos de comparacion son la compatibilidad con el modelo base MiniMax H3 y la composicion con otros LoRA del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. El dataset de entrenamiento esta sesgado hacia escenas sociales, fiestas, raves y entornos luminosos; el autor indica que no incluye deportes de accion, por lo que esas categorias no estan cubiertas.
- Riesgo de alucinacion: no se documenta, aunque al tratarse de generacion de video los sujetos, fondos y movimientos pueden divergir de lo solicitado, especialmente si el prompt es demasiado largo. La model card recomienda prompts de 100 a 200 palabras densas en vez de descripciones largas.
- Limitaciones de contexto o idioma: no se especifican idiomas. El autor recomienda escribir el prompt en ingles con la estructura modular de la guia.
- Necesidad de coherencia en el prompt: la palabra de activacion `F1ish5y5` debe ser la primera palabra, la palabra "fisheye" debe aparecer en cada plano (tambien tras cada corte) y debe incluirse una de las dos lineas sobre el borde de la lente; de lo contrario, el efecto casi no aparece.
- Audio: el LoRA no genera audio; el sonido procede del modelo base MiniMax.
- Cortes y planos multiples: el autor advierte que esta entrenado principalmente con planos unicos y recomienda empezar por un solo plano, aunque los cortes se pueden pedir.
- Licencia: la licencia es "other" y la informacion disponible no detalla sus condiciones ni si permite uso comercial, por lo que es necesario consultar el termino exacto en el repositorio antes de usarlo en produccion.
- Ausencia de benchmarks: no hay datos publicados que permitan medir la calidad o la fidelidad del estilo frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MelloModels/Mellos_Gopro_Fisheye_Lens_Minimax_H3
- Descarga directa del safetensors: https://www.melloai.art/renders/models/gopro_minimax/Mello_GoPro_V1_Public_Release.safetensors
- Ejemplos y prompts en Civitai: https://civitai.red/models/3096923/
- Demo y servicio alojado del autor: https://app.melloai.art/
- Modelo base en Hugging Face: https://huggingface.co/MiniMax-AI/MiniMax-H3
