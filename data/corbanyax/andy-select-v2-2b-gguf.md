# corbanyax/andy-select-v2-2b-GGUF

## Resumen

Andy-Select v2 2B es un modelo de seleccion de acciones para agentes moviles Android, desarrollado por el usuario corbanyax y publicado en Hugging Face. No es un modelo conversacional de proposito general: es un selector de acciones de un solo paso que, dado un objetivo, el arbol de accesibilidad de la pantalla y una lista numerada de acciones permitidas, elige la siguiente accion y devuelve una confianza calibrada para que el agente pueda actuar o ceder el control al usuario. Deriva del modelo base Qwen/Qwen3.5-2B mediante fine-tuning y destilacion, y se distribuye en formato GGUF para su uso con llama.cpp en dispositivos moviles.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y se ofrece en cuantizacion Q4_K_M (1,27 GB) y BF16 (3,78 GB), lo que permite inferencia en CPU de un telefono de gama media. Su relevancia actual reside en que demuestra que un modelo de 2B puede superar en precision a modelos mas grandes en una tarea acotada de agente GUI: obtiene 0,655 de exactitud por paso en AndroidControl frente a 0,501 de Qwen3.5 4B y 0,444 de Gemma 4 E2B, con un error de calibracion esperado (ECE) de 0,026 tras escalado de temperatura.

La version v2 mejora en +0,020 la exactitud respecto a v1 (McNemar p = 0,001), principalmente en pasos de tipo `wait`, gracias a un prompt ampliado con linea de cambio de pantalla y carga, ademas de posiciones de elementos. El autor indica que existe una version posterior, corbanyax/andy-select-v3-2b-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen3.5-2B (fine-tuning) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de inferencia con `n_ctx=4096`) |
| Tipos de cuantizacion | Q4_K_M y BF16 (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parametros, y se especializa mediante fine-tuning y destilacion para la tarea de seleccion de acciones en agentes Android. El dataset declarado es corbanyax/andy-android-steps y la evaluacion se realiza sobre AndroidControl. El autor tambien publica adaptadores LoRA (andy-select-2b-lora) que pueden fusionarse en Qwen3.5-2B para reproducir el modelo.

La innovacion tecnica principal no esta en la arquitectura sino en el procedimiento de decision: cada accion candidata se puntua por log-verosimilitud, se aplica softmax con una temperatura calibrada (T = 0,907 para el archivo Q4_K_M) y el agente actua solo si la probabilidad de la mejor accion supera un umbral tau80 = 0,4494. Este esquema de scoring sobre un conjunto cerrado de candidatos garantiza que la salida nunca sea malformada: el autor reporta 0 respuestas malformadas en generacion libre con gramatica. La calibracion de temperatura reduce el ECE a 0,026. El prompt version 2 incorpora una linea de cambio de pantalla y carga, ademas de las posiciones en pixeles de los elementos del arbol de accesibilidad.

## Capacidades

- Seleccion de acciones Android de un solo paso sobre un conjunto cerrado de candidatos (tap, scroll, back, home, wait, done, handoff).
- Estimacion de confianza calibrada por paso (ECE 0,026), con capacidad de cesion al usuario cuando la confianza es baja: cede el 22,4% de los pasos y es 0,750 exacto en el resto.
- Garantia de salida valida: el scoring restringe la eleccion a la lista permitida; la generacion libre con gramatica produjo 0 respuestas malformadas.
- Procesamiento del arbol de accesibilidad: identificadores, clase, etiqueta, flags, profundidad y limites en pixeles de cada elemento.
- Uso de historial de acciones y de la pantalla anterior (cambio de pantalla y carga) para desambiguar pasos.
- Inferencia en dispositivo (on-device) en CPU, sin GPU.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y etiquetado solo para ingles.
- No dispone de vision, audio, tool calling generico ni modo de razonamiento extendido; su alcance es la seleccion de acciones.

## Casos de uso

- Agentes de automatizacion Android en produccion: el modelo decide el siguiente paso sobre el arbol de accesibilidad y devuelve una confianza que permite al orquestador actuar o pedir intervencion humana, reduciendo acciones erroneas en flujos largos.
- Asistentes de accesibilidad en el propio telefono: al ejecutarse en CPU con Q4_K_M (1,27 GB), permite guiar a usuarios con dificultades motoras o visuales paso a paso sin enviar datos de pantalla a la nube.
- Automatizacion de pruebas de UI: un pipeline de QA puede usar el modelo para generar y validar secuencias de acciones sobre una app a partir de un objetivo en lenguaje natural, aprovechando la salida siempre valida.
- Relleno de formularios y navegacion de apps: con el historial de acciones y la pantalla previa, el modelo elige entre campos, botones y scroll para completar tareas repetitivas de introduccion de datos.
- Enrutado con cesion al humano en asistentes de soporte: el umbral tau80 permite que el sistema derive al operador los pasos ambiguos (22,4% en la evaluacion) y resuelva el resto de forma autonoma.
- Prototipado e investigacion en agentes GUI: al ser un modelo pequeno y calibrado, sirve como componente de referencia para comparar politicas de seleccion de acciones y estudiar el equilibrio entre autonomia y seguridad.
- Despliegue en dispositivos de gama media sin GPU: el ejemplo del autor en un OnePlus Nord CE5 (solo CPU) da unos 8,7 s por decision con estado guardado y unos 27 s desde cero, adecuado para tareas asincronas mas que para interaccion en tiempo real.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre AndroidControl, muestra de test de 2.003 pasos:

| Modelo | Exactitud por paso | Tamano de archivo | Probado en telefono |
|---|---|---|---|
| Andy-Select v2 2B Q4_K_M (este repo) | 0,655 | 1,27 GB | si (via v1, mismo tamano, solo CPU) |
| Qwen3.5 4B Q4_K_M | 0,501 | 2,74 GB | no |
| Gemma 4 E2B Q4_0 | 0,444 | 2,84 GB | no |
| Qwen3.5 2B Q4_K_M (base sin fine-tuning) | 0,335 | 1,28 GB | si, solo CPU |

Metricas adicionales del model-index: exactitud por paso 0,655 con Q4_K_M y scoring de candidatos; ECE de 0,026 tras escalado de temperatura. En el umbral de entrega, cede el 22,4% de los pasos al usuario y es 0,750 exacto en el resto. La mejora de v2 sobre v1 es de +0,020 en exactitud sobre los mismos pasos (McNemar p = 0,001).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU, Q4_K_M ocupa 1,27 GB de memoria y BF16 3,78 GB.
- GPU recomendadas: no aplica para el caso de uso objetivo; puede ejecutarse en cualquier GPU con suficiente memoria si se desea, pero el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria para Q4_K_M, aunque el objetivo es el telefono.
- Despliegue: llama.cpp y llama-cpp-python; el autor proporciona `andy_select.py` para renderizar el prompt y puntuar candidatos, ademas de una gramatica para generacion libre.
- Latencia y throughput: en un OnePlus Nord CE5 (solo CPU), unos 8,7 s por decision con estado guardado y unos 27 s desde cero.
- Nota: la temperatura y el umbral estan ajustados para el archivo Q4_K_M y el prompt version 2; si se cambia cualquiera de los dos, deben reajustarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud AndroidControl | Licencia | Formato |
|---|---|---|---|---|---|
| Andy-Select v2 2B | 1,88 B | 4096 | 0,655 | apache-2.0 | GGUF |
| Qwen3.5 4B | no disponible | no disponible | 0,501 | no disponible | GGUF |
| Gemma 4 E2B | no disponible | no disponible | 0,444 | no disponible | GGUF |
| Qwen3.5 2B (base) | 1,88 B | no disponible | 0,335 | no disponible | GGUF |

## Limitaciones y advertencias

- Modelo especializado: solo selecciona acciones de una lista cerrada; no es un chatbot ni un modelo de proposito general.
- Idioma: unicamente ingles; el rendimiento en otros idiomas no esta documentado.
- Sesgos: no se documentan sesgos especificos; al entrenarse sobre AndroidControl, puede heredar los sesgos de esa distribucion de apps y flujos.
- Alucinacion: el scoring sobre candidatos evita salidas malformadas, pero la eleccion puede ser incorrecta; el ECE de 0,026 no elimina el riesgo de acciones erroneas en pantallas fuera de distribucion.
- Calibracion dependiente del artefacto: T y tau80 estan ajustados para el archivo Q4_K_M y el prompt version 2; cambiarlos invalida la calibracion.
- Rendimiento movil: 8,7-27 s por decision en CPU limita su uso a flujos asincronos, no a interaccion en tiempo real.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- Version superada: el autor indica una version posterior, corbanyax/andy-select-v3-2b-GGUF, por lo que v2 puede quedar obsoleta.
- Benchmarks no verificados: los resultados del model-index estan marcados como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- Version v1: https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Adaptadores LoRA: https://huggingface.co/corbanyax/andy-select-2b-lora
- Version posterior v3: https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/corbanyax/andy-android-steps
