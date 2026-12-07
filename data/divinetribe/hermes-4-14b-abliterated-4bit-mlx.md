# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion en 4 bits del modelo Hermes-4-14B-abliterated en formato MLX, optimizada para inferencia local en Apple Silicon. Lo publica el usuario divinetribe (Matt Macosko) y deriva de Babsie/Hermes-4-14B-BF16-abliterated, que a su vez parte del post-entrenamiento Hermes 4 de NousResearch sobre una base Qwen3 de 14B. El modelo conserva la arquitectura Qwen3 y hereda su tokenizador y plantilla de chat, pero incorpora el ajuste de instrucciones de Hermes, orientado a uso de herramientas, salida estructurada y seguimiento de instrucciones.

La innovacion principal de esta version es doble. Por un lado, la abliteracion aplicada por Babsie proyecta fuera la direccion de rechazo de los pesos BF16 siguiendo el metodo de Arditi et al. (2024), de modo que el modelo deja de declinar peticiones benignas pero incomodas. Por otro, la conversion a 4 bits afines con grupo de 64 reduce el peso en disco a unos 8,3 GB, lo que permite ejecutar un modelo de 14.768.307.200 parametros en un MacBook con 16 GB de memoria unificada.

El resultado es un modelo de texto conversacional en ingles, con 40.960 tokens de contexto, pensado para despliegue on-device sin API ni telemetria. Su interes actual reside en que combina tres piezas dificiles de reunir: un modelo de 14B con buen seguimiento de instrucciones, una variante sin rechazos y un formato MLX que aprovecha de forma nativa la GPU y la memoria unificada de los chips Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4 bits afines, group size 64 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (dos shards: 5,35 GB y 2,95 GB) |
| Tamano del repo | 8,3 GB |
| Libreria | mlx-lm (conversion realizada con mlx-lm 0.31.2) |
| Modelo base | Babsie/Hermes-4-14B-BF16-abliterated |
| Relacion con el base | quantized |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3, con 14.768.307.200 parametros. Sobre esa base, NousResearch aplico el post-entrenamiento Hermes 4, que segun la model card esta afinado para uso de herramientas, salida estructurada y respuestas a preguntas benignas pero delicadas sin rechazo preventivo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en esa fase.

La capa de abliteracion la aporta Babsie sobre los pesos BF16: se aplica una proyeccion de la direccion de rechazo siguiendo el metodo de Arditi et al. (2024, arXiv:2406.11717), que elimina la direccion latente asociada a las respuestas de negativa sin reentrenar el modelo. Posteriormente, divinetribe convierte los pesos a MLX con cuantizacion de 4 bits afines y grupo de 64, dividiendo el resultado en dos shards. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal; la ganancia de rendimiento proviene del formato MLX y de la reduccion de precision.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones y salida estructurada, herencia del post-entrenamiento Hermes 4.
- Uso de herramientas y function calling, segun la model card del modelo base.
- Razonamiento de varios pasos y flujos de agente, con 40.960 tokens de contexto.
- Respuestas a peticiones benignas pero delicadas sin rechazo preventivo, gracias a la abliteracion.
- Inferencia local en Apple Silicon mediante mlx-lm, con servidor compatible con la API de OpenAI.
- Integracion con clientes de la API de Anthropic a traves del stack claude-code-local.
- Capacidades multimodales, de audio o de vision: no disponibles en esta variante.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en el flujo de claude-code-local y atender peticiones de edicion y generacion de codigo sin enviar datos a la nube, aprovechando sus 40 K de contexto para mantener el estado de un proyecto mediano.
- Automatizacion de agentes con tool calling: al soportar function calling y razonamiento multi-paso, encaja en pipelines donde el modelo decide que herramienta invocar y encadena varias llamadas dentro de la misma ventana de contexto.
- Procesamiento de documentos confidenciales: al ejecutarse on-device y sin telemetria, es adecuado para resumir contratos, informes o historiales en entornos con requisitos de confidencialidad, como los flujos de AirGap AI que menciona el autor.
- Prototipado rapido en un MacBook de 16 GB: con solo 8,3 GB en disco, permite probar un modelo de 14B en hardware de consumo sin GPU dedicada, lo que acelera la iteracion en experimentos de prompting.
- Servidor local compatible con OpenAI: mediante mlx_lm.server se expone un endpoint /v1/chat/completions en localhost al que pueden apuntar SDKs existentes, util para pruebas de integracion sin coste de API.
- Generacion de texto creativo sin filtros: la abliteracion permite redactar ficcion con temas delicados o personajes moralmente ambiguos sin que el modelo introduzca negativas, dejando la moderacion al operador.
- Evaluacion de modelos y comparativas internas: sirve como referencia de un 14B cuantizado en MLX frente a otras variantes de la misma familia en pruebas de calidad y latencia sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 8,3 GB de pesos en 4 bits; con overhead de ejecucion conviene reservar 10-12 GB.
- Cabe en un Mac con 16 GB de memoria unificada, segun la model card, y va con holgura en equipos de 32 GB o mas.
- En maquinas de 64 GB o mas se pueden mantener varios modelos cargados a la vez.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3 y M4, en variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA ni AMD.
- Despliegue: mlx-lm para Python, mlx_lm.server como servidor compatible con OpenAI, y el stack claude-code-local para clientes de la API de Anthropic.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Disco | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14,8 B | ~8 GB | 40.960 | MLX 4 bits | Apache 2.0 | 14B sin rechazos para Macs de 16 GB |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (divinetribe) | 71 B | ~75 GB | no disponible | MLX 8 bits | no disponible | Razonamiento mas exigente, Macs de 96 GB o mas |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | 31 B | ~16 GB | no disponible | MLX 4 bits | no disponible | Codigo diario, Macs de 32 GB o mas |
| Babsie/Hermes-4-14B-BF16-abliterated (base) | 14,8 B | ~28 GB | 40.960 | Safetensors BF16 | Apache 2.0 | Misma capacidad sin cuantizar, requiere mas memoria |

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo, no mejora las capacidades del modelo; puede aumentar la probabilidad de respuestas inapropiadas o daninas y traslada toda la moderacion al operador.
- Riesgo de alucinacion habitual en modelos de 14B, especialmente en tareas de conocimiento factual denso y con contextos largos cerca del limite de 40 K.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta verificado y puede degradarse.
- La cuantizacion a 4 bits introduce perdida de precision respecto al BF16 original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- La licencia Apache 2.0 se hereda de la familia Hermes 4 y Qwen3, pero el uso comercial de una variante abliterada puede entrar en conflicto con las politicas de los proveedores upstream y con la normativa aplicable; conviene revisarlo antes de produccion.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a vLLM, TGI ni llama.cpp sin reconvertir los pesos.
- El repositorio tiene pocas descargas y likes (2.492 y 5 en el momento de la consulta), por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteracion (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Qwen en Hugging Face: https://huggingface.co/Qwen
- Babsie en Hugging Face: https://huggingface.co/Babsie
- mlx-lm: https://github.com/ml-explore/mlx-lm
- claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Coleccion de modelos MLX abliterados: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
