# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

gemma-4-12B-it-abliterated-4bit-mlx es una cuantización a 4 bits en formato MLX del modelo OpenYourMind/gemma-4-12B-it-abliterated-uncensored, una variante "abliterated" (con la dirección de rechazo suprimida) de Gemma 4 12B en su version instruct. Lo publica el usuario divinetribe, que se limita a realizar la conversion y cuantizacion para Apple Silicon; el trabajo de abliteracion corresponde a OpenYourMind. El modelo no aporta capacidades nuevas sobre el base: su proposito es ofrecer una version ligera, sin censura integrada y ejecutable en local sobre Macs.

La relevancia practica esta en el empaquetado: 11 GB de pesos en 4 bits con group size 64, pensados para correr comodamente en un Mac de 32 GB de memoria unificada (y ajustado en uno de 24 GB), sin nube ni clave de API. Se integra con la libreria mlx-vlm y con el stack claude-code-local del mismo autor, que expone un servidor compatible con la API de Anthropic de forma nativa en MLX.

Arquitectura Gemma 4 (etiquetada como "unified" y convertida con mlx-vlm), 11.959.730.224 parametros totales segun los safetensors del repo, licencia Gemma y soporte declarado unicamente de ingles. No se publican en la informacion disponible datos sobre longitud de contexto, composicion del entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer; conversion con mlx-vlm |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX); repo de 11,0 GB |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de OpenYourMind/gemma-4-12B-it-abliterated-uncensored, que a su vez deriva de Gemma 4 12B instruct. La arquitectura subyacente es la de Gemma 4 en su variante "unified", y la conversion a MLX se ha realizado con mlx-vlm, lo que sugiere soporte para entradas multimodales en el pipeline de conversion, aunque la model card no detalla capacidades de vision.

La innovacion tecnica del modelo es la abliteration: una intervencion sobre los pesos o activaciones que suprime la direccion interna asociada al rechazo de peticiones, de modo que el modelo deja de negarse ante solicitudes benignas pero incomodas. El autor advierte explicitamente de que esto no mejora las capacidades del modelo. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 4 12B instruct.
- Respuesta sin rechazos ante peticiones benignas pero sensibles, gracias a la abliteration.
- Ejecucion 100% local en Apple Silicon mediante MLX, sin conexion a servicios externos.
- Integracion como backend en el stack claude-code-local, que emula la API de Anthropic para usar Claude Code en local.
- Uso como agente local en tareas de codigo y manejo del sistema de archivos, segun el leaderboard Agent-12 del autor.
- Capacidades multimodales: no confirmadas en la informacion disponible (la conversion usa mlx-vlm, pero la model card no las detalla).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: solo ingles declarado.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo se integra en claude-code-local apuntando MLX_MODEL al repo, de modo que Claude Code opera contra un servidor MLX nativo sin salir del equipo. Adecuado por su tamano de 11 GB, que cabe en un Mac de 24-32 GB.
- Agente de automatizacion de tareas de sistema de archivos: el leaderboard Agent-12 evalua tareas reales juzgadas por el sistema de archivos, por lo que el modelo puede emplearse en flujos de edicion y creacion de ficheros en local.
- Prototipado de aplicaciones conversacionales sin coste de API: al ejecutarse en MLX con mlx-vlm, permite iterar sobre prompts y flujos multi-turno sin dependencia de la nube.
- Investigacion sobre alineacion y rechazo: la variante abliterated sirve para estudiar como afecta la supresion de la direccion de rechazo al comportamiento del modelo frente a la version original de Gemma 4.
- Procesamiento de texto sensible en local: al no enviar datos a terceros, encaja en escenarios donde la confidencialidad impide usar APIs en la nube.
- Despliegue de un LLM de 12B en equipos Apple Silicon de gama alta: con 4 bits y group size 64, el modelo es una opcion practica para demos y herramientas internas en MacBook con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 GB de pesos en 4 bits; el autor indica que funciona comodamente en un Mac de 32 GB de memoria unificada y de forma ajustada en uno de 24 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (MacBook y equipos Mac con 24-32 GB o mas). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se indica compatibilidad con GPUs de consumo convencionales.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), stack claude-code-local con MLX_MODEL apuntando al repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-4bit-mlx | ~12B | no disponible | MLX 4 bits | gemma | Objeto de esta ficha; abliterated, solo ingles |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | ~12B | no disponible | safetensors | gemma | Modelo base sin cuantizar; requiere mas memoria |
| Gemma 4 12B instruct (original) | ~12B | no disponible | safetensors | gemma | Version con rechazos integrados; no abliterated |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos ante peticiones benignas pero incomodas; no es una mejora de capacidad y puede aumentar la probabilidad de respuestas inapropiadas o daninas si no se filtra la salida.
- Riesgo de alucinacion propio de un modelo de 12B: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Soporte declarado unicamente de ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana grande para conversaciones multi-turno o documentos largos.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la Gemma License, que imponen restricciones y obligaciones de atribucion; la abliteration no altera esas condiciones.
- Formato MLX exclusivo para Apple Silicon: no es portable a CUDA ni a otros runtimes sin reconversion.
- El modelo se distribuye como cuantizacion de terceros; la calidad de la conversion y de la cuantizacion 4 bits no ha sido validada con benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Libreria MLX: https://github.com/ml-explore/mlx
