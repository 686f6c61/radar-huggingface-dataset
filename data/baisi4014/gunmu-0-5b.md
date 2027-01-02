# BaiSi4014/Gunmu-0.5B

## Resumen

Gunmu-0.5B (滚木 · Gunmu-0.5B) es un modelo de generacion de texto en chino obtenido mediante fine-tuning con LoRA de Qwen/Qwen2.5-0.5B-Instruct. Lo publica el usuario BaiSi4014 en Hugging Face y su proposito es conversacional y de humor: el modelo tiende a responder con excusas ingeniosas para admitir que no sabe algo, a veces con referencias humoristicas a pagar una suscripcion o un "membrecia". Esta orientado a pruebas locales, programas de conversacion y experimentos de fine-tuning de modelos pequenos.

El modelo parte de la arquitectura Qwen2 y conserva el tamano del底座: 494.032.768 parametros distribuidos en 24 capas con dimension oculta de 896. El contexto configurado en el archivo de configuracion es de 32.768 tokens, aunque el autor no ha evaluado el comportamiento en contextos largos. Se distribuye en formato safetensors (FP32, aproximadamente 1,99 GB) y en GGUF F16 (994 MB), ademas de un adaptador LoRA de 35,2 MB.

Resulta relevante como ejemplo de micro-fine-tuning de un modelo de 0,5B para un nicho muy concreto (humor y respuestas evasivas en chino) y como banco de pruebas para experimentos de cuantizacion, despliegue local con llama.cpp y evaluacion de problemas conocidos de modelos pequenos, como la repeticion de enlaces o la deriva en tareas de calculo. No incluye datos de entrenamiento ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens segun configuracion; comportamiento real no evaluado |
| Tipos de cuantizacion | FP32 (safetensors), GGUF F16; adaptador LoRA en BF16/FP16 segun el repositorio |
| Idiomas soportados | Chino (zh); el autor no declara otros idiomas |
| Licencia | No disponible para la parte fine-tuned; el texto LICENSE del repositorio corresponde a Apache License 2.0 del底座 |
| Formato de pesos | safetensors (raiz del repositorio), GGUF (carpeta GGUF), adaptador LoRA (carpeta LoRA, r=16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con 24 capas, dimension oculta 896 y 494.032.768 parametros en total. El autor indica que el modelo fue obtenido mediante fine-tuning con LoRA sobre el底座 oficial de Qwen, con r=16, alpha=32 y dropout=0,05, lo que anade 8.798.208 parametros al adaptador. El repositorio incluye tanto los pesos completos fusionados (raiz y GGUF) como el adaptador LoRA por separado; no deben cargarse ambos a la vez.

No se han publicado datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, el numero de pasos ni si se empleo RLHF o DPO. Tampoco hay resultados de evaluacion formales. La model card solo documenta ejemplos cualitativos generados con llama.cpp b7824 y F16 GGUF, con temperatura 0,85, top_k 20, top_p 0,8, repeat penalty 1,1 y semilla 233.

## Capacidades

- Generacion de texto conversacional en chino con un tono humoristico y autoreferencial.
- Respuestas evasivas y excusas creativas cuando el modelo no sabe resolver una tarea ("no he aprendido eso", "esto esta fuera del temario").
- Plantillas de chat compatibles con el formato Qwen2 (el ejemplo del autor usa `apply_chat_template`).
- Capacidad de recibir una instruccion de sistema que define el personaje, segun los ejemplos proporcionados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Multilingue limitado al chino; no hay evidencia de rendimiento en castellano u otros idiomas.

## Casos de uso

- Chat local de pruebas: cargar el GGUF F16 con llama.cpp o el modelo en FP32 con Transformers para conversar en un portatil sin GPU. Es adecuado por su tamano de 0,5B y sus 994 MB en GGUF.
- Programas de entrevistas humoristicas: el modelo esta entrenado con ejemplos de preguntas de entrevista y respuestas evasivas, por lo que encaja en contenido de entretenimiento o sketch.
- Chatbots de personaje en juegos o demos: el system prompt define el rol y el modelo produce respuestas breves y coherentes con el tono, siempre en chino.
- Banco de pruebas para fine-tuning de modelos pequenos: el repositorio incluye LoRA separado, lo que permite estudiar el efecto del adaptador sobre el底座 sin modificar los pesos originales.
- Experimentos de despliegue y cuantizacion: la comparacion entre FP32 (1,99 GB) y GGUF F16 (994 MB) permite medir diferencias de calidad y latencia en un mismo modelo.
- Evaluacion de fenomenos patologicos en LLM pequenos: la model card documenta un sesgo conocido hacia incluir enlaces de videos (Bilibili) al final de las respuestas, util como caso de estudio de repeticion y alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo ofrece ejemplos cualitativos de conversacion generados con llama.cpp b7824 y F16 GGUF bajo parametros de muestreo concretos (temperatura 0,85, top_k 20, top_p 0,8, repeat penalty 1,1, semilla 233). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en FP32 para los pesos (1,99 GB de archivo), mas memoria para contexto y activaciones; aproximadamente 1 GB para el GGUF F16, mas KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el GGUF F16 (RTX 3050, GTX 1660, integradas modernas). En FP32 se recomienda al menos 4-6 GB para dejar margen a contexto y computo.
- Cabe en consumer GPU: si, incluso en GPU de gama baja y en portatiles con GPU integrada, usando el GGUF o cuantizaciones de llama.cpp.
- Opciones de despliegue: llama.cpp (el autor usa llama.cpp b7824 con llama-cli), Transformers en CPU o GPU, y el adaptador LoRA con PEFT. No hay documentacion sobre vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el modelo se probo en CPU con FP32 y en llama.cpp con F16; no aporta tiempos ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gunmu-0.5B (este) | 494.032.768 | 32.768 en configuracion (no evaluado) | No disponible para la parte fine-tuned; LICENSE del repositorio = Apache License 2.0 del底座 | Hugging Face, safetensors, GGUF, LoRA |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 | Apache License 2.0 | Hugging Face, oficial |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | Apache License 2.0 | Hugging Face, oficial |
| Modelos de humor en chino de ~0,5B | no disponible | no disponible | no disponible | no disponible |

Alternativas en la misma categoria (modelos conversacionales de 0,5B en chino con fine-tuning de humor) no han podido identificarse en la informacion proporcionada. La comparacion mas directa es con el底座 Qwen2.5-0.5B-Instruct, que comparte arquitectura y tamano pero no el comportamiento conversacional humoristico.

## Limitaciones y advertencias

- Licencia de la parte fine-tuned no declarada: el repositorio incluye el LICENSE de Apache 2.0 del底座, pero el autor no especifica bajo que condiciones se autoriza el uso del modelo ajustado. Conviene tratar el uso comercial como no restringido hasta confirmacion del autor.
- Idioma unico: solo chino. No hay evidencia de rendimiento en castellano u otros idiomas.
- Alucinacion elevada: el autor advierte de que el modelo puede responder de forma inutil en tareas de aritmetica o hechos, incluso con preguntas simples como 1+1.
- Repeticion patologica: la model card documenta que las respuestas suelen terminar con enlaces de la plataforma Bilibili, a menudo repetidos o variados, sin que el modelo haya realizado ninguna busqueda web. En aplicaciones de produccion hay que evitar que esos enlaces se abran automaticamente o se traten como contenido verificado.
- Contenido humoristico sobre pagos: las menciones a recargar creditos o hacerse miembro son bromas generadas por el modelo, no peticiones reales.
- Contexto largo no evaluado: aunque la configuracion admite 32.768 tokens, no hay pruebas de coherencia o calidad en ventanas largas.
- Sin datos de entrenamiento ni evaluacion: no se conocen el dataset, el numero de pasos, las revisiones del底座 usadas ni resultados formales de calidad.
- Carga de LoRA y pesos completos: el autor advierte de que no deben cargarse simultaneamente el adaptador LoRA y los pesos completos, ya que la doble aplicacion altera el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BaiSi4014/Gunmu-0.5B
- GGUF F16: https://huggingface.co/BaiSi4014/Gunmu-0.5B/resolve/main/GGUF/Gunmu-0.5B-F16.gguf
- Adaptador LoRA: https://huggingface.co/BaiSi4014/Gunmu-0.5B/tree/main/LoRA
- LICENSE (Apache License 2.0 del底座): https://huggingface.co/BaiSi4014/Gunmu-0.5B/blob/main/LICENSE
- Modelo底座 Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del底座: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
