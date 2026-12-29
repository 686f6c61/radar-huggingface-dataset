# Dr8g0nZ/MiniMax-H3-Image-PE

## Resumen

MiniMax-H3-Image-PE es un modelo de expansion de prompts (prompt expansion, PE) desarrollado por MiniMax para alimentar su modelo de generacion de imagenes MiniMax-H3-Image. Su funcion es convertir una instruccion breve del usuario en una descripcion detallada de la imagen deseada, junto con una recomendacion de relacion de aspecto para la generacion posterior. Esta finetuneado a partir de Qwen3.8-27B y se distribuye en formato FP4.

El modelo cubre dos flujos de trabajo: expansion de prompts para text-to-image (T2I), con pesos propios, prompts de tarea y de sistema, y un cliente de ejemplo; y expansion de prompts para edicion de imagenes, que en esta version solo incluye el prompt de tarea y un ejemplo de ensamblado de mensajes para un modelo vision-lenguaje a eleccion del usuario, ya que esa parte sigue en desarrollo.

Su relevancia radica en que la calidad de los modelos de difusion depende criticamente de la calidad del prompt: un modelo especializado en expansion permite estandarizar y enriquecer las instrucciones del usuario de forma controlada, con salida JSON restringida por gramatica y un parser de razonamiento dedicado. El repositorio ocupa 17,9 GB y esta orientado a despliegue con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | No disponible (recuento sin verificar; no se infiere tamano de pesos) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 (checkpoint publicado); tags adicionales: 8-bit, modelopt |
| Idiomas soportados | Ingles (en) |
| Licencia | MiniMax-H3-Image Community License Agreement (licencia `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un modelo de lenguaje de la familia Qwen3, y se ha finetuneado especificamente para la tarea de expansion de prompts orientada a generacion de imagenes. El checkpoint se publica en precision FP4, lo que reduce el espacio en disco y la memoria necesaria para servirlo, y se sirve mediante SGLang con configuracion FP4 leida directamente del checkpoint.

El pipeline de inferencia recomendado combina tres componentes: un parser de razonamiento (`qwen3`) que separa el razonamiento interno de la respuesta final, un backend de gramatica XGrammar que restringe la salida al esquema JSON esperado, y un prompt de tarea concreto (`prompt/t2i/task_prompt.txt`) que se rellena con la consulta del usuario mediante `.format(user_query)`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Expansion de prompts para text-to-image: transforma una instruccion corta en una descripcion detallada de la imagen objetivo.
- Recomendacion de relacion de aspecto: la salida incluye una sugerencia de aspect ratio para la generacion posterior.
- Salida estructurada en JSON: el uso de XGrammar con `--constrained-json-disable-any-whitespace` garantiza que la respuesta cumpla el esquema.
- Separacion de razonamiento y respuesta final mediante el parser `qwen3`.
- Soporte para flujo de edicion de imagenes: en esta version solo se libera el prompt de tarea y el ejemplo de ensamblado de mensajes; el modelo de vision-lenguaje debe aportarlo el usuario.
- Capacidad conversacional y de generacion de texto heredada del modelo base.
- No se documentan capacidades de tool calling, agentes multi-paso, vision nativa ni audio en la informacion disponible.

## Casos de uso

- Generacion de imagenes en produccion: el modelo actua como capa previa al generador MiniMax-H3-Image, enriqueciendo automaticamente los prompts de usuario antes de enviarlos a la API de text-to-image, lo que reduce la variabilidad de resultados.
- Plataformas de creacion visual para no expertos: los usuarios escriben instrucciones breves y el modelo las convierte en descripciones tecnicamente ricas, con relacion de aspecto recomendada, sin que el usuario tenga que conocer vocabulario de prompting.
- Integracion via API gestionada: MiniMax ofrece endpoints de text-to-image, edicion y prompt expansion en `platform.minimax.io` y `platform.minimaxi.cn`, lo que permite usar el flujo completo sin desplegar el modelo.
- Servicio self-hosted con SGLang: despliegue con `sglang serve` y salida JSON restringida por gramatica, adecuado para pipelines que requieren control estricto del formato de respuesta.
- Edicion de imagenes asistida: usando el prompt de tarea de edicion y un modelo vision-lenguaje externo, el flujo genera instrucciones de edicion detalladas a partir de imagenes de referencia (funcionalidad en desarrollo).
- Estandarizacion de prompts en equipos de diseno: el prompt de sistema y el de tarea fijos permiten que todas las solicitudes pasen por el mismo proceso de expansion, facilitando la reproducibilidad y el control de calidad.
- Evaluacion comparativa de generadores: al fijar el proceso de expansion, se pueden comparar distintos modelos de difusion bajo condiciones de prompt homogeneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 17,9 GB en disco, con pesos en FP4.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de pesos no debe inferirse del recuento de parametros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang (recomendado, `sglang>=0.5.23` con `xgrammar>=0.2.7`); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-PE | No disponible | No disponible | No disponible | MiniMax-H3-Image Community License | Hugging Face y API |
| MiniMax-H3-Image | No disponible | No disponible | No disponible | MiniMax-H3-Image Community License | Hugging Face y API |
| Qwen3.8-27B (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas especificas de expansion de prompts.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- La expansion de prompts para edicion de imagenes esta en desarrollo: solo se publica el prompt de tarea, no los pesos del modelo de vision-lenguaje.
- Riesgo de alucinacion inherente a los modelos de lenguaje: la descripcion expandida puede anadir detalles no solicitados por el usuario.
- La licencia es la MiniMax-H3-Image Community License Agreement, no una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.
- Dependencia de un stack concreto: SGLang y XGrammar son necesarios para el flujo recomendado con salida JSON restringida.
- El modelo esta disenado para un proposito muy especifico (expansion de prompts); no es un modelo generalista.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dr8g0nZ/MiniMax-H3-Image-PE
- Repositorio oficial del modelo en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE
- Modelo de generacion asociado: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GitHub: https://github.com/MiniMax-AI/MiniMax-H3
- Plataforma API global: https://platform.minimax.io
- Plataforma API China: https://platform.minimaxi.cn
- Documentacion de text-to-image: https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Documentacion de edicion de imagenes: https://platform.minimax.io/docs/api-reference/image-generation-h3-edits
- Documentacion de prompt expansion: https://platform.minimax.io/docs/api-reference/image-generation-h3-context-ir
- Hailuo AI: https://hailuoai.video
- Web de MiniMax: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/dbMxutw7tP
