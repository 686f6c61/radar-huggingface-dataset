# Danyal-Yousafzai/Qwen2.5-Coder-1.5B-Instruct-MegaBit-LoRA

## Resumen

MegaBit-Coder-1.5B es un adaptador LoRA de 73,9 MB entrenado por Danyal-Yousafzai sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct (arquitectura transformer de 1.500 millones de parametros). Su objetivo no es mejorar la capacidad de generacion de codigo del modelo base, sino ensenar a un modelo pequeno de codigo a comportarse como un agente de programacion fiable: emitir llamadas a herramientas en el formato exacto de etiquetas tool_call, inspeccionar el codigo antes de editarlo, recuperarse de errores y conservar intactas las habilidades de Python del modelo original.

La relevancia tecnica del proyecto reside en el diagnostico que documenta: en el checkpoint base, los tokens `<tool_call>` (id 151657) y `</tool_call>` (id 151658) tienen vectores de embedding practicamente identicos (similitud coseno 1.000000, solo 26 de 1.536 dimensiones difieren), por lo que un LoRA estandar que congela la tabla de embeddings nunca consigue que el modelo emita etiquetas tool_call validas. El autor desbloquea unicamente esas dos filas de la matriz de embeddings y las entrena junto al adaptador, lo que eleva la tasa de llamadas a herramientas validas del 4,7% al 33,7% y la recuperacion tras error del 0% al 50,7%.

El modelo esta publicado como adaptador PEFT en formato safetensors, con licencia Apache 2.0, entrenado exclusivamente en ingles sobre trayectorias de agentes y datos de instrucciones de Python. Es un experimento de investigacion con 0 descargas, orientado a entornos de agentes de codigo con ventanas de contexto muy reducidas y presupuesto de hardware minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal sobre Qwen2.5-Coder-1.5B-Instruct; adaptador LoRA (PEFT) con desbloqueo selectivo de dos filas de embedding |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de 73,9 MB (rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (adapter safetensors en FP); al ser PEFT, admite cuantizacion del base al fusionar o cargar el base en GGUF/AWQ/etc., pero no se documenta |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, lr=4e-5, weight decay 0.0) acoplado al transformer causal Qwen2.5-Coder-1.5B-Instruct. La innovacion principal es el desbloqueo selectivo de dos filas de la tabla de embeddings (`trainable_token_indices=[151657, 151658]`, lr=5e-4, wd=0.0), correspondientes a las etiquetas tool_call de apertura y cierre. El modelo base tiene `tie_word_embeddings=True`, y sus dos vectores de etiqueta presentaban similitud coseno 1.000000 con norma 0.3906, inferior a la de `<|im_start|>` (0.4099). Tras el entrenamiento, la similitud bajo a 0.817055 y las normas crecieron a 0.4546 y 0.4558.

El dataset de entrenamiento combina el 82,31% de trayectorias del conjunto Sumama-Jameel/megabit-trajectories (132.831 tokens) con un 17,69% de replay de capacidades previas (28.543 tokens: 26.659 de codigo Python, 1.160 de respuestas directas sin herramientas y 724 de respuestas directas con herramientas definidas), de forma que el modelo no olvide el uso normal del lenguaje ni la programacion. Se anadio tambien el dataset iamtarun/python_code_instructions_18k_alpaca, segun los metadatos del repo. El formato de prompt se alineo exactamente con el de evaluacion: definiciones completas de herramientas (`fixtures_tools`) pasadas a `apply_chat_template`, normalizacion `todo_read` -> `todoread` y mascara de perdida solo en turnos del asistente. El entrenamiento completo levo unos 91 minutos en una Tesla T4 gratuita de Kaggle, y la perdida de validacion bajo de 1.8237 a 0.7332. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de codigo Python funcional: mantiene 18/20 (90%) en tareas de Python con pruebas unitarias, igual que el modelo base.
- Llamada a herramientas (tool calling) en formato estricto: emite tags tool_call correctos para `read`, `glob`, `grep`, `edit`, `write`, `bash`, `todo_write` y `todoread`; pasa de 8/172 (4,7%) a 58/172 (33,7%) en el benchmark oficial `toolcall`.
- Recuperacion tras error: lee salidas fallidas y tracebacks y genera llamadas de seguimiento validas; pasa de 0/75 (0%) a 38/75 (50,7%) en `recovery` y de 0/24 a 19/24 (79,2%) en recuperacion de conjunto retenido.
- Comportamiento de agente de codigo: deseos de inspeccionar el fichero antes de editarlo, de 0/6 a 6/6 (100%) en tareas de planificacion retenidas.
- Respuesta directa sin herramientas: 32/40 (80%) en el test `notool`, con 0 falsas llamadas a herramientas.
- Formatos e instrucciones basicas: 25/30 (83,3%) en el test `instruct`, sin variacion respecto al base.
- Idioma: solo ingles.

## Casos de uso

- Agentes de codigo en entornos con recursos minimos: el adaptador sobre el base de 1,5B permite integrar un agente que llama a `read`, `grep` y `edit` en un pipeline de programacion automatizada con muy baja memoria, adecuado para servidores sin GPU dedicada o con GPUs consumer.
- Correccion automatica de errores en bucles de CI: en el paso de fallo de una build, el modelo puede recibir el traceback y emitir una llamada `edit` o `bash` valida para aplicar el cambio; la tasa del 50,7% en `recovery` es util para sistemas con verificacion humana posterior.
- Generacion y edicion de codigo Python en IDE o asistente local: con 90% en pruebas unitarias de Python y 80% en respuestas sin herramientas, sirve como un asistente autocompletado de bajo coste que no requiere conexion externa.
- Evaluacion de agentes y conjuntos de datos sinteticos: el modelo puede usarse como generador de trayectorias de agente en formato tool_call para crear datos de entrenamiento o pruebas de otros frameworks, dado que el formato de salida es estricto y consistente con el benchmark `mbft`.
- Prototipado de agentes de exploracion de repositorios: su comportamiento de leer o buscar antes de editar (100% en tareas de planificacion) lo hace util en tareas de localizacion de ficheros y diff minimos en repositorios pequenos.
- Investigacion sobre fallos de embeddings atados: el metodo de desbloqueo de filas de embedding documentado es reproducible en otros modelos con `tie_word_embeddings=True`, y la ficha en si sirve como referencia para experimentos de LoRA con tokens de control.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa base frente a adaptador, protocolo `mbft` commit `a7c8abde`):

| Prueba | Metrica | Base | MegaBit-Coder-1.5B | Cambio |
|---|---|---|---|---|
| Official `toolcall` (estricto) | herramienta y argumentos validos en tags tool_call | 8/172 (4,7%) | 58/172 (33,7%) | +29,0 pts |
| Official `recovery` (estricto) | correccion de llamada fallida | 0/75 (0,0%) | 38/75 (50,7%) | +50,7 pts |
| Official `instruct` (guarda) | reglas de formato | 25/30 (83,3%) | 25/30 (83,3%) | +0,0 pts |
| Official `notool` (guarda) | respuesta directa sin herramientas | 36/40 (90,0%) | 32/40 (80,0%) | -10,0 pts |
| Python coding (20 pruebas unitarias) | pass@1 | 18/20 (90,0%) | 18/20 (90,0%) | +0,0 pts |
| Held-out recovery (estricto) | tool_call valido tras error no visto | 0/24 (0,0%) | 19/24 (79,2%) | +79,2 pts |
| Held-out recovery (no repetido) | accion distinta tras error | 17/24 (70,8%) | 18/24 (75,0%) | +4,2 pts |
| Planning (inspeccionar primero) | lee o busca antes de editar | 0/6 (0,0%) | 6/6 (100,0%) | +100,0 pts |
| Held-out perplexity (menor es mejor) | confianza en trayectorias no vistas | 18,54 | 1,59 | -16,95 |

Llamadas tool_call validas emitidas: `toolcall` de 0 a 71; `recovery` de 0 a 48. El veredicto de `mbft.cli compare` es `comparable`. Sobre la caida de 10 puntos en `notool`, la model card indica 0/40 falsas llamadas a herramientas y que 3 de las 4 fallos fueron numeros correctos que no superaron la coincidencia exacta de palabras en ingles.

## Requisitos de hardware

- VRAM estimada en inferencia: el adaptador pesa 73,9 MB; el base de 1,5B en FP16 ocupa aproximadamente 3 GB de pesos (mas KV cache). No se han publicado mediciones exactas de VRAM para esta combinacion, por lo que los valores son estimaciones segun el tamano del base.
- GPU recomendadas: prueba de entrenamiento realizada en una Tesla T4 de 16 GB (91 minutos), suficiente tambien para inferencia. Cualquier GPU consumer con 6-8 GB como una RTX 3060 o superior es aceptable; en CUDA moderno de NVIDIA la carga sera inmediata.
- Cabe en GPU consumer: si, con precision bfloat16/FP16 en GPUs de al menos 4-6 GB, o cuantizado (4 bits) en configuraciones de menor memoria; no se documenta una configuracion concreta.
- Opciones de despliegue: PEFT + Transformers (libreria indicada por el autor), y al ser un adaptador sobre Qwen2.5-Coder-1.5B-Instruct se puede fusionar con el base y servir con vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; la model card no detalla que combinacion se ha probado.
- Latencia y throughput: no se publican datos de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaBit-Coder-1.5B (este adaptador) | 1,5B + LoRA 73,9 MB | no disponible | 33,7% estricto en `mbft` `toolcall`; 50,7% `recovery` | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 4,7% estricto en `mbft` `toolcall`; 0% `recovery` | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos de codigo de 1,5B sin adaptador tipo agent skill (p. ej. DeepSeek-Coder-1.3B-Instruct) | ~1,3B | no disponible | no disponible | MIT o comunitaria segun version | Hugging Face |

No se dispone de datos comparativos de otros modelos en el mismo benchmark `mbft`, por lo que la comparacion numerica se limita al base frente al adaptador.

## Limitaciones y advertencias

- Solo esta entrenado en ingles y para un conjunto cerrado de ocho herramientas (`read`, `glob`, `grep`, `edit`, `write`, `bash`, `todo_write`, `todoread`); los nombres y argumentos fuera de ese esquema no estan cubiertos.
- La tasa de exito en tool calling estricto es del 33,7% (58/172): dos de cada tres llamadas no estaran en formato estricto, por lo que se requiere validacion y reintento en produccion.
- El uso de etiquetas tool_call depende del desbloqueo de dos filas de embedding; si se reentrena o fusiona el adaptador sin conservar ese cambio, o si se cuantiza en formatos que alteren el embedding, el comportamiento puede degradarse.
- El test `notool` baja 10 puntos (de 90% a 80%) respecto al base: hay un riesgo leve de respuestas directas degradadas en formato o extraccion.
- Sobreajuste al formato de evaluacion: el prompt de entrenamiento replica exactamente la plantilla con definiciones de herramientas y nombres normalizados; prompts con otro formato podrian dar tasas mas bajas.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas son especificas del benchmark `mbft` y de 20 pruebas unitarias de Python.
- Licencia Apache 2.0 permite uso comercial del adaptador y del base, pero cualquier uso en produccion debe revisar el modelo base Qwen2.5-Coder-1.5B-Instruct, que tambien es Apache 2.0.
- Es un experimento reciente con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni revisiones de terceros; tratalo como prototipo investigable y no como dependencia estable.
- La ventana de contexto y la cuantizacion no estan documentadas en la model card; hereda las limitaciones del base, que no se detallan aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danyal-Yousafzai/Qwen2.5-Coder-1.5B-Instruct-MegaBit-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Pull request del proyecto megabit-finetune: https://github.com/Sumama-Jameel/megabit-finetune/pull/3
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/danyalyousafzai/fine-tuning
- Perfil de GitHub del autor: https://github.com/Danyal-Yousafzai
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/danyal-yousafzai/
- Dataset principal: https://huggingface.co/datasets/Sumama-Jameel/megabit-trajectories
- Dataset de replay de Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
