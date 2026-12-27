# AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-direct-v2

## Resumen

AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-direct-v2 es un ajuste bilingue urdu-ingles del modelo base Qwen/Qwen2.5-0.5B, desarrollado por el usuario AhmedIbrahim491 como proyecto de fin de semestre universitario. Resuelve un nicho concreto: disponer de un modelo conversacional compacto que responda con fluidez tanto en urdu (escritura arabica `urd_Arab`) como en ingles, siguiendo un formato de chat ChatML estandar.

La variante "direct-v2" se caracteriza por prescindir del preentrenamiento continuo (CPT) en esta iteracion y aplicar un SFT con LoRA sobre los modulos `embed_tokens` y `lm_head`, corrigiendo el token de fin de secuencia (EOS) y evitando truncamientos en la ventana de entrenamiento (0/60 truncaciones). Con 494 millones de parametros, esta pensado para despliegue en entornos con recursos muy limitados.

Su relevancia radica en la escasez de modelos conversacionales bilingues urdu-ingles de tamano sub-1B con licencia Apache 2.0, lo que facilita su uso en investigacion, prototipado y despliegue en CPU o GPUs de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-0.5B: 32.768 tokens segun especificaciones del modelo base, no confirmado para el ajuste) |
| Tipos de cuantizacion | no disponible explicitamente; los pesos en safetensors permiten cuantizacion posterior a GGUF/INT8/INT4 mediante herramientas externas |
| Idiomas soportados | ur (urdu), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar de la familia Qwen2. La variante "direct-v2" se entrena en dos fases segun la model card: primero un preentrenamiento continuo (CPT) sobre texto en urdu limpio y deduplicado (corpus propio de la Assignment-1 + FineWeb-2 `urd_Arab` + Wikipedia en urdu) mezclado con un buffer de replay en ingles (FineWeb-Edu + Wikipedia) para mitigar el olvido catastrofico; despues un ajuste supervisado (SFT) con plantilla ChatML sobre una mezcla bilingue de instrucciones, calculando la perdida solo sobre los turnos del asistente.

La etiqueta "direct" indica que esta version concreta omite el CPT en la iteracion final (segun el README: "no CPT, EOS-fixed LoRA SFT with modules_to_save=[embed_tokens, lm_head], 0/60 truncation"), es decir, aplica SFT con LoRA incluyendo los modulos de embedding y proyeccion de salida dentro de los parametros entrenables, con el token EOS corregido y sin truncamientos en los ejemplos. Los datasets de instrucciones citados son large-traversaal/urdu-instruct, CohereLabs/aya_dataset y yahma/alpaca-cleaned. No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Respuesta en el mismo idioma que la pregunta del usuario (instruccion de sistema explicita en el ejemplo de uso).
- Traduccion entre urdu e ingles cuando el usuario la solicita.
- Razonamiento basico de conversacion multi-turno mediante plantilla ChatML.
- Soporte de system prompt para definir el comportamiento del asistente.
- Ejecucion en entornos de bajos recursos gracias a sus 494M de parametros.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de asistentes conversacionales en urdu para aplicaciones educativas o de atencion ciudadana en entornos con pocos recursos, aprovechando su tamano reducido y su soporte de ChatML.
- Traduccion basica urdu-ingles en pipelines internos donde no se requiera calidad de produccion, usando el system prompt para forzar el idioma de salida.
- Investigacion academica sobre ajuste fino bilingue: sirve como linea base reproducible para comparar estrategias de CPT + SFT, LoRA y correccion de EOS en idiomas de bajos recursos.
- Evaluacion de forgetting catastrofico: al emplear un buffer de replay en ingles durante el CPT, es util para estudiar como preserva el ingles un modelo ajustado en urdu.
- Despliegue en CPU o GPU de gama de entrada (por ejemplo, portatiles o Raspberry Pi con cuantizacion) para demos interactivas de chat bilingue.
- Generacion de contenido breve en urdu (resumenes, respuestas a preguntas frecuentes) en aplicaciones de bajo coste donde no hay alternativa comercial con licencia permisiva.
- Fine-tuning adicional como punto de partida para tareas especificas en urdu (clasificacion, extraccion) dada su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1 GB para los pesos (494M x 2 bytes), mas overhead de activaciones segun longitud de contexto; manejable en cualquier GPU con 2 GB o mas.
- VRAM estimada con cuantizacion INT8: ~500 MB; con INT4/GGUF Q4: ~300-400 MB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3050, RTX 4090) o incluso CPU con suficiente RAM; tambien A100/H100 para lotes grandes, aunque el modelo esta sobredimensionado para ellas.
- Cabe en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (soportado oficialmente, tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama tras conversion a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-en-chat-direct-v2 | 494M | no disponible (base Qwen2.5: 32K) | ur, en | Apache 2.0 | Ajuste bilingue comunitario, sin benchmarks publicados |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache 2.0 | Modelo base oficial; cobertura de urdu limitada frente al ajuste |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | multilingue | Apache 2.0 | Version instruct oficial; sin enfoque especifico en urdu |
| Modelos urdu ligeros de la comunidad | no disponible | no disponible | ur, en | variable | No se dispone de datos comparables verificados |

## Limitaciones y advertencias

- Con 0.5B de parametros, los errores factuales y las alucinaciones son frecuentes, especialmente en urdu (advertencia explicita de la model card).
- No ha recibido ajuste de seguridad (no safety-tuned); puede generar contenido inapropiado o sesgado.
- El tokenizador de Qwen consume aproximadamente 3 tokens por palabra en urdu frente a ~1.1 en ingles, lo que reduce de forma efectiva la ventana de contexto disponible para urdu.
- El modelo esta orientado a un proyecto academico; no se han publicado evaluaciones cuantitativas (benchmarks) que respalden su calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- No se documentan capacidades de tool calling ni agentes, por lo que no deberia asumirse su uso en pipelines que dependan de ellas.
- La model card indica que esta version concreta es "direct" (sin CPT en la iteracion), por lo que la calidad en urdu puede ser inferior a la de una version con CPT completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-direct-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
