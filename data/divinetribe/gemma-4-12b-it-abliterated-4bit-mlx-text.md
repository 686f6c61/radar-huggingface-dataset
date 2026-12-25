# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` es una conversion a 4 bits en formato MLX del modelo Gemma 4 12B IT, previamente sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) por el usuario OpenYourMind. Lo publica divinetribe, un autor que mantiene una coleccion de modelos "abliterated" adaptados a Apple Silicon, y esta pensado para ejecutarse en Macs con `mlx-lm`.

Su rasgo diferencial es tecnico: el checkpoint original de Google se distribuye con `model_type: gemma4_unified` (texto, vision y audio en un unico fichero), pero la version de `mlx-lm` disponible en PyPI (0.31.3) no incluye loader para ese tipo y falla con el error `Model type gemma4_unified not supported`. Esta build elimina las torres multimodal (`vision_embedder`, `embed_vision`, `embed_audio`, etc.) y reetiqueta el modelo como `gemma4`, de modo que carga directamente con `mlx_lm` sin parches.

El modelo resultante es solo texto, conserva los pesos abliterated en 4 bits byte a byte y ocupa aproximadamente 11 GB en el repositorio (en torno a 7 GB de pesos segun la model card). Con 12 000 millones de parametros, esta orientado a inferencia local en macOS sobre chips de la serie M de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), torre de texto unicamente; el checkpoint base es multimodal del tipo `gemma4_unified` antes de eliminar vision y audio |
| Parametros totales | 12B (segun el identificador del modelo y la model card; recuento no verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos cuantizados en formato MLX); no se ofrecen otras variantes en este repositorio |
| Idiomas soportados | Ingles (`en`) segun los metadatos del repositorio |
| Licencia | Gemma (`license: gemma`) |
| Formato de pesos | Safetensors con cuantizacion MLX; libreria `mlx`, ejecutable con `mlx-lm` |

## Arquitectura y entrenamiento

El modelo es una derivacion de `google/gemma-4-12B-it`, un transformer de 12 000 millones de parametros perteneciente a la familia Gemma 4. Segun la model card, el checkpoint original de Google se empaqueta con `model_type: gemma4_unified` e integra torres de vision y audio junto a la torre de lenguaje, a diferencia del Gemma 4 de 31B, que se distribuye como `gemma4` convencional. Sobre esa base, OpenYourMind aplico un proceso de abliteration para reducir los mecanismos de rechazo del modelo afinado por instrucciones, generando `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`.

La aportacion de divinetribe no es de entrenamiento sino de empaquetado: parte de una conversion previa a 4 bits en MLX, elimina todos los tensores de las torres `vision_embedder`, `embed_vision`, `embed_audio` y similares, conserva solo los tensores `language_model.*` y cambia el campo `model_type` a `gemma4` para que el loader estandar de `mlx-lm` la acepte. Segun el autor, los pesos cuantizados no se recuantizan: se preservan byte a byte. No hay informacion disponible sobre el volumen de tokens empleado en el entrenamiento original, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas de decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional en ingles en formato instruct (IT), con ajuste por instrucciones heredado de `gemma-4-12B-it`.
- Razonamiento y respuesta a preguntas de proposito general; el modelo base del que deriva tiene 12B parametros, lo que sitúa su capacidad en la gama media-alta para modelos locales.
- Generacion de codigo y contenido tecnico, aunque no se publican resultados de evaluacion especificos.
- Comportamiento "uncensored" derivado de la abliteration: el autor indica que se han moderado las direcciones de rechazo, de modo que el modelo atiende solicitudes que el Gemma original rechazaria con mayor frecuencia.
- Ejecucion local en Apple Silicon mediante `mlx-lm` o servidores MLX compatibles con la API de Anthropic.
- No dispone de vision ni audio: funcionamiento exclusivamente de texto tras el recorte de torres.
- No se documenta soporte de tool calling, function calling, modo pensamiento ni capacidades de agente.

## Casos de uso

- Asistente conversacional local en un Mac: el modelo se carga con `mlx_lm.load` y responde con 4 bits y aproximadamente 7 GB de pesos, adecuado para prototipos y uso personal sin conexion.
- Agente de codigo local con Claude Code Local: el autor integra el modelo en `nicedreamzapp/claude-code-local`, un servidor compatible con la API de Anthropic que ejecuta Claude Code en local sobre Apple Silicon; este repositorio figura como uno de los modelos soportados.
- Evaluacion comparativa de modelos locales: al cargar en la version publica de `mlx-lm` sin parches, sirve para probar Gemma 4 12B abliterated en pipelines de evaluacion ya existentes.
- Analisis de texto y generacion de contenido sin restricciones: util en investigacion sobre alineacion y moderacion, donde interesa comparar la salida del modelo abliterated con la del Gemma original.
- Generacion de documentacion tecnica y borradores en ingles dentro de un flujo de trabajo local, sin enviar datos a la nube.
- Transcripcion conceptual de tareas de programacion y preguntas de conocimiento general en entornos de desarrollo con hardware Apple, aprovechando la integracion con `mlx-lm` y servidores MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones para esta build ni para el modelo base abliterated. El autor menciona un "Agent-12 local agent leaderboard" con tareas de agente evaluadas por el sistema de ficheros, pero no se aportan resultados concretos en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: aproximadamente 7 GB de pesos en 4 bits segun la model card; el repositorio ocupa 11,0 GB en disco, por lo que conviene reservar ese espacio para la descarga y algo mas para el KV cache.
- Hardware recomendado: Apple Silicon con memoria unificada. La model card indica que se ejecuta "comodamente en un Mac de 32 GB" y menciona un minimo practico de 24 GB de Mac.
- Cabe en GPU de consumo: si, en Macs de la serie M con 24 GB o mas de memoria unificada; no es un formato ejecutable en GPU NVIDIA sin reconversion, ya que los pesos estan en formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria Python), servidores MLX, y el servidor MLX-native compatible con la API de Anthropic del proyecto Claude Code Local. No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` | 12B | no disponible | MLX 4 bits, solo texto | Gemma | Hugging Face, `mlx-lm` |
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` | 12B | no disponible | MLX 4 bits, versión previa con torres | Gemma | Hugging Face (predecesor del anterior) |
| `OpenYourMind/gemma-4-12B-it-abliterated-uncensored` | 12B | no disponible | Safetensors sin cuantizar (modelo base) | Gemma | Hugging Face |
| `google/gemma-4-12B-it` | 12B | no disponible | Safetensors, `gemma4_unified` (texto+vision+audio) | Gemma | Hugging Face |
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` | 31B | no disponible | MLX 4 bits | Gemma | Hugging Face |

La diferencia clave frente al resto es el empaquetado: la build de este repositorio esta recortada a texto y reetiquetada para cargar en `mlx-lm` 0.31.3, mientras que el checkpoint de Google y el de OpenYourMind no son directamente ejecutables con esa version. El autor advierte de que, si se incorpora el arreglo de #1349 a una release de `mlx-lm`, la ventaja de este repositorio se reducira a la abliteration.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad en tareas que dependen del filtrado de seguridad y aumentar la probabilidad de generar contenido inapropiado, peligroso o ilegal. No se han publicado evaluaciones que cuantifiquen ese efecto.
- Riesgo de alucinacion estandar de los modelos de 12B locales, sin datos especificos de esta build.
- Solo ingles: los metadatos indican `en` como unico idioma; no hay constancia de soporte multilingue, aunque la familia Gemma suele serlo.
- Sin vision ni audio: las torres multimodales del original han sido eliminadas deliberadamente; si se necesita capacidad multimodal, hay que usar otro checkpoint.
- La longitud de contexto no se indica en la model card; cualquier aplicacion que requiera ventanas largas debe verificarla experimentalmente.
- La licencia `gemma` impone condiciones de uso adicionales a la licencia Apache o MIT tipica: conviene revisar el texto de la licencia Gemma antes de usarlo en produccion o de forma comercial.
- Los pesos estan en formato MLX y no son portables a otros backends sin reconversion; no funciona con Ollama, llama.cpp, vLLM ni TGI tal cual.
- La version actual de `mlx-lm` en PyPI no carga el `gemma4_unified` original, por lo que este repositorio depende de un parche manual del loader; conviene revisar si futuras versiones de la libreria cambian la compatibilidad.
- El recuento de parametros no esta verificado y el autor no publica metricas de rendimiento ni de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Repositorio sobre el que se construye: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Gemma 4 31B abliterated en MLX: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Pull request de mlx-lm para soporte `gemma4_unified`: https://github.com/ml-explore/mlx-lm/pull/1349
- Patrocinio en GitHub: https://github.com/sponsors/nicedreamzapp
