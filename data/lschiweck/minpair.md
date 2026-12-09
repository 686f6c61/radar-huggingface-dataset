# lschiweck/MinPair

## Resumen

MinPair es un modelo de difusion texto-a-movimiento desarrollado por Lennart Schiweck y Cristobal Curio en el grupo Cognitive Systems de la Universidad de Reutlingen (Alemania). Resuelve un problema concreto dentro de la generacion de movimiento humano: el control fino sobre como se ejecuta una accion (a que altura, con que velocidad, cuanta distancia y cuantos grados de giro), no solo sobre que accion se realiza. Para ello introduce el concepto de pares minimos medidos: captions reales emparejados con copias alteradas en un unico atributo, y una perdida contrastiva que obliga al denoiser a reconstruir el movimiento original mejor desde su caption verdadera que desde la alterada.

Tecnicamente es un denoiser Transformer de 14,8 millones de parametros que opera sobre fotogramas de movimiento y ocho pistas corporales (accion, trayectoria, columna, cabeza, brazo izquierdo, brazo derecho, pierna izquierda y pierna derecha). Cada pista recibe oraciones temporizadas independientes, codificadas con T5-Large, mientras que la caption global se codifica con CLIP ViT-B/32. La salida se convierte a rotaciones y posiciones de articulaciones en formato SMPL-H.

El modelo es relevante para investigacion en generacion de movimiento porque demuestra que una perdida contrastiva construida a partir de mediciones reales mejora el control granular sin cambiar el proceso de inferencia, que sigue siendo un muestreador de difusion estandar. Su licencia es estrictamente no comercial y su adopcion practica esta limitada al ambito academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denoiser de difusion sobre fotogramas de movimiento con cross-attention a pistas corporales |
| Parametros totales | 14.808.871 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | maximo 400 fotogramas (20 s a 20 fps); segmentos temporizados en segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (captions y segmentos) |
| Licencia | frankenmotion-noncommercial (other) |
| Formato de pesos | safetensors (model.safetensors); codigo Python con custom_code |

## Arquitectura y entrenamiento

El denoiser es un Transformer de cuatro bloques que procesa secuencias de fotogramas de movimiento. Dos tokens adicionales transportan el paso de difusion y la caption global. En cada bloque, cada fotograma atiende mediante cross-attention al segmento activo en ese instante en cada una de las ocho pistas, lo que permite instrucciones temporizadas y solapadas por parte del cuerpo. La caption global se codifica con CLIP ViT-B/32 y las oraciones de cada pista con el encoder de T5-Large, ambos congelados y cargados desde sus fuentes publicas en el primer uso. El muestreo emplea 100 pasos DDPM con schedule coseno y prediccion de movimiento limpio, sin classifier-free guidance.

El entrenamiento se basa en captions MinPair: oraciones temporizadas por pista escritas a partir de mediciones de cada movimiento real, con escalas de palabras fijas (por ejemplo, altura de rodilla, altura de hombro u overhead para alturas; still, slow, moderate o fast para tempo; numero de pasos para distancia; angulo de giro redondeado a 5 grados). La innovacion central es la perdida de pares contrastivos: por cada clip real se construye una copia alterada en la que un unico atributo toma el valor medido en otro clip real de la misma accion, y el denoiser debe reconstruir el clip original con mayor precision desde su caption verdadera que desde la alterada. La inferencia no cambia respecto a un muestreador de difusion convencional.

## Capacidades

- Generacion de movimiento humano 3D en formato SMPL-H (rotaciones y posiciones de articulaciones) a partir de texto.
- Control fino de atributos de ejecucion: altura, velocidad, distancia recorrida y angulo de giro de cada parte del cuerpo.
- Captions globales opcionales y segmentos temporizados por pista con limites independientes.
- Ocho pistas corporales: accion, trayectoria (pelvis), columna, cabeza, brazo izquierdo, brazo derecho, pierna izquierda y pierna derecha.
- Generacion por lotes: acepta listas de prompts, ordenadas por longitud y procesadas en batches (batch_frames por defecto 32000 fotogramas).
- Movimientos de hasta 400 fotogramas (20 segundos) a 20 fps.
- Reproducibilidad mediante semilla de ruido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidad multilingue limitada al ingles en captions y segmentos.

## Casos de uso

- Investigacion en control granular de generacion de movimiento: permite aislar el efecto de un unico atributo (por ejemplo, altura de la rodilla) manteniendo fijo el ruido de muestreo, lo que facilita estudios controlados de interpretabilidad.
- Animacion de personajes con instrucciones por parte del cuerpo: un animador puede especificar que la pierna izquierda se levante a la altura de la cadera con tobillo rapido mientras el torso permanece erguido, usando segmentos temporizados independientes.
- Generacion de datasets sinteticos de movimiento etiquetados: el modelo produce clips con atributos medibles y controlados, utiles para aumentar corpus de entrenamiento de otros sistemas de reconocimiento de accion.
- Prototipado rapido en videojuegos y previsualizacion: generar variantes de una accion (mas rapida, mas alta, con giro de 45 grados) cambiando una sola palabra de la caption, sin reentrenar.
- Evaluacion de sistemas texto-a-movimiento: los pares minimos permiten construir tests de sensibilidad donde solo cambia un atributo y medir si el modelo responde de forma consistente.
- Docencia y demostraciones en generacion generativa 3D: el modelo es pequeno (14,8 M de parametros, repo de 0,1 GB) y cabe en una GPU de consumo, lo que facilita su uso en laboratorios y aulas.
- Rehabilitacion y biomecanica (solo investigacion): generar movimientos con parametros de amplitud y tempo controlados para estudiar percepcion o planificacion motora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 14,8 M de parametros en el denoiser, el peso es minimo, pero los encoders de texto congelados (CLIP ViT-B/32 y T5-Large) dominan el consumo y se cargan aparte.
- GPU recomendadas: se recomienda una GPU CUDA; T5-Large requiere varios GB de VRAM adicionales a los del denoiser.
- GPU de consumo: previsiblemente viable en tarjetas consumer con suficiente VRAM para T5-Large, aunque el dato no se confirma en la model card.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `AutoModel.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el muestreo usa 100 pasos DDPM y procesa lotes de hasta 32000 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinPair | 14,8 M | 400 fotogramas (20 s) | Texto-a-movimiento con control fino por atributos | no comercial | Hugging Face |
| FrankenMotion | no disponible | no disponible | Texto-a-movimiento con captions por pistas | no comercial (heredada) | GitHub / Hugging Face |
| Otros modelos texto-a-movimiento | no disponible | no disponible | Texto-a-movimiento | variable | no disponible |

La informacion proporcionada solo permite comparar con FrankenMotion, del que MinPair hereda el formato de captions por pistas y la licencia. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencia frankenmotion-noncommercial: prohibido el uso comercial; solo investigacion no comercial.
- Entrenado exclusivamente con captions en ingles y con el estilo de caption MinPair (escalas de palabras fijas); prompts fuera de ese formato pueden degradar la calidad.
- Longitud maxima de 400 fotogramas (20 segundos a 20 fps); movimientos mas largos no estan soportados.
- Requiere cargar CLIP y T5-Large congelados desde fuentes externas, lo que anade dependencias y consumo de memoria no incluidos en el repo.
- El codigo depende de `trust_remote_code=True` y de versiones fijadas de setuptools y wheel por el uso de `pkg_resources` en el paquete CLIP.
- Riesgo de alucinacion en el sentido de generar movimientos que no respetan exactamente la caption o los segmentos, especialmente con instrucciones ambiguas o contradictorias entre pistas.
- Sesgos en los datos de movimiento de entrenamiento no documentados en la informacion disponible.
- Sin datos publicados de benchmarks, por lo que la calidad relativa frente a alternativas no esta cuantificada.
- Modelo de investigacion con 41 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lschiweck/MinPair
- Paper: https://arxiv.org/abs/2611.32549
- Paper adicional referenciado: https://arxiv.org/abs/2601.10909
- Pagina del proyecto: https://lschiweck.github.io/minpair/
- Repositorio FrankenMotion: https://github.com/Coral79/FrankenMotion-Code
- T5-Large: https://huggingface.co/google-t5/t5-large
