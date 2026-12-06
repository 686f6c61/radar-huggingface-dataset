# AletheiaAING/gemma-3-1b-csw-best-pruned-fp8

## Resumen

`gemma-3-1b-csw-best-pruned-fp8` es un modelo de generacion de texto derivado de `google/gemma-3-1b-it`, desarrollado por AletheiaAING y especializado en dos tareas concretas sobre lenguas africanas: code-switching (alternancia de lenguas dentro de una misma frase) y reescritura con abundancia de modismos. El modelo parte de la arquitectura Gemma 3 de Google, un transformer decoder-only, y ha sido podado a un vocabulario de 108.172 tokens y cuantizado a FP8 (8 bits) para su despliegue en vLLM. El resultado son aproximadamente 822 millones de parametros reales (segun los safetensors) y un repositorio de 0,9 GB.

El modelo cubre 37 lenguas africanas, entre ellas yoruba, hausa, igbo, suajili, zulu, xhosa, afrikaans, amharico, somali, ruandes, lingala, luganda, shona, chichewa, setsuana, malgache, wolof, ewé, twi, oromo y tigrina, ademas de ingles como lengua de mezcla. No realiza traduccion convencional: su funcion es transformar texto en variantes code-switched o idiomáticas, con un bloque de etiquetas que marca los segmentos alternados o los modismos empleados.

Es relevante porque las herramientas de generacion de texto para lenguas africanas con alternancia de codigo son escasas, y este modelo aborda un caso de uso muy concreto (generacion de datos sinteticos para ASR, TTS, deteccion de cambio de lengua y entrenamiento de chatbots multilingues) con un formato de prompt estricto y una licencia permisiva con atribucion. Su tamano reducido permite ejecutarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 822.510.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits); pesos en safetensors |
| Idiomas soportados | yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti (37 lenguas africanas, mas ingles como lengua de mezcla) |
| Licencia | other (uso comercial y no comercial libre con atribucion a AletheiaAING; se aplican ademas los Terminos de Uso de Gemma) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Gemma 3 de 1B en su variante instruct (`google/gemma-3-1b-it`). La arquitectura subyacente es un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, tal como corresponde a la familia Gemma 3. Sobre esa base, el autor ha aplicado una poda del vocabulario hasta 108.172 tokens y una cuantizacion a FP8 orientada a la inferencia en vLLM. El modelo conserva la funcionalidad conversacional del modelo base, pero se ha especializado mediante un formato de prompt propio con etiquetas de tarea (`<hm>`, `<ood>`) y codigos de lengua entre angulos (`<yor>`, `<eng>`, etc.).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el proceso de especializacion. La model card indica que la calidad se mantiene igual que la del modelo completo `gemma-3-1b-csw-best`, del que deriva. La innovacion tecnica principal es el formato de salida estructurado: el modelo genera un bloque `<dev>` que lista los segmentos alternados o los modismos utilizados, lo que facilita la validacion automatica y el filtrado de salidas. La poda de vocabulario reduce el tamano del modelo y acelera la decodificacion sin degradar la calidad declarada.

## Capacidades

- Generacion de texto con code-switching controlado: transforma texto en ingles o en una lengua base en una version que mezcla frases de una segunda lengua, seleccionable mediante el codigo de tres letras.
- Reescritura idiomática: convierte texto plano en una version con expresiones coloquiales, refranes y comparaciones propias de hablantes nativos.
- Combinacion de ambas tareas (`hm_ood`): reescribe texto ya code-switched manteniendo la alternancia y anadiendo modismos.
- Generacion de datos sinteticos etiquetados: el bloque `<dev>` marca los segmentos alternados o los modismos, util para entrenar y evaluar detectores de cambio de lengua.
- Soporte de conversacion de un solo turno con formato de prompt estricto (una unica instruccion de usuario, sin system prompt).
- Cobertura multilingue de 37 lenguas africanas con codigos ISO de tres letras.
- No realiza traduccion convencional; la model card lo desaconseja explicitamente para esa tarea.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de datos de chat code-switched: a partir de instrucciones en ingles o en una sola lengua, el modelo produce consultas y respuestas que mezclan lenguas como hablan realmente los usuarios, lo que permite entrenar chatbots mas robustos ante mensajes mixtos.
- Creacion de guiones para ASR y TTS: se generan frases code-switched para que hablantes nativos las graben, y listas de palabras con las frases alternadas; el texto debe revisarse antes de grabar el audio.
- Pruebas de estres de sistemas NLP: se fabrican entradas mezcladas para comprobar como responden traductores, herramientas de identificacion de lengua o modelos de analisis de sentimiento y NER ante alternancia de codigo.
- Entrenamiento y evaluacion de detectores de cambio de lengua: el bloque `<dev>` proporciona spans etiquetados de las frases alternadas, directamente utilizables como datos supervisados.
- Redaccion de copys y dialogos con tono natural: la tarea `ood` reescribe textos planos en estilo idiomatico para relatos, dialogos de videojuegos, publicaciones en redes o anuncios, con revision posterior por un hablante nativo.
- Ensenanza de lenguas: mostrar a estudiantes como los hablantes mezclan lenguas y que refranes emplean, con ejemplos generados y revisados.
- Aumento de datos para modelos propios: generar multiples variantes por prompt mediante muestreo o MBR y filtrar las salidas validas para ampliar corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos FP8 (955 MB declarados), mas overhead de KV cache y activaciones; con contexto corto cabe en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU con soporte de FP8 en vLLM (H100, L40S, A100 con kernels adecuados); en GPUs consumer sin FP8 nativo puede requerir conversion o ejecucion en precision superior.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM, aunque el soporte de FP8 en consumer es limitado y puede requerir fallback a FP16/BF16.
- Opciones de despliegue: vLLM es el destino declarado por el autor; llama.cpp, Ollama o TGI no se mencionan y requeririan conversion de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-csw-best-pruned-fp8 | 822 M | no disponible | 37 lenguas africanas + ingles | other (atribucion + Gemma Terms) | Hugging Face, 95 descargas |
| google/gemma-3-1b-it | 1 B | no disponible | multilingue amplio | Gemma Terms of Use | Hugging Face |
| gemma-3-1b-csw-best (modelo completo del mismo autor) | no disponible | no disponible | 37 lenguas africanas | other | Hugging Face |

La comparativa con alternativas de la misma categoria (generacion code-switched para lenguas africanas) no esta disponible en la informacion proporcionada; el modelo completo del mismo autor es la referencia directa, con calidad declarada equivalente y mayor tamano de vocabulario.

## Limitaciones y advertencias

- Todo el texto generado es sintetico; la model card recomienda filtrarlo y revisarlo por un hablante nativo antes de usarlo.
- Algunos segmentos marcados en `<dev>` pueden ser torpes o inventados, como reconoce el propio autor en los ejemplos de la model card.
- No es un modelo de traduccion; usarlo para traducir produce resultados no fiables.
- El formato de prompt es estricto: una sola instruccion de usuario, sin system prompt, codigos de tres letras entre angulos, dos espacios tras los dos puntos y tokenizer propio del repositorio. Desviarse del formato degrada la salida.
- Si falta el bloque `<dev>` en la salida, debe considerarse invalida y volver a muestrear.
- Riesgo de alucinacion en modismos y expresiones idiomaticas, especialmente en lenguas con menos datos.
- No se documentan sesgos especificos, pero al derivar de Gemma 3 hereda los sesgos del modelo base.
- Licencia: uso comercial permitido con atribucion obligatoria a AletheiaAING y conservacion del aviso; se aplican ademas los Terminos de Uso de Gemma de Google, que imponen restricciones adicionales.
- La cuantizacion FP8 limita el despliegue a stacks con soporte adecuado (vLLM); en otros entornos puede requerir conversion.
- No hay informacion sobre longitud de contexto maxima ni sobre rendimiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-best-pruned-fp8
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de Uso de Gemma: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
