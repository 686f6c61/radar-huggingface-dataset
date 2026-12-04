# mlx-community/Qwen4-35B-A3B-6bit

## Resumen

Qwen4-35B-A3B-6bit es una cuantizacion en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta version la publica la organizacion mlx-community, que adapta modelos de pesos abiertos para su ejecucion eficiente en hardware Apple Silicon mediante el framework MLX. El modelo resuelve tareas de generacion de texto, razonamiento y comprension de imagenes en un unico pipeline image-text-to-text.

La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales en el nombre comercial y 55.964.571.376 parametros totales reales segun los pesos safetensors, de los cuales solo una fraccion se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). Esta combinacion permite una capacidad de conocimiento cercana a modelos densos mucho mayores con un coste de computo por token mucho menor.

La relevancia de esta ficha concreta radica en que es una conversion a 6 bits afines con group size 64 (6,6 bits por peso) pensada para ejecucion local en equipos con memoria unificada grande, como un Mac Studio o Mac Pro con chip M3 Ultra, donde el modelo completo ocupa aproximadamente 46 GB en disco y alcanzo un pico de unos 47 GB de memoria en una prueba corta con imagen. Mantiene el encoder de vision y el router en bf16 para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | 55.964.571.376 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B); no disponible el dato exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afin con group size 64 (6,6 bits por peso); router y encoder de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos en la que, por cada token, el router selecciona un subconjunto de expertos, de modo que solo se activan alrededor de 3.000 millones de parametros aunque el total almacenado supere los 55.900 millones. La variante aqui descrita anade un encoder de vision que procesa imagenes y las proyecta al espacio del modelo de lenguaje, habilitando entradas image-text-to-text. El router y el encoder de vision se mantienen en bf16 en esta conversion, mientras que el resto de pesos se cuantiza a 6 bits.

La model card de esta conversion no aporta detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen4-35B-A3B y no se incluye en la informacion disponible. La model card menciona que el modelo original dispone de una cabeza MTP (multi-token prediction) que esta conversion no incluye, y que el template de chat soporta control de esfuerzo de razonamiento (reasoning_effort) con valor por defecto alto, asi como la posibilidad de desactivar el modo de razonamiento mediante etiquetas think en la configuracion del template.

## Capacidades

- Generacion de texto conversacional multi-turno con template de chat Jinja estandar de Hugging Face, sin necesidad de trust_remote_code.
- Razonamiento explicito con modo thinking activado por defecto y esfuerzo de razonamiento configurable (high por defecto, low o desactivado).
- Comprension de imagenes: acepta entradas visuales mediante los tokens especiales de vision y responde en texto sobre el contenido de la imagen.
- Procesamiento conjunto de texto e imagen en el mismo prompt (pipeline image-text-to-text).
- No soporta entrada de video en esta conversion, segun la model card.
- No incluye la cabeza MTP del modelo original, por lo que no se beneficia de decodificacion especulativa basada en esa cabeza.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente local en Apple Silicon: desplegar el modelo con mlx_lm.server en un Mac Studio con M3 Ultra permite tener un asistente conversacional multimodal sin enviar datos a la nube, aprovechando los aproximadamente 47 GB de pico de memoria documentados.
- Descripcion y analisis de imagenes en flujos de accesibilidad: dado un prompt con los tokens de vision y una imagen, el modelo genera descripciones textuales que se pueden integrar en herramientas de lectura de pantalla o catalogacion de contenido visual.
- Prototipado de razonamiento controlado: el parametro reasoning_effort permite alternar entre respuestas rapidas (low o thinking desactivado) y respuestas con cadena de razonamiento larga, util para comparar calidad y latencia en tareas de analisis.
- Extraccion de informacion de capturas y documentos escaneados: combinando entrada de imagen y preguntas en texto, se puede construir un pipeline de extraccion de campos estructurados a partir de formularios o recibos.
- Evaluacion e investigacion de modelos MoE multimodales: al ser una conversion abierta con licencia Apache 2.0, sirve para experimentar con tecnicas de cuantizacion, comparar el comportamiento del router en bf16 frente al resto en 6 bits y medir degradacion de calidad.
- Chatbot de soporte tecnico con contexto visual: un usuario puede adjuntar una captura de error y el modelo razona sobre ella y propone pasos de solucion en una conversacion multi-turno.
- Desarrollo de demos offline en entornos sin conectividad: el formato MLX y el tamano de 46 GB permiten ejecutar el modelo en local en estaciones de trabajo Apple, util para ferias, aulas o entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el repo ocupa 46,0 GB en disco y la model card reporta un pico de aproximadamente 47 GB de memoria en una prueba corta con imagen en un M3 Ultra.
- Hardware objetivo: equipos Apple Silicon con memoria unificada amplia; un M3 Ultra con 96 GB o mas es el escenario documentado. No cabe en configuraciones consumer tipicas de 16 o 32 GB.
- GPU dedicadas: no hay datos de ejecucion en A100, H100 o RTX 4090 en la informacion proporcionada, ya que el formato MLX esta orientado a Apple Silicon.
- Despliegue: mlx_lm (generate y server) con la version del PR ml-explore/mlx-lm#2141 y MLX 0.32.5; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-6bit | 55.964.571.376 totales, ~3.000 M activos | No disponible | safetensors MLX | Apache 2.0 | Conversion multimodal 6 bits para Apple Silicon |
| mlx-community/Qwen4-35B-A3B-6bit-text | Mismo modelo base | No disponible | safetensors MLX | Apache 2.0 | Variante solo texto, sin encoder de vision |
| Qwen/Qwen4-35B-A3B | Mismo modelo base | No disponible | No disponible | Apache 2.0 | Modelo original en bf16, incluye cabeza MTP y soporte de video |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No soporta entrada de video, a diferencia del modelo original.
- No incluye la cabeza MTP, lo que puede reducir el rendimiento en decodificacion especulativa respecto al modelo base.
- La cuantizacion a 6 bits puede introducir degradacion de calidad frente al bf16 original; no se han publicado evaluaciones de esa perdida.
- El router y el encoder de vision permanecen en bf16, por lo que el ahorro de memoria es menor que si se cuantizara todo el modelo.
- Requiere una version especifica de mlx-lm (rama del PR 2141) y MLX 0.32.5; la compatibilidad con versiones futuras no esta garantizada.
- El modo de razonamiento esta activado por defecto con esfuerzo alto, lo que incrementa la latencia y el consumo de tokens si no se ajusta.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica en la model card de esta conversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo original para condiciones adicionales.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo texto: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
