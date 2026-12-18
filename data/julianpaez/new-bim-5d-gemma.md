# Julianpaez/new-bim-5d-gemma

## Resumen

New BIM 5D assistant es un ajuste fino (fine-tune) del modelo google/functiongemma-270m-it, publicado por el usuario Julianpaez en Hugging Face. Su proposito declarado en la model card es invocar las acciones de la aplicacion New BIM 5D (https://zeromouseclicks.com/apps/new-bim-5d/) a partir de peticiones formuladas en ingles o espanol. Se trata, por tanto, de un modelo especializado en function calling para un dominio muy concreto (BIM 5D), no de un modelo de proposito general.

El modelo base, functiongemma-270m-it, es una variante de Gemma 3 orientada a llamadas a funciones con 268 millones de parametros, arquitectura transformer de tipo gemma3_text y licencia Gemma. El repositorio ocupa 1,1 GB en formato safetensors y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia es acotada: resulta interesante como ejemplo de fine-tuning ligero de un modelo de menos de 300 millones de parametros para automatizar acciones de una aplicacion especifica, pero no dispone de benchmarks publicados, no declara idiomas en los metadatos del Hub y su uso esta restringido por los terminos de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), segun el tag del Hub |
| Parametros totales | 268.098.176 (~268 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; la model card menciona peticiones en ingles o espanol |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text del modelo base google/functiongemma-270m-it, un transformer con 268 millones de parametros. El tag `base_model:finetune:google/functiongemma-270m-it` indica que se trata de un ajuste fino supervisado sobre ese checkpoint, orientado a la generacion de llamadas a funciones (function calling) para las acciones de New BIM 5D.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La model card enlaza el codigo de entrenamiento en https://github.com/zeromouseclicks/zero-mouse-clicks/tree/main/training/new-bim-5d-assistant, pero no detalla hiperparametros ni datos en el texto disponible.

## Capacidades

- Generacion de llamadas a funciones (function calling) para las acciones de la aplicacion New BIM 5D.
- Comprension de peticiones en ingles y espanol, segun la model card.
- Integracion en flujos de automatizacion de tareas BIM 5D a traves de las acciones expuestas por la aplicacion.
- Capacidades generales de generacion de texto y razonamiento heredadas del modelo base FunctionGemma 270M, aunque no documentadas en la model card.
- No se documenta soporte de vision, audio, modo de razonamiento explicito ni agentes multi-paso.

## Casos de uso

- Automatizacion de acciones BIM 5D: el modelo traduce una peticion en lenguaje natural ("crea una tarea de presupuesto para el muro X") en la llamada a la accion correspondiente de New BIM 5D, evitando la navegacion manual por la interfaz.
- Asistente conversacional dentro de la aplicacion: al estar ajustado sobre un modelo de function calling, puede gestionar turnos cortos de peticion-respuesta para ejecutar comandos sobre el modelo BIM.
- Integracion en pipelines de automatizacion de obra: un script puede enviar peticiones en espanol o ingles al modelo y ejecutar las acciones devueltas sobre el proyecto BIM 5D.
- Prototipado rapido de asistentes de dominio: su tamano de 268 M permite iterar y desplegar en local sin infraestructura GPU dedicada, util para equipos que quieran validar el enfoque antes de escalar a modelos mayores.
- Educacion y demos de function calling: sirve como ejemplo reproducible de fine-tuning ligero de un modelo Gemma para una tarea concreta, con codigo de entrenamiento publicado.
- Despliegue en entornos con recursos limitados: al caber en CPU o en GPU de consumo, puede ejecutarse en estaciones de trabajo de obra o portatiles sin conexion a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 268 M de parametros, en fp16 rondaria 0,5-0,6 GB de pesos; en cuantizacion de 8 bits, aproximadamente 0,3 GB; en 4 bits, alrededor de 0,15-0,2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no documentadas por el autor. Al ser un modelo gemma3_text en safetensors, seria compatible con frameworks habituales para modelos Gemma (transformers, vLLM, TGI, llama.cpp/Ollama si se convierte a GGUF), aunque no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Julianpaez/new-bim-5d-gemma | 268 M | No disponible | Gemma | Hugging Face (0 descargas) |
| google/functiongemma-270m-it (modelo base) | 268 M | No disponible | Gemma | Hugging Face |
| Gemma 3 270M (modelo general) | ~270 M | No disponible en esta ficha | Gemma | Hugging Face |

El modelo se diferencia del base google/functiongemma-270m-it por el ajuste fino para las acciones de New BIM 5D; no hay datos de rendimiento que permitan comparar su calidad frente al base u otras alternativas.

## Limitaciones y advertencias

- Modelo muy especializado: su utilidad fuera del dominio New BIM 5D no esta documentada y previsiblemente sera limitada.
- Riesgo de alucinacion en la generacion de llamadas a funciones: al ser un modelo de 268 M, puede producir nombres de accion o argumentos incorrectos; conviene validar las llamadas antes de ejecutarlas.
- No hay benchmarks ni evaluaciones publicadas que respalden su calidad.
- Idiomas no declarados en los metadatos del Hub; la model card solo menciona ingles y espanol.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones largas o documentos extensos.
- Restricciones de licencia: sujeto a los Gemma Terms of Use (ai.google.dev/gemma/terms), que imponen condiciones de uso comercial y de redistribucion que deben revisarse antes de produccion.
- Repositorio sin descargas ni "likes" y creado en diciembre de 2026: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documentan cuantizaciones oficiales ni formatos GGUF; habria que generarlos a partir de los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/Julianpaez/new-bim-5d-gemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Codigo de entrenamiento: https://github.com/zeromouseclicks/zero-mouse-clicks/tree/main/training/new-bim-5d-assistant
- Aplicacion New BIM 5D: https://zeromouseclicks.com/apps/new-bim-5d/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
