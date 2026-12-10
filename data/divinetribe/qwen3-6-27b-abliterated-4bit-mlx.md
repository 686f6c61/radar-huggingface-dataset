# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversión a formato MLX de 4 bits del modelo huihui-ai/Huihui-Qwen3.6-27B-abliterated, que a su vez deriva de la familia Qwen3.6 de Alibaba. El autor de esta build, divinetribe, no ha entrenado ni modificado los pesos más allá de la cuantización: su aportación es empaquetar el modelo abliterado en un formato nativo para Apple Silicon que ocupa aproximadamente 15,2 GB en disco y puede ejecutarse en un Mac con 32 GB de memoria unificada.

El modelo base es un transformer denso de 26.895.993.856 parámetros (unos 27B), etiquetado internamente como arquitectura qwen3_5, convertido con la librería mlx-lm. La "abliteración" realizada por huihui-ai consiste en suprimir la dirección de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder peticiones benignas pero incómodas; no es una mejora de capacidades y no altera el conocimiento subyacente.

Su relevancia actual es práctica: ofrece inferencia local de un modelo de ~27B en hardware de consumo Apple sin depender de la nube ni de claves de API, integrándose en el stack claude-code-local del mismo autor para ejecutar agentes de código en local. La licencia declarada es Apache 2.0, aunque el autor recuerda que se mantiene la licencia upstream de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.6, etiqueta interna qwen3_5) |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX); repo distribuido unicamente en 4-bit |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 (sujeta a la licencia upstream de Qwen) |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27B parametros, perteneciente a la familia Qwen3.6 y etiquetado con el identificador de arquitectura qwen3_5 en el ecosistema MLX. Esta build concreta no aporta entrenamiento adicional: la unica transformacion aplicada por divinetribe es la conversion y cuantizacion a 4 bits con group size 64 mediante mlx-lm, lo que reduce el peso del repositorio a 15,2 GB.

La innovacion tecnica relevante no esta en esta build sino en el trabajo de huihui-ai: la abliteracion, una tecnica que identifica y suprime la direccion de rechazo en el espacio de activaciones del modelo. El resultado es un modelo que conserva las capacidades del original pero deja de emitir negativas ante peticiones benignas pero incomodas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a peticiones que el modelo original rechazaria por defecto (comportamiento abliterado).
- Generacion de codigo, dado que el modelo se integra en el stack claude-code-local para tareas de agente de programacion.
- Ejecucion como agente local a traves de un servidor compatible con la API de Anthropic sobre MLX.
- Inferencia completamente on-device en Apple Silicon, sin llamadas a la nube.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no confirmado en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en macOS: el modelo se integra como backend en claude-code-local, apuntando la variable MLX_MODEL al repositorio, lo que permite ejecutar tareas de programacion asistida sin enviar codigo a servidores externos.
- Asistente de desarrollo en portatiles Apple: con 15,2 GB de huella encaja en un Mac de 32 GB, lo que permite tener un modelo de ~27B en local junto al IDE y el navegador.
- Prototipado de aplicaciones conversacionales: el pipeline text-generation y la API de mlx-lm permiten generar respuestas con un comando de linea y validar prompts antes de desplegar.
- Investigacion sobre alineacion y rechazo: la version abliterada permite estudiar como se comporta el modelo cuando se elimina la direccion de rechazo, comparandolo con el modelo original.
- Procesamiento de texto sensible que no puede salir del dispositivo: por ejemplo, borradores internos o documentacion confidencial que se quiere resumir o reescribir sin exponerla a APIs externas.
- Evaluacion de modelos locales en benchmarks de agente: el autor mantiene un leaderboard (Agent-12) donde este modelo compite como "fighter" en tareas reales juzgadas por el sistema de ficheros.
- Experimentacion con cuantizacion MLX: sirve como referencia para medir el impacto de 4 bits con group size 64 sobre un modelo denso de 27B en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 15,2 GB de pesos en 4 bits; se recomienda un Mac con 32 GB de memoria unificada para dejar margen al sistema y al contexto.
- Hardware objetivo: Apple Silicon (serie M). El autor lo posiciona como el punto dulce para un Mac de 32 GB.
- GPU NVIDIA: no aplica; el formato MLX esta pensado para Apple Silicon y no se ejecuta en CUDA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo con el formato actual.
- Opciones de despliegue: mlx-lm (generacion por linea de comandos), servidor compatible con la API de Anthropic del proyecto claude-code-local; vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-abliterated-4bit-mlx (este) | ~27B | No disponible | MLX 4-bit | Apache 2.0 | Solo Apple Silicon, abliterado |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | ~27B | No disponible | safetensors (full precision) | Apache 2.0 | Modelo base sin cuantizar, abliterado |
| Qwen3.6-27B original (upstream) | ~27B | No disponible | safetensors | Licencia Qwen | Version no abliterada, con rechazos |
| Otras builds MLX de divinetribe | Variable | No disponible | MLX 4-bit | Apache 2.0 | Misma coleccion "Abliterated MLX for Apple Silicon" |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, pero no mejora las capacidades del modelo; puede aumentar la probabilidad de respuestas inapropiadas o inseguras en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de ~27B; no hay datos de benchmarks que cuantifiquen su fiabilidad.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no documentada en la informacion disponible, lo que impide planificar tareas de contexto largo con garantias.
- Licencia: se declara Apache 2.0, pero el autor recuerda que el uso queda sujeto a la licencia upstream de Qwen; conviene revisarla antes de un despliegue comercial.
- Compatibilidad: los pesos MLX no son portables a CUDA ni a llama.cpp sin conversion; el modelo queda restringido a hardware Apple Silicon.
- El repositorio tiene 944 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No hay informacion sobre tool calling, modo thinking ni capacidades multimodales; no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Perfil del autor: https://huggingface.co/divinetribe
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon-6a222fed584be7ce97633768
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Libreria MLX: https://github.com/ml-explore/mlx
- Perfil GitHub del autor: https://github.com/nicedreamzapp
