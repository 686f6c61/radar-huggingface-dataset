# AletheiaAING/gemma-3-1b-csw-best-pruned

## Resumen

gemma-3-1b-csw-best-pruned es un ajuste fino del modelo google/gemma-3-1b-it desarrollado por AletheiaAING, orientado a dos tareas concretas de generacion de texto en 37 lenguas africanas: la alternancia de codigo (code-switching), que reproduce el habla mezclada de dos idiomas tal como ocurre en conversaciones reales, y la reescritura idiomatica, que transforma un texto plano en una version coloquial cargada de expresiones propias de hablantes nativos. El modelo no traduce: reformula y enriquece el texto manteniendo el significado.

La variante "pruned" recorta el vocabulario del modelo original de 262.144 a 108.172 tokens, eliminando las entradas no utilizadas, lo que reduce el tamano a aproximadamente 0,82B parametros (947.124.352 segun los pesos en safetensors) y 1,9 GB en bf16, sin perdida de calidad segun el autor. Se distribuye bajo una licencia propia que permite uso comercial y no comercial con atribucion, sujeta ademas a los Terminos de Uso de Gemma.

Su relevancia radica en cubrir un nicho poco atendido: la generacion controlada de texto code-switched y idiomatico para lenguas africanas, util para aumentar datos de entrenamiento de chatbots, ASR y TTS, y para probar la robustez de sistemas de PLN ante entradas mezcladas. El modelo expone una interfaz de prompts con etiquetas de tarea y bloques de marcas que facilitan el filtrado y la validacion de las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino de google/gemma-3-1b-it |
| Parametros totales | 947.124.352 (aprox. 0,82B tras el pruning del vocabulario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 1,9 GB) |
| Idiomas soportados | 37 lenguas africanas: yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti (lista de tags; la model card menciona 37 en total) |
| Licencia | other (uso comercial y no comercial con atribucion a AletheiaAING; aplican los Terminos de Uso de Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 en su variante de 1B parametros, y se ha ajustado mediante fine-tuning supervisado para dos tareas especificas. La modificacion estructural principal es el pruning del vocabulario: se conservan 108.172 de los 262.144 tokens originales, lo que reduce el embedding y la cabeza de salida y baja el total a unos 0,82B parametros efectivos. Segun el autor, la calidad se mantiene identica a la del modelo completo gemma-3-1b-csw-best.

El entrenamiento se orienta a un formato de prompt estricto con etiquetas de tarea (`<hm>` para code-switching y `<ood>` para reescritura idiomatica), codigos de idioma de tres letras entre parentesis angulares y un bloque `<dev>` en la salida que lista las expresiones mezcladas o los idiomas utilizados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card insiste en usar el tokenizer del propio repositorio y en escribir las etiquetas como texto plano.

## Capacidades

- Generacion de texto con alternancia de codigo controlada: dado un texto en ingles (`eng_hm`) o en la lengua base (`m_hm`), produce la misma idea mezclando frases de la lengua secundaria indicada.
- Reescritura idiomatica: convierte texto plano en una version coloquial con refranes, comparaciones y expresiones nativas (`eng_ood`, `m_ood`).
- Combinacion de ambas tareas (`hm_ood`): reescribe un texto ya code-switched manteniendo la mezcla y anadiendo idiomatismos.
- Etiquetado de spans: el bloque `<dev>` de la salida marca las frases mezcladas o los idiomas empleados, lo que permite extraer anotaciones de forma automatica.
- Cobertura multilingue en 37 lenguas africanas, con pares de mezcla predefinidos en la tabla de idiomas de la model card.
- Generacion de variantes multiples por prompt mediante muestreo, util para aumentar datos y para seleccion con MBR.
- No realiza traduccion simple; el autor remite explicitamente a un modelo de traduccion para esa funcion.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Aumento de datos para chatbots: tomar instrucciones en ingles o en una sola lengua y generar versiones code-switched (`eng_hm`, `m_hm`) para que los asistentes aprendan a manejar mensajes en los que el usuario mezcla idiomas, algo frecuente en contextos urbanos africanos.
- Generacion de guiones para ASR y TTS: producir frases mezcladas para que hablantes nativos las lean en estudio, ampliando corpus de voz; el texto generado debe revisarse antes de grabar.
- Pruebas de robustez: crear entradas mixtas para evaluar como responden chatbots, sistemas de traduccion, detectores de idioma o modelos de NER y analisis de sentimiento ante texto code-switched.
- Entrenamiento de detectores de cambio de codigo: el bloque `<dev>` proporciona spans etiquetados que sirven como datos supervisados para modelos de deteccion de alternancia.
- Copy y dialogos con tono natural: reescribir textos planos en estilo idiomatico (`ood`) para relatos, dialogos de videojuegos, publicaciones en redes o anuncios, con revision posterior por un hablante nativo.
- Didactica de lenguas: mostrar a estudiantes como los hablantes reales mezclan idiomas y que expresiones coloquiales emplean, usando las salidas como material de ejemplo.
- Aumento de corpus propios: generar muchas variantes por prompt mediante muestreo y filtrado para entrenar modelos propios de PLN en lenguas africanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 1,9 GB de pesos requieren aproximadamente 2-3 GB de VRAM incluyendo overhead de activaciones y cache; en cuantizaciones de 8 bits o 4 bits cabria en menos de 1,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU consumer, incluidas las integradas con memoria unificada suficiente.
- Opciones de despliegue: transformers con el tokenizer del repositorio, llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors, y vLLM o TGI para servir en produccion; el autor solo garantiza el uso del tokenizer incluido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-csw-best-pruned | 947.124.352 | no disponible | Code-switching e idiomatismos en 37 lenguas africanas | other (atribucion + Terminos Gemma) | Hugging Face |
| google/gemma-3-1b-it | aprox. 1B | no disponible en esta ficha | Instrucciones generales, multilingue | Terminos de Uso de Gemma | Hugging Face |
| gemma-3-1b-csw-best | aprox. 1B (vocabulario completo) | no disponible | Code-switching e idiomatismos | other (atribucion + Terminos Gemma) | Hugging Face |

La comparativa con otros ajustes especializados en code-switching para lenguas africanas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Todo el texto generado es sintetico; el autor recomienda filtrarlo y revisarlo por hablantes nativos antes de usarlo en produccion o en datasets.
- El modelo no traduce; usarlo para traduccion produce resultados incorrectos.
- El formato de prompt es estricto: etiquetas en texto plano, codigos de tres letras entre parentesis angulares, dos espacios tras los dos puntos y tokenizer del repositorio; desviarse invalida la salida.
- Si falta el bloque `<dev>` en la salida, esta debe considerarse invalida y volver a muestrear.
- Los pares de lenguas para `<hm>` estan limitados a los definidos en la tabla de idiomas de la model card.
- No se documentan sesgos especificos, pero al derivar de Gemma 3 hereda los sesgos del modelo base y de los datos de ajuste fino.
- Riesgo de alucinacion en la generacion de idiomatismos y frases mezcladas, especialmente en lenguas con menos datos.
- La licencia permite uso comercial con atribucion obligatoria a AletheiaAING y sujecion a los Terminos de Uso de Gemma; conviene revisar ambas antes de desplegar.
- El pruning del vocabulario implica que el tokenizer original de Gemma no es compatible; hay que usar el del repositorio.
- No hay datos publicados de contexto maximo, benchmarks ni cuantizaciones oficiales, lo que limita la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-best-pruned
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
