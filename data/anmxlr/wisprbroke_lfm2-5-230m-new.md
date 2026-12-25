# anmxlr/wisprbroke_lfm2.5-230m-new

## Resumen

`wisprbroke_lfm2.5-230m-new` es una cuantizacion en GGUF del modelo base LiquidAI/LFM2.5-230M, publicada por el usuario anmxlr el 22 de diciembre de 2026. Se trata de un modelo de 229.693.184 parametros (aproximadamente 230 millones) afinado especificamente para limpiar y corregir texto transcrito por voz sin necesidad de system prompts. El autor lo distribuye bajo licencia Apache 2.0 y lo orienta a ejecucion totalmente local.

El modelo nace de la aplicacion WisprBroke, cuyo caso de uso es la dictacion por voz: el texto que sale de un motor de reconocimiento automatico del habla suele contener muletillas, repeticiones, puntuacion incorrecta y errores de transcripcion. En lugar de usar un LLM generalista con un system prompt largo, este modelo esta afinado para realizar esa tarea de limpieza directamente, lo que reduce la latencia y el consumo de tokens. Es relevante ahora porque demuestra una tendencia creciente: modelos pequenos y especializados que corren en el dispositivo del usuario y compiten en velocidad con modelos mucho mayores.

Al estar basado en LFM2.5-230M de LiquidAI, hereda la arquitectura y el entrenamiento del modelo original, aunque la informacion disponible no detalla las modificaciones exactas introducidas en el afinado. El repositorio ocupa 0,2 GB y cuenta con 186 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de LiquidAI/LFM2.5-230M) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (`en` segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de su base, LiquidAI/LFM2.5-230M, un modelo de lenguaje de aproximadamente 230 millones de parametros desarrollado por LiquidAI. No se detallan el numero de capas, el tipo de atencion, la ventana de contexto ni la composicion del dataset de entrenamiento. Tampoco se especifica si el afinado para WisprBroke se realizo mediante SFT, DPO u otra tecnica, ni el volumen de datos utilizados.

Lo unico documentado es el objetivo del entrenamiento: limpiar y corregir texto transcrito sin depender de system prompts. Esta especializacion implica que el modelo ha sido ajustado para recibir directamente la transcripcion bruta y devolver el texto corregido, lo que evita la sobrecarga de un prompt de sistema en cada peticion y acelera la inferencia. No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades

- Generacion de texto en ingles orientada a la correccion y limpieza de transcripciones de voz.
- Eliminacion de muletillas, repeticiones y errores tipicos del habla transcrita.
- Correccion de puntuacion y mayusculas en el texto resultante.
- Funcionamiento sin system prompts: la tarea esta incorporada en los pesos.
- Inferencia local en el dispositivo del usuario.
- Soporte conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Dictado por voz en escritorio: el modelo recibe la salida bruta del motor ASR y devuelve texto limpio y puntuado, ejecutandose en local y sin enviar datos a la nube.
- Integracion en la aplicacion WisprBroke: es el caso para el que fue construido; se usa como paso posterior a la transcripcion para producir texto listo para pegar en cualquier editor.
- Notas rapidas en movil o portatil: al ocupar 0,2 GB en GGUF, cabe en dispositivos con poca memoria y permite dictar notas sin conexion.
- Correccion de subtitulos: se puede aplicar a transcripciones de video generadas por ASR para eliminar repeticiones y anadir puntuacion antes de publicarlas.
- Procesamiento por lotes de transcripciones: su tamano reducido permite procesar grandes volumenes de texto transcrito en CPU con llama.cpp, con bajo coste por documento.
- Asistente de escritura por voz en herramientas internas: integrado en un pipeline que captura audio, transcribe y pasa el resultado por este modelo antes de enviarlo a un CMS o a un sistema de tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un GGUF de aproximadamente 230 millones de parametros, el modelo cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0,2 GB) y el numero de parametros, la inferencia en cuantizaciones de 4 bits deberia situarse en torno a unos pocos cientos de MB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada para este tamano, y tambien es viable en Apple Silicon y en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el Hub indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles; el autor afirma que es significativamente mas rapido que usar LLMs generalistas con system prompts, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anmxlr/wisprbroke_lfm2.5-230m-new | 229,7M | No disponible | Apache 2.0 | GGUF | Afinado para limpiar transcripciones de voz sin system prompts |
| LiquidAI/LFM2.5-230M | Aproximadamente 230M | No disponible | No disponible en esta ficha | No disponible | Modelo base del anterior; tarea generalista |
| Alternativas de correccion de texto con modelos pequenos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparativa fiable es frente a su modelo base: este checkpoint anade la especializacion en limpieza de transcripciones y se distribuye en GGUF listo para inferencia local. No hay datos de rendimiento que permitan compararlo numericamente con otros modelos.

## Limitaciones y advertencias

- Solo se declara soporte de ingles (`en`); el comportamiento en castellano u otros idiomas no esta documentado.
- Al ser un modelo de 230 millones de parametros, su capacidad de razonamiento y de conocimiento general es limitada; esta pensado exclusivamente para la tarea de limpieza de texto.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de reescritura, un modelo pequeno puede introducir cambios no deseados en el contenido.
- La longitud de contexto no esta documentada, por lo que no se recomienda usarlo con transcripciones muy largas sin verificar el comportamiento.
- La model card no detalla el proceso de afinado ni el dataset utilizado, lo que dificulta evaluar sesgos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los terminos del modelo base LiquidAI/LFM2.5-230M antes de desplegarlo en produccion.
- Es un repositorio de un usuario individual con 186 descargas y 1 like; no consta validacion externa ni mantenimiento a largo plazo.
- No se documentan cuantizaciones concretas disponibles dentro del repositorio de 0,2 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anmxlr/wisprbroke_lfm2.5-230m-new
- Pagina del proyecto WisprBroke: https://www.anmxlr.dev/wisprbroke
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
