# m5ruk/tweeter

## Resumen

Tweeter es un modelo de lenguaje pequeno (361,8 millones de parametros) obtenido mediante ajuste fino de HuggingFaceTB/SmolLM2-360M-Instruct sobre un corpus de publicaciones publicas de X (Twitter) recopilado en el dataset gk4u/x_dataset_3. Lo desarrolla el usuario m5ruk y su proposito es generar textos breves con el registro de un tuit: frases cortas, informales y directas. El modelo admite conversacion multi-turno a traves de la plantilla de chat de SmolLM2 y permite pedirle que escriba un tuit sobre cualquier tema.

Su relevancia practica reside en ser un ejemplo de ajuste fino ligero (300 pasos de entrenamiento, perdida final de 3,000 y perplejidad de validacion de 14,3) de un modelo sub-500M para una tarea de estilo muy concreta, con una huella de repositorio de 0,7 GB y licencia Apache 2.0, lo que permite ejecutarlo en hardware de consumo y usarlo como base para demos, prototipos o experimentos de generacion de contenido social.

Al tratarse de un modelo de 360M, su utilidad esta acotada a generacion corta y creativa; la propia model card advierte de que pierde coherencia en salidas largas y de que imita texto publico, por lo que puede producir afirmaciones falsas, lenguaje ofensivo o contenido promocional tipo spam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama/SmolLM2), etiquetado como `llama` en los metadatos del Hub |
| Parametros totales | 361.821.120 (~361,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de SmolLM2-360M-Instruct; no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors sin cuantizar |
| Idiomas soportados | Ingles y multilingue (etiquetas `en` y `multilingual`), si bien el corpus de ajuste es en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`; compatible con text-generation-inference y endpoints compatibles) |

## Arquitectura y entrenamiento

Tweeter es un ajuste fino supervisado de HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 361,8 millones de parametros con pesos en safetensors. No se documentan cambios arquitectonicos respecto al modelo base ni innovaciones tecnicas adicionales (no hay decodificacion especulativa, atencion lineal ni componentes MoE). La plantilla de chat ya incorpora un system prompt propio: "You are Tweeter, a small AI trained on public posts from X. You talk like a tweet: short, casual and to the point."

El entrenamiento se realizo sobre el dataset gk4u/x_dataset_3. Se leyeron 66.267 filas y se conservaron 20.000 tuits limpios y deduplicados (19.802 de entrenamiento y 198 de validacion); se descartaron 0 retuits, 44.498 publicaciones filtradas y 447 duplicados. La limpieza consistio en desescapar entidades HTML, eliminar enlaces, sustituir `@mentions` por `@user`, descartar retuits, eliminar publicaciones con menos de 3 palabras reales o fuera de los limites de longitud y borrar casi-duplicados. El ajuste consta de 300 pasos, con una perdida final de entrenamiento de 3,000, perdida de validacion de 2,659 y perplejidad de validacion de 14,3. No se informa de RLHF, DPO ni otras fases de alineamiento adicionales.

## Capacidades

- Generacion de texto corto con estilo de tuit (X/Twitter): frases breves, tono informal y directo.
- Conversacion multi-turno mediante la plantilla de chat heredada de SmolLM2-360M-Instruct.
- Generacion de publicaciones sobre un tema o hashtag indicado por el usuario (por ejemplo, "write a tweet about #ai").
- Uso mediante `transformers` `pipeline("text-generation")` con mensajes en formato de chat.
- Interfaz de linea de comandos propia distribuida en el repositorio git del autor (`tweeter --model hf:m5ruk/tweeter`).
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Capacidades multilingues declaradas en las etiquetas del Hub, aunque el entrenamiento se hizo sobre texto en ingles.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de borradores de tuit para redes sociales: dado un tema o un hashtag, el modelo produce una publicacion corta con el registro adecuado; su ventana y formato de salida estan alineados con la longitud tipica de un tuit.
- Asistencia de copywriting para community managers: sirve para generar variantes de un mensaje breve que despues revisa una persona, aprovechando la temperatura configurable (`temperature=0.8`) para obtener propuestas diversas.
- Prototipos de chatbots con personalidad concreta: la plantilla de chat incluye un system prompt de estilo, de modo que el modelo puede integrarse en demos conversacionales donde la voz del asistente sea informal y concisa.
- Ajuste fino experimental y ensino: al ser un modelo de 361,8 M con licencia Apache 2.0 y un repositorio de 0,7 GB, sirve como caso de estudio reproducible de fine-tuning sobre un dataset social y de evaluacion con perplejidad.
- Investigacion sobre estilos y sesgos en texto social: el corpus limpio y deduplicado (20.000 publicaciones) permite estudiar que patrones linguisticos y sesgos reproduce un modelo pequeno entrenado con datos de X.
- Pruebas de infraestructura de despliegue: por su tamano reducido y su compatibilidad con text-generation-inference y endpoints, puede emplearse para validar pipelines de inferencia o de cuantizacion en entornos con recursos limitados.
- Generacion de respuestas breves en entornos con restricciones de CPU o GPU de gama baja: al no requerir aceleradores de gran memoria, es apto para demos locales.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la de validacion del ajuste:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 300 |
| Perdida final de entrenamiento | 3,000 |
| Perdida de validacion | 2,659 |
| Perplejidad de validacion | 14,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp16/bf16): del orden de 0,75 a 1 GB solo para pesos, mas la memoria de la cache KV; con 361,8 M de parametros cabe holgadamente en cualquier GPU de consumo.
- En cuantizacion de 8 bits o 4 bits el modelo se situa por debajo de 0,5 GB de pesos, aunque la model card no publica versiones cuantizadas ni cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU, dado el tamano.
- Despliegue: `transformers` (pipeline de text-generation), text-generation-inference, endpoints compatibles con la API de Hugging Face y, potencialmente, herramientas tipo llama.cpp u Ollama si se generan pesos convertidos (no se ofrece GGUF en el repositorio).
- Latencia y throughput: no disponibles; no se publican mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m5ruk/tweeter | 361,8 M | No disponible | Perplejidad de validacion 14,3 (tarea propia) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| HuggingFaceTB/SmolLM2-360M-Instruct (modelo base) | 361,8 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo popular) |
| SmolLM2-135M-Instruct (familia base) | 135 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (familia comparable en tamano) | ~500 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 (segun politica del autor; no verificado en esta ficha) | Hugging Face |

La comparacion con alternativas de la misma categoria se limita a datos de parametros y licencia, ya que no hay benchmarks comparativos publicados para Tweeter.

## Limitaciones y advertencias

- Imita texto publico de redes sociales, por lo que puede producir afirmaciones falsas, publicaciones con aspecto de spam, promocion de criptomonedas, lenguaje ofensivo y opiniones sesgadas. No debe presentarse su salida como hecho ni como palabras de una persona real.
- Es un modelo pequeno: pierde coherencia en salidas largas y esta pensado para experimentos, demos y uso creativo.
- No debe emplearse para suplantar a personas, operar cuentas inautenticas ni generar spam; segun la model card, ello vulnera las normas de X y, en muchos lugares, la legislacion.
- Etiquetas think: la model card no menciona etiquetas de razonamiento, pero, si el modelo base las incorpora en su plantilla, conviene revisar el prompt final antes de integrarlo en produccion.
- El corpus de entrenamiento es en ingles; el soporte multilingue declarado en el Hub no esta respaldado por datos de entrenamiento en otros idiomas descritos en la model card.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones anteriores (suplantacion, spam, difusion de afirmaciones falsas) siguen aplicando como advertencias de uso responsable.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se publica la longitud de contexto efectiva tras el ajuste ni datos de cuantizacion oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m5ruk/tweeter
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gk4u/x_dataset_3
- Repositorio del autor con la CLI: https://github.com/m5rcel-vibecodes/tweeter
