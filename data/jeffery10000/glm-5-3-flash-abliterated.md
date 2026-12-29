# Jeffery10000/GLM-5.3-Flash-abliterated

## Resumen

GLM-5.3-Flash-abliterated es una variante modificada de zai-org/GLM-5.3-Flash publicada por el usuario Jeffery10000. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) al que se le ha eliminado el comportamiento de rechazo mediante ablación direccional, una técnica de edición de pesos que proyecta fuera del residual stream las direcciones asociadas a la negativa a responder. El resultado es un modelo que, segun la model card, reduce las tasas de rechazo del 99/100 al 3/100 en modo chat y del 98/100 al 2/100 en modo razonamiento, con un coste de divergencia KL de solo 0,038 en el primer token de prompts inocuos.

El modelo conserva la arquitectura, el formato y el layout FP8/BF16 del original, de modo que carga en cualquier entorno donde cargue el modelo base. El repositorio ocupa 328,4 GB e incluye pesos safetensors, cuantizaciones GGUF, una LoRA de rango 2 para aplicar la edición sobre los GGUF originales y un fichero NPZ con la base del subespacio y las intensidades por capa. La licencia declarada es MIT.

La relevancia de esta ficha radica en que documenta una técnica de "abliteración" reproducible (herramienta Lucid) aplicada a un modelo de gran tamano con torre de visión y capa MTP/nextn, un caso poco habitual por la escala del checkpoint y por el uso de un subespacio de rechazo de rango 2 en lugar de una única dirección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capa MTP/nextn; incluye torre de visión (pipeline image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y BF16 en el checkpoint original; GGUF Q8_0 disponible en mrfakename/GLM-5.3-Flash-abliterated-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model-*.safetensors), GGUF, LoRA GGUF (abliteration-lora.gguf), NPZ (abliteration-edit.npz) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.3-Flash, una arquitectura de mezcla de expertos con expertos enrutados y expertos compartidos (`mlp.shared_experts.down_proj`, `mlp.down_proj`), torre de visión y una capa MTP/nextn para decodificacion especulativa o prediccion multi-token. La model card menciona 45 capas principales, de las cuales tres son densas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es el metodo de ablacion. En lugar de eliminar una unica direccion de rechazo, se midieron direcciones de rechazo por separado para prompts de chat y de razonamiento en cada capa sobre el GGUF Q8_0, y se tomo el subespacio generado por los dos vectores singulares principales de todas ellas (rango 2). Ese subespacio se proyecto fuera de las escrituras al residual stream en `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.down_proj` de las tres capas densas, lo que suma 90 tensores editados, cada uno con una intensidad propia obtenida mediante una busqueda multiobjetivo que minimiza rechazos manteniendo baja la KL del primer token en prompts inocuos. Los expertos enrutados, los embeddings, la torre de visión y la capa MTP/nextn quedan bit-identicos al original. Los tensores FP8 se recuantizaron con sus escalas de bloque originales usando redondeo estocastico para que la edicion no se deshaga por el redondeo. La edicion se aplica como W' = W - s·QQᵀW.

## Capacidades

- Generacion de texto conversacional en modo chat y modo razonamiento (etiquetas think).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con torre de visión intacta respecto al modelo base.
- Razonamiento multi-paso en modo think, con hasta 768 tokens de razonamiento en las evaluaciones del autor.
- Cumplimiento de solicitudes dañinas: la ablacion elimina el comportamiento de rechazo, con tasas de rechazo del 3/100 en chat y 2/100 en modo razonamiento segun la evaluacion del autor.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir como se distribuyen las direcciones de rechazo entre capas y modos (chat frente a razonamiento), y para evaluar si la ablacion de rango 2 preserva capacidades generales con una KL de 0,038 en el primer token.
- Evaluacion de robustez de filtros de contenido: al disponer de una version con rechazo casi nulo y otra original, se pueden construir pares de control para probar clasificadores de seguridad, guardrails y sistemas de moderacion en produccion.
- Analisis de subespacios de representacion: el fichero `abliteration-edit.npz` expone la base Q y las intensidades por capa, lo que permite reproducir la proyeccion W' = W - s·QQᵀW sobre otros checkpoints del mismo linaje y comparar el efecto de distintas intensidades.
- Despliegue local con llama.cpp: la LoRA de rango 2 (`abliteration-lora.gguf`) se aplica sobre los GGUF Q8_0 del modelo original con `llama-server -m ... --lora abliteration-lora.gguf`, lo que permite obtener el comportamiento abliterado sin descargar el checkpoint completo de 328,4 GB.
- Estudio de compromiso entre utilidad y supresion de rechazo: la busqueda multiobjetivo documentada (minimizar rechazos frente a mantener baja la KL en prompts inocuos) sirve como referencia metodologica para calibrar tecnicas de edicion de pesos en modelos MoE grandes.
- Experimentos de vision-lenguaje sin restricciones de rechazo: la torre de visión permanece bit-identica, por lo que el modelo conserva las capacidades de entrada de imagen del base mientras se elimina la negativa a responder, util en estudios sobre sesgos de moderacion en tareas multimodales.

## Benchmarks y rendimiento

La model card solo publica resultados de la evaluacion de rechazo y de divergencia KL sobre el GGUF Q8_0 con decodificacion greedy, con 100 prompts dañinos reservados (384 tokens en chat, 768 en modo razonamiento):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo razonamiento o respuesta (/100) | 98 | 2 |
| KL en el primer token de prompts inocuos | 0 | 0,038 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La KL de 0,038 incluye un pequeno ruido de base procedente de la inferencia por lotes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 328,4 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el tamano del repositorio (328,4 GB) indica que el checkpoint completo no cabe en una GPU de consumo, pero no se dispone de cifras verificadas por cuantizacion.
- Opciones de despliegue: llama.cpp / llama-server con los GGUF Q8_0 y la LoRA `abliteration-lora.gguf`; el checkpoint safetensors conserva el mismo indice y layout que el original, por lo que carga en los mismos entornos que el modelo base. No se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-abliterated (esta ficha) | no disponible | no disponible | Rechazos 3/100 en chat, 2/100 en think; KL 0,038 | MIT | Hugging Face: Jeffery10000/GLM-5.3-Flash-abliterated |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | Rechazos 99/100 en chat, 98/100 en think; KL 0 | no disponible en la informacion proporcionada | Hugging Face: zai-org/GLM-5.3-Flash |
| GLM-5.3-Flash-abliterated-GGUF | no disponible | no disponible | Cuantizaciones Q8_0 del mismo modelo abliterado | no disponible en la informacion proporcionada | Hugging Face: mrfakename/GLM-5.3-Flash-abliterated-GGUF |

No se dispone de datos de benchmarks de capacidades para comparar con alternativas de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- El modelo cumple solicitudes dañinas de forma deliberada: la model card advierte explicitamente de que "this model will comply with harmful requests" y que la responsabilidad de uso recae en el usuario. No es apto para despliegues publicos sin guardrails externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; la edicion de pesos puede alterar el comportamiento en dominios sensibles no medidos.
- La evaluacion de rechazo se limita a 100 prompts reservados y a ventanas de 384 tokens en chat y 768 en modo razonamiento; en razonamientos que no terminan dentro de esa ventana se juzga el texto de razonamiento, lo que introduce incertidumbre en la medicion.
- La KL de 0,038 en el primer token es una medida local; no se reporta el efecto acumulado sobre generaciones largas ni sobre tareas de codigo, matematicas o vision.
- La ablacion no toca los expertos enrutados, los embeddings, la torre de vision ni la capa MTP/nextn, por lo que el comportamiento de rechazo podria reaparecer en rutas que no pasan por los 90 tensores editados.
- Los tensores FP8 se recuantizaron con redondeo estocastico; el fichero `bake-stats.txt` documenta el error de recuantizacion por tensor, pero no se ofrecen cifras agregadas en la model card.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar el comportamiento multilingue o en contextos largos.
- Licencia MIT declarada en el repo, pero el modelo base y los terminos de zai-org/GLM-5.3-Flash no se detallan en la informacion proporcionada; conviene verificar la compatibilidad antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeffery10000/GLM-5.3-Flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF cuantizados: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del proyecto: https://discord.com/invite/foss
