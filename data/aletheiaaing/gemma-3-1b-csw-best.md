# AletheiaAING/gemma-3-1b-csw-best

## Resumen

gemma-3-1b-csw-best es un ajuste fino (fine-tuning) del modelo google/gemma-3-1b-it desarrollado por AletheiaAING. Su proposito es la generacion de texto con code-switching (mezcla de idiomas dentro de una misma frase) y la reescritura idiomatica en 37 lenguas africanas, incluyendo yoruba, hausa, igbo, suajili, zulu, xhosa, afrikaans, amharico, somali, ruandes, lingala, ganda, shona, chichewa, sesoto, setsuana, malgache, wolof, ewe, twi, oromo y tigrinya, entre otras. El modelo parte de la arquitectura Gemma 3 de 1.300 millones de parametros, con vocabulario completo y pesos en bf16.

El modelo resuelve un problema concreto: la mayoria de los corpus y sistemas de PLN estan dominados por texto monolingue formal, mientras que el habla real en Africa mezcla idiomas de forma natural. Este modelo genera variantes code-switched y reescrituras con expresiones idiomaticas a partir de una frase de entrada, util para aumentar datos de entrenamiento, probar sistemas y producir texto conversacional mas natural. No es un modelo de traduccion: transforma el registro y la mezcla linguistica, no el significado entre lenguas.

Con 1.300 millones de parametros y un tamano de repositorio de 2,6 GB, es un modelo ligero que puede ejecutarse en hardware de consumo. Su relevancia actual radica en cubrir lenguas africanas de bajos recursos con una tarea poco atendida (code-switching controlado y reescritura idiomatica) sobre una base moderna como Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante gemma3_text) |
| Parametros totales | 1.301.875.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; pesos publicados en bf16 |
| Idiomas soportados | yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti (37 lenguas africanas segun la model card) |
| Licencia | other (uso comercial y no comercial con atribucion a AletheiaAING; se aplican ademas los Terminos de Uso de Gemma) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3. Conserva la arquitectura y el vocabulario completo del modelo base, con pesos en bf16 y un repositorio de 2,6 GB. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales al ajuste fino.

La innovacion principal no es arquitectonica sino de control de tareas: el modelo se activa mediante etiquetas de tarea en el prompt (`<hm>` para code-switching, `<ood>` para reescritura idiomatica, `hm_ood` para reescritura sobre texto ya mezclado) y codigos de tres letras entre parentesis angulares para seleccionar la lengua base y la lengua de mezcla. La salida incluye un bloque `<dev>` que enumera las frases mezcladas o los idiomas utilizados, lo que facilita el filtrado y la verificacion automatica de las generaciones. Esta estructura de salida etiquetada es el mecanismo que permite usar el modelo como generador de datos anotados.

## Capacidades

- Generacion de texto con code-switching controlado: mezcla una segunda lengua en frases de la lengua base, con seleccion explicita de la lengua de mezcla.
- Reescritura idiomatica: convierte texto plano en una version conversacional con expresiones idiomaticas, refranes y comparaciones propias de hablantes nativos.
- Combinacion de ambas tareas (`hm_ood`): reescritura idiomatica sobre texto ya code-switched, manteniendo la mezcla.
- Salida estructurada con bloque `<dev>` que marca las frases mezcladas o los idiomas usados, util para etiquetado y deteccion.
- Cobertura de 37 lenguas africanas, incluidas yoruba, hausa, igbo, suajili, zulu, xhosa, afrikaans, amharico, somali, wolof, twi, oromo y tigrinya.
- Generacion de variantes multiples mediante muestreo, con posibilidad de seleccion por MBR (minimum Bayes risk) segun la model card.
- No realiza traduccion simple: la model card indica explicitamente que para traducir debe usarse un modelo de traduccion.
- Soporte de tool calling, agentes, vision o audio: no disponible segun la informacion proporcionada.

## Casos de uso

- Aumento de datos de chat e instrucciones: convertir consultas de usuario o respuestas de asistente de ingles o de una sola lengua a variantes code-switched con `eng_hm` o `m_hm`, para que los modelos conversacionales aprendan a manejar mensajes que mezclan idiomas como lo hacen los hablantes reales.
- Generacion de datos para ASR y TTS: producir frases code-switched para guiones de grabacion, texto de entrenamiento de modelos de lenguaje y listas de palabras con las frases mezcladas; el audio debe grabarse con hablantes reales y el texto revisarse por un nativo.
- Pruebas de robustez de sistemas: generar entradas multilingues para comprobar como responden chatbots, sistemas de traduccion, identificadores de lengua o modelos de sentimiento y NER ante texto mezclado.
- Entrenamiento y evaluacion de detectores de code-switching: el bloque `<dev>` marca las frases cambiadas, de modo que se obtienen spans etiquetados para entrenar o evaluar detectores de mezcla de lenguas.
- Redaccion de copys y dialogos naturales: reescribir texto plano en estilo idiomatico y conversacional (`ood`) para relatos, dialogos de videojuegos, publicaciones en redes o anuncios, con revision posterior por un hablante nativo.
- Ensenanza de lenguas: mostrar a estudiantes como los hablantes mezclan idiomas y que refranes y expresiones usan en contextos cotidianos.
- Generacion masiva de datos de entrenamiento propios: producir muchas variantes por prompt mediante muestreo multiple o MBR y filtrarlas antes de incorporarlas a un pipeline de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6-3 GB de pesos, mas memoria para el contexto y el runtime; en la practica, unos 4-6 GB con contexto moderado.
- Cuantizacion: aunque no se publican versiones GGUF en el repositorio, al tratarse de un modelo de 1.300 millones de parametros es viable cuantizarlo a 8 bits o 4 bits para reducir la VRAM por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 6 GB de VRAM, y en CPU con cuantizacion.
- Opciones de despliegue: transformers con PyTorch, vLLM, llama.cpp u Ollama tras conversion a GGUF, y TGI. La model card exige usar el tokenizer del repositorio y escribir las etiquetas de tarea como texto plano.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-csw-best | 1.300 M | no disponible | Code-switching e idiomatico en 37 lenguas africanas | other (atribucion + terminos Gemma) | Hugging Face |
| google/gemma-3-1b-it | 1.000 M aprox. (familia 1B) | no disponible | Instrucciones generales multilingues | Gemma Terms of Use | Hugging Face |
| Modelos de traduccion para lenguas africanas (p. ej. NLLB-200) | variable | no disponible | Traduccion entre lenguas | variable | Hugging Face |

La comparativa con alternativas especificas de code-switching para lenguas africanas no esta disponible en la informacion proporcionada. Frente al modelo base Gemma 3 1B, la diferencia clave es la especializacion en tareas de mezcla de lenguas y reescritura idiomatica con salida etiquetada, no una mejora general de capacidades.

## Limitaciones y advertencias

- Todo el texto generado es sintetico; la model card recomienda filtrarlo y revisarlo por hablantes nativos antes de usarlo en produccion o en datasets.
- El modelo no traduce: para translation debe emplearse un modelo especifico.
- La salida puede ser invalida si falta el bloque `<dev>`; en ese caso debe muestrearse de nuevo.
- Requiere seguir estrictamente el formato de prompt: una sola etiqueta de tarea, codigos de tres letras entre parentesis angulares, dos espacios tras los dos puntos y el tokenizer del repositorio.
- La licencia es "other" con atribucion obligatoria a AletheiaAING y sujeta a los Terminos de Uso de Gemma; conviene revisar ambas condiciones antes de uso comercial.
- No se dispone de datos publicados sobre sesgos, tasas de alucinacion ni evaluacion cuantitativa de calidad por lengua.
- La cobertura de 37 lenguas no garantiza la misma calidad en todas ellas; la propia model card sugiere revision nativa.
- El contexto maximo no se especifica en la informacion disponible, lo que limita la planificacion de cargas con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-best
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de Uso de Gemma: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
