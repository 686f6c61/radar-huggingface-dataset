# ifx-pse-sys-ml/spark-13m-grounded

## Resumen

spark-13m-grounded es un modelo de lenguaje decoder de 13,2 millones de parámetros en inglés, desarrollado por ifx-pse-sys-ml, diseñado específicamente para responder únicamente a partir del contexto que se le proporciona. Se concibe como la mitad lingüística de un pequeño modelo visión-lenguaje (VLM), donde el contexto serán tokens visuales en lugar de texto. Es un fine-tune de spark-13m-instruct siguiendo la receta de flame-27m-grounded a la mitad de tamaño, con una etapa adicional de GRPO con recompensa verificable.

El problema que aborda es la alucinación en decoders pequeños acoplados a encoders visuales: el modelo instruct base afirma que un objeto ausente está presente el 97 % de las veces. Este checkpoint reduce esa tasa al 16,7 % mediante SFT sobre 297k conversaciones (65 % QA fundamentado a partir de escenas de Visual Genome renderizadas como texto, 35 % replay de chat) y una etapa de GRPO sobre 9,9k preguntas reservadas.

Es relevante ahora porque demuestra que los comportamientos de fundamentación (decir "no", abstenerse, negar premisas falsas) pueden aprenderse a 13M de parámetros, aunque la robustez ante formulaciones nuevas sigue siendo limitada. La arquitectura es un decoder estilo Llama con contexto de 1024 tokens y vocabulario BPE inglés de 6400 entradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer denso) con GQA y RoPE |
| Parámetros totales | 13.227.648 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Hidden size | 384 |
| Capas | 6 |
| Cabezas de atención | 6 cabezas / 2 KV heads (GQA) |
| Intermediate size | 1216 |
| RoPE theta | 1e6 |
| Vocabulario | 6400 (BPE inglés) |
| Modelo base | ifx-pse-sys-ml/spark-13m-instruct |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso estilo Llama con 6 capas, hidden size 384, 6 cabezas de atención con 2 KV heads (GQA), intermediate size 1216, RoPE con theta 1e6 y contexto de 1024 tokens. Comparte arquitectura y tokenizador con spark-13m-instruct, lo que permite intercambiarlos sin cambios en el pipeline.

El entrenamiento parte de spark-13m-instruct y aplica una época de SFT sobre 297k conversaciones: 65 % QA fundamentado generado a partir de scene graphs de Visual Genome renderizados como texto, y 35 % replay de chat, los mismos datos que flame-27m-grounded. Después se aplica una etapa de GRPO sobre 9,9k preguntas fundamentadas reservadas, con una recompensa verificable: +1,0 por respuesta correcta, +0,2 por seguir el formato solicitado (solo si es correcta), −0,5 por decir "yes" sobre un objeto ausente y −0,5 por rechazar una pregunta respondible. La recompensa se calcula con el mismo verificador de respuestas que la evaluación. A partir del paso 300 de GRPO, la precisión global se mantiene dentro de 0,1 puntos del checkpoint final.

## Capacidades

- Generación de texto y respuesta a preguntas fundamentadas exclusivamente en el contexto proporcionado.
- QA visual (visual question answering) cuando se usa como decoder de un VLM: verificación de presencia de objetos, atributos, material, color, conteo, relaciones y posición izquierda/derecha.
- Abstención explícita ("I can't tell") ante preguntas no respondibles desde el contexto.
- Negación de premisas falsas (por ejemplo, preguntas sobre un objeto que no está presente).
- Respuestas breves y con formato adherido (media de 5,0 palabras por respuesta, 92,12 % de adherencia de formato).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Multilingüe: no, solo inglés.

## Casos de uso

- Decoder de un VLM pequeño: se acopla a un encoder visual para construir un modelo visión-lenguaje de bajo coste que responda preguntas sobre imágenes sin inventar objetos ausentes, gracias a su tasa de alucinación del 16,7 % en POPE.
- Verificación de presencia de objetos en pipelines de inspección: dado un contexto de tokens visuales, responde "yes"/"no" sobre si un objeto aparece, con un 83,3 % de acierto al decir "no" ante objetos ausentes.
- Sistemas de QA con contexto cerrado: responde solo con la información del contexto suministrado y se abstiene cuando la respuesta no está en él (68,6 % de abstención correcta), lo que reduce afirmaciones no soportadas.
- Detección de premisas falsas en asistentes documentales: niega preguntas que presuponen hechos inexistentes (72,5 % de acierto), útil en entornos donde una respuesta inventada es costosa.
- Anotación automática de atributos visuales: clasifica material (91,1 %), verifica atributos (85,2 %), cuenta objetos (78,3 %) y determina posición izquierda/derecha (75,0 %) sobre descripciones de escenas.
- Prototipado e investigación en modelos pequeños: sirve como banco de pruebas para estudiar mitigación de alucinación y GRPO con recompensas verificables a escala de 13M parámetros, con un repo de 0,1 GB que cabe en cualquier entorno.
- Generación de respuestas cortas y formatadas: su adherencia de formato del 92,12 % y su media de 5 palabras lo hacen adecuado para tareas donde se exige una salida concisa y estructurada.

## Benchmarks y rendimiento

Evaluación sobre un split reservado de 11.780 preguntas sobre 2.032 imágenes no vistas.

| Comportamiento | spark-13m-instruct | spark-13m-grounded | flame-27m-grounded (2×) |
|---|---|---|---|
| Precisión global fundamentada | 17,95 % | 71,98 % | 79,26 % |
| Tasa de alucinación de objeto (POPE) | 97,49 % | 16,71 % | 21,60 % |
| Dice "no" ante objeto ausente | 2,51 % | 83,29 % | 78,40 % |
| Dice "I can't tell" si no es respondible | 0,09 % | 68,58 % | 74,98 % |
| Niega premisa falsa | 1,83 % | 72,48 % | 86,11 % |
| Sobrerrechazo en preguntas respondibles | 2,60 % | 4,81 % | 3,24 % |
| Adherencia de formato | 45,37 % | 92,12 % | 94,50 % |
| Precisión POPE (yes/no balanceado) | 25,99 % | 70,76 % | 85,53 % |
| F1 POPE ("yes" = positivo) | 40,04 % | 66,27 % | 86,40 % |
| Ratio de "yes" (50 % = sin sesgo) | 55,02 % | 31,26 % | 50,60 % |
| Palabras medias por respuesta | 16,7 | 5,0 | 4,9 |

Por habilidad:

| Habilidad | spark-13m-instruct | spark-13m-grounded | flame-27m-grounded |
|---|---|---|---|
| Material | 22,5 % | 91,1 % | 83,8 % |
| Verificación de atributos | 10,4 % | 85,2 % | 95,0 % |
| Objeto ausente ("no") | 2,5 % | 83,3 % | 78,4 % |
| Conteo | 13,8 % | 78,3 % | 82,0 % |
| Izquierda/derecha | 24,0 % | 75,0 % | 71,1 % |
| Premisa falsa | 1,8 % | 72,5 % | 86,1 % |
| Abstención | 0,1 % | 68,6 % | 75,0 % |
| Color | 14,8 % | 66,2 % | 75,8 % |
| Caption | 31,7 % | 64,1 % | 65,2 % |
| Relación | 33,0 % | 60,7 % | 57,8 % |
| Objeto presente ("yes") | 49,9 % | 58,0 % | 92,8 % |

Formulación vista frente a no vista:

| | Formulación vista (3.555 ítems) | Formulación no vista (5.578 ítems) |
|---|---|---|
| spark-13m-grounded | 94,4 % | 52,7 % |
| flame-27m-grounded | 95,1 % | 66,9 % |

Comparación SFT frente a SFT + GRPO:

| Métrica | SFT (época 1) | SFT + GRPO (este modelo) |
|---|---|---|
| Precisión global fundamentada | 69,36 % | 71,98 % |
| Niega premisa falsa | 56,62 % | 72,48 % |
| Tasa de alucinación POPE | 19,50 % | 16,71 % |
| Sobrerrechazo | 5,74 % | 4,81 % |
| Formulación no vista | 48,5 % | 52,7 % |
| Abstención si no respondible | 69,42 % | 68,58 % |
| Objeto presente ("yes") | 64,0 % | 58,0 % |
| F1 POPE | 69,63 % | 66,27 % |
| Media general (7 tareas) | 34,77 | 34,62 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (13,2M parámetros), lo que permite inferencia en CPU sin problemas.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: transformers (librería nativa, requiere `trust_remote_code` por el código custom), llama.cpp y Ollama si se convierte a GGUF (no se proporciona GGUF oficial), vLLM y TGI para servir en producción.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en GPU y throughput muy alto en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión global | Alucinación POPE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| spark-13m-grounded | 13,2M | 1024 | 71,98 % | 16,71 % | Apache 2.0 | Hugging Face |
| flame-27m-grounded | ~27M | no disponible | 79,26 % | 21,60 % | no disponible | Hugging Face |
| spark-13m-instruct | 13,2M | 1024 | 17,95 % | 97,49 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgo hacia el "no": el ratio de "yes" es del 31,26 % frente al 50 % neutro, y el F1 POPE es 66,27 frente al 86,40 de flame-27m-grounded. El sesgo se concentra casi por completo en una formulación de pregunta no vista en entrenamiento.
- Fragilidad ante formulaciones nuevas: la precisión cae del 94,4 % en formulaciones vistas al 52,7 % en no vistas. Casos extremos: objeto presente pasa de 99,3 % a 17,4 % con formulación nueva.
- El rechazo se filtra a preguntas sin contexto: el modelo tiende a rechazar también preguntas abiertas sin contexto adjunto, por lo que no es apto para chat abierto. Para eso debe usarse spark-13m-instruct.
- Riesgo de alucinación: aunque reducido (16,71 % en POPE), sigue presente; no debe usarse como fuente de verdad sin verificación.
- Solo inglés: el tokenizador y el vocabulario (6400 entradas) son específicos de inglés.
- Contexto limitado a 1024 tokens.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- Para uso como decoder de un VLM, se recomienda formular las preguntas con las plantillas del entrenamiento ("Is there a cat in the image?", "What color is the car?") o hacer fine-tune con los formatos propios.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifx-pse-sys-ml/spark-13m-grounded
- Modelo base: https://huggingface.co/ifx-pse-sys-ml/spark-13m-instruct
- Modelo de referencia (2× tamaño): https://huggingface.co/ifx-pse-sys-ml/flame-27m-grounded
