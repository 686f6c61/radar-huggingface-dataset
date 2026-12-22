# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversion a 4 bits en formato MLX del modelo huihui-ai/Huihui-Qwen3.6-27B-abliterated, una version "abliterated" de Qwen3.6 27B en la que se ha suprimido la direccion de rechazo (refusal direction) del modelo original. El trabajo de abliteracion lo realiza huihui-ai; divinetribe se encarga unicamente de la conversion y cuantizacion a MLX para Apple Silicon. La arquitectura subyacente es Qwen3.6 (etiquetada como `qwen3_5` en la libreria MLX), con aproximadamente 27.000 millones de parametros en el modelo base.

La relevancia de esta ficha radica en que ofrece un modelo de 27B en un peso de unos 15,2 GB, pensado para ejecutarse en Macs con 32 GB de memoria unificada sin conexion a la nube ni claves de API. La cuantizacion es de 4 bits con group size 64, lo que reduce drasticamente el espacio frente a los pesos en precision completa. El modelo esta orientado a generacion de texto y conversacion en ingles, y se integra en el stack claude-code-local del autor.

Conviene subrayar que la abliteracion no mejora las capacidades del modelo: solo elimina la tendencia a rechazar peticiones consideradas benignas pero sensibles. El modelo hereda la licencia Apache 2.0 del modelo base y el aviso del autor de usarlo de forma responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 (identificador `qwen3_5` en MLX), transformer |
| Parametros totales | ~27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion a MLX de huihui-ai/Huihui-Qwen3.6-27B-abliterated, que a su vez deriva de Qwen3.6 27B. La arquitectura es de tipo transformer Qwen3.6, identificada en la libreria MLX como `qwen3_5`. La conversion se realiza con `mlx-lm` y aplica cuantizacion de 4 bits con group size 64, lo que produce un repositorio de 15,2 GB.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO. La unica innovacion tecnica documentada es la abliteracion realizada por huihui-ai, que consiste en suprimir la direccion de rechazo del modelo para que no deniegue peticiones benignas pero sensibles. El autor advierte explicitamente de que esto no constituye una mejora de capacidades.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y generacion de codigo, segun la naturaleza del modelo base Qwen3.6.
- Soporte de tool calling y function calling: no documentado en la model card, pero habitual en la familia Qwen3; no disponible como dato confirmado.
- Capacidades de agente y razonamiento multi-paso: el modelo esta integrado en el stack claude-code-local, que ejecuta agentes de codigo en local, lo que sugiere uso como modelo de agente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo "thinking" o etiquetas think: no documentado en la informacion disponible.
- Vision y audio: no disponible.

## Casos de uso

- Asistente de codigo en local en Apple Silicon: el modelo se puede usar como backend de un agente de codigo (por ejemplo, claude-code-local) mediante un servidor MLX compatible con la API de Anthropic, sin enviar datos a la nube. Su tamano de 15,2 GB encaja en un Mac de 32 GB.
- Generacion de codigo en pipelines de desarrollo: al ejecutarse con `mlx-lm.generate`, puede integrarse en scripts locales de generacion de codigo o documentacion tecnica en entornos sin conectividad.
- Prototipado de agentes locales: el modelo forma parte del leaderboard Agent-12, orientado a tareas de agente evaluadas por el sistema de archivos, lo que lo hace adecuado para experimentar con agentes de edicion de ficheros en local.
- Conversacion tecnica sin censura en entornos de investigacion: para investigadores que necesitan estudiar respuestas del modelo a peticiones sensibles sin que el modelo se niegue, siempre dentro de un marco responsable.
- Privacidad y cumplimiento: al ejecutarse completamente en local, es adecuado para procesar texto confidencial (codigo propietario, documentacion interna) que no puede salir de la maquina.
- Evaluacion comparativa de modelos abliterated: util para comparar el efecto de la abliteracion frente al modelo Qwen3.6 original en tareas de generacion de texto y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 15,2 GB de pesos en 4 bits, con margen adicional para el contexto y el estado de ejecucion; el autor indica que cabe comodamente en un Mac de 32 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (MacBook, Mac Studio). No es compatible con CUDA de forma nativa, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con 32 GB de memoria unificada; no se indica soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` (generacion y servidor), stack claude-code-local con servidor MLX nativo de API de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | ~27B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face, 1121 descargas |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | ~27B | no disponible | safetensors (prec. completa) | apache-2.0 | Hugging Face (modelo base) |
| Qwen3.6 27B original | ~27B | no disponible | safetensors | apache-2.0 | no disponible en la informacion |

La diferencia principal frente al modelo base de huihui-ai es el formato y la cuantizacion: esta version ocupa 15,2 GB en 4 bits MLX, mientras que el modelo base se distribuye en precision completa. Frente al Qwen3.6 original, la diferencia es la abliteracion (supresion de la direccion de rechazo) y la conversion a MLX.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que puede incrementar la probabilidad de respuestas inapropiadas o daninas; el autor recomienda uso responsable.
- La abliteracion no mejora las capacidades del modelo; es un cambio de comportamiento, no de rendimiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se documentan mitigaciones especificas.
- Idiomas: solo ingles segun la etiqueta del modelo; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que limita la planificacion de casos de uso con ventanas largas.
- Licencia: Apache 2.0, pero el autor recuerda que el usuario sigue sujeto a la licencia upstream de Qwen.
- Formato MLX: no es portable a GPUs NVIDIA ni a stacks CUDA sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Repositorio MLX: https://github.com/ml-explore/mlx
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
