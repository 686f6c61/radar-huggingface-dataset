# Athekunal/ultrabert-jev-380m-softmax-yesno

## Resumen

UltraBERT-JEV-380M-Softmax-YesNo es un modelo de decisión basado en el encoder UltraBERT-380M de dmis-lab, afinado por el usuario Athekunal para elegir una opción entre varias en un único forward pass, sin generar texto. Dado un estado (una o varias pasadas de contexto), una pregunta y una lista de opciones, inserta un token de máscara delante de cada opción y puntúa cada una a partir de los logits de los tokens " yes" y " no" en esa posición de máscara, aplicando un softmax sobre las opciones durante el entrenamiento.

El checkpoint tiene 429,97 millones de parámetros, una licencia Apache 2.0 y está entrenado y evaluado en inglés. Se entrenó un epoch sobre la mezcla de 13 conjuntos del dataset Reason+Long del trabajo LLM-as-Jev, con el conjunto Nimble añadido, y alcanza un 74,5 % de precisión media en dev y un 73,4 % en test (medias de cinco semillas: 73,1 ± 1,2 % y 72,7 ± 0,6 %), además de un 59,9 % en seis benchmarks externos.

Su relevancia radica en que sustituye la generación autoregresiva por una clasificación de opciones de un solo paso, con un coste de inferencia muy inferior al de un modelo generativo de tamaño comparable para tareas de enrutado, verificación y respuesta a preguntas de opción múltiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), fine-tuning completo del modelo base dmis-lab/UltraBERT-380M con token de máscara por opción |
| Parametros totales | 429.966.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entradas de hasta 10.240 tokens en entrenamiento; longitud máxima del modelo base no disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; el autor recomienda cargar en fp32 (fp16 equivalentes; bf16 altera decisiones límite) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de UltraBERT-380M, un encoder de la familia UltraBERT, y recibe un fine-tuning completo con `AutoModelForMaskedLM`. El prompt de entrenamiento tiene un formato fijo: bloque `State:` con una o varias pasadas de contexto separadas por líneas en blanco, la pregunta, la instrucción "Mark the correct option with yes and every other option with no." y una lista de opciones donde cada opción va precedida por un token de máscara. La puntuación de la opción k se obtiene con los logits de los tokens `" yes"` y `" no"` en la máscara correspondiente, y la decisión es la opción con el score más alto, donde score = logit(" yes") − logit(" no").

El entrenamiento consistió en un solo epoch, batch de 32 y learning rate de 2e-5, sobre la mezcla de 13 conjuntos Reason+Long del trabajo LLM-as-Jev más el conjunto Nimble. El learning rate se seleccionó en dev entre {0,5; 1; 1,5; 2; 3}×1e-5 (media de dos semillas), y después se entrenaron cinco semillas adicionales, eligiendo como checkpoint final la de mayor precisión en dev. El loss es un softmax sobre las opciones con los scores yes-no. Los cuatro checkpoints de la familia comparten datos, hiperparámetros y prompt, y difieren únicamente en la función de score y la loss (softmax-yes, softmax-yesno, sigmoid-norm y sqrt-softplus).

## Capacidades

- Decisión de opción múltiple en un único forward pass, sin decodificación autoregresiva.
- Respuesta a preguntas sobre un estado multi-pasada (contexto, hechos, contratos, etc.) con selección entre opciones arbitrarias, incluidas opciones binarias Yes/No.
- Puntuación continua de todas las opciones (s_k), utilizable para umbrales o análisis de confianza, no solo para la elección argmax.
- Procesamiento de entradas largas de hasta 10.240 tokens durante el entrenamiento.
- Soporte de `transformers` 5.20.2 y `torch` 2.9 con la clase UltraBERT incluida; no requiere `trust_remote_code`.
- Sin generación de texto, sin tool calling, sin capacidades de agente ni de visión/audio. No proporciona justificación textual de sus decisiones.

## Casos de uso

- Enrutado de consultas: clasificar una petición de usuario en un conjunto cerrado de categorías pasando la conversación como `state` y las categorías como opciones; al ser una pasada de encoder, la latencia es muy inferior a la de un modelo generativo.
- Verificación de afirmaciones (fact-checking): comprobar si una frase se sigue del contexto proporcionado con opciones ["Yes", "No"]; el score yes-no sirve como puntuación de verosimilitud.
- Respuesta a preguntas de opción múltiple sobre documentación larga: admite hasta 10.240 tokens de contexto de entrada, suficiente para cuestionarios sobre contratos, informes o bases de conocimiento.
- Triaje y clasificación de soporte: asignar un ticket a una cola o severidad eligiendo entre opciones predefinidas tras pasar el histórico del ticket y los datos del cliente.
- Evaluación automática de respuestas (LLM-as-a-judge): usarse como componente barato para decidir si una salida cumple un criterio, con opciones de categoría o escala discreta.
- Selección de candidatos en pipelines de recuperación: puntuar pasajes recuperados por un buscador frente a una pregunta, usando el score yes-no como señal de re-ranking.
- Control de calidad en pipelines de datos: filtrar si un texto cumple una condición declarativa (idioma, dominio, cumplimiento) con prompts estructurados.

## Benchmarks y rendimiento

| Conjunto | Este checkpoint | Media ± SD (5 semillas) |
|---|---|---|
| Dev (media sobre 13 datasets) | 74,5 % | 73,1 ± 1,2 % |
| Test (media sobre 13 datasets) | 73,4 % | 72,7 ± 0,6 % |
| Externo (media sobre 6 benchmarks, p. ej. MMLU, BoolQ) | 59,9 % | 59,3 ± 1,1 % |

El autor advierte de que la cifra a reportar es la media de cinco semillas, no el resultado del test de este checkpoint concreto, ya que se eligió por precisión en dev. No se publican resultados por dataset individual ni comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,7 GB en fp32 (429,97 M de parámetros × 4 bytes) o unos 0,86 GB en fp16; la memoria total para inferencia ronda 2–3 GB con activaciones, dependiendo de la longitud de entrada.
- Cabe con holgura en cualquier GPU consumer: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB), incluso en tarjetas de 4 GB en fp16.
- GPU de datacenter (A100, H100) no son necesarias; solo aportarían mayor throughput en lotes grandes.
- Despliegue: funciona con `transformers` 5.20.2 y `torch` 2.9 usando `AutoModelForMaskedLM`; no usar `trust_remote_code=True` porque el código remoto del repo base nombra los pesos de forma distinta y dejarían de cargarse. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, y el formato GGUF no está disponible.
- Latencia y throughput: no disponibles. Por arquitectura y tamaño, la inferencia se limita a una pasada de encoder, sin generación token a token, lo que reduce drásticamente el coste frente a modelos generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yesno | 430 M | 10.240 tokens en entrenamiento | Decisión por puntuación yes-no de opciones | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | 430 M | 10.240 tokens en entrenamiento | Decisión por logit " yes" con softmax | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430 M | 10.240 tokens en entrenamiento | Decisión yes-no con normalización sigmoide | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | 430 M | 10.240 tokens en entrenamiento | Decisión yes-no con normalización sqrt-softplus | Apache 2.0 | Hugging Face |

Los cuatro checkpoints comparten modelo base, datos, hiperparámetros y prompt; solo cambian el score y la loss. No se proporcionan comparativas de rendimiento entre ellos ni frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento fuera de la mezcla de entrenamiento cae a un 59,3 % aproximadamente en seis benchmarks externos como MMLU y BoolQ.
- La precisión depende estrictamente del formato de prompt: el modelo se entrenó con los tokens `" yes"` y `" no"` y con un token de máscara delante de cada opción; un uso genérico de fill-mask no reproduce los resultados.
- Hay que cargar los pesos en fp32 (o fp16); bf16 modifica algunas decisiones límite (hasta 2 puntos en MuSiQue, dentro de 0,4 puntos en precisión global).
- No dar `trust_remote_code=True`: el código remoto del repo base nombra los pesos de otra forma y dejaría los pesos sin cargar.
- No proporciona explicaciones ni razonamiento del porqué de su elección, lo que dificulta la auditoría de decisiones en producción.
- Entradas limitadas a 10.240 tokens durante el entrenamiento; el comportamiento con entradas más largas no está validado.
- Sesgos: no se documentan sesgos específicos; al proceder de un encoder entrenado en inglés y sobre una mezcla concreta de datasets, hereda los sesgos de esa composición.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero puede emitir decisiones erróneas o sobreconfiadas; el score yes-no se recomienda usar con umbral o validación adicional.
- Licencia Apache 2.0 permisiva para uso comercial, con las obligaciones habituales de atribución y avisos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
