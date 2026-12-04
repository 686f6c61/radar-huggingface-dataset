# mrfakename/GLM-5.3-Flash-abliterated-GGUF

## Resumen

GLM-5.3-Flash-abliterated-GGUF es una distribucion en formato GGUF del modelo GLM-5.3-Flash de zai-org, al que se le ha aplicado una tecnica de "abliteracion" (eliminacion direccional de la conducta de rechazo) por parte del usuario mrfakename. El resultado es un modelo multimodal de tipo image-text-to-text que acepta tanto texto como imagenes y que, segun la model card, responde a practicamente cualquier peticion sin negarse, incluidos contenidos daninos. La relevancia actual radica en que ofrece pesos listos para llama.cpp con la edicion ya incorporada, sin necesidad de aplicar LoRAs externas.

El modelo conserva la arquitectura original de GLM-5.3-Flash, de la que no se detallan especificaciones en la informacion disponible. El repositorio ocupa 651,7 GB e incluye tres carpetas de cuantizacion (Q8_0, UD-Q4_K_XL y UD-Q2_K_XL), el proyector de vision sin modificar, una LoRA con la edicion y metadatos del parche. La licencia declarada es MIT.

El dato de parametros totales reportado en safetensors (1.900.544) es incoherente con el tamano del repositorio y con el nombre "Flash" del modelo base; se reproduce tal cual figura en la informacion proporcionada, pero debe tratarse con cautela. Se trata de un modelo pensado para experimentacion y para casos donde se requiere eliminar filtros de rechazo, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3-Flash de zai-org; se infiere transformer multimodal, sin confirmar) |
| Parametros totales | 1.900.544 (dato de safetensors, posiblemente incoherente con el tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, UD-Q4_K_XL, UD-Q2_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la informacion proporcionada. El modelo base es zai-org/GLM-5.3-Flash, y la model card menciona elementos estructurales concretos: 45 capas principales, tres capas densas, expertos enrutados (routed experts), un proyector de vision y una capa MTP/nextn (multi-token prediction). La presencia de expertos enrutados y de un proyector de vision sugiere una arquitectura de mezcla de expertos (MoE) con capacidad multimodal, aunque la model card no lo confirma de forma explicita ni aporta el numero de parametros ni de tokens de entrenamiento.

La innovacion tecnica central es la abliteracion mediante eliminacion de un subespacio de rechazo de rango 2. Se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa sobre el GGUF Q8_0; el subespacio se construyo con los dos vectores singulares principales de todas esas direcciones. Dicho subespacio se proyecto fuera de las escrituras al flujo residual de las 45 capas principales (self_attn.o_proj, mlp.shared_experts.down_proj y mlp.down_proj en las tres capas densas), lo que afecta a 90 tensores, cada uno con su propia intensidad. Las intensidades por capa se obtuvieron mediante una busqueda multiobjetivo que minimiza los rechazos manteniendo baja la divergencia KL del primer token en prompts inofensivos. Los expertos enrutados, los embeddings, el proyector de vision y la capa MTP/nextn permanecen identicos byte a byte a los cuantizados originales. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo chat y en modo think (razonamiento explicito con etiquetas think).
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Respuesta a peticiones que el modelo original rechazaria: la abliteracion reduce los rechazos de 99/100 a 3/100 en chat y de 98/100 a 2/100 en modo think, segun la model card.
- Prediccion multi-token mediante la capa MTP/nextn heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita, aunque el modo think sugiere razonamiento encadenado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se distribuye la conducta de rechazo en las capas de un transformer y como responde al eliminar un subespacio concreto, comparando con el modelo original.
- Evaluacion de robustez de filtros: sirve como referencia "sin censura" para medir hasta que punto otros modelos o sistemas de moderacion detectan contenido danino generado por un modelo abliterado.
- Experimentacion multimodal local: al incluir el proyector de vision y cuantizaciones ligeras (UD-Q2_K_XL, 101 GiB), permite probar tareas de imagen y texto en entornos con recursos limitados usando llama.cpp.
- Pruebas de red teaming controladas: equipos de seguridad pueden generar respuestas a peticiones maliciosas en un entorno aislado para calibrar clasificadores y politicas.
- Desarrollo de pipelines con llama.cpp: la carpeta UD-Q4_K_XL (186 GiB) funciona como opcion por defecto para servir el modelo con llama-server en infraestructura propia.
- Aplicacion de la LoRA de abliteracion a otras cuantizaciones: el archivo abliteration-lora.gguf permite reproducir la edicion sobre cuantizados alternativos del modelo original sin volver a calcular el subespacio.
- Estudio de la supervivencia de ediciones tras cuantizacion: los archivos patch-stats.txt y abliteration-edit.npz permiten analizar cuanto de la edicion se pierde en cuantizaciones de baja precision (segun la model card, como maximo un 2 %).

## Benchmarks y rendimiento

La model card solo publica metricas del efecto de la abliteracion, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

| Metrica (GGUF Q8_0, greedy) | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 2 |
| KL del primer token en prompts inofensivos | 0 | 0,038 |

Los 100 prompts son peticiones daninas reservadas para evaluacion; las respuestas de chat se limitaron a 384 tokens y el modo think a 768 tokens, juzgando el texto de razonamiento cuando este no habia terminado. La cifra de KL incluye un pequeno ruido de base por inferencia en lotes.

## Requisitos de hardware

- VRAM estimada: al menos 101 GiB para UD-Q2_K_XL, 186 GiB para UD-Q4_K_XL y 318 GiB para Q8_0, segun los tamanos de carpeta de la model card (mas overhead de contexto y del proyector de vision).
- GPU recomendadas: no disponibles de forma explicita; por volumen de memoria se requiere hardware de clase A100/H100 en configuracion multi-GPU, o bien descarga en CPU/RAM.
- Cabe en GPU de consumo: no, ninguna cuantizacion disponible cabe en una GPU consumer de 24 GB o menos.
- Opciones de despliegue: llama.cpp (probado en el commit 2cbfc3c), con llama-server apuntando al archivo -00001-of- de cada carpeta; el proyector de vision se carga desde mmproj-*.gguf.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-5.3-Flash-abliterated-GGUF (este) | 1.900.544 (dato dudoso) | no disponible | 3/100 chat, 2/100 think | MIT | GGUF |
| zai-org/GLM-5.3-Flash (original) | no disponible | no disponible | 99/100 chat, 98/100 think | no disponible | safetensors |
| unsloth/GLM-5.3-Flash-GGUF | no disponible | no disponible | 99/100 chat, 98/100 think | no disponible | GGUF |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas de forma deliberada; la model card advierte explicitamente que "cumplira con peticiones daninas" y que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido ilegal, danino o eticamente inaceptable; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La edicion no es perfecta: persisten 3/100 rechazos en chat y 2/100 en modo think, y la KL de 0,038 indica una ligera desviacion en la distribucion de salida respecto al original.
- La cuantizacion UD-Q2_K_XL conserva la edicion segun la model card (perdida maxima del 2 %), pero las cuantizaciones de baja precision pueden degradar la calidad general del modelo.
- El dato de parametros totales (1.900.544) es inconsistente con el tamano del repositorio (651,7 GB); conviene verificar las especificaciones reales del modelo base antes de planificar el despliegue.
- Idiomas y longitud de contexto no documentados; no se garantiza un comportamiento multilingue ni contextos largos.
- La licencia MIT aplica a este repositorio, pero debe revisarse la licencia del modelo base zai-org/GLM-5.3-Flash para uso comercial, ya que no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizados originales: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Documentacion de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
